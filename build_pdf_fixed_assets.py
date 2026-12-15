from pathlib import Path
from report_template import build_pdf_from_markdown

BASE_DIR = Path(__file__).resolve().parent
SOURCE_PATH = BASE_DIR / "Chị trân" / "QUY_TRINH_TSCD_TRAN_MP3.md"
OUTPUT_PATH = SOURCE_PATH.with_name("BAO_CAO_QUY_TRINH_KE_TOAN_TSCD_TRAN_MP3.pdf")

if __name__ == "__main__":
    build_pdf_from_markdown(
        source_path=SOURCE_PATH,
        output_path=OUTPUT_PATH,
        doc_title="Báo cáo quy trình kế toán TSCĐ – MP3",
        department_label="BỘ PHẬN KẾ TOÁN TSCĐ – CHỊ TRÂN (MP3)",
        header_title="DAN-D PAK  |  QUY TRÌNH KẾ TOÁN TSCĐ (NAV)",
        footer_title="Báo cáo Quy trình Kế toán TSCĐ – Dan On Foods / Dan-D Pak",
        year_label="2025",
    )
