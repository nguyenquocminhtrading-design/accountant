import html
import os
import re
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import (
    HRFlowable,
    Image,
    KeepTogether,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

BASE_DIR = Path(__file__).resolve().parent
LOGO_PATH = BASE_DIR / "dandpak_logo.png"

FONT_REG = "SegoeUI"
FONT_BOLD = "SegoeUI-Bold"
FONT_ITALIC = "SegoeUI-Italic"
FONT_BOLD_ITALIC = "SegoeUI-BoldItalic"

# --- BẢNG MÀU THIẾT KẾ CHUẨN DAN-D PAK (THEO build_pdf_fixed_assets.py) ---
PRIMARY_RED = colors.HexColor("#D32F2F")
NAVY_BLUE = colors.HexColor("#1A237E")
TEAL_DARK = colors.HexColor("#00695C")
TEXT_DARK = colors.HexColor("#212121")
TEXT_MUTED = colors.HexColor("#546E7A")
BG_LIGHT = colors.HexColor("#F8F9FA")
BG_CARD = colors.HexColor("#F1F3F5")
BORDER_COLOR = colors.HexColor("#CFD8DC")
CONFIRMED_GREEN = colors.HexColor("#2E7D32")
WARNING_AMBER = colors.HexColor("#E65100")
INFO_BLUE = colors.HexColor("#0277BD")

RACI_COLORS = {
    "R": (colors.HexColor("#FFEBEE"), "#C62828"),
    "A": (colors.HexColor("#FFF3E0"), "#EF6C00"),
    "R/C": (colors.HexColor("#FFF3E0"), "#E65100"),
    "C": (colors.HexColor("#E1F5FE"), "#0277BD"),
    "I": (colors.HexColor("#F5F5F5"), "#616161"),
}

CONTENT_WIDTH = A4[0] - 72


def register_fonts():
    if FONT_REG in pdfmetrics.getRegisteredFontNames():
        return
    font_dir = Path(os.environ.get("WINDIR", r"C:\Windows")) / "Fonts"
    font_files = {
        FONT_REG: font_dir / "segoeui.ttf",
        FONT_BOLD: font_dir / "segoeuib.ttf",
        FONT_ITALIC: font_dir / "segoeuii.ttf",
        FONT_BOLD_ITALIC: font_dir / "segoeuiz.ttf",
    }
    missing = [str(path) for path in font_files.values() if not path.is_file()]
    if missing:
        raise FileNotFoundError(
            "Required Segoe UI font file(s) not found: " + ", ".join(missing)
        )
    for font_name, font_path in font_files.items():
        pdfmetrics.registerFont(TTFont(font_name, str(font_path)))
    pdfmetrics.registerFontFamily(
        FONT_REG,
        normal=FONT_REG,
        bold=FONT_BOLD,
        italic=FONT_ITALIC,
        boldItalic=FONT_BOLD_ITALIC,
    )


register_fonts()
styles = getSampleStyleSheet()

STYLE_TITLE = ParagraphStyle(
    "ReportTitle",
    parent=styles["Normal"],
    fontName=FONT_BOLD,
    fontSize=17,
    leading=21,
    textColor=PRIMARY_RED,
    spaceAfter=4,
)
STYLE_SUBTITLE = ParagraphStyle(
    "ReportSubtitle",
    parent=styles["Normal"],
    fontName=FONT_BOLD,
    fontSize=10.5,
    leading=14,
    textColor=NAVY_BLUE,
    spaceAfter=7,
)
STYLE_H1 = ParagraphStyle(
    "SectionHeading",
    parent=styles["Normal"],
    fontName=FONT_BOLD,
    fontSize=10.5,
    leading=13.5,
    textColor=colors.white,
)
STYLE_H2 = ParagraphStyle(
    "SubsectionHeading",
    parent=styles["Normal"],
    fontName=FONT_BOLD,
    fontSize=10.3,
    leading=13.5,
    textColor=NAVY_BLUE,
)
STYLE_H3 = ParagraphStyle(
    "MinorHeading",
    parent=styles["Normal"],
    fontName=FONT_BOLD,
    fontSize=9.2,
    leading=12,
    textColor=TEAL_DARK,
    spaceBefore=5,
)
STYLE_BODY = ParagraphStyle(
    "ReportBody",
    parent=styles["Normal"],
    fontName=FONT_REG,
    fontSize=8.5,
    leading=12,
    textColor=TEXT_DARK,
    spaceAfter=4,
)
STYLE_LIST = ParagraphStyle(
    "ReportList",
    parent=STYLE_BODY,
    leftIndent=12,
    firstLineIndent=-8,
    spaceAfter=2,
)
STYLE_CALLOUT = ParagraphStyle(
    "ReportCallout",
    parent=STYLE_BODY,
    spaceAfter=0,
)
STYLE_TABLE_HEADER = ParagraphStyle(
    "ReportTableHeader",
    parent=styles["Normal"],
    fontName=FONT_BOLD,
    fontSize=7.8,
    leading=9.8,
    textColor=colors.white,
    alignment=1,
)
STYLE_TABLE_CELL = ParagraphStyle(
    "ReportTableCell",
    parent=styles["Normal"],
    fontName=FONT_REG,
    fontSize=7.8,
    leading=10.2,
    textColor=TEXT_DARK,
)
STYLE_TABLE_CELL_COMPACT = ParagraphStyle(
    "ReportTableCellCompact",
    parent=STYLE_TABLE_CELL,
    fontSize=6.8,
    leading=8.6,
)
STYLE_TABLE_CELL_CENTER = ParagraphStyle(
    "ReportTableCellCenter",
    parent=STYLE_TABLE_CELL,
    alignment=1,
)
STYLE_FLOW = ParagraphStyle(
    "ReportFlow",
    parent=styles["Normal"],
    fontName=FONT_BOLD,
    fontSize=8,
    leading=10.5,
    textColor=NAVY_BLUE,
    alignment=1,
)
STYLE_ARROW = ParagraphStyle(
    "ReportArrow",
    parent=STYLE_BODY,
    alignment=1,
    spaceAfter=0,
)


def make_canvas_class(header_title: str, footer_title: str):
    class BrandedNumberedCanvas(canvas.Canvas):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            self._saved_page_states = []

        def showPage(self):
            self._saved_page_states.append(dict(self.__dict__))
            self._startPage()

        def save(self):
            page_count = len(self._saved_page_states)
            for state in self._saved_page_states:
                self.__dict__.update(state)
                self.draw_page_decorations(page_count)
                super().showPage()
            super().save()

        def draw_page_decorations(self, page_count):
            self.saveState()
            page_width, page_height = A4

            if self._pageNumber > 1:
                self.setFillColor(PRIMARY_RED)
                self.rect(
                    36, page_height - 35, page_width - 72, 2.5, fill=True, stroke=False
                )
                if LOGO_PATH.is_file():
                    self.drawImage(
                        str(LOGO_PATH),
                        36,
                        page_height - 31,
                        height=16,
                        preserveAspectRatio=True,
                        mask="auto",
                    )
                self.setFont(FONT_BOLD, 8)
                self.setFillColor(NAVY_BLUE)
                self.drawRightString(page_width - 36, page_height - 26, header_title)

            self.setStrokeColor(BORDER_COLOR)
            self.setLineWidth(0.5)
            self.line(36, 38, page_width - 36, 38)
            self.setFont(FONT_REG, 8)
            self.setFillColor(TEXT_MUTED)
            self.drawString(
                36,
                25,
                f"{footer_title}  •  Bảo mật nội bộ",
            )
            self.drawRightString(
                page_width - 36, 25, f"Trang {self._pageNumber} / {page_count}"
            )
            self.restoreState()

    return BrandedNumberedCanvas


def inline_markup(text: str) -> str:
    text = text.replace("🔴", "[CAO]").replace("🟡", "[TRUNG BÌNH]")
    text = text.replace("✅", "[ĐÃ XÁC NHẬN]").replace("⚠️", "[CẦN XÁC NHẬN]")
    text = re.sub(r"\[([^\]]+)\]\((?:#[^)]*|https?://[^)]*)\)", r"\1", text)
    text = html.escape(text, quote=False)
    text = re.sub(r"`([^`]+)`", r'<font backColor="#F1F3F5">\1</font>', text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<i>\1</i>", text)
    replacements = [
        ("[CONFIRMED]", '<font color="#2E7D32"><b>[ĐÃ XÁC NHẬN]</b></font>'),
        ("[ĐÃ XÁC NHẬN]", '<font color="#2E7D32"><b>[ĐÃ XÁC NHẬN]</b></font>'),
        ("[TO BE CONFIRMED]", '<font color="#E65100"><b>[CẦN XÁC NHẬN]</b></font>'),
        ("[CẦN XÁC NHẬN]", '<font color="#E65100"><b>[CẦN XÁC NHẬN]</b></font>'),
        ("[NOTE]", '<font color="#0277BD"><b>[GHI CHÚ]</b></font>'),
        ("[INFERRED]", '<font color="#0277BD"><b>[SUY LUẬN]</b></font>'),
        ("[RECOMMENDATION]", '<font color="#0277BD"><b>[ĐỀ XUẤT]</b></font>'),
        ("[CAO]", '<font color="#C62828"><b>[CAO]</b></font>'),
        ("[TRUNG BÌNH]", '<font color="#E65100"><b>[TRUNG BÌNH]</b></font>'),
    ]
    for src, dst in replacements:
        text = text.replace(src, dst)
        # Also replace inside <font backColor="#F1F3F5">...</font>
        text = text.replace(
            f'<font backColor="#F1F3F5">{src}</font>', dst
        )
    return text


def make_section_heading(text: str, level: int):
    if level == 2:
        paragraph = Paragraph(f"<b>{inline_markup(text.upper())}</b>", STYLE_H1)
        table = Table([[paragraph]], colWidths=[CONTENT_WIDTH])
        table.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, -1), PRIMARY_RED),
                    ("TOPPADDING", (0, 0), (-1, -1), 5),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                    ("LEFTPADDING", (0, 0), (-1, -1), 8),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                ]
            )
        )
        return KeepTogether([Spacer(1, 8), table, Spacer(1, 4)])

    style = STYLE_H2 if level == 3 else STYLE_H3
    paragraph = Paragraph(inline_markup(text), style)
    if level == 3:
        table = Table([[paragraph]], colWidths=[CONTENT_WIDTH])
        table.setStyle(
            TableStyle(
                [
                    ("LINELEFT", (0, 0), (0, 0), 3, PRIMARY_RED),
                    ("LEFTPADDING", (0, 0), (-1, -1), 6),
                    ("TOPPADDING", (0, 0), (-1, -1), 2),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
                ]
            )
        )
        return KeepTogether([Spacer(1, 6), table, Spacer(1, 3)])
    return paragraph


def make_callout(text: str):
    markup = "<br/>".join(inline_markup(part) for part in text.split("\n"))
    if "CẦN XÁC NHẬN" in text or "TO BE CONFIRMED" in text or "⚠️" in text:
        border_color = WARNING_AMBER
        fill_color = colors.HexColor("#FFF3E0")
    elif "CONFIRMED" in text or "ĐÃ XÁC NHẬN" in text:
        border_color = CONFIRMED_GREEN
        fill_color = colors.HexColor("#E8F5E9")
    else:
        border_color = PRIMARY_RED
        fill_color = BG_CARD

    paragraph = Paragraph(markup, STYLE_CALLOUT)
    table = Table([[paragraph]], colWidths=[CONTENT_WIDTH])
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), fill_color),
                ("LINELEFT", (0, 0), (0, 0), 3, border_color),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ("RIGHTPADDING", (0, 0), (-1, -1), 8),
            ]
        )
    )
    return KeepTogether([Spacer(1, 3), table, Spacer(1, 4)])


def split_table_row(line: str):
    cells = line.strip().strip("|").split("|")
    return [cell.strip() for cell in cells]


def is_table_separator(line: str) -> bool:
    cells = split_table_row(line)
    return bool(cells) and all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells)


def table_column_widths(rows):
    column_count = len(rows[0])
    weights = []
    for column in range(column_count):
        longest = max(
            len(re.sub(r"[*`]", "", row[column]))
            for row in rows
            if column < len(row)
        )
        weights.append(max(0.85, min(longest, 34) ** 0.58))
    available = CONTENT_WIDTH - 8 * column_count
    total_weight = sum(weights)
    widths = [available * weight / total_weight for weight in weights]

    if column_count >= 5:
        first_column = min(max(widths[0], 110), available * 0.36)
        remaining = available - first_column
        other_total = sum(weights[1:])
        widths = [first_column] + [
            remaining * weight / other_total for weight in weights[1:]
        ]
    return [width + 8 for width in widths]


def make_markdown_table(lines):
    rows = [split_table_row(line) for line in lines if not is_table_separator(line)]
    if not rows:
        return None

    column_count = max(len(row) for row in rows)
    rows = [row + [""] * (column_count - len(row)) for row in rows]
    compact_style = STYLE_TABLE_CELL_COMPACT if column_count >= 6 else STYLE_TABLE_CELL

    data = []
    raci_commands = []
    for row_index, row in enumerate(rows):
        row_cells = []
        for col_index, cell in enumerate(row):
            if row_index == 0:
                row_cells.append(Paragraph(inline_markup(cell), STYLE_TABLE_HEADER))
                continue

            stripped = cell.strip()
            raci_key = stripped.split(" ")[0] if stripped else ""
            if col_index > 0 and raci_key in RACI_COLORS and len(stripped) <= 16:
                bg_col, fg_hex = RACI_COLORS[raci_key]
                raci_commands.append(
                    ("BACKGROUND", (col_index, row_index), (col_index, row_index), bg_col)
                )
                raci_commands.append(
                    ("ALIGN", (col_index, row_index), (col_index, row_index), "CENTER")
                )
                styled_text = stripped.replace(
                    raci_key, f'<font color="{fg_hex}"><b>{raci_key}</b></font>', 1
                )
                row_cells.append(Paragraph(styled_text, STYLE_TABLE_CELL_CENTER))
            elif col_index == 0 and stripped.isdigit():
                row_cells.append(Paragraph(f"<b>{stripped}</b>", STYLE_TABLE_CELL_CENTER))
            else:
                row_cells.append(Paragraph(inline_markup(cell), compact_style))
        data.append(row_cells)

    table = Table(
        data,
        colWidths=table_column_widths(rows),
        repeatRows=1,
        splitByRow=True,
        hAlign="LEFT",
    )
    table_commands = [
        ("BACKGROUND", (0, 0), (-1, 0), NAVY_BLUE),
        ("GRID", (0, 0), (-1, -1), 0.45, BORDER_COLOR),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, BG_LIGHT]),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
    ] + raci_commands
    if column_count >= 6:
        table_commands.append(("ALIGN", (1, 1), (-1, -1), "CENTER"))
    table.setStyle(TableStyle(table_commands))
    return table


def make_flowchart(code: str):
    groups = []
    current_group = []
    for raw_line in code.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line in {"↓", "▼", "v"}:
            if current_group:
                groups.append(current_group)
                current_group = []
            continue
        current_group.append(line)
    if current_group:
        groups.append(current_group)

    flowables = []
    for index, group in enumerate(groups):
        label = "<br/>".join(inline_markup(part) for part in group)
        paragraph = Paragraph(label, STYLE_FLOW)
        card = Table([[paragraph]], colWidths=[CONTENT_WIDTH - 28])
        card.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, -1), BG_CARD),
                    ("BOX", (0, 0), (-1, -1), 0.75, NAVY_BLUE),
                    ("TOPPADDING", (0, 0), (-1, -1), 4.5),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 4.5),
                    ("LEFTPADDING", (0, 0), (-1, -1), 8),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                ]
            )
        )
        flowables.append(card)
        if index < len(groups) - 1:
            flowables.append(
                Paragraph('<font color="#D32F2F"><b>↓</b></font>', STYLE_ARROW)
            )
    return KeepTogether([Spacer(1, 3)] + flowables + [Spacer(1, 5)])


def extract_metadata(lines):
    metadata = {}
    for line in lines[:15]:
        match = re.match(r">\s*\*\*(.+?):\*\*\s*(.*)", line)
        if match:
            metadata[match.group(1).strip().lower()] = match.group(2).strip()
    return metadata


def make_cover(title: str, metadata: dict, department_label: str, year_label: str):
    if not LOGO_PATH.is_file():
        raise FileNotFoundError(f"Dan-D Pak logo not found: {LOGO_PATH}")

    title_text = title.removeprefix("#").strip()
    if "–" in title_text:
        report_name, _ = [part.strip() for part in title_text.split("–", 1)]
    else:
        report_name = title_text

    title_table = Table(
        [
            [Paragraph(inline_markup(report_name), STYLE_TITLE)],
            [Paragraph(inline_markup(department_label), STYLE_SUBTITLE)],
            [
                Paragraph(
                    "<b>Công ty:</b> Dan On Foods / Dan-D Pak"
                    "  •  <b>Phiên bản:</b> "
                    + inline_markup(metadata.get("phiên bản", "1.0"))
                    + "  •  <b>Năm:</b> "
                    + inline_markup(metadata.get("năm", metadata.get("ngày lập", year_label))),
                    STYLE_BODY,
                )
            ],
        ],
        colWidths=[CONTENT_WIDTH - 120],
    )
    title_table.setStyle(
        TableStyle(
            [
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                ("TOPPADDING", (0, 0), (-1, -1), 0),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
            ]
        )
    )
    logo = Image(str(LOGO_PATH), width=105, height=68)

    banner = Table([[title_table, logo]], colWidths=[CONTENT_WIDTH - 120, 120])
    banner.setStyle(
        TableStyle(
            [
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("ALIGN", (1, 0), (1, 0), "RIGHT"),
                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ]
        )
    )

    summary_parts = ["<b>MỤC TIÊU &amp; TỔNG QUAN:</b>"]
    if metadata.get("mục tiêu"):
        summary_parts.append("<b>Mục tiêu báo cáo:</b> " + inline_markup(metadata["mục tiêu"]))
    if metadata.get("phạm vi"):
        summary_parts.append("<b>Phạm vi:</b> " + inline_markup(metadata["phạm vi"]))
    if metadata.get("nguồn dữ liệu"):
        summary_parts.append("<b>Nguồn dữ liệu:</b> " + inline_markup(metadata["nguồn dữ liệu"]))

    callout = Table(
        [[Paragraph("<br/>".join(summary_parts), STYLE_CALLOUT)]],
        colWidths=[CONTENT_WIDTH],
    )
    callout.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), BG_LIGHT),
                ("LINELEFT", (0, 0), (0, 0), 3, NAVY_BLUE),
                ("TOPPADDING", (0, 0), (-1, -1), 7),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ("RIGHTPADDING", (0, 0), (-1, -1), 8),
            ]
        )
    )
    return [
        banner,
        HRFlowable(
            width="100%",
            thickness=1.5,
            color=PRIMARY_RED,
            spaceBefore=2,
            spaceAfter=8,
        ),
        callout,
        Spacer(1, 5),
    ]


def is_structural_line(line: str) -> bool:
    return (
        line.startswith("#")
        or line.startswith(">")
        or line.startswith("|")
        or line.startswith("```")
        or line.startswith("---")
        or re.match(r"^\s*[-*]\s+", line)
        or re.match(r"^\s*\d+[.)]\s+", line)
    )


def render_markdown(source_text: str, department_label: str, year_label: str = "2026"):
    lines = source_text.splitlines()
    title_line = next((line for line in lines if line.startswith("# ")), None)
    if title_line is None:
        raise ValueError("No report title (# ...) found in source Markdown")

    metadata = extract_metadata(lines)
    story = make_cover(title_line, metadata, department_label, year_label)
    title_seen = False
    in_toc = False
    index = 0

    while index < len(lines):
        line = lines[index].strip()

        if line == title_line.strip() and not title_seen:
            title_seen = True
            index += 1
            continue
        if re.match(
            r">\s*\*\*(?:Phiên bản|Nguồn dữ liệu|Ngày lập|Mục tiêu|Phạm vi|Bộ phận|Năm):\*\*",
            line,
        ):
            index += 1
            continue
        if line.lower().startswith("## mục lục"):
            in_toc = True
            index += 1
            continue
        if in_toc:
            if re.match(r"##\s+\d+\.", line):
                in_toc = False
            else:
                index += 1
                continue

        if not line:
            index += 1
            continue

        heading = re.match(r"^(#{1,6})\s+(.+)$", line)
        if heading:
            level = len(heading.group(1))
            heading_text = heading.group(2).strip()
            if level == 1 and heading_text.startswith("BÁO CÁO"):
                index += 1
                continue
            story.append(make_section_heading(heading_text, level))
            index += 1
            continue

        if line.startswith("```"):
            code_lines = []
            index += 1
            while index < len(lines) and not lines[index].strip().startswith("```"):
                code_lines.append(lines[index])
                index += 1
            if index >= len(lines):
                raise ValueError("Unclosed fenced code block in the source Markdown")
            story.append(make_flowchart("\n".join(code_lines)))
            index += 1
            continue

        if line.startswith("|"):
            table_lines = []
            while index < len(lines) and lines[index].strip().startswith("|"):
                table_lines.append(lines[index].strip())
                index += 1
            table = make_markdown_table(table_lines)
            if table is not None:
                story.append(table)
                story.append(Spacer(1, 5))
            continue

        if line.startswith(">"):
            quote_lines = []
            while index < len(lines) and lines[index].strip().startswith(">"):
                quote_lines.append(re.sub(r"^>\s?", "", lines[index].strip()))
                index += 1
            story.append(make_callout("\n".join(quote_lines)))
            continue

        if line.startswith("---"):
            story.append(Spacer(1, 4))
            index += 1
            continue

        if re.match(r"^\s*[-*]\s+", line) or re.match(r"^\s*\d+[.)]\s+", line):
            list_indent = len(lines[index]) - len(lines[index].lstrip())
            ordered = bool(re.match(r"^\s*\d+[.)]\s+", line))
            item_index = 1
            while index < len(lines):
                current = lines[index]
                stripped = current.strip()
                bullet_match = re.match(r"^[-*]\s+(.+)$", stripped)
                number_match = re.match(r"^\d+[.)]\s+(.+)$", stripped)
                if not bullet_match and not number_match:
                    break
                content = bullet_match.group(1) if bullet_match else number_match.group(1)
                prefix = f"{item_index}." if ordered else "•"
                indent = len(current) - len(current.lstrip())
                paragraph_style = STYLE_LIST
                if indent > list_indent:
                    paragraph_style = ParagraphStyle(
                        "NestedReportList",
                        parent=STYLE_LIST,
                        leftIndent=24,
                    )
                story.append(
                    Paragraph(f"{prefix} {inline_markup(content)}", paragraph_style)
                )
                item_index += 1
                index += 1
            continue

        paragraph_lines = [line]
        index += 1
        while index < len(lines):
            next_line = lines[index].strip()
            if not next_line or is_structural_line(next_line):
                break
            paragraph_lines.append(next_line)
            index += 1

        joined = " ".join(paragraph_lines)
        if re.match(r"^`\[(?:CONFIRMED|TO BE CONFIRMED|NOTE|INFERRED|RECOMMENDATION)\]`", joined):
            story.append(make_callout(joined))
        else:
            story.append(Paragraph(inline_markup(joined), STYLE_BODY))

    return story


def build_pdf_from_markdown(
    source_path: Path,
    output_path: Path,
    *,
    doc_title: str,
    department_label: str,
    header_title: str,
    footer_title: str,
    year_label: str = "2026",
):
    if not source_path.is_file():
        raise FileNotFoundError(f"Source Markdown not found: {source_path}")
    source_text = source_path.read_text(encoding="utf-8")
    story = render_markdown(source_text, department_label, year_label)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    document = SimpleDocTemplate(
        str(output_path),
        pagesize=A4,
        leftMargin=36,
        rightMargin=36,
        topMargin=46,
        bottomMargin=46,
        title=doc_title,
        author="Dan On Foods / Dan-D Pak",
    )
    canvas_cls = make_canvas_class(header_title=header_title, footer_title=footer_title)
    document.build(story, canvasmaker=canvas_cls)
    print(f"PDF successfully built: {output_path}")
