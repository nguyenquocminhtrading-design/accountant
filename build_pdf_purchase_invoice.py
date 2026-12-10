import os
import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, KeepTogether, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

# --- FONT REGISTRATION (Segoe UI có sẵn trên Windows, hỗ trợ chuẩn Unicode Tiếng Việt) ---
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

# --- BẢNG MÀU THIẾT KẾ CHUẨN DAN-D PAK ---
PRIMARY_RED = colors.HexColor('#D32F2F')      # Dan-D Pak Red
NAVY_BLUE = colors.HexColor('#1A237E')        # Tiêu đề Level 2 & Accent chính
TEAL_DARK = colors.HexColor('#00695C')        # Tiêu đề Level 3
TEXT_DARK = colors.HexColor('#212121')        # Màu chữ chính
TEXT_MUTED = colors.HexColor('#546E7A')       # Chữ phụ chú
BG_LIGHT = colors.HexColor('#F8F9FA')         # Màu xen kẽ dòng bảng
BG_CARD = colors.HexColor('#F1F3F5')          # Khung callout / flowchart
BORDER_COLOR = colors.HexColor('#CFD8DC')     # Đường viền phân cách

CONFIRMED_GREEN = colors.HexColor('#2E7D32')
WARNING_AMBER = colors.HexColor('#E65100')

# RACI Colors
RACI_R_BG = colors.HexColor('#FFEBEE')
RACI_R_FG = colors.HexColor('#C62828')
RACI_A_BG = colors.HexColor('#FFF3E0')
RACI_A_FG = colors.HexColor('#EF6C00')
RACI_C_BG = colors.HexColor('#E1F5FE')
RACI_C_FG = colors.HexColor('#0277BD')
RACI_I_BG = colors.HexColor('#F5F5F5')
RACI_I_FG = colors.HexColor('#616161')

# Đường dẫn thư mục làm việc và Logo
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOGO_PATH = os.path.join(BASE_DIR, 'dandpak_logo.png')

# --- NUMBERED CANVAS (ĐÁNH SỐ TRANG ĐỘNG & HEADER/FOOTER) ---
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

        # Running Header (từ trang 2 trở đi)
        if self._pageNumber > 1:
            self.setFillColor(PRIMARY_RED)
            self.rect(36, page_h - 35, page_w - 72, 2.5, fill=True, stroke=False)

            if os.path.exists(LOGO_PATH):
                try:
                    self.drawImage(LOGO_PATH, 36, page_h - 30, height=16, preserveAspectRatio=True, mask='auto')
                except Exception:
                    pass

            self.setFont(FONT_BOLD, 8)
            self.setFillColor(NAVY_BLUE)
            self.drawRightString(page_w - 36, page_h - 26, "DAN-D PAK  |  QUY TRÌNH KẾ TOÁN CÔNG NỢ & PURCHASE INVOICE")

        # Running Footer (tất cả các trang)
        self.setStrokeColor(BORDER_COLOR)
        self.setLineWidth(0.5)
        self.line(36, 38, page_w - 36, 38)

        self.setFont(FONT_REG, 8)
        self.setFillColor(TEXT_MUTED)
        self.drawString(36, 25, "Báo cáo Quy trình SOP Kế toán Công nợ (Chị Linh) — Dan On Foods / Dan-D Pak  •  Bảo mật nội bộ")
        
        page_str = f"Trang {self._pageNumber} / {page_count}"
        self.drawRightString(page_w - 36, 25, page_str)

        self.restoreState()

# --- CÁC ĐỊNH DẠNG STYLE NỘI DUNG ---
styles = getSampleStyleSheet()

style_doc_title = ParagraphStyle(
    'DocTitle',
    parent=styles['Normal'],
    fontName=FONT_BOLD,
    fontSize=17,
    leading=21,
    textColor=PRIMARY_RED,
    spaceAfter=4
)

style_doc_subtitle = ParagraphStyle(
    'DocSubtitle',
    parent=styles['Normal'],
    fontName=FONT_BOLD,
    fontSize=10.5,
    leading=14.5,
    textColor=NAVY_BLUE,
    spaceAfter=8
)

style_h1 = ParagraphStyle(
    'SectionH1',
    parent=styles['Normal'],
    fontName=FONT_BOLD,
    fontSize=10.5,
    leading=13.5,
    textColor=colors.white,
    spaceBefore=0,
    spaceAfter=0
)

style_h2 = ParagraphStyle(
    'SectionH2',
    parent=styles['Normal'],
    fontName=FONT_BOLD,
    fontSize=10,
    leading=13.5,
    textColor=NAVY_BLUE,
    spaceBefore=0,
    spaceAfter=0
)

style_body = ParagraphStyle(
    'BodyTextCustom',
    parent=styles['Normal'],
    fontName=FONT_REG,
    fontSize=8.5,
    leading=12,
    textColor=TEXT_DARK,
    spaceAfter=4
)

style_bullet = ParagraphStyle(
    'BulletCustom',
    parent=style_body,
    leftIndent=12,
    firstLineIndent=-8,
    spaceAfter=2.5
)

style_callout = ParagraphStyle(
    'CalloutText',
    parent=styles['Normal'],
    fontName=FONT_REG,
    fontSize=8.3,
    leading=11.8,
    textColor=TEXT_DARK
)

style_th = ParagraphStyle(
    'TableHeader',
    parent=styles['Normal'],
    fontName=FONT_BOLD,
    fontSize=8,
    leading=10.5,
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
    leading=10.5,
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
    return KeepTogether([Spacer(1, 9), t, Spacer(1, 5)])

def make_h2(text):
    p = Paragraph(f"<b>{text}</b>", style_h2)
    t = Table([[p]], colWidths=[523.27])
    t.setStyle(TableStyle([
        ('LINELEFT', (0,0), (0,0), 3.5, PRIMARY_RED),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
    ]))
    return KeepTogether([Spacer(1, 7), t, Spacer(1, 4)])

def make_callout(text, bg_color=BG_CARD, border_color=NAVY_BLUE):
    formatted = text.replace('[CONFIRMED]', '<font color="#2E7D32"><b>[ĐÃ XÁC NHẬN]</b></font>')
    formatted = formatted.replace('[CẦN XÁC NHẬN]', '<font color="#E65100"><b>[CẦN XÁC NHẬN]</b></font>')
    p = Paragraph(formatted, style_callout)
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

def create_flowchart_vertical(steps, col_width=490):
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
        t = Table([[p]], colWidths=[col_width])
        t.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), BG_CARD),
            ('BOX', (0,0), (-1,-1), 0.75, NAVY_BLUE),
            ('TOPPADDING', (0,0), (-1,-1), 3.5),
            ('BOTTOMPADDING', (0,0), (-1,-1), 3.5),
            ('LEFTPADDING', (0,0), (-1,-1), 8),
            ('RIGHTPADDING', (0,0), (-1,-1), 8),
            ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ]))
        flowables.append(t)

        if i < len(steps) - 1:
            arrow_p = Paragraph("<font color='#D32F2F' size=8.5><b>↓</b></font>", style_td_center)
            flowables.append(arrow_p)

    return KeepTogether([Spacer(1, 4)] + flowables + [Spacer(1, 5)])

def build_pdf():
    pdf_filename = os.path.join(BASE_DIR, 'BAO_CAO_QUY_TRINH_PURCHASE_INVOICE_VA_THANH_TOAN_ERP.pdf')
    
    doc = SimpleDocTemplate(
        pdf_filename,
        pagesize=A4,
        leftMargin=36,
        rightMargin=36,
        topMargin=46,
        bottomMargin=46
    )

    story = []

    # --- BANNER TIÊU ĐỀ ĐẦU TRANG ---
    logo_img = Image(LOGO_PATH, width=120, height=78) if os.path.exists(LOGO_PATH) else Paragraph("", style_body)

    header_text_data = [
        [Paragraph("BÁO CÁO QUY TRÌNH KẾ TOÁN CÔNG NỢ", style_doc_title)],
        [Paragraph("PURCHASE INVOICE & ĐỐI CHIẾU CHỨNG TỪ – NAV ERP", style_doc_subtitle)],
        [Paragraph("<b>Công ty:</b> Dan On Foods / Dan-D Pak  •  <b>Phụ trách chính:</b> Chị Linh  •  <b>Phiên bản:</b> 2.1 (2025)", style_body)]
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
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
    ]))
    story.append(header_banner_table)
    story.append(HRFlowable(width="100%", thickness=1.5, color=PRIMARY_RED, spaceAfter=7, spaceBefore=2))

    # Meta Overview Card
    meta_p = (
        "<b>Mục tiêu báo cáo:</b> Mô tả chi tiết và chuẩn xác chu trình nghiệp vụ thực thi của Kế toán Công nợ (Chị Linh): "
        "kiểm tra đối chiếu 3 chiều (3-Way Match), phân loại chi phí/tài sản (mã PRS/PRL), "
        "nhập và ghi sổ Purchase Invoice (PI) trên hệ thống ERP NAV, lập Giấy đề nghị thanh toán (ĐNTT), "
        "ma trận trách nhiệm RACI và các điểm kiểm soát rủi ro chốt chặn."
    )
    story.append(make_callout("<b>TỔNG QUAN PHẠM VI NGHIỆP VỤ:</b><br/>" + meta_p, bg_color=BG_LIGHT, border_color=NAVY_BLUE))

    # --- 1. TỔNG QUAN CHỨC NĂNG KẾ TOÁN CÔNG NỢ ---
    story.append(make_h1("1. TỔNG QUAN CHỨC NĂNG KẾ TOÁN CÔNG NỢ"))
    story.append(make_h2("1.1 Vị trí và phạm vi công việc của Chị Linh"))
    story.append(Paragraph("Trong chu trình <b>Procure-to-Pay (P2P)</b> của Dan On Foods, Kế toán Công nợ (Chị Linh) giữ vai trò chốt chặn then chốt, bao gồm:", style_body))
    
    linh_roles = [
        "<b>Tiếp nhận & kiểm soát chứng từ đầu vào:</b> Hóa đơn GTGT từ NCC, Phiếu nhập kho từ Bộ phận Kho, Purchase Order (PO) từ Thu Mua, và Hợp đồng/Biên bản nghiệm thu.",
        "<b>Thực hiện đối chiếu 3 chiều (3-Way Match):</b> Kiểm soát khớp đúng tuyệt đối giữa PO – Phiếu Nhập Kho (GRN) – Hóa đơn tài chính.",
        "<b>Phân loại bản chất khoản mua:</b> Phân định chính xác giữa chi phí phát sinh trong kỳ, chi phí nguyên vật liệu/hàng hóa nhập kho, hay mua sắm tài sản/CCDC.",
        "<b>Thiết lập mã hạch toán & tài sản:</b> Chọn mã tài khoản chi phí hoặc tạo mã tài sản và gán mã phân bổ thời gian (ngắn hạn PRS vs dài hạn PRL).",
        "<b>Khởi tạo đề nghị thanh toán:</b> Lập Giấy Đề Nghị Thanh Toán (ĐNTT) theo lịch T2–T4 trong Payment Journals và bàn giao hồ sơ sang bộ phận thanh toán."
    ]
    for r in linh_roles:
        story.append(Paragraph(f"• {r}", style_bullet))

    story.append(make_h2("1.2 Ma trận phối hợp với các bên liên quan"))
    stk_data = [
        [Paragraph("Đối tượng liên kết", style_th), Paragraph("Vai trò phối hợp trong quy trình của Chị Linh", style_th)],
        [Paragraph("<b>Bộ phận Thu Mua</b>", style_td_bold), Paragraph("Cung cấp đơn đặt hàng PO đã duyệt; hỗ trợ làm rõ sai lệch giá/số lượng với NCC", style_td)],
        [Paragraph("<b>Bộ phận Kho</b>", style_td_bold), Paragraph("Cung cấp Phiếu Nhập Kho (GRN x2 bản) có đầy đủ chữ ký xác nhận số lượng thực nhập", style_td)],
        [Paragraph("<b>Phòng ban yêu cầu</b>", style_td_bold), Paragraph("Cung cấp Hợp đồng kinh tế, Biên bản nghiệm thu dịch vụ và hồ sơ giải trình chi phí", style_td)],
        [Paragraph("<b>Nhà Cung Cấp (Vendor)</b>", style_td_bold), Paragraph("Cung cấp Hóa đơn GTGT hợp pháp, bảng kê chi tiết và thông tin định danh/tài khoản NH", style_td)],
        [Paragraph("<b>Kế toán Thanh toán (A Hiếu)</b>", style_td_bold), Paragraph("Tiếp nhận Giấy ĐNTT và hồ sơ căn cứ chi tiền do Chị Linh bàn giao để lập Phiếu chi & Lệnh NH", style_td)],
        [Paragraph("<b>Kiểm soát viên (Nguyên / Xuân)</b>", style_td_bold), Paragraph("Rà soát tính hợp pháp, hợp lệ và đúng quy chế trước khi trình duyệt chi", style_td)],
        [Paragraph("<b>Cấp phê duyệt (Anh Nghĩa)</b>", style_td_bold), Paragraph("Phê duyệt đơn đặt hàng PO và phê duyệt tờ trình thanh toán", style_td)],
    ]
    t_stk = Table(stk_data, colWidths=[150, 373.27])
    t_stk.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), NAVY_BLUE),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, BG_LIGHT]),
        ('TOPPADDING', (0,0), (-1,-1), 3.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3.5),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_stk)

    # --- 2. QUY TRÌNH KIỂM TRA ĐỐI CHIẾU 3-WAY MATCH ---
    story.append(make_h1("2. QUY TRÌNH KIỂM TRA & ĐỐI CHIẾU CHỨNG TỪ (3-WAY MATCH)"))
    story.append(Paragraph("Chị Linh thực hiện kiểm soát chốt chặn qua nguyên tắc 3 chiều: <b>Purchase Order (PO) — Goods Receipt Note (GRN) — VAT Invoice</b>.", style_body))

    chk_headers = [Paragraph("STT", style_th), Paragraph("Nội dung kiểm tra", style_th), Paragraph("Phương pháp kiểm tra cụ thể", style_th), Paragraph("Điều kiện đạt / Đầu ra chuẩn", style_th)]
    chk_data = [
        chk_headers,
        [Paragraph("1", style_td_center), Paragraph("Nhà cung cấp (Vendor)", style_td_bold), Paragraph("Đối chiếu tên công ty, địa chỉ, MST trên HĐ với PO và hợp đồng", style_td), Paragraph("Thông tin pháp nhân NCC đồng nhất hoàn toàn", style_td)],
        [Paragraph("2", style_td_center), Paragraph("Mã Vendor trên ERP", style_td_bold), Paragraph("Kiểm tra Vendor tồn tại hay áp dụng mã chung vãng lai", style_td), Paragraph("Chọn đúng mã Vendor theo phân quyền quản lý", style_td)],
        [Paragraph("3", style_td_center), Paragraph("Số đơn hàng (PO No.)", style_td_bold), Paragraph("Đối chiếu số PO trên hồ sơ với PO điện tử đã duyệt trên NAV", style_td), Paragraph("Số PO hợp lệ và ở trạng thái Approved", style_td)],
        [Paragraph("4", style_td_center), Paragraph("Đơn giá (Unit Price)", style_td_bold), Paragraph("So sánh đơn giá từng mã hàng trên hóa đơn với PO", style_td), Paragraph("Đơn giá khớp 100% (chênh lệch phải có duyệt)", style_td)],
        [Paragraph("5", style_td_center), Paragraph("Số lượng (Quantity)", style_td_bold), Paragraph("Đối chiếu số lượng xuất hóa đơn với Phiếu Nhập Kho thực tế", style_td), Paragraph("Số lượng HĐ ≤ Số lượng thực nhập; không vượt GRN", style_td)],
        [Paragraph("6", style_td_center), Paragraph("Giá trị & Tiền thuế", style_td_bold), Paragraph("Kiểm tra phép nhân (Số lượng x Đơn giá) và tổng tiền thuế GTGT", style_td), Paragraph("Khớp từng đồng, thuế suất đúng quy định", style_td)],
        [Paragraph("7", style_td_center), Paragraph("Phí nhập kho kèm theo", style_td_bold), Paragraph("Kiểm tra phí vận chuyển, bốc xếp, lưu kho phát sinh kèm lô hàng", style_td), Paragraph("Có hóa đơn phí hợp pháp và đối chiếu với PO mua", style_td)],
        [Paragraph("8", style_td_center), Paragraph("Phiếu Nhập Kho (GRN)", style_td_bold), Paragraph("Kiểm tra sự hiện diện của Phiếu Nhập Kho (2 bản) cho hàng hóa", style_td), Paragraph("<b>Bắt buộc có GRN</b> mới ghi sổ hóa đơn hàng hóa", style_td)],
        [Paragraph("9", style_td_center), Paragraph("Hợp đồng kinh tế", style_td_bold), Paragraph("Đối chiếu giá trị, tiến độ giao hàng và điều khoản thanh toán", style_td), Paragraph("Phù hợp với điều khoản trong hợp đồng đã ký", style_td)],
        [Paragraph("10", style_td_center), Paragraph("Thời hạn thực hiện", style_td_bold), Paragraph("Kiểm tra ngày hoàn thành giao dịch so với hạn mức cam kết", style_td), Paragraph("Đúng thời hạn cam kết hoặc có phụ lục gia hạn", style_td)],
        [Paragraph("11", style_td_center), Paragraph("Biên bản nghiệm thu", style_td_bold), Paragraph("Kiểm tra chữ ký xác nhận của hai bên đối với dịch vụ hoàn thành", style_td), Paragraph("Có biên bản nghiệm thu hợp lệ khi HĐ yêu cầu", style_td)],
        [Paragraph("12", style_td_center), Paragraph("Bản chất khoản mua", style_td_bold), Paragraph("Đánh giá khoản mua là Chi phí trong kỳ, Hàng tồn kho hay Tài sản", style_td), Paragraph("Xác định phân loại chính xác trước khi mở PI", style_td)],
        [Paragraph("13", style_td_center), Paragraph("Tài khoản / Mã tài sản", style_td_bold), Paragraph("Xác định tài khoản chi phí hoặc tạo mã tài sản kèm phân bổ", style_td), Paragraph("Mã TK hợp lệ hoặc mã tài sản khởi tạo chuẩn", style_td)],
    ]
    t_chk = Table(chk_data, colWidths=[22, 110, 195, 196.27])
    t_chk.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), NAVY_BLUE),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, BG_LIGHT]),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_chk)

    # --- 3. NGHIỆP VỤ NHẬP PI VÀ PHÂN LOẠI CHI PHÍ / TÀI SẢN ---
    story.append(make_h1("3. NHẬP PURCHASE INVOICE & PHÂN LOẠI CHI PHÍ / TÀI SẢN TRÊN NAV"))
    story.append(make_h2("3.1 Phân loại 4 nhóm khoản mua hàng hóa & dịch vụ"))
    
    group_data = [
        [Paragraph("Nhóm khoản mua", style_th), Paragraph("Ví dụ thực tế tại Dan On Foods", style_th), Paragraph("Cách thức xử lý trên NAV ERP", style_th), Paragraph("Bộ chứng từ căn cứ", style_th)],
        [Paragraph("<b>Chi phí dịch vụ</b>", style_td_bold), Paragraph("Cước vận chuyển, thuê ngoài, kiểm định chất lượng, dịch vụ IT", style_td), Paragraph("Ghi nhận chi phí phát sinh trong kỳ; xem xét mã tài khoản phù hợp (như TK 642 cho chi phí quản lý)", style_td), Paragraph("Hóa đơn GTGT, PO dịch vụ, Hợp đồng & Nghiệm thu", style_td)],
        [Paragraph("<b>Nguyên vật liệu / hàng hóa</b>", style_td_bold), Paragraph("Hạt điều thô, hạnh nhân, bao bì đóng gói Dan-D Pak", style_td), Paragraph("Hạch toán vào tài khoản hàng tồn kho (TK 152, 156); liên kết trực tiếp với dòng nhập kho", style_td), Paragraph("PO mua hàng, Hóa đơn GTGT, Phiếu Nhập Kho (GRN x2)", style_td)],
        [Paragraph("<b>Mua sắm tài sản / CCDC</b>", style_td_bold), Paragraph("Máy móc chế biến, băng chuyền đóng gói, máy vi tính", style_td), Paragraph("<b>Bắt buộc tạo mã tài sản (Fixed Asset / CCDC)</b> trên hệ thống; thiết lập kế hoạch phân bổ", style_td), Paragraph("Hóa đơn, PO, Biên bản bàn giao TS, Hồ sơ kỹ thuật", style_td)],
        [Paragraph("<b>Phí nhập kho & phụ phí</b>", style_td_bold), Paragraph("Chi phí bốc dỡ cảng, phí hải quan, phí cẩu hàng", style_td), Paragraph("Ghi nhận bổ sung vào giá trị lô hàng nhập hoặc chi phí phát sinh tùy tính chất", style_td), Paragraph("PO phí, Hóa đơn phí, Chứng từ giao nhận liên quan", style_td)],
    ]
    t_group = Table(group_data, colWidths=[100, 110, 160, 153.27])
    t_group.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), NAVY_BLUE),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, BG_LIGHT]),
        ('TOPPADDING', (0,0), (-1,-1), 3.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3.5),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_group)
    story.append(make_callout("<b>Lưu ý nghiệp vụ tài khoản:</b> Mã tài khoản 642 nêu trong ghi chú dành cho chi phí quản lý phát sinh trong kỳ. Tuyệt đối không tự động gán mã 642 cho mọi dịch vụ hay nguyên vật liệu mà phải tuân thủ chuẩn danh mục tài khoản NAV. [CONFIRMED]"))

    story.append(make_h2("3.2 Quy tắc tạo mã tài sản & thời gian phân bổ (PRS vs PRL)"))
    asset_rules = [
        [Paragraph("Thời gian phân bổ", style_th), Paragraph("Mã quy ước nghiệp vụ", style_th), Paragraph("Hành động xử lý bắt buộc của Chị Linh", style_th)],
        [Paragraph("<b>Dưới 1 năm (&lt; 1 năm)</b>", style_td_bold), Paragraph("<b>PRS</b>", style_td_center), Paragraph("Tạo mã tài sản ngắn hạn / CCDC; thiết lập phân bổ đều trong năm tài chính", style_td)],
        [Paragraph("<b>Trên 1 năm (&gt; 1 năm)</b>", style_td_bold), Paragraph("<b>PRL</b>", style_td_center), Paragraph("Tạo mã tài sản dài hạn / TSCĐ; thiết lập lịch trích khấu hao / phân bổ dài hạn trên ERP", style_td)],
    ]
    t_arule = Table(asset_rules, colWidths=[140, 110, 273.27])
    t_arule.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), PRIMARY_RED),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, BG_LIGHT]),
        ('TOPPADDING', (0,0), (-1,-1), 3.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3.5),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_arule)
    story.append(make_callout("<b>CẦN XÁC NHẬN:</b> Cần đối chiếu với Kế toán trưởng để chuẩn hóa ý nghĩa chính thức của PRS và PRL trên cấu hình NAV (mã nhóm tài sản, mã loại phân bổ hay quy ước định danh), tiêu chí ngưỡng giá trị tài sản, và cách xử lý trường hợp đúng tròn 1 năm. [CẦN XÁC NHẬN]"))

    story.append(make_h2("3.3 Quản lý Vendor không thường xuyên & Mã dùng chung"))
    story.append(make_callout("<b>Nguyên tắc kiểm soát Vendor chung:</b> Việc sử dụng mã Vendor dùng chung (Generic Vendor Code) tuyệt đối không được làm mất dấu vết pháp lý của từng NCC thực tế. Chị Linh bắt buộc thu thập và lưu trữ đầy đủ MST, tên công ty và số tài khoản ngân hàng thực tế của NCC trên tờ trình ĐNTT. [CONFIRMED]"))

    story.append(make_h2("3.4 Ma trận quyết định xử lý Purchase Invoice (Decision Matrix)"))
    dec_headers = [Paragraph("Câu hỏi kiểm tra nghiệp vụ", style_th), Paragraph("Nếu ĐÚNG (Có)", style_th), Paragraph("Nếu SAI (Không)", style_th)]
    dec_data = [
        dec_headers,
        [Paragraph("Khoản mua là hàng hóa/sản phẩm nhập kho?", style_td_bold), Paragraph("Bắt buộc kiểm tra Phiếu Nhập Kho (GRN); Số lượng HĐ ≤ GRN thực", style_td), Paragraph("Tiếp tục phân loại dịch vụ hoặc tài sản", style_td)],
        [Paragraph("Giao dịch mua sắm có đơn đặt hàng PO?", style_td_bold), Paragraph("Đối chiếu 3 bên: số PO, đơn giá và số lượng khớp 100%", style_td), Paragraph("Làm rõ căn cứ mua hàng & quy trình ngoại lệ", style_td)],
        [Paragraph("Giao dịch có hợp đồng kinh tế đi kèm?", style_td_bold), Paragraph("Kiểm tra điều khoản, mốc thời gian, tỷ lệ thanh toán và nghiệm thu", style_td), Paragraph("Kiểm tra theo hóa đơn và đề nghị mua hàng", style_td)],
        [Paragraph("Hợp đồng có điều khoản yêu cầu nghiệm thu?", style_td_bold), Paragraph("Bắt buộc có Biên bản nghiệm thu có ký duyệt hai bên", style_td), Paragraph("Không tự ý đòi hỏi biên bản nếu không có căn cứ", style_td)],
        [Paragraph("Khoản mua được xác định là tài sản/CCDC?", style_td_bold), Paragraph("Tạo mã tài sản trên NAV; gán mã phân bổ (<1 năm: PRS, >1 năm: PRL)", style_td), Paragraph("Xác định tài khoản chi phí hoặc kho hàng hóa", style_td)],
        [Paragraph("Nhà cung cấp không thường xuyên (vãng lai)?", style_td_bold), Paragraph("Kiểm tra điều kiện dùng mã chung; lưu đầy đủ MST & STK gốc", style_td), Paragraph("Sử dụng mã Vendor định danh chuẩn trên ERP", style_td)],
    ]
    t_dec = Table(dec_data, colWidths=[180, 170, 173.27])
    t_dec.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), NAVY_BLUE),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, BG_LIGHT]),
        ('TOPPADDING', (0,0), (-1,-1), 3.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3.5),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_dec)

    # --- 4. LẬP GIẤY ĐNTT VÀ BÀN GIAO THANH TOÁN ---
    story.append(make_h1("4. LẬP GIẤY ĐỀ NGHỊ THANH TOÁN (ĐNTT) & BÀN GIAO THANH TOÁN"))
    story.append(make_h2("4.1 Phân biệt rõ ràng giữa Giấy ĐNTT và Phiếu Chi [CONFIRMED]"))
    vdiff = [
        [Paragraph("Đặc điểm so sánh", style_th), Paragraph("Giấy Đề Nghị Thanh Toán (ĐNTT)", style_th), Paragraph("Phiếu Chi (Payment Voucher)", style_th)],
        [Paragraph("<b>Người lập</b>", style_td_bold), Paragraph("<b>Chị Linh (Kế toán Công nợ)</b>", style_td), Paragraph("<b>A Hiếu (Kế toán Thanh toán)</b>", style_td)],
        [Paragraph("<b>Thời điểm phát sinh</b>", style_td_bold), Paragraph("Sau khi nhập và kiểm tra hoàn tất bộ PI", style_td), Paragraph("Sau khi Giấy ĐNTT được kiểm tra và duyệt chi", style_td)],
        [Paragraph("<b>Bản chất nghiệp vụ</b>", style_td_bold), Paragraph("Đề xuất xin duyệt chi tiền cho công nợ đến hạn", style_td), Paragraph("Chứng từ kế toán thực tế xuất quỹ tiền mặt/ngân hàng", style_td)],
        [Paragraph("<b>Nơi lưu trữ gốc</b>", style_td_bold), Paragraph("Lưu tại <b>Hồ sơ công nợ Chị Linh</b>", style_td), Paragraph("Lưu tại <b>Hồ sơ Phiếu chi của A Hiếu</b>", style_td)],
    ]
    t_vdiff = Table(vdiff, colWidths=[120, 200, 203.27])
    t_vdiff.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), PRIMARY_RED),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, BG_LIGHT]),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_vdiff)

    story.append(make_h2("4.2 Quy tắc ghép chứng từ trong Payment Journals [CONFIRMED]"))
    story.append(Paragraph("Trong phân hệ thanh toán NAV, Chị Linh thực hiện ghép: <b>Payment Request (Giấy ĐNTT) &lt;—&gt; Purchase Invoice (PI)</b>.", style_body))
    story.append(make_callout("<b>Quy tắc kiểm soát nghiêm ngặt 1:1:</b> Mỗi một Hóa đơn/chứng từ chi (HCV) <b>chỉ được phép ghép với duy nhất 1 Vendor</b>. Tuyệt đối không cho phép 1 HCV đi với 2 Vendor khác nhau trên hệ thống ERP. [CONFIRMED]"))

    story.append(make_h2("4.3 Lịch chuyển đề nghị thanh toán (Chu kỳ T2–T4) & Bàn giao"))
    sched_info = [
        ("1. Lọc công nợ theo chu kỳ", "Lọc công nợ 2 đợt trong tháng: từ đầu tháng đến ngày TT, và từ sau ngày TT đến cuối tháng"),
        ("2. Lập Giấy ĐNTT trên NAV", "Khởi tạo đề nghị thanh toán trong phân hệ Payment Journals theo lịch Thứ 2 – Thứ 4 hàng tuần"),
        ("3. Tập hợp hồ sơ chứng từ liên quan", "Kẹp toàn bộ chứng từ (PRS, PO, GRN x2, HĐGTGT x2, ĐNTT, Hợp đồng, Biên bản nghiệm thu)"),
        ("4. Bàn giao sang kiểm soát & phê duyệt", "Chuyển giao Chị Nguyên/Xuân kiểm tra và trình Anh Nghĩa ký duyệt chi"),
        ("5. Chuyển giao sang A Hiếu", "Bàn giao hồ sơ căn cứ chi tiền cho Kế toán Thanh toán (A Hiếu) lập Phiếu Chi & Lệnh ngân hàng")
    ]
    story.append(create_flowchart_vertical(sched_info))

    # --- 5. MA TRẬN RACI VÀ KIỂM SOÁT RỦI RO ---
    story.append(make_h1("5. MA TRẬN TRÁCH NHIỆM (RACI) & KIỂM SOÁT RỦI RO CỦA PI"))
    story.append(Paragraph("<b>Chú thích RACI:</b> <font color='#C62828'><b>R</b></font> = Thực hiện chính; "
                           "<font color='#EF6C00'><b>A</b></font> = Phê duyệt / Chịu trách nhiệm cuối; "
                           "<font color='#0277BD'><b>C</b></font> = Tham vấn / Cung cấp thông tin; "
                           "<font color='#616161'><b>I</b></font> = Nhận thông tin", style_body))

    def r_badge(txt):
        color_map = {
            'R': (RACI_R_BG, RACI_R_FG),
            'A': (RACI_A_BG, RACI_A_FG),
            'R / A': (RACI_R_BG, RACI_R_FG),
            'C': (RACI_C_BG, RACI_C_FG),
            'I': (RACI_I_BG, RACI_I_FG),
            '—': (colors.white, TEXT_MUTED)
        }
        bg, fg = color_map.get(txt, (colors.white, TEXT_DARK))
        return Paragraph(f"<font color='{fg.hexval()}'><b>{txt}</b></font>", style_td_center)

    raci_headers = [Paragraph("Nghiệp vụ công nợ", style_th), Paragraph("Phòng Ban", style_th), Paragraph("Thu Mua", style_th), Paragraph("Bộ Phận Kho", style_th), Paragraph("Chị Linh (AP)", style_th), Paragraph("Nguyên/Xuân", style_th), Paragraph("Anh Nghĩa", style_th), Paragraph("A Hiếu (TT)", style_th)]
    raci_data = [
        raci_headers,
        [Paragraph("Khởi tạo nhu cầu mua (PRS)", style_td), r_badge("R"), r_badge("—"), r_badge("—"), r_badge("—"), r_badge("—"), r_badge("A"), r_badge("—")],
        [Paragraph("Tạo đơn đặt hàng (PO)", style_td), r_badge("—"), r_badge("R"), r_badge("—"), r_badge("—"), r_badge("—"), r_badge("A"), r_badge("—")],
        [Paragraph("Nhận hàng & Lập GRN (x2)", style_td), r_badge("—"), r_badge("—"), r_badge("R"), r_badge("I"), r_badge("—"), r_badge("—"), r_badge("—")],
        [Paragraph("Nhận HĐ & Tập hợp hồ sơ", style_td), r_badge("—"), r_badge("—"), r_badge("—"), r_badge("R / A"), r_badge("—"), r_badge("—"), r_badge("—")],
        [Paragraph("Đối chiếu 3-Way Match", style_td), r_badge("—"), r_badge("C"), r_badge("C"), r_badge("R"), r_badge("C"), r_badge("—"), r_badge("—")],
        [Paragraph("Phân loại TS (PRS/PRL) / Chi phí", style_td), r_badge("—"), r_badge("—"), r_badge("—"), r_badge("R"), r_badge("—"), r_badge("A"), r_badge("—")],
        [Paragraph("Ghi sổ PI trên hệ thống NAV", style_td), r_badge("—"), r_badge("—"), r_badge("—"), r_badge("R / A"), r_badge("—"), r_badge("—"), r_badge("I")],
        [Paragraph("Lập Giấy ĐNTT trong Journal", style_td), r_badge("—"), r_badge("—"), r_badge("—"), r_badge("R"), r_badge("I"), r_badge("—"), r_badge("—")],
        [Paragraph("Kiểm tra chứng từ trước chi", style_td), r_badge("—"), r_badge("—"), r_badge("—"), r_badge("I"), r_badge("R / A"), r_badge("—"), r_badge("I")],
        [Paragraph("Phê duyệt đề nghị thanh toán", style_td), r_badge("—"), r_badge("—"), r_badge("—"), r_badge("—"), r_badge("—"), r_badge("R / A"), r_badge("—")],
        [Paragraph("Bàn giao hồ sơ chi tiền", style_td), r_badge("—"), r_badge("—"), r_badge("—"), r_badge("R"), r_badge("—"), r_badge("—"), r_badge("R (Nhận)")],
    ]
    t_raci = Table(raci_data, colWidths=[120, 52, 50, 60, 65, 62, 54, 60.27])
    t_raci.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), NAVY_BLUE),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, BG_LIGHT]),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('LEFTPADDING', (0,0), (-1,-1), 3),
        ('RIGHTPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t_raci)

    story.append(make_h2("5.1 Bảng điểm kiểm soát chốt chặn của Chị Linh"))
    ctrl_data = [
        [Paragraph("#", style_th), Paragraph("Điểm kiểm soát chốt chặn", style_th), Paragraph("Rủi ro nếu bỏ qua", style_th), Paragraph("Biện pháp kiểm soát bắt buộc", style_th), Paragraph("Mức độ", style_th)],
        [Paragraph("1", style_td_center), Paragraph("3-Way Match: PO – GRN – HĐ", style_td_bold), Paragraph("Thanh toán khi chưa nhập hàng, sai số lượng", style_td), Paragraph("Đối chiếu khớp từng dòng trước khi ghi sổ PI", style_td), Paragraph("<font color='#C62828'><b>🔴 Cao</b></font>", style_td_center)],
        [Paragraph("2", style_td_center), Paragraph("1 HCV chỉ đi với 1 Vendor duy nhất", style_td_bold), Paragraph("Ghi nhận nhầm công nợ, sai lệch sổ AP", style_td), Paragraph("Chặn trên ERP; kiểm soát khi ghép Payment Journal", style_td), Paragraph("<font color='#C62828'><b>🔴 Cao</b></font>", style_td_center)],
        [Paragraph("3", style_td_center), Paragraph("Phiếu Nhập Kho (GRN x2) với hàng hóa", style_td_bold), Paragraph("Ghi nhận hóa đơn khống khi hàng chưa về kho", style_td), Paragraph("Bắt buộc đính kèm đủ 2 bản GRN có chữ ký thủ kho", style_td), Paragraph("<font color='#C62828'><b>🔴 Cao</b></font>", style_td_center)],
        [Paragraph("4", style_td_center), Paragraph("Nghiệm thu với dịch vụ có hợp đồng", style_td_bold), Paragraph("Thanh toán dịch vụ chưa hoàn thành đạt chuẩn", style_td), Paragraph("Rà soát điều khoản HĐ, bắt buộc có biên bản ký nhận", style_td), Paragraph("<font color='#EF6C00'><b>🟡 Trung bình</b></font>", style_td_center)],
        [Paragraph("5", style_td_center), Paragraph("Phân loại Tài sản vs Chi phí (PRS/PRL)", style_td_bold), Paragraph("Sai bản chất BCTC, sai trích khấu hao", style_td), Paragraph("Kiểm tra thời gian phân bổ, tạo đúng mã tài sản", style_td), Paragraph("<font color='#EF6C00'><b>🟡 Trung bình</b></font>", style_td_center)],
        [Paragraph("6", style_td_center), Paragraph("Quản lý danh tính Vendor dùng chung", style_td_bold), Paragraph("Mất dấu vết NCC gốc, rủi ro sai tài khoản", style_td), Paragraph("Lưu trữ MST, tên và STK thực tế trên ĐNTT", style_td), Paragraph("<font color='#EF6C00'><b>🟡 Trung bình</b></font>", style_td_center)],
    ]
    t_ctrl = Table(ctrl_data, colWidths=[20, 140, 130, 160, 73.27])
    t_ctrl.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), PRIMARY_RED),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, BG_LIGHT]),
        ('TOPPADDING', (0,0), (-1,-1), 3.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3.5),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_ctrl)

    story.append(make_h2("5.2 Danh mục nội dung cần làm rõ với Kế toán trưởng về cấu hình ERP"))
    conf_data = [
        [Paragraph("STT", style_th), Paragraph("Nội dung cần xác nhận với Kế toán trưởng", style_th), Paragraph("Tác động nghiệp vụ trên hệ thống NAV", style_th)],
        [Paragraph("1", style_td_center), Paragraph("Phạm vi áp dụng tài khoản chi phí 642", style_td_bold), Paragraph("Chuẩn hóa danh mục tài khoản chi phí theo từng loại dịch vụ, tránh áp dụng một mã chung", style_td)],
        [Paragraph("2", style_td_center), Paragraph("Tài khoản ghi nhận NVL & hàng tồn kho", style_td_bold), Paragraph("Xác định tài khoản chi tiết (152, 156) và thiết lập định tuyến kho tự động trên NAV", style_td)],
        [Paragraph("3", style_td_center), Paragraph("Cách hạch toán phí nhập kho", style_td_bold), Paragraph("Xác nhận phí nhập kho được nhập gộp trên cùng PI hay tách PI riêng để phân bổ vào giá vốn", style_td)],
        [Paragraph("4", style_td_center), Paragraph("Bản chất hệ thống của mã PRS và PRL", style_td_bold), Paragraph("Xác nhận PRS và PRL là mã loại tài sản, mã nhóm phân bổ hay quy ước mã hóa quy trình trên NAV", style_td)],
        [Paragraph("5", style_td_center), Paragraph("Trường hợp tài sản phân bổ đúng tròn 1 năm", style_td_bold), Paragraph("Quy định rõ trường hợp đúng 12 tháng áp dụng mã PRS hay PRL", style_td)],
        [Paragraph("6", style_td_center), Paragraph("Ngưỡng giá trị bắt buộc tạo mã tài sản", style_td_bold), Paragraph("Quy định mức giá trị tối thiểu (ví dụ: trên 30 triệu là TSCĐ, dưới 30 triệu là CCDC phân bổ)", style_td)],
        [Paragraph("7", style_td_center), Paragraph("Quy định mã Vendor dùng chung", style_td_bold), Paragraph("Ban hành danh mục trường hợp được dùng mã chung và quy trình kiểm soát tài khoản thụ hưởng", style_td)],
        [Paragraph("8", style_td_center), Paragraph("Quy trình ngoại lệ khi mua hàng không có PO", style_td_bold), Paragraph("Quy định rõ thẩm quyền duyệt đặc biệt và hồ sơ thay thế đối với các khoản chi khẩn cấp", style_td)],
    ]
    t_conf = Table(conf_data, colWidths=[25, 210, 288.27])
    t_conf.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), NAVY_BLUE),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, BG_LIGHT]),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_conf)

    # --- 6. PHỤ LỤC THUẬT NGỮ NAV ERP ---
    story.append(make_h1("6. PHỤ LỤC THUẬT NGỮ NGHIỆP VỤ NAV ERP"))
    glossary_raw = [
        ("P2P", "Procure-to-Pay", "Chu trình mua hàng từ khi đề xuất đến khi hoàn tất thanh toán"),
        ("PRS", "Purchase Request", "Giấy đề nghị mua hàng do các phòng ban nội bộ khởi tạo"),
        ("PO", "Purchase Order", "Đơn đặt hàng chính thức gửi cho Nhà cung cấp có duyệt"),
        ("GRN", "Goods Receipt Note", "Phiếu Nhập Kho xác nhận hàng hóa đã về kho thực tế (x2 bản)"),
        ("PI", "Purchase Invoice / Package Invoice", "Hóa đơn mua hàng / Bộ chứng từ công nợ tổng hợp"),
        ("ĐNTT", "Payment Request", "Giấy Đề Nghị Thanh Toán do Chị Linh lập đề xuất chi tiền"),
        ("HCV", "Voucher / Invoice Receipt", "Hóa đơn / Chứng từ chi được quản lý trong hệ thống ERP"),
        ("HĐGTGT", "Value Added Tax (VAT) Invoice", "Hóa đơn Giá Trị Gia Tăng hợp pháp từ Nhà cung cấp"),
        ("AP", "Accounts Payable", "Phân hệ Kế toán Công nợ phải trả Nhà cung cấp"),
        ("GL", "General Ledger", "Sổ Cái Kế Toán tổng hợp"),
        ("NCC / Vendor", "Supplier / Vendor", "Nhà Cung Cấp hàng hóa, dịch vụ cho doanh nghiệp"),
        ("3-Way Match", "Three-Way Matching", "Nguyên tắc đối chiếu khớp đúng 3 chiều: PO – GRN – Invoice"),
        ("PRS (Asset)", "Short-term Allocation Code", "Mã phân bổ tài sản ngắn hạn dưới 1 năm trên hệ thống NAV"),
        ("PRL (Asset)", "Long-term Allocation Code", "Mã phân bổ tài sản dài hạn trên 1 năm trên hệ thống NAV"),
        ("NAV", "Microsoft Dynamics NAV", "Hệ thống phần mềm ERP đang vận hành tại Dan On Foods"),
    ]
    glossary_headers = [Paragraph("Thuật ngữ", style_th), Paragraph("Tên tiếng Anh đầy đủ", style_th), Paragraph("Ý nghĩa nghiệp vụ trong chu trình Công nợ", style_th)]
    glossary_table_data = [glossary_headers]
    for code, eng, desc in glossary_raw:
        glossary_table_data.append([Paragraph(f"<b>{code}</b>", style_td_center), Paragraph(eng, style_td), Paragraph(desc, style_td)])

    t_gloss = Table(glossary_table_data, colWidths=[70, 160, 293.27])
    t_gloss.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), NAVY_BLUE),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, BG_LIGHT]),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
    ]))
    story.append(t_gloss)

    # --- TIẾN HÀNH XUẤT FILE PDF ---
    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"Báo cáo PDF đã được tạo thành công tại: {pdf_filename}")

if __name__ == '__main__':
    build_pdf()
