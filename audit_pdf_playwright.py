import base64
import json
import sys
from pathlib import Path

import fitz
from playwright.sync_api import sync_playwright


def analyze_pdf_geometry(pdf_path: Path, out_dir: Path):
    doc = fitz.open(str(pdf_path))
    pages_info = []
    margin = 35.0  # slight 1pt tolerance around 36pt margin

    for idx, page in enumerate(doc):
        rect = page.rect
        pix = page.get_pixmap(dpi=150)
        img_path = out_dir / f"page_{idx + 1}.png"
        pix.save(str(img_path))

        text_dict = page.get_text("dict")
        spans_count = 0
        overflow_right = []
        overflow_bottom = []
        fonts_used = set()

        for block in text_dict.get("blocks", []):
            for line in block.get("lines", []):
                for span in line.get("spans", []):
                    txt = span.get("text", "").strip()
                    if not txt:
                        continue
                    spans_count += 1
                    fonts_used.add(span.get("font", ""))
                    x0, y0, x1, y1 = span["bbox"]
                    if x1 > rect.width - margin + 2:
                        overflow_right.append((round(x1, 1), txt[:40]))
                    if y1 > rect.height - 15:
                        overflow_bottom.append((round(y1, 1), txt[:40]))

        # Check drawings for brand colors (#D32F2F -> 0.827, 0.184, 0.184 | #1A237E -> 0.102, 0.137, 0.494)
        has_red = False
        has_navy = False
        for d in page.get_drawings():
            for key in ("fill", "color"):
                col = d.get(key)
                if isinstance(col, (tuple, list)) and len(col) == 3:
                    r, g, b = col
                    if abs(r - 0.827) < 0.05 and abs(g - 0.184) < 0.05:
                        has_red = True
                    if abs(r - 0.102) < 0.05 and abs(b - 0.494) < 0.05:
                        has_navy = True

        pages_info.append(
            {
                "page": idx + 1,
                "width": round(rect.width, 2),
                "height": round(rect.height, 2),
                "is_a4": abs(rect.width - 595.28) < 2 and abs(rect.height - 841.89) < 2,
                "text_chars": len(page.get_text().strip()),
                "spans_count": spans_count,
                "fonts": sorted(fonts_used),
                "has_primary_red": has_red,
                "has_navy_blue": has_navy,
                "has_footer_page_num": f"Trang {idx + 1} / {len(doc)}" in page.get_text(),
                "overflow_right": overflow_right,
                "overflow_bottom": overflow_bottom,
                "image_path": str(img_path),
            }
        )
    return pages_info


def run_playwright_visual_audit(pages_info):
    cards_html = []
    for p in pages_info:
        b64 = base64.b64encode(Path(p["image_path"]).read_bytes()).decode("ascii")
        cards_html.append(
            f'<div class="page-card" data-page="{p["page"]}">'
            f'<img src="data:image/png;base64,{b64}" />'
            f'</div>'
        )

    html = (
        "<!DOCTYPE html><html><body style='margin:0;background:#111;'>"
        + "".join(cards_html)
        + "</body></html>"
    )

    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(viewport={"width": 1280, "height": 900})
        page.set_content(html, wait_until="load")

        browser_checks = page.evaluate(
            """() => {
                const imgs = Array.from(document.querySelectorAll('.page-card img'));
                return imgs.map((img, i) => {
                    const canvas = document.createElement('canvas');
                    canvas.width = img.naturalWidth;
                    canvas.height = img.naturalHeight;
                    const ctx = canvas.getContext('2d');
                    ctx.drawImage(img, 0, 0);
                    const data = ctx.getImageData(0, 0, canvas.width, canvas.height).data;
                    let nonWhite = 0;
                    let redPixels = 0;
                    let navyPixels = 0;
                    for (let k = 0; k < data.length; k += 16) {
                        const r = data[k], g = data[k+1], b = data[k+2];
                        if (r < 248 || g < 248 || b < 248) nonWhite++;
                        if (r > 190 && g < 70 && b < 70) redPixels++;
                        if (r < 50 && g < 60 && b > 100) navyPixels++;
                    }
                    const totalSampled = data.length / 16;
                    return {
                        page: i + 1,
                        naturalWidth: img.naturalWidth,
                        naturalHeight: img.naturalHeight,
                        loaded: img.complete && img.naturalWidth > 0,
                        inkRatioPct: Number(((nonWhite / totalSampled) * 100).toFixed(2)),
                        redPixels,
                        navyPixels,
                    };
                });
            }"""
        )
        browser.close()
    return browser_checks


def audit_pdf(pdf_path: Path):
    if not pdf_path.is_file():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    out_dir = pdf_path.parent / f"_audit_{pdf_path.stem}"
    out_dir.mkdir(parents=True, exist_ok=True)

    geom_info = analyze_pdf_geometry(pdf_path, out_dir)
    pw_info = run_playwright_visual_audit(geom_info)

    report = []
    all_ok = True
    for g, p in zip(geom_info, pw_info):
        issues = []
        if not g["is_a4"]:
            issues.append("NOT_A4")
        if g["text_chars"] < 50 or p["inkRatioPct"] < 1.0:
            issues.append("BLANK_OR_SPARSE_PAGE")
        if not g["has_footer_page_num"]:
            issues.append("MISSING_FOOTER_PAGE_NUM")
        if g["overflow_right"]:
            issues.append(f"RIGHT_OVERFLOW({len(g['overflow_right'])})")
        if g["overflow_bottom"]:
            issues.append(f"BOTTOM_OVERFLOW({len(g['overflow_bottom'])})")
        if not p["loaded"]:
            issues.append("IMAGE_RENDER_FAIL")
        if p["redPixels"] == 0 and p["navyPixels"] == 0:
            issues.append("MISSING_BRAND_COLORS")

        if issues:
            all_ok = False

        report.append(
            {
                "page": g["page"],
                "status": "PASS" if not issues else "WARN",
                "issues": issues,
                "inkRatioPct": p["inkRatioPct"],
                "redPixels": p["redPixels"],
                "navyPixels": p["navyPixels"],
                "hasFooter": g["has_footer_page_num"],
                "png": g["image_path"],
            }
        )

    audit_json = out_dir / "audit_report.json"
    audit_json.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"=== PLAYWRIGHT PDF AUDIT: {pdf_path.name} ({len(report)} pages) ===")
    for r in report:
        print(
            f"Page {r['page']:>2}: {r['status']} | ink={r['inkRatioPct']}% | "
            f"red={r['redPixels']} navy={r['navyPixels']} | footer={r['hasFooter']} | "
            f"issues={r['issues']}"
        )
    print(f"Audit JSON: {audit_json}")
    print(f"Overall: {'PASS' if all_ok else 'NEEDS_REVIEW'}")
    return 0 if all_ok else 1


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python audit_pdf_playwright.py <path_to_pdf>")
        sys.exit(2)
    sys.exit(audit_pdf(Path(sys.argv[1]).resolve()))
