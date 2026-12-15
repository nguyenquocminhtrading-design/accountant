import os
import sys
import re
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, KeepTogether, HRFlowable, PageBreak
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

# --- FONT REGISTRATION ---
FONT_REG = 'SegoeUI'
FONT_BOLD = 'SegoeUI-Bold'
FONT_ITALIC = 'SegoeUI-Italic'
FONT_BOLD_ITALIC = 'SegoeUI-BoldItalic'

pdfmetrics.registerFont(TTFont(FONT_REG, r'C:\Windows\Fonts\segoeui.ttf'))
pdfmetrics.registerFont(TTFont(FONT_BOLD, r'C:\Windows\Fonts\segoeuib.ttf'))
pdfmetrics.registerFont(TTFont(FONT_ITALIC, r'C:\Windows\Fonts\segoeuii.ttf'))
pdfmetrics.registerFont(TTFont(FONT_BOLD_ITALIC, r'C:\Windows\Fonts\segoeuiz.ttf'))

pdfmetrics.registerFontFamily(
    FONT_REG,
    normal=FONT_REG,
    bold=FONT_BOLD,
    italic=FONT_ITALIC,
    boldItalic=FONT_BOLD_ITALIC
)

# --- COLOR PALETTE ---
PRIMARY_RED = colors.HexColor('#D32F2F')      # Dan-D Pak Red
DARK_RED = colors.HexColor('#990000')         # Deep Red Accent
NAVY_BLUE = colors.HexColor('#1A237E')        # Header Level 2 & Accent
TEAL_DARK = colors.HexColor('#00695C')        # Header Level 3
TEXT_DARK = colors.HexColor('#212121')        # Main body text
TEXT_MUTED = colors.HexColor('#546E7A')       # Secondary text
BG_LIGHT = colors.HexColor('#F8F9FA')         # Table alternate row
BG_CARD = colors.HexColor('#F1F3F5')          # Callout box / flowchart box
BORDER_COLOR = colors.HexColor('#CFD8DC')     # Card border

CONFIRMED_GREEN = colors.HexColor('#2E7D32')
CONFIRMED_BG = colors.HexColor('#E8F5E9')
WARNING_AMBER = colors.HexColor('#E65100')
WARNING_BG = colors.HexColor('#FFF3E0')

# RACI colors
RACI_R_BG = colors.HexColor('#FFEBEE')
RACI_R_FG = colors.HexColor('#C62828')
RACI_A_BG = colors.HexColor('#FFF3E0')
RACI_A_FG = colors.HexColor('#EF6C00')
RACI_C_BG = colors.HexColor('#E1F5FE')
RACI_C_FG = colors.HexColor('#0277BD')
RACI_I_BG = colors.HexColor('#F5F5F5')
RACI_I_FG = colors.HexColor('#616161')

# --- NUMBERED CANVAS FOR HEADER & FOOTER ---
class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_page_decorations(self, page_count):
        self.saveState()
        page_w, page_h = A4

        # Running Header on page > 1
        if self._pageNumber > 1:
            self.setFillColor(PRIMARY_RED)
            self.rect(36, page_h - 35, page_w - 72, 2.5, fill=True, stroke=False)

            logo_path = r'C:\Users\Acer\Desktop\Dan on food\Accounting_team\dandpak_logo.png'
            if os.path.exists(logo_path):
                try:
                    self.drawImage(logo_path, 36, page_h - 30, height=16, preserveAspectRatio=True, mask='auto')
                except Exception:
                    pass

            self.setFont(FONT_BOLD, 8)
            self.setFillColor(NAVY_BLUE)
            self.drawRightString(page_w - 36, page_h - 26, "DAN-D PAK  |  QUY TRÌNH THANH TOÁN ERP (NAV)")

        # Running Footer (All Pages)
        self.setStrokeColor(BORDER_COLOR)
        self.setLineWidth(0.5)
        self.line(36, 38, page_w - 36, 38)

        self.setFont(FONT_REG, 8)
        self.setFillColor(TEXT_MUTED)
        self.drawString(36, 25, "Báo cáo Quy trình SOP Kế toán — Dan On Foods / Dan-D Pak  •  Bảo mật nội bộ")
        
        page_str = f"Trang {self._pageNumber} / {page_count}"
        self.drawRightString(page_w - 36, 25, page_str)

        self.restoreState()

# --- STYLES SETUP ---
styles = getSampleStyleSheet()

style_doc_title = ParagraphStyle(
    'DocTitle',
    parent=styles['Normal'],
    fontName=FONT_BOLD,
    fontSize=18,
    leading=22,
    textColor=PRIMARY_RED,
    spaceAfter=4
)

style_doc_subtitle = ParagraphStyle(
    'DocSubtitle',
    parent=styles['Normal'],
    fontName=FONT_BOLD,
    fontSize=11,
    leading=15,
    textColor=NAVY_BLUE,
    spaceAfter=10
)

style_h1 = ParagraphStyle(
    'SectionH1',
    parent=styles['Normal'],
    fontName=FONT_BOLD,
    fontSize=11,
    leading=14,
    textColor=colors.white,
    spaceBefore=0,
    spaceAfter=0
)

style_h2 = ParagraphStyle(
    'SectionH2',
    parent=styles['Normal'],
    fontName=FONT_BOLD,
    fontSize=10.5,
    leading=14,
    textColor=NAVY_BLUE,
    spaceBefore=0,
    spaceAfter=0
)

style_h3 = ParagraphStyle(
    'SectionH3',
    parent=styles['Normal'],
    fontName=FONT_BOLD,
    fontSize=9.5,
    leading=13,
    textColor=TEAL_DARK,
    spaceBefore=8,
    spaceAfter=4,
    keepWithNext=True
)

style_body = ParagraphStyle(
    'BodyTextCustom',
    parent=styles['Normal'],
    fontName=FONT_REG,
    fontSize=8.5,
    leading=12,
    textColor=TEXT_DARK,
    spaceAfter=5
)

style_body_bold = ParagraphStyle(
    'BodyBoldCustom',
    parent=style_body,
    fontName=FONT_BOLD
)

style_bullet = ParagraphStyle(
    'BulletCustom',
    parent=style_body,
    leftIndent=12,
    firstLineIndent=-8,
    spaceAfter=3
)

style_callout = ParagraphStyle(
    'CalloutText',
    parent=styles['Normal'],
    fontName=FONT_REG,
    fontSize=8.5,
    leading=12,
    textColor=TEXT_DARK
)

style_th = ParagraphStyle(
    'TableHeader',
    parent=styles['Normal'],
    fontName=FONT_BOLD,
    fontSize=8,
    leading=11,
    textColor=colors.white,
    alignment=1
)

style_td = ParagraphStyle(
    'TableCell',
    parent=styles['Normal'],
    fontName=FONT_REG,
    fontSize=7.5,
    leading=10.5,
    textColor=TEXT_DARK
)

style_td_center = ParagraphStyle(
    'TableCellCenter',
    parent=style_td,
    alignment=1
)

style_td_bold = ParagraphStyle(
    'TableCellBold',
    parent=style_td,
    fontName=FONT_BOLD
)

style_flow_box = ParagraphStyle(
    'FlowBoxText',
    parent=styles['Normal'],
    fontName=FONT_BOLD,
    fontSize=8,
    leading=10,
    textColor=NAVY_BLUE,
    alignment=1
)

def make_h1(text):
    p = Paragraph(f"<b>{text.upper()}</b>", style_h1)
    t = Table([[p]], colWidths=[523.27])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), PRIMARY_RED),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
    ]))
    return KeepTogether([Spacer(1, 10), t, Spacer(1, 6)])

def make_h2(text):
    p = Paragraph(f"<b>{text}</b>", style_h2)
    t = Table([[p]], colWidths=[523.27])
    t.setStyle(TableStyle([
        ('LINELEFT', (0,0), (0,0), 3.5, PRIMARY_RED),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
    ]))
    return KeepTogether([Spacer(1, 8), t, Spacer(1, 4)])

def make_callout(text, bg_color=BG_CARD, border_color=NAVY_BLUE):
    formatted_text = text.replace('[CONFIRMED]', '<font color="#2E7D32"><b>[ĐÃ XÁC NHẬN]</b></font>')
    formatted_text = formatted_text.replace('[TO BE CONFIRMED]', '<font color="#E65100"><b>[CẦN XÁC NHẬN]</b></font>')
    formatted_text = formatted_text.replace('[RECOMMENDATION]', '<font color="#0277BD"><b>[ĐỀ XUẤT]</b></font>')
    
    p = Paragraph(formatted_text, style_callout)
    t = Table([[p]], colWidths=[523.27])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), bg_color),
        ('LINELEFT', (0,0), (0,0), 3, border_color),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
    ]))
    return KeepTogether([Spacer(1, 4), t, Spacer(1, 4)])

def create_flowchart_vertical(steps):
    flowables = []
    for i, step in enumerate(steps):
        if isinstance(step, tuple):
            title, desc = step
            text = f"<b>{title}</b>"
            if desc:
                text += f"<br/><font color='#546E7A' size=7.5>{desc}</font>"
        else:
            text = f"<b>{step}</b>"

        p = Paragraph(text, style_flow_box)
        t = Table([[p]], colWidths=[480])
        t.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), BG_CARD),
            ('BOX', (0,0), (-1,-1), 0.75, NAVY_BLUE),
            ('TOPPADDING', (0,0), (-1,-1), 4),
            ('BOTTOMPADDING', (0,0), (-1,-1), 4),
            ('LEFTPADDING', (0,0), (-1,-1), 8),
            ('RIGHTPADDING', (0,0), (-1,-1), 8),
            ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ]))
        flowables.append(t)

        if i < len(steps) - 1:
            arrow_p = Paragraph("<font color='#D32F2F' size=9><b>↓</b></font>", style_td_center)
            flowables.append(arrow_p)

    return KeepTogether([Spacer(1, 4)] + flowables + [Spacer(1, 6)])

def build_pdf():
    pdf_filename = r'C:\Users\Acer\Desktop\Dan on food\Accounting_team\BAO_CAO_QUY_TRINH_THANH_TOAN_ERP_DAN_D_PAK.pdf'
    
    doc = SimpleDocTemplate(
        pdf_filename,
        pagesize=A4,
        leftMargin=36,
        rightMargin=36,
        topMargin=46,
        bottomMargin=46
    )

    story = []

    # --- COVER / HEADER BANNER ---
    logo_path = r'C:\Users\Acer\Desktop\Dan on food\Accounting_team\dandpak_logo.png'
    logo_img = Image(logo_path, width=120, height=78) if os.path.exists(logo_path) else Paragraph("", style_body)

    header_text_data = [
        [Paragraph("BÁO CÁO QUY TRÌNH THANH TOÁN", style_doc_title)],
        [Paragraph("BỘ PHẬN KẾ TOÁN THANH TOÁN – A HIẾU (NAV ERP)", style_doc_subtitle)],
        [Paragraph("<b>Công ty:</b> Dan On Foods / Dan-D Pak  •  <b>Phiên bản:</b> 1.0  •  <b>Năm:</b> 2025", style_body)]
    ]
    header_text_table = Table(header_text_data, colWidths=[380])
    header_text_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
        ('BOTTOMPADDING', (0,0), (-1,-1), 0),
        ('TOPPADDING', (0,0), (-1,-1), 0),
    ]))

    header_banner_table = Table([[header_text_table, logo_img]], colWidths=[390, 133.27])
    header_banner_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('ALIGN', (1,0), (1,0), 'RIGHT'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(header_banner_table)
    story.append(HRFlowable(width="100%", thickness=1.5, color=PRIMARY_RED, spaceAfter=8, spaceBefore=2))

    # Meta Info Card
    meta_p = Paragraph(
        "<b>Mục tiêu báo cáo:</b> Tái dựng toàn bộ luồng dữ liệu tài chính từ sự kiện nghiệp vụ → ghi sổ ERP → đối chiếu ngân hàng → báo cáo tài chính.<br/>"
        "<b>Nguồn dữ liệu:</b> Ghi chú quy trình nội bộ + Biên bản trao đổi nghiệp vụ + Bản tổng hợp SOP.",
        style_callout
    )
    story.append(make_callout("<b>MỤC TIÊU & TỔNG QUAN:</b><br/>" + meta_p.text, bg_color=BG_LIGHT, border_color=NAVY_BLUE))

    # --- 1. TỔNG QUAN ---
    story.append(make_h1("1. TỔNG QUAN"))
    story.append(make_h2("1.1 Phạm vi chức năng"))
    story.append(Paragraph("Bộ phận Kế toán Thanh toán (A Hiếu) chịu trách nhiệm quản lý toàn bộ chu trình <b>Procure-to-Pay (P2P)</b>, bao gồm:", style_body))
    
    bullets = [
        "Tiếp nhận và xử lý chứng từ thanh toán từ bộ phận Mua hàng và Kế toán Công nợ (Chị Linh).",
        "Lập và kiểm soát <b>Phiếu Chi</b> (Payment Voucher).",
        "Thực hiện <b>Lệnh Thanh Toán</b> lên Ngân Hàng.",
        "Theo dõi <b>Thanh Toán Công Nợ</b> theo lịch T2–T4 hàng tuần.",
        "Quản lý <b>Trade Finance</b> (LC xuất, DP nhập) qua ngân hàng HSBC.",
        "Theo dõi <b>Hạn Mức Tín Dụng</b> và <b>Vay Vốn Ngân Hàng</b>.",
        "Thực hiện <b>Đối Chiếu Ngân Hàng</b> (Bank Reconciliation)."
    ]
    for b in bullets:
        story.append(Paragraph(f"• {b}", style_bullet))

    story.append(make_h2("1.2 Các bên liên quan chính"))
    
    stk_data = [
        [Paragraph("Vai trò", style_th), Paragraph("Trách nhiệm chính trong quy trình NAV ERP", style_th)],
        [Paragraph("<b>A Hiếu</b>", style_td_bold), Paragraph("Kế toán Thanh toán – lập phiếu chi, lệnh ngân hàng, quản lý vay", style_td)],
        [Paragraph("<b>Chị Linh</b>", style_td_bold), Paragraph("Kế toán Công nợ – quản lý bộ PI, nhập hóa đơn vào ERP", style_td)],
        [Paragraph("<b>Chị Nguyện / Chị Xuân</b>", style_td_bold), Paragraph("Kiểm tra chứng từ trước khi chi", style_td)],
        [Paragraph("<b>Anh Nghĩa</b>", style_td_bold), Paragraph("Phê duyệt PO và phê duyệt chi tiền", style_td)],
        [Paragraph("<b>TBP</b>", style_td_bold), Paragraph("Trưởng bộ phận – phê duyệt PRS (Purchase Request)", style_td)],
        [Paragraph("<b>Bộ phận Thu Mua</b>", style_td_bold), Paragraph("Tạo PO, thực hiện mua hàng", style_td)],
        [Paragraph("<b>Ngân Hàng</b>", style_td_bold), Paragraph("HSBC (Trade Finance), Techcombank (công nợ nhanh)", style_td)],
    ]
    t_stk = Table(stk_data, colWidths=[140, 383.27])
    t_stk.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), NAVY_BLUE),
        ('ALIGN', (0,0), (-1,0), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, BG_LIGHT]),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_stk)

    # --- 2. KIẾN TRÚC QUY TRÌNH END-TO-END ---
    story.append(make_h1("2. KIẾN TRÚC QUY TRÌNH END-TO-END"))
    story.append(Paragraph("Luồng dữ liệu tài chính đi qua 11 giai đoạn kiểm soát từ sự kiện mua hàng đến báo cáo tài chính:", style_body))

    e2e_steps = [
        ("SỰ KIỆN NGHIỆP VỤ", "Nhu cầu mua hàng phát sinh từ phòng ban"),
        ("CHỨNG TỪ GỐC (PRS)", "Purchase Request do phòng ban khởi tạo"),
        ("PHÊ DUYỆT NỘI BỘ", "TBP duyệt PRS → Thu Mua tạo PO → Anh Nghĩa phê duyệt PO"),
        ("BỘ PI – CÔNG NỢ", "Chị Linh tập hợp toàn bộ hồ sơ gốc và hóa đơn GTGT"),
        ("KIỂM TRA CHỨNG TỪ", "Chị Nguyên & Chị Xuân kiểm tra tính hợp lệ trước khi chi"),
        ("LẬP PHIẾU CHI", "A Hiếu lập Phiếu Chi (Payment Voucher) trên ERP"),
        ("PHÊ DUYỆT CHI", "Anh Nghĩa ký duyệt Phiếu Chi"),
        ("LẬP LỆNH NGÂN HÀNG", "A Hiếu lập lệnh chuyển tiền ngân hàng độc lập"),
        ("NGÂN HÀNG THỰC THI", "Ngân hàng thực hiện chuyển tiền (Money Out)"),
        ("ĐỐI CHIẾU NGÂN HÀNG", "Bank Reconciliation & Posting Date khớp ngày tiền đi"),
        ("GHI SỔ CÁI & BÁO CÁO", "Ghi nhận sổ cái General Ledger (GL) & Báo cáo tài chính")
    ]
    story.append(create_flowchart_vertical(e2e_steps))
    story.append(make_callout("<b>Lưu ý quan trọng:</b> Ngày Posting Date trên ERP <b>phải khớp</b> với ngày ngân hàng cắt tiền thực tế. Đây là điểm kiểm soát bắt buộc. [CONFIRMED]"))

    # --- 3. QUY TRÌNH MUA HÀNG VÀ THANH TOÁN (P2P) ---
    story.append(make_h1("3. QUY TRÌNH MUA HÀNG VÀ THANH TOÁN (PROCURE-TO-PAY)"))
    story.append(make_h2("3.1 Sơ đồ quy trình chi tiết (12 bước)"))

    p2p_steps = [
        ("Bước 1: Lập PRS", "Các phòng ban lập Purchase Request"),
        ("Bước 2: Phê duyệt PRS", "Trưởng bộ phận (TBP) phê duyệt"),
        ("Bước 3: Gửi Thu Mua", "Thu Mua tiếp nhận yêu cầu"),
        ("Bước 4: Lập PO", "Thu Mua tạo Purchase Order"),
        ("Bước 5: Phê duyệt PO", "Anh Nghĩa ký duyệt PO"),
        ("Bước 6: Nhập Kho", "Hàng về → Nhập kho → Lập Phiếu Nhập Kho"),
        ("Bước 7: Nhận Hóa Đơn", "NCC gửi HĐGTGT → Chị Linh nhận, lập bộ PI"),
        ("Bước 8: Đề Nghị Thanh Toán", "Lập Giấy ĐNTT → Chị Linh phê duyệt"),
        ("Bước 9: Kiểm Tra Hồ Sơ", "Chị Nguyên & Chị Xuân kiểm tra bộ chứng từ"),
        ("Bước 10: Lập Phiếu Chi", "A Hiếu lập Phiếu Chi"),
        ("Bước 11: Ký Phiếu Chi", "Anh Nghĩa ký duyệt Phiếu Chi"),
        ("Bước 12: Lệnh Ngân Hàng", "A Hiếu lập Lệnh Ngân Hàng → Tiền đi")
    ]
    story.append(create_flowchart_vertical(p2p_steps))

    story.append(make_h2("3.2 Bảng quy trình chi tiết (Procure-to-Pay Table)"))
    
    p2p_table_data = [
        [Paragraph("B", style_th), Paragraph("Giai đoạn", style_th), Paragraph("Người thực hiện", style_th), Paragraph("Chứng từ vào", style_th), Paragraph("Hoạt động", style_th), Paragraph("Chứng từ ra", style_th), Paragraph("Phê duyệt", style_th), Paragraph("Điểm kiểm soát", style_th)],
        [Paragraph("1", style_td_center), Paragraph("Khởi tạo yêu cầu", style_td), Paragraph("Các phòng ban", style_td), Paragraph("Nhu cầu nội bộ", style_td), Paragraph("Lập PRS", style_td), Paragraph("PRS", style_td), Paragraph("—", style_td_center), Paragraph("Nhu cầu hợp lệ?", style_td)],
        [Paragraph("2", style_td_center), Paragraph("Phê duyệt yêu cầu", style_td), Paragraph("TBP", style_td), Paragraph("PRS", style_td), Paragraph("Review & approve", style_td), Paragraph("PRS đã duyệt", style_td), Paragraph("TBP", style_td_center), Paragraph("Đủ ngân sách?", style_td)],
        [Paragraph("3", style_td_center), Paragraph("Tiếp nhận thu mua", style_td), Paragraph("Thu Mua", style_td), Paragraph("PRS đã duyệt", style_td), Paragraph("Tiếp nhận, xử lý", style_td), Paragraph("—", style_td), Paragraph("—", style_td_center), Paragraph("—", style_td_center)],
        [Paragraph("4", style_td_center), Paragraph("Lập đơn hàng", style_td), Paragraph("Thu Mua", style_td), Paragraph("PRS", style_td), Paragraph("Tạo PO", style_td), Paragraph("Purchase Order", style_td), Paragraph("—", style_td_center), Paragraph("NCC đúng chuẩn?", style_td)],
        [Paragraph("5", style_td_center), Paragraph("Phê duyệt PO", style_td), Paragraph("Anh Nghĩa", style_td), Paragraph("PO", style_td), Paragraph("Review & approve", style_td), Paragraph("PO đã duyệt", style_td), Paragraph("Anh Nghĩa", style_td_center), Paragraph("Giá & điều khoản", style_td)],
        [Paragraph("6", style_td_center), Paragraph("Nhận hàng nhập kho", style_td), Paragraph("Bộ phận Kho", style_td), Paragraph("PO, hàng thực tế", style_td), Paragraph("Kiểm đếm, nhập kho", style_td), Paragraph("Phiếu Nhập Kho (x2)", style_td), Paragraph("—", style_td_center), Paragraph("3-way match: PO-GRN-Inv", style_td)],
        [Paragraph("7", style_td_center), Paragraph("Nhận hóa đơn", style_td), Paragraph("Chị Linh", style_td), Paragraph("HĐGTGT từ NCC", style_td), Paragraph("Nhập ERP, lập PI", style_td), Paragraph("Bộ PI", style_td), Paragraph("—", style_td_center), Paragraph("Hóa đơn hợp lệ?", style_td)],
        [Paragraph("8", style_td_center), Paragraph("Lập đề nghị TT", style_td), Paragraph("Chị Linh", style_td), Paragraph("Bộ PI", style_td), Paragraph("Tạo Payment Request", style_td), Paragraph("Giấy ĐNTT", style_td), Paragraph("Chị Linh", style_td_center), Paragraph("Ghép PRS với PI", style_td)],
        [Paragraph("9", style_td_center), Paragraph("Kiểm tra chứng từ", style_td), Paragraph("Chị Nguyên / Xuân", style_td), Paragraph("Toàn bộ chứng từ", style_td), Paragraph("Kiểm tra, xác nhận", style_td), Paragraph("Chứng từ đã duyệt", style_td), Paragraph("Chị Nguyên/Xuân", style_td_center), Paragraph("HCV khớp vendor?", style_td)],
        [Paragraph("10", style_td_center), Paragraph("Lập phiếu chi", style_td), Paragraph("A Hiếu", style_td), Paragraph("Giấy ĐNTT + PI", style_td), Paragraph("Lập Phiếu Chi", style_td), Paragraph("Phiếu Chi", style_td), Paragraph("—", style_td_center), Paragraph("Thông tin chính xác", style_td)],
        [Paragraph("11", style_td_center), Paragraph("Ký phiếu chi", style_td), Paragraph("Anh Nghĩa", style_td), Paragraph("Phiếu Chi", style_td), Paragraph("Ký duyệt", style_td), Paragraph("Phiếu Chi đã ký", style_td), Paragraph("Anh Nghĩa", style_td_center), Paragraph("Đủ thẩm quyền", style_td)],
        [Paragraph("12", style_td_center), Paragraph("Lập lệnh ngân hàng", style_td), Paragraph("A Hiếu", style_td), Paragraph("Phiếu Chi đã ký", style_td), Paragraph("Tạo lệnh TT, gửi NH", style_td), Paragraph("Lệnh ngân hàng", style_td), Paragraph("—", style_td_center), Paragraph("Posting = ngày cắt tiền", style_td)],
        [Paragraph("13", style_td_center), Paragraph("Thực thi thanh toán", style_td), Paragraph("Ngân hàng", style_td), Paragraph("Lệnh TT", style_td), Paragraph("Chuyển tiền", style_td), Paragraph("Bank Statement", style_td), Paragraph("—", style_td_center), Paragraph("Xác nhận ngân hàng", style_td)],
    ]
    t_p2p = Table(p2p_table_data, colWidths=[18, 62, 60, 60, 75, 65, 55, 88.27])
    t_p2p.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), PRIMARY_RED),
        ('ALIGN', (0,0), (-1,0), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, BG_LIGHT]),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('LEFTPADDING', (0,0), (-1,-1), 3),
        ('RIGHTPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t_p2p)

    # --- 4. BỘ CHỨNG TỪ VÀ LUỒNG TÀI LIỆU ---
    story.append(make_h1("4. BỘ CHỨNG TỪ VÀ LUỒNG TÀI LIỆU"))
    story.append(make_h2("4.1 Cấu trúc 1 bộ hóa đơn hoàn chỉnh [CONFIRMED]"))

    doc_set_data = [
        [Paragraph("STT", style_th), Paragraph("Tên Chứng Từ", style_th), Paragraph("Số lượng", style_th), Paragraph("Nơi lưu trữ gốc", style_th)],
        [Paragraph("1", style_td_center), Paragraph("PRS (Purchase Request)", style_td), Paragraph("1 bản", style_td_center), Paragraph("Bộ PI – Chị Linh", style_td)],
        [Paragraph("2", style_td_center), Paragraph("Phiếu Nhập Kho (Goods Receipt Note)", style_td), Paragraph("2 bản", style_td_center), Paragraph("Bộ PI – Chị Linh", style_td)],
        [Paragraph("3", style_td_center), Paragraph("Hóa Đơn GTGT", style_td), Paragraph("2 bản", style_td_center), Paragraph("Bộ PI – Chị Linh", style_td)],
        [Paragraph("4", style_td_center), Paragraph("Giấy Đề Nghị Thanh Toán (ĐNTT)", style_td), Paragraph("1 bản", style_td_center), Paragraph("Bộ PI – Chị Linh", style_td)],
        [Paragraph("5", style_td_center), Paragraph("Phiếu Chi (Payment Voucher)", style_td), Paragraph("1 bản", style_td_center), Paragraph("Hồ sơ Phiếu Chi – A Hiếu", style_td)],
        [Paragraph("6", style_td_center), Paragraph("Hợp Đồng Kinh Tế (nếu có)", style_td), Paragraph("1 bản", style_td_center), Paragraph("Bộ PI – Chị Linh", style_td)],
        [Paragraph("7", style_td_center), Paragraph("Biên Bản Nghiệm Thu (nếu có)", style_td), Paragraph("1 bản", style_td_center), Paragraph("Bộ PI – Chị Linh", style_td)],
        [Paragraph("8", style_td_center), Paragraph("Lệnh Ngân Hàng", style_td), Paragraph("1 bản", style_td_center), Paragraph("Hồ sơ Phiếu Chi – A Hiếu", style_td)],
    ]
    t_doc = Table(doc_set_data, colWidths=[35, 218, 70, 200.27])
    t_doc.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), NAVY_BLUE),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, BG_LIGHT]),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_doc)

    story.append(make_h2("4.2 Phân biệt hồ sơ giữa A Hiếu và Chị Linh"))
    
    split_doc_data = [
        [Paragraph("Bộ Hồ Sơ", style_th), Paragraph("Nội dung chứa đựng", style_th), Paragraph("Mục đích sử dụng & Pháp lý", style_th)],
        [Paragraph("<b>Hồ sơ A Hiếu</b><br/>(Hồ sơ Phiếu Chi)", style_td), Paragraph("Giấy ĐNTT + Hóa đơn + Lệnh Ngân hàng", style_td), Paragraph("Căn cứ thực chi tiền và giao dịch ngân hàng", style_td)],
        [Paragraph("<b>Bộ PI – Chị Linh</b><br/>(Container Hồ Sơ Gốc)", style_td), Paragraph("Toàn bộ hồ sơ gốc: HĐ, PRS, PO, Phiếu Nhập Kho, HĐGTGT, BB Nghiệm thu, Hợp đồng", style_td), Paragraph("Hồ sơ pháp lý đầy đủ, lưu trữ cho Kiểm toán & Thuế", style_td)],
    ]
    t_split = Table(split_doc_data, colWidths=[130, 200, 193.27])
    t_split.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), PRIMARY_RED),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_split)

    story.append(make_callout("<b>Quy tắc kiểm soát:</b> Tất cả chứng từ gốc đều nằm trong <b>Bộ PI của Chị Linh</b>. Hồ sơ của A Hiếu chỉ cần đủ làm <b>căn cứ chi tiền</b> (Hóa đơn + Điều kiện TT + Lệnh thực hiện). [CONFIRMED]"))

    story.append(make_h2("4.3 Vai trò của Bộ PI (Purchase Invoice Package)"))
    pi_box_text = (
        "<b>PI (Purchase Invoice) đóng vai trò là Document tổng hợp bao gồm:</b><br/>"
        "• Purchase Request (PRS)<br/>"
        "• Purchase Order (PO)<br/>"
        "• Goods Receipt Note (Phiếu Nhập Kho)<br/>"
        "• Hóa Đơn GTGT<br/>"
        "• Giấy Đề Nghị Thanh Toán<br/>"
        "• Hợp Đồng & Biên Bản Nghiệm Thu (nếu có)<br/>"
        "• Báo Nợ Ngân Hàng (nếu có) [CONFIRMED]"
    )
    story.append(make_callout(pi_box_text, bg_color=BG_LIGHT, border_color=PRIMARY_RED))

    story.append(make_h2("4.4 Posting Date – Quy tắc bắt buộc [CONFIRMED]"))
    
    post_date_data = [
        [Paragraph("Loại Ngày Posting", style_th), Paragraph("Ý nghĩa nghiệp vụ kế toán", style_th)],
        [Paragraph("<b>Ngày chi của hóa đơn</b>", style_td), Paragraph("Ngày thực tế giao dịch / phát hành hóa đơn", style_td)],
        [Paragraph("<b>Ngày nhập hệ thống (A Hiếu)</b>", style_td), Paragraph("Luôn luôn là <b>ngày ngân hàng cắt tiền thực tế</b> [CONFIRMED]", style_td)],
    ]
    t_post = Table(post_date_data, colWidths=[150, 373.27])
    t_post.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), NAVY_BLUE),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_post)
    story.append(Paragraph("<i>Ví dụ:</i> Chị Linh nhận hóa đơn ngày 25, nhưng đến ngày 3 hoặc 20 mới bổ sung hóa đơn → vẫn có 2 ngày khác nhau trên hệ thống ERP.", style_body))

    # --- 5. QUY TRÌNH THANH TOÁN CÔNG NỢ ---
    story.append(make_h1("5. QUY TRÌNH THANH TOÁN CÔNG NỢ"))
    story.append(make_h2("5.1 Lịch thanh toán & Ngân hàng thực hiện [CONFIRMED]"))

    pay_sched_data = [
        [Paragraph("Tham số nghiệp vụ", style_th), Paragraph("Quy định thực thi", style_th)],
        [Paragraph("<b>Thời gian thanh toán công nợ</b>", style_td), Paragraph("<b>Thứ 2 – Thứ 4 (T2–T4)</b> hàng tuần [CONFIRMED]", style_td)],
        [Paragraph("<b>Ngân hàng thực hiện</b>", style_td), Paragraph("<b>HSBC</b> (chính) / <b>Techcombank</b> (công nợ nhanh)", style_td)],
    ]
    t_sched = Table(pay_sched_data, colWidths=[150, 373.27])
    t_sched.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), PRIMARY_RED),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_sched)

    story.append(make_h2("5.2 Quy trình lọc công nợ"))
    story.append(Paragraph("Chu kỳ lọc công nợ được chia làm 2 khoảng thời gian trong tháng:", style_body))
    story.append(Paragraph("• <b>Khoảng 1:</b> Ngày đầu tháng → Ngày thanh toán (T2–T4)", style_bullet))
    story.append(Paragraph("• <b>Khoảng 2:</b> Ngày tiếp theo sau ngày thanh toán → Ngày cuối tháng", style_bullet))

    story.append(make_h2("5.3 Ghép chứng từ trong Payment Journals [CONFIRMED]"))
    story.append(Paragraph("Hệ thống NAV ERP thực hiện ghép: <b>Payment Request (PRS) ⟷ PI</b> trong <i>Payment Journals</i>.", style_body))
    story.append(make_callout("<b>Quy tắc kiểm soát bắt buộc:</b> 1 HCV (Hóa đơn / chứng từ chi) chỉ được ghép với <b>1 vendor duy nhất</b>. Không được phép 1 HCV đi với 2 vendor. [CONFIRMED]", bg_color=WARNING_BG, border_color=WARNING_AMBER))

    story.append(make_h2("5.4 Phân biệt hai loại chứng từ chi [CONFIRMED]"))
    
    voucher_diff_data = [
        [Paragraph("Loại Chứng Từ", style_th), Paragraph("Tên Tiếng Anh / Mã", style_th), Paragraph("Bản chất & Ý nghĩa", style_th)],
        [Paragraph("<b>Giấy ĐNTT</b>", style_td_bold), Paragraph("Payment Request", style_td), Paragraph("Yêu cầu chi tiền công nợ nhà cung cấp", style_td)],
        [Paragraph("<b>Phiếu Chi</b>", style_td_bold), Paragraph("Payment Voucher", style_td), Paragraph("Chứng từ thực chi tiền mặt hoặc chuyển khoản", style_td)],
    ]
    t_vdiff = Table(voucher_diff_data, colWidths=[100, 120, 303.27])
    t_vdiff.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), NAVY_BLUE),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_vdiff)

    # --- 6. QUY TRÌNH CHI TIỀN – PHIẾU CHI ---
    story.append(make_h1("6. QUY TRÌNH CHI TIỀN – PHIẾU CHI"))
    story.append(make_h2("6.1 Luồng xử lý Phiếu Chi"))

    pv_steps = [
        ("Lập Phiếu Chi", "A Hiếu thực hiện lập phiếu chi trên hệ thống ERP"),
        ("Kiểm Tra Chứng Từ", "Chị Nguyên & Chị Xuân kiểm tra tính chính xác của hồ sơ"),
        ("Ký Duyệt", "Anh Nghĩa ký duyệt Phiếu Chi"),
        ("In Phiếu Chi", "In bản cứng lưu trữ và làm căn cứ lập lệnh"),
        ("Lập Lệnh Ngân Hàng", "A Hiếu lập lệnh chuyển tiền gửi sang ngân hàng"),
        ("Thực Chi (Tiền Đi)", "Ngân hàng cắt tiền và xác nhận thành công")
    ]
    story.append(create_flowchart_vertical(pv_steps))

    story.append(make_h2("6.2 Nội dung hồ sơ Phiếu Chi của A Hiếu"))
    
    hiieu_file_data = [
        [Paragraph("Chứng từ trong bộ", style_th), Paragraph("Vai trò kiểm soát", style_th)],
        [Paragraph("<b>Giấy ĐNTT</b>", style_td), Paragraph("Căn cứ yêu cầu chi tiền", style_td)],
        [Paragraph("<b>Hóa đơn GTGT</b>", style_td), Paragraph("Chứng từ pháp lý chi tiền", style_td)],
        [Paragraph("<b>Điều kiện thanh toán</b>", style_td), Paragraph("Xác nhận điều khoản hợp đồng quy định", style_td)],
        [Paragraph("<b>Lệnh thực hiện</b>", style_td), Paragraph("Căn cứ chuyển tiền ngân hàng thực tế", style_td)],
    ]
    t_hfile = Table(hiieu_file_data, colWidths=[140, 383.27])
    t_hfile.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), PRIMARY_RED),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_hfile)
    story.append(Paragraph("<i>Lưu ý:</i> Sau khi PI được thanh toán, bộ PI gốc được trả về ngay cho Chị Linh. A Hiếu chỉ lưu bộ hồ sơ Phiếu Chi riêng. [CONFIRMED]", style_body))

    story.append(make_h2("6.3 Trường hợp đặc biệt: Thanh toán trước (Advance Payment)"))
    
    adv_steps = [
        ("A Hiếu trả tiền trước", "Thực hiện chuyển tiền ứng trước cho NCC theo hợp đồng"),
        ("Chờ hóa đơn bổ sung", "Theo dõi chứng từ và hóa đơn GTGT từ nhà cung cấp"),
        ("Chị Linh nhập PI", "Chị Linh nhập bộ PI lên ERP khi nhận đủ hóa đơn"),
        ("Posting Date = Ngày cắt tiền", "Posting date ghi nhận trùng khớp với ngày đã trả tiền trước"),
        ("Quản lý Hợp đồng", "Hợp đồng lưu tại Phiếu Chi → Khi tính vào PI mới rút ra ghép")
    ]
    story.append(create_flowchart_vertical(adv_steps))

    # --- 7. QUY TRÌNH NGÂN HÀNG VÀ LỆNH THANH TOÁN ---
    story.append(make_h1("7. QUY TRÌNH NGÂN HÀNG VÀ LỆNH THANH TOÁN"))
    story.append(make_h2("7.1 Quy trình tạo lệnh ngân hàng [CONFIRMED]"))

    bank_order_steps = [
        ("In Phiếu Chi", "Hoàn tất ký duyệt và in Phiếu Chi"),
        ("Tạo Lệnh Ngân Hàng", "Tạo lệnh thanh toán từ Phiếu Chi đã duyệt"),
        ("Kiểm tra lệnh", "Kiểm tra chi tiết thông tin theo giấy HOẶC theo file"),
        ("Gửi từng lệnh độc lập", "Gửi từng lệnh một lên ngân hàng (kiểm tra từng cái một) [CONFIRMED]"),
        ("Ngân hàng thực thi", "Ngân hàng xác thực và cắt tiền (Tiền đi)")
    ]
    story.append(create_flowchart_vertical(bank_order_steps))

    story.append(make_h2("7.2 Phương thức gửi lệnh ngân hàng"))
    
    bank_method_data = [
        [Paragraph("Phương thức", style_th), Paragraph("Đặc điểm & Quy trình kiểm soát", style_th)],
        [Paragraph("<b>Theo giấy</b>", style_td_bold), Paragraph("Kiểm tra và gửi từng lệnh thủ công [CONFIRMED]", style_td)],
        [Paragraph("<b>Theo file</b>", style_td_bold), Paragraph("Upload file batch nhưng vẫn kiểm tra từng lần [TO BE CONFIRMED]", style_td)],
    ]
    t_bmethod = Table(bank_method_data, colWidths=[120, 403.27])
    t_bmethod.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), NAVY_BLUE),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_bmethod)

    story.append(make_h2("7.3 Nghiệp vụ ngoại tệ & Đổi tiền [CONFIRMED]"))
    
    fx_data = [
        [Paragraph("Nghiệp vụ", style_th), Paragraph("Chi tiết thực hiện", style_th)],
        [Paragraph("<b>Bán USD → VND</b>", style_td_bold), Paragraph("Thực hiện giao dịch bán ngoại tệ tại ngân hàng", style_td)],
        [Paragraph("<b>Bán CAD → VND</b>", style_td_bold), Paragraph("Thực hiện giao dịch bán ngoại tệ tại ngân hàng", style_td)],
        [Paragraph("<b>Sau khi đổi tiền</b>", style_td_bold), Paragraph("In Phiếu Chi → Tạo Lệnh Ngân Hàng tương ứng", style_td)],
    ]
    t_fx = Table(fx_data, colWidths=[140, 383.27])
    t_fx.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), PRIMARY_RED),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_fx)

    story.append(make_h2("7.4 Quy trình xác minh thông tin thanh toán [CONFIRMED]"))
    story.append(Paragraph("Trước khi thực hiện lệnh thanh toán, A Hiếu tuân thủ 3 bước xác minh:", style_body))
    story.append(Paragraph("1. Dựa trên <b>hóa đơn chứng từ NCC</b> để đánh giá nhà cung cấp.", style_bullet))
    story.append(Paragraph("2. In giấy ra, sau đó <b>liên hệ xác nhận lại</b> điều kiện thanh toán và thông tin tài khoản thụ hưởng.", style_bullet))
    story.append(Paragraph("3. Những thông tin đã thanh toán trước đó được <b>lưu sẵn trong hệ thống</b> (số tài khoản, tên người thụ hưởng, ngân hàng).", style_bullet))
    story.append(make_callout("<b>Điểm kiểm soát rủi ro:</b> Thông tin nào chưa thanh toán lần nào (NCC mới) thì chưa có trong hệ thống → <b>Bắt buộc xác minh thủ công 100%</b>. [CONFIRMED]"))

    # --- 8. QUẢN LÝ TRADE FINANCE – LC & DP ---
    story.append(make_h1("8. QUẢN LÝ TRADE FINANCE – LC & DP"))
    story.append(make_h2("8.1 Tổng quan nghiệp vụ Trade Finance"))

    tf_data = [
        [Paragraph("Nghiệp vụ", style_th), Paragraph("Thuật ngữ", style_th), Paragraph("Ngân hàng", style_th), Paragraph("Hướng giao dịch", style_th)],
        [Paragraph("<b>LC xuất</b>", style_td_bold), Paragraph("Letter of Credit", style_td), Paragraph("HSBC", style_td_center), Paragraph("Xuất khẩu", style_td)],
        [Paragraph("<b>DP nhập</b>", style_td_bold), Paragraph("Document of Payment", style_td), Paragraph("HSBC", style_td_center), Paragraph("Nhập khẩu", style_td)],
    ]
    t_tf = Table(tf_data, colWidths=[100, 150, 120, 153.27])
    t_tf.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), NAVY_BLUE),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_tf)

    story.append(make_h2("8.2 Chứng từ tái cấp hạn mức [CONFIRMED]"))
    
    limit_steps = [
        ("Dịch vụ ngân hàng chung", "MP3 và DO dùng chung dịch vụ ngân hàng"),
        ("Hồ sơ cấp hạn mức", "DO trình chứng từ cấp hạn mức với các ngân hàng liên quan → Chị Xuân"),
        ("Xử lý hồ sơ A Hiếu", "Ngân hàng chuẩn bị toàn bộ hồ sơ cho A Hiếu (Một số ngân hàng gửi A Hiếu check, một số làm việc trực tiếp với Chị Xuân)")
    ]
    story.append(create_flowchart_vertical(limit_steps))
    story.append(make_callout("<b>Đặc điểm:</b> Đa số các ngân hàng tự soạn hồ sơ. A Hiếu không cần soạn, chỉ cần <b>check và xác nhận</b>. [CONFIRMED]"))

    story.append(make_h2("8.3 Vòng quay hạn mức (Credit Revolving)"))
    
    rev_data = [
        [Paragraph("Loại Hạn Mức", style_th), Paragraph("Cơ chế xoay vòng (Revolving)", style_th)],
        [Paragraph("<b>UP, FC, Phí công ban</b>", style_td_bold), Paragraph("MP3 tự quay vòng (tự revolve)", style_td)],
        [Paragraph("<b>DC, KT, K3, SC, CN</b>", style_td_bold), Paragraph("MP3 quay vòng ra ban bộ dùng chung", style_td)],
    ]
    t_rev = Table(rev_data, colWidths=[160, 363.27])
    t_rev.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), PRIMARY_RED),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_rev)

    story.append(make_h2("8.4 Giao dịch nội bộ (Intercompany - DO / MP3)"))
    story.append(make_callout("<b>Quy trình:</b> DO vay hộ MP3 → Phân loại: <i>Inter Transfer</i> → <b>Loại khỏi AR mỗi tháng</b> (AR elimination). [CONFIRMED]"))

    # --- 9. QUẢN LÝ KHOẢN VAY VÀ HẠN MỨC TÍN DỤNG ---
    story.append(make_h1("9. QUẢN LÝ KHOẢN VAY VÀ HẠN MỨC TÍN DỤNG"))
    story.append(make_h2("9.1 Quy trình vay vốn ngân hàng (6 bước)"))

    loan_steps = [
        ("Bước 1: Kiểm tra Hạn mức", "Kiểm tra Credit Limit trong Financial Management"),
        ("Bước 2: Cập nhật Lãi suất", "Kiểm tra lãi suất hiện hành (cập nhật theo tuần)"),
        ("Bước 3: Liên hệ Ngân hàng", "Trao đổi điều kiện tín dụng với ngân hàng"),
        ("Bước 4: Gửi Hồ Sơ Vay", "Gửi hồ sơ cho ngân hàng xét duyệt"),
        ("Bước 5: Nhận Giải Ngân", "Giải ngân qua Paper-based hoặc Online"),
        ("Bước 6: Ghi Sổ ERP", "Ghi nhận khoản vay vào hệ thống ERP")
    ]
    story.append(create_flowchart_vertical(loan_steps))

    story.append(make_h2("9.2 Các thông tin theo dõi trong Financial Management"))
    
    fin_mag_data = [
        [Paragraph("Thông tin", style_th), Paragraph("Ý nghĩa quản lý nghiệp vụ", style_th)],
        [Paragraph("<b>Bank</b>", style_td_bold), Paragraph("Ngân hàng cấp tín dụng", style_td)],
        [Paragraph("<b>Credit Limit</b>", style_td_bold), Paragraph("Hạn mức tín dụng tổng được cấp", style_td)],
        [Paragraph("<b>Utilized Limit</b>", style_td_bold), Paragraph("Hạn mức đã sử dụng (dư nợ hiện tại)", style_td)],
        [Paragraph("<b>Available Limit</b>", style_td_bold), Paragraph("Hạn mức còn khả dụng có thể vay tiếp", style_td)],
    ]
    t_fin = Table(fin_mag_data, colWidths=[140, 383.27])
    t_fin.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), NAVY_BLUE),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_fin)

    story.append(make_h2("9.3 Ghi nhận thu tiền vay [CONFIRMED]"))
    story.append(make_callout("<b>Bút toán kế toán:</b> Nhận giải ngân từ ngân hàng = Ngân hàng ghi CÓ (Credit) = <b>Mình ghi NỢ (Debit) vào tài khoản tiền vay</b> (Thu tiền vay = Khoản Deposit nhận từ NH). [CONFIRMED]"))

    story.append(make_h2("9.4 Lãi suất khoản vay"))
    story.append(Paragraph("• <b>Tần suất cập nhật:</b> Hàng tuần<br/>• <b>Hình thức áp dụng:</b> Theo kỳ hạn thỏa thuận với ngân hàng.", style_body))

    # --- 10. MA TRẬN TRÁCH NHIỆM (RACI) ---
    story.append(make_h1("10. MA TRẬN TRÁCH NHIỆM (RACI)"))
    story.append(Paragraph("Phân định vai trò: <b>R</b> (Responsible - Thực hiện), <b>A</b> (Accountable - Chịu trách nhiệm), <b>C</b> (Consulted - Tham vấn), <b>I</b> (Informed - Nhận thông tin).", style_body))

    raci_headers = [Paragraph("Quy trình", style_th), Paragraph("Phòng Ban", style_th), Paragraph("TBP", style_th), Paragraph("Thu Mua", style_th), Paragraph("Chị Linh", style_th), Paragraph("A Hiếu", style_th), Paragraph("Chị Nguyên/Xuân", style_th), Paragraph("Anh Nghĩa", style_th), Paragraph("Ngân Hàng", style_th)]
    
    def rchip(val):
        if not val or val == "—":
            return Paragraph("—", style_td_center)
        if "R" in val and "A" in val:
            bg, fg = RACI_R_BG, RACI_R_FG
        elif "R" in val:
            bg, fg = RACI_R_BG, RACI_R_FG
        elif "A" in val:
            bg, fg = RACI_A_BG, RACI_A_FG
        elif "C" in val:
            bg, fg = RACI_C_BG, RACI_C_FG
        else:
            bg, fg = RACI_I_BG, RACI_I_FG
        return Paragraph(f"<font color='{fg.hexval()}'><b>{val}</b></font>", style_td_center)

    raci_raw = [
        ["Lập PRS", "R", "A", "—", "—", "—", "—", "—", "—"],
        ["Phê duyệt PRS", "I", "R/A", "—", "—", "—", "—", "—", "—"],
        ["Lập PO", "—", "—", "R", "—", "—", "—", "—", "—"],
        ["Phê duyệt PO", "—", "—", "I", "—", "—", "—", "R/A", "—"],
        ["Lập bộ PI", "—", "—", "—", "R/A", "—", "—", "—", "—"],
        ["Lập Giấy ĐNTT", "—", "—", "—", "R/A", "—", "—", "—", "—"],
        ["Kiểm tra chứng từ", "—", "—", "—", "I", "I", "R/A", "—", "—"],
        ["Lập Phiếu Chi", "—", "—", "—", "—", "R", "—", "—", "—"],
        ["Ký Phiếu Chi", "—", "—", "—", "—", "I", "C", "A", "—"],
        ["Lập Lệnh NH", "—", "—", "—", "—", "R", "—", "—", "—"],
        ["Thực thi TT", "—", "—", "—", "—", "I", "—", "—", "R/A"],
        ["Quản lý hạn mức", "—", "—", "—", "—", "R", "—", "—", "C"],
        ["Trade Finance (LC/DP)", "—", "—", "—", "—", "R", "C", "—", "A"],
    ]

    raci_table_data = [raci_headers]
    for row in raci_raw:
        r_cells = [Paragraph(f"<b>{row[0]}</b>", style_td)]
        for cval in row[1:]:
            r_cells.append(rchip(cval))
        raci_table_data.append(r_cells)

    t_raci = Table(raci_table_data, colWidths=[110, 50, 48, 50, 52, 50, 68, 50, 45.27])
    t_raci.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), NAVY_BLUE),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, BG_LIGHT]),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('LEFTPADDING', (0,0), (-1,-1), 2),
        ('RIGHTPADDING', (0,0), (-1,-1), 2),
    ]))
    story.append(t_raci)

    # --- 11. KIỂM SOÁT NỘI BỘ VÀ ĐIỂM RỦI RO ---
    story.append(make_h1("11. KIỂM SOÁT NỘI BỘ VÀ ĐIỂM RỦI RO"))
    story.append(make_h2("11.1 Các điểm kiểm soát chính"))

    ctrl_headers = [Paragraph("#", style_th), Paragraph("Điểm kiểm soát", style_th), Paragraph("Người kiểm soát", style_th), Paragraph("Rủi ro nếu thiếu", style_th), Paragraph("Mức độ", style_th)]
    
    ctrl_data = [
        ctrl_headers,
        [Paragraph("1", style_td_center), Paragraph("1 HCV chỉ đi với 1 vendor", style_td), Paragraph("Chị Nguyên / Xuân / A Hiếu", style_td), Paragraph("Thanh toán nhầm vendor", style_td), Paragraph("<font color='#C62828'><b>🔴 Cao</b></font>", style_td_center)],
        [Paragraph("2", style_td_center), Paragraph("Posting Date = Ngày NH cắt tiền", style_td), Paragraph("A Hiếu", style_td), Paragraph("Sai kỳ kế toán, lệch sổ sách", style_td), Paragraph("<font color='#C62828'><b>🔴 Cao</b></font>", style_td_center)],
        [Paragraph("3", style_td_center), Paragraph("Ghép PRS với PI trong Payment Journals", style_td), Paragraph("Hệ thống NAV", style_td), Paragraph("Thanh toán trùng đơn hàng", style_td), Paragraph("<font color='#C62828'><b>🔴 Cao</b></font>", style_td_center)],
        [Paragraph("4", style_td_center), Paragraph("Xác minh thông tin tài khoản thụ hưởng", style_td), Paragraph("A Hiếu", style_td), Paragraph("Chuyển tiền sai tài khoản", style_td), Paragraph("<font color='#C62828'><b>🔴 Cao</b></font>", style_td_center)],
        [Paragraph("5", style_td_center), Paragraph("3-way match: PO – GRN – Invoice", style_td), Paragraph("Chị Linh", style_td), Paragraph("Thanh toán khi chưa đủ hàng", style_td), Paragraph("<font color='#EF6C00'><b>🟡 Trung bình</b></font>", style_td_center)],
        [Paragraph("6", style_td_center), Paragraph("Phê duyệt 2 cấp (Chị Linh + Anh Nghĩa)", style_td), Paragraph("Chị Linh, Anh Nghĩa", style_td), Paragraph("Vượt quyền phán quyết", style_td), Paragraph("<font color='#EF6C00'><b>🟡 Trung bình</b></font>", style_td_center)],
        [Paragraph("7", style_td_center), Paragraph("Lưu chứng từ gốc tại Bộ PI (Chị Linh)", style_td), Paragraph("Chị Linh", style_td), Paragraph("Mất hồ sơ kiểm toán / thuế", style_td), Paragraph("<font color='#EF6C00'><b>🟡 Trung bình</b></font>", style_td_center)],
        [Paragraph("8", style_td_center), Paragraph("Hạn mức tín dụng cập nhật tuần", style_td), Paragraph("A Hiếu", style_td), Paragraph("Vay vượt hạn mức cấp", style_td), Paragraph("<font color='#EF6C00'><b>🟡 Trung bình</b></font>", style_td_center)],
    ]
    t_ctrl = Table(ctrl_data, colWidths=[20, 150, 110, 160, 83.27])
    t_ctrl.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), PRIMARY_RED),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, BG_LIGHT]),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_ctrl)

    story.append(make_h2("11.2 Rủi ro và đề xuất cải thiện [RECOMMENDATION]"))

    risk_data = [
        [Paragraph("Rủi ro hiện hữu", style_th), Paragraph("Mức độ", style_th), Paragraph("Đề xuất cải thiện", style_th)],
        [Paragraph("Nhập tay Posting Date có thể phát sinh sai sót", style_td), Paragraph("<font color='#C62828'><b>🔴 Cao</b></font>", style_td_center), Paragraph("Tự động hóa lấy ngày từ Bank Statement API/File", style_td)],
        [Paragraph("Kiểm tra lệnh NH từng cái thủ công tốn thời gian", style_td), Paragraph("<font color='#EF6C00'><b>🟡 Trung bình</b></font>", style_td_center), Paragraph("Upload batch file kèm auto validation trên ERP", style_td)],
        [Paragraph("Thông tin NCC chưa có sẵn khi phát sinh mới", style_td), Paragraph("<font color='#EF6C00'><b>🟡 Trung bình</b></font>", style_td_center), Paragraph("Yêu cầu NCC điền form Vendor Onboarding chuẩn", style_td)],
        [Paragraph("Hồ sơ tái cấp hạn mức phụ thuộc làm việc thủ công", style_td), Paragraph("<font color='#EF6C00'><b>🟡 Trung bình</b></font>", style_td_center), Paragraph("Chuẩn hóa checklist hồ sơ theo từng ngân hàng", style_td)],
        [Paragraph("Chưa rõ quy trình loại AR intercompany", style_td), Paragraph("<font color='#EF6C00'><b>🟡 Trung bình</b></font>", style_td_center), Paragraph("Lập SOP riêng cho giao dịch DO vay hộ MP3", style_td)],
    ]
    t_risk = Table(risk_data, colWidths=[180, 80, 263.27])
    t_risk.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), NAVY_BLUE),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, BG_LIGHT]),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_risk)

    # --- 12. DANH SÁCH NỘI DUNG CẦN XÁC NHẬN ---
    story.append(make_h1("12. DANH SÁCH NỘI DUNG CẦN XÁC NHẬN"))

    confirm_headers = [Paragraph("STT", style_th), Paragraph("Nội dung quy trình / nghiệp vụ", style_th), Paragraph("Trạng thái xác nhận", style_th)]
    
    raw_confirm = [
        ("1", "Posting Date của Phiếu Chi = ngày NH cắt tiền", "✅ Đã xác nhận"),
        ("2", "1 HCV không đi với 2 vendor", "✅ Đã xác nhận"),
        ("3", "Bộ PI chứa toàn bộ hồ sơ gốc tại Chị Linh", "✅ Đã xác nhận"),
        ("4", "Giấy ĐNTT ≠ Phiếu Chi (2 chứng từ khác nhau)", "✅ Đã xác nhận"),
        ("5", "Thanh toán công nợ T2–T4", "✅ Đã xác nhận"),
        ("6", "HSBC là ngân hàng Trade Finance chính", "✅ Đã xác nhận"),
        ("7", "Lãi suất cập nhật theo tuần", "✅ Đã xác nhận"),
        ("8", "DO vay hộ MP3 → loại AR mỗi tháng", "✅ Đã xác nhận"),
        ("9", "Quy trình upload file batch lên ngân hàng", "⚠️ Cần xác nhận chi tiết"),
        ("10", "Quy trình loại AR intercompany cụ thể", "⚠️ Cần xác nhận chi tiết"),
        ("11", "Financial Management module trên NAV", "⚠️ Cần tìm hiểu hệ thống"),
        ("12", "Chuyển đổi khoản vay VND → USD", "⚠️ Cần xác nhận chi tiết"),
        ("13", "Quy trình theo dõi và thanh toán lãi vay", "⚠️ Cần xác nhận chi tiết"),
        ("14", "Hạn mức tín dụng từng ngân hàng cụ thể", "⚠️ Cần cập nhật số liệu"),
        ("15", "Lộ trình đào tạo D1–D3, 4–6 (Excel, Math)", "⚠️ Cần xác nhận"),
    ]

    confirm_table_data = [confirm_headers]
    for stt, text, status in raw_confirm:
        if "✅" in status:
            s_p = Paragraph("<font color='#2E7D32'><b>✅ Đã xác nhận</b></font>", style_td_center)
        else:
            s_p = Paragraph("<font color='#E65100'><b>⚠️ Cần xác nhận</b></font>", style_td_center)
        confirm_table_data.append([Paragraph(stt, style_td_center), Paragraph(text, style_td), s_p])

    t_conf = Table(confirm_table_data, colWidths=[35, 340, 148.27])
    t_conf.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), PRIMARY_RED),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, BG_LIGHT]),
        ('TOPPADDING', (0,0), (-1,-1), 3.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3.5),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_conf)

    # --- PHỤ LỤC – THUẬT NGỮ ---
    story.append(make_h1("PHỤ LỤC – THUẬT NGỮ NÀY DÙNG TRONG NAV ERP"))
    
    glossary_raw = [
        ("PRS", "Purchase Request", "Giấy đề nghị mua hàng"),
        ("PO", "Purchase Order", "Đơn đặt hàng"),
        ("PI", "Purchase Invoice / Package Invoice", "Bộ chứng từ công nợ tổng hợp"),
        ("ĐNTT", "—", "Giấy Đề Nghị Thanh Toán"),
        ("HCV", "—", "Hóa đơn / Chứng từ chi"),
        ("HĐGTGT", "—", "Hóa đơn Giá Trị Gia Tăng"),
        ("GRN", "Goods Receipt Note", "Phiếu Nhập Kho"),
        ("LC", "Letter of Credit", "Thư tín dụng xuất khẩu"),
        ("DP", "Document of Payment", "Chứng từ thanh toán nhập khẩu"),
        ("AR", "Accounts Receivable", "Phải thu khách hàng"),
        ("AP", "Accounts Payable", "Phải trả nhà cung cấp"),
        ("GL", "General Ledger", "Sổ Cái Kế Toán"),
        ("NCC", "—", "Nhà Cung Cấp"),
        ("TBP", "—", "Trưởng Bộ Phận"),
        ("NH", "—", "Ngân Hàng"),
        ("NAV", "Microsoft Dynamics NAV", "Hệ thống ERP đang sử dụng"),
    ]

    glossary_headers = [Paragraph("Thuật ngữ", style_th), Paragraph("Tiếng Anh / Tên đầy đủ", style_th), Paragraph("Ý nghĩa nghiệp vụ kế toán", style_th)]
    glossary_table_data = [glossary_headers]
    for code, eng, desc in glossary_raw:
        glossary_table_data.append([Paragraph(f"<b>{code}</b>", style_td_center), Paragraph(eng, style_td), Paragraph(desc, style_td)])

    t_gloss = Table(glossary_table_data, colWidths=[70, 170, 283.27])
    t_gloss.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), NAVY_BLUE),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, BG_LIGHT]),
        ('TOPPADDING', (0,0), (-1,-1), 3.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3.5),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_gloss)

    # --- BUILD PDF DOCUMENT ---
    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"PDF successfully built: {pdf_filename}")

if __name__ == '__main__':
    build_pdf()
