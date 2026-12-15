import argparse
import sys
from pathlib import Path

from audit_pdf_playwright import audit_pdf
from report_template import build_pdf_from_markdown, extract_metadata


def derive_report_config(source_path: Path, output_path: Path | None = None) -> dict:
    text = source_path.read_text(encoding="utf-8")
    lines = text.splitlines()
    title_line = next((ln for ln in lines if ln.startswith("# ")), None)
    if title_line is None:
        raise ValueError(f"Missing '# <Title>' in {source_path}")

    raw_title = title_line.removeprefix("#").strip()
    if "–" in raw_title:
        report_name, suffix = [part.strip() for part in raw_title.split("–", 1)]
    else:
        report_name, suffix = raw_title, "DAN ON FOODS"

    meta = extract_metadata(lines)
    department_label = meta.get("bộ phận") or f"BỘ PHẬN KẾ TOÁN – {suffix}"
    year_label = meta.get("năm") or meta.get("ngày lập") or "2026"

    if output_path is None:
        stem = source_path.stem
        if not stem.upper().startswith("BAO_CAO_"):
            stem = f"BAO_CAO_{stem}"
        output_path = source_path.with_name(f"{stem}.pdf")

    return {
        "source_path": source_path,
        "output_path": output_path,
        "doc_title": raw_title,
        "department_label": department_label,
        "header_title": f"DAN-D PAK  |  {report_name.upper()}",
        "footer_title": f"{report_name} – Dan On Foods / Dan-D Pak",
        "year_label": year_label,
    }


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Build Dan On Foods / Dan-D Pak PDF report from Markdown and run Playwright audit."
    )
    parser.add_argument("input_md", help="Path to source Markdown (.md) file")
    parser.add_argument(
        "--output", "-o", help="Optional output PDF path (defaults to BAO_CAO_<name>.pdf)"
    )
    parser.add_argument(
        "--no-audit",
        action="store_true",
        help="Skip automatic Playwright PDF audit after build",
    )
    args = parser.parse_args(argv)

    source_path = Path(args.input_md).resolve()
    output_path = Path(args.output).resolve() if args.output else None
    cfg = derive_report_config(source_path, output_path)

    build_pdf_from_markdown(**cfg)

    if not args.no_audit:
        return audit_pdf(cfg["output_path"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
