from pathlib import Path
from report_template import build_pdf_from_markdown

BASE_DIR = Path(__file__).resolve().parent
SOURCE_PATH = BASE_DIR / "Chị lượng" / "QUY_TRINH_AR_DAN_ON.md"
OUTPUT_PATH = SOURCE_PATH.with_name("BAO_CAO_QUY_TRINH_AR_DAN_ON.pdf")

if __name__ == "__main__":
    build_pdf_from_markdown(
        source_path=SOURCE_PATH,
        output_path=OUTPUT_PATH,
        doc_title="Quy trình Kế toán Công nợ Phải thu (AR) – Dan On",
        department_label="BỘ PHẬN KẾ TOÁN CÔNG NỢ PHẢI THU (AR) – DAN ON",
        header_title="DAN-D PAK  |  QUY TRÌNH KẾ TOÁN CÔNG NỢ PHẢI THU (AR)",
        footer_title="Báo cáo Quy trình Kế toán AR – Dan On Foods / Dan-D Pak",
        year_label="2026",
    )
