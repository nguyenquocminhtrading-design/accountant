# Quy chuẩn Báo cáo Quy trình Dan On Foods / Dan-D Pak

Khi nhận bất kỳ yêu cầu tạo, chỉnh sửa hoặc xuất PDF từ file Markdown (`.md`) trong workspace này, bắt buộc tuân thủ quy trình sau:

1. **Làm rõ & Lập kế hoạch trước khi thực thi**:
   - Nếu nội dung `.md` đầu vào thiếu metadata (`Bộ phận`, `Phạm vi`, `Mục tiêu`, `Nguồn dữ liệu`) hoặc có điểm chưa rõ, dùng `/grill-me` (hỏi từng câu một) và `/plan` để thống nhất trước khi sinh file.
2. **Định dạng & Template chuẩn Dan-D Pak**:
   - Tuyệt đối không tự ý đổi sang bảng màu khác. Mọi báo cáo phải dùng `report_template.py` / `build_report.py` với bảng màu chuẩn:
     - Primary Red: `#D32F2F` | Navy Blue: `#1A237E` | Teal Dark: `#00695C`
     - Logo: `dandpak_logo.png` | Font: `Segoe UI`
3. **Kiểm định bắt buộc bằng Playwright**:
   - Sau khi xuất PDF, luôn chạy `audit_pdf_playwright.py` và chỉ bàn giao khi `Overall: PASS` (không tràn lề, không trang trắng, đủ footer `Trang X / Y`, đủ màu thương hiệu).
