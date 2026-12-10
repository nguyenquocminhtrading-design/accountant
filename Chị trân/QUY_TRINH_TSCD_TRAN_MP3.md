# BÁO CÁO QUY TRÌNH KẾ TOÁN TÀI SẢN CỐ ĐỊNH – CHỊ TRÂN (NAV ERP)

> **Phiên bản:** 1.0
> **Nguồn dữ liệu:** Biên bản bàn giao công việc Kế toán TSCĐ – MP3 + Ghi chú nghiệp vụ trực tiếp
> **Ngày lập:** 2025
> **Mục tiêu:** Tái dựng toàn bộ luồng dữ liệu tài sản cố định từ sự kiện nhập khẩu → ghi nhận ERP → khấu hao → đối chiếu sổ sách → báo cáo tài chính

---

## MỤC LỤC

1. [Tổng quan chức năng Kế toán TSCĐ](#1-tổng-quan)
2. [Kiến trúc quy trình End-to-End](#2-kiến-trúc-quy-trình-end-to-end)
3. [Danh mục mã TSCĐ và phân loại tài sản](#3-danh-mục-mã-tscđ-và-phân-loại-tài-sản)
4. [Quy trình tạo mã tài sản trên ERP](#4-quy-trình-tạo-mã-tài-sản-trên-erp)
5. [Nhập hóa đơn TSCĐ – PI và PIM](#5-nhập-hóa-đơn-tscđ--pi-và-pim)
6. [Kết chuyển tài khoản 241/242 sang mã TSCĐ](#6-kết-chuyển-tài-khoản-241242-sang-mã-tscđ)
7. [Quy trình chạy khấu hao cuối tháng](#7-quy-trình-chạy-khấu-hao-cuối-tháng)
8. [Đối chiếu và xuất sổ TSCĐ](#8-đối-chiếu-và-xuất-sổ-tscđ)
9. [Ma trận trách nhiệm (RACI)](#9-ma-trận-trách-nhiệm-raci)
10. [Kiểm soát nội bộ và điểm rủi ro](#10-kiểm-soát-nội-bộ-và-điểm-rủi-ro)
11. [Danh sách nội dung cần xác nhận](#11-danh-sách-nội-dung-cần-xác-nhận)

---

## 1. TỔNG QUAN

### 1.1 Phạm vi chức năng

Bộ phận Kế toán TSCĐ (Chị Trân – MP3) chịu trách nhiệm quản lý toàn bộ chu trình **Fixed Asset Lifecycle**, bao gồm:

- Tiếp nhận bộ chứng từ từ bộ phận **XNK** (Xuất Nhập Khẩu) về kho.
- Xác định **máy có được sử dụng trong kỳ hay không** để xác định mốc bắt đầu khấu hao.
- Tạo **mã tài sản** mới trên hệ thống ERP (Fix Assets).
- Nhập **PI (Purchase Invoice)** cho hóa đơn trong nước và **PIM (Purchase Invoice Import)** cho tờ khai hàng nhập khẩu.
- Thiết lập thông tin **Dimension**: Department, Expense, Workcenter.
- Thực hiện **kết chuyển 241/242** sang mã TSCĐ hoặc mã phân bổ CCDC.
- Chạy **khấu hao / phân bổ cuối tháng** và đối chiếu sổ sách.

### 1.2 Các bên liên quan chính

| Vai trò                     | Trách nhiệm chính                                                                |
| --------------------------- | -------------------------------------------------------------------------------- |
| **Chị Trân**                | Kế toán TSCĐ – tạo mã, nhập PI/PIM, chạy khấu hao, đối chiếu sổ               |
| **Chị Hạnh**                | Bên giao – người hướng dẫn ban đầu, tham chiếu khi có vướng mắc               |
| **Bộ phận XNK**             | Cung cấp bộ chứng từ nhập khẩu (tờ khai hải quan, hóa đơn nước ngoài)         |
| **Bộ phận Thu Mua**         | Xác nhận tình trạng lắp đặt, đưa vào sử dụng của máy móc (đang treo 241*)     |
| **Bộ phận Bảo Trì / Dự án** | Xác nhận máy móc / dự án đã được đưa vào sử dụng để kết chuyển 241*           |
| **Kế toán Thanh Toán**      | Cung cấp thông tin tỷ giá thanh toán thực tế để chị Trân nhập đúng vào PIM    |

---

## 2. KIẾN TRÚC QUY TRÌNH END-TO-END

```
SỰ KIỆN NGHIỆP VỤ (Nhập khẩu máy móc / Mua tài sản trong nước)
        ↓
BỘ CHỨNG TỪ TỪ XNK VỀ KHO
(Tờ khai hải quan, hóa đơn nước ngoài / hóa đơn GTGT trong nước)
        ↓
XÁC ĐỊNH MÁY CÓ ĐƯỢC SỬ DỤNG TRONG KỲ HAY KHÔNG
(Kiểm tra ngày bắt đầu sử dụng → xác định mốc khấu hao)
        ↓
TẠO MÃ TÀI SẢN / MÃ PHÂN BỔ CCDC TRÊN ERP
(Fix Assets → New → Nhập đầy đủ thông tin tài sản)
        ↓
NHẬP THÔNG TIN DIMENSION
(Department – Expense – Workcenter)
        ↓
NHẬP HÓA ĐƠN: PI (nội địa) hoặc PIM (nhập khẩu)
        ↓
IN VÀ POST PI / PIM
        ↓
CUỐI THÁNG: KẾT CHUYỂN 241* (nếu có) → CHẠY KHẤU HAO
        ↓
XUẤT SỔ – ĐỐI CHIẾU – LƯU FILE CHUNG
        ↓
```

> **Lưu ý quan trọng:** Trước khi chạy khấu hao, **bắt buộc** phải check lại với Thu Mua và hóa đơn điện tử để xem còn bộ tài sản / phân bổ nào đã có hóa đơn nhưng chưa nhập. Hạn chế tối đa tình trạng nhập sai ngày khấu hao. `[CONFIRMED]`

---

## 3. DANH MỤC MÃ TSCĐ VÀ PHÂN LOẠI TÀI SẢN

### 3.1 Bảng mã phân loại TSCĐ

| Mã FA Class | Phân loại               | Ví dụ tài sản                              | Posting Group gợi ý |
| ----------- | ----------------------- | ------------------------------------------- | ------------------- |
| **FAA**     | Tài sản vô hình / khác  | Phần mềm, bản quyền                        | *(cần xác nhận)*    |
| **FAO**     | Tài sản văn phòng       | Bàn ghế, thiết bị văn phòng                | *(cần xác nhận)*    |
| **FAK**     | Kho / Kết cấu hạ tầng  | Nhà kho, giá kệ lớn                        | *(cần xác nhận)*    |
| **FAL**     | Phương tiện vận chuyển  | Xe tải, xe nâng                             | *(cần xác nhận)*    |
| **FAM**     | Máy móc sản xuất        | Máy đóng gói, máy chiết rót, máy in nhãn   | **Machine1**        |
| **CCDC**    | Công cụ dụng cụ ngắn hạn | Dụng cụ sản xuất, thiết bị nhỏ            | **TOOL-PRO-S**      |

> **Lưu ý:** Với **FAM – máy móc phục vụ hoạt động sản xuất**, chọn Posting Group = **"Machine1"**. Với **công cụ dụng cụ ngắn hạn dùng cho sản xuất**, chọn **"TOOL-PRO-S"**. `[CONFIRMED]`

### 3.2 Các thông tin bắt buộc khi tạo mã TSCĐ (ví dụ FAM)

| Trường thông tin          | Nội dung cần nhập                                                   | Nguồn lấy dữ liệu                      |
| ------------------------- | -------------------------------------------------------------------- | --------------------------------------- |
| **Tên tài sản**           | Tên máy móc đầy đủ                                                  | Hóa đơn / tờ khai hải quan             |
| **Mã Serial**             | Số serial trên tờ khai hải quan                                     | Tờ khai hải quan                        |
| **Model sản phẩm**        | Model của máy móc                                                   | Hóa đơn nước ngoài / catalogue         |
| **Ngày bắt đầu khấu hao** | Ngày máy được đưa vào sử dụng (xem hóa đơn hoặc biên bản nghiệm thu) | Hóa đơn / biên bản nghiệm thu         |
| **Số năm khấu hao**       | Theo bảng khấu hao TSCĐ quy định hoặc tham khảo mã cũ              | Bảng khấu hao nội bộ                   |
| **Nhà cung cấp (NCC)**    | Mua từ NCC nào – để dễ theo dõi                                    | Hóa đơn / tờ khai                      |
| **FA Class code**         | FAM (máy móc), FAL (vận chuyển), v.v.                              | Danh mục mã FA                          |
| **FA Subclass code**      | Nhập tương ứng theo từng trường hợp                                 | Danh mục phân loại nội bộ              |
| **FA Location code**      | Nhà máy / khu vực đặt tài sản                                       | Thực tế lắp đặt                        |
| **Posting Group**         | Machine1 / TOOL-PRO-S / v.v.                                        | Bảng quy định posting group            |
| **Branch**                | MP3 (đối với TSCĐ) / CCDC (đối với mã phân bổ CCDC)              | Cơ cấu tổ chức                         |

---

## 4. QUY TRÌNH TẠO MÃ TÀI SẢN TRÊN ERP

### 4.1 Sơ đồ quy trình chi tiết

```
Bước 1: Nhận bộ chứng từ từ XNK về kho
        ↓
Bước 2: Xác định máy có được sử dụng trong kỳ → xác định ngày bắt đầu KH
        ↓
Bước 3: Trên thanh tìm kiếm → nhập "Fix Assets"
        ↓
Bước 4: Nhập mã code TSCĐ hoặc CCDC ở ô No. → tìm list tương ứng
        ↓
Bước 5: Chọn "New" để tạo mã mới
        ↓
Bước 6: Nhập toàn bộ thông tin tài sản (xem bảng 3.2)
        ↓
        ⚠️ Lưu ý thứ tự nhập:
        - TSCĐ: nhập từ trên xuống dưới
        - Mã phân bổ CCDC: nhập Depreciation Book TRƯỚC khi nhập FA Class code
        ↓
Bước 7: Nhấp chọn "Dimension" → Điền Department / Expense / Workcenter
        ↓
Bước 8: Lưu mã tài sản → Tiến hành nhập PI hoặc PIM
```

### 4.2 Chi tiết thiết lập Dimension

| Dimension      | Nội dung cần điền                                                              | Lưu ý                                                      |
| -------------- | ------------------------------------------------------------------------------ | ---------------------------------------------------------- |
| **Department** | Bộ phận sử dụng tài sản                                                       | Bắt buộc                                                   |
| **Expense**    | Loại chi phí (B003 / B005 / B006 / ...) – áp dụng cho TSCĐ B007 hoặc phân bổ | Xác định đúng loại chi phí để hạch toán đúng              |
| **Workcenter** | Công đoạn sản xuất – bộ phận (khâu SX) đang sử dụng máy                     | Mã phân bổ CCDC có thể không có thông tin Workcenter `[INFERRED]` |

---

## 5. NHẬP HÓA ĐƠN TSCĐ – PI VÀ PIM

### 5.1 Phân biệt PI và PIM

| Loại chứng từ | Áp dụng cho                                        | Số thứ tự trên ERP |
| ------------- | --------------------------------------------------- | ------------------- |
| **P-PI**      | Hóa đơn GTGT mua tài sản **trong nước**            | Tự động nhảy       |
| **P-PIM**     | Tờ khai hàng **nhập khẩu** hoặc hóa đơn nước ngoài | Tự động nhảy       |

### 5.2 Quy trình tạo PI (Hóa đơn trong nước)

```
Bước 1: Thanh tìm kiếm → "Purchase Invoices" → Chọn New
        ↓
Bước 2: Chọn P-PI ở ô No. (click chuột 2 lần để số tự động nhảy)
        ↓
Bước 3: Nhập các thông tin ở mục General:
   - Vendor No / Vendor Name → chọn NCC theo hóa đơn
   - Document Date → ngày trên hóa đơn
   - Ký hiệu và số hóa đơn: [ký hiệu HĐ | số HĐ]
   - Posting Description → copy paste vào Vietnam Description + VAT Description
     VD: "Mua [tên TS] theo HĐ số [X]: [số HĐ] + [số PI hệ thống tự nhảy]"
   ⚠️ NCC vãng lai: nhập thêm tên NCC ở "Buy-from Vietnamese Name"
                    và mã số thuế ở "VAT Registration No"
        ↓
Bước 4: Nhập dòng Lines:
   - Type: chọn Fix Asset
   - No.: chọn tìm mã tài sản / phân bổ vừa tạo
        ↓
Bước 5: In PI → Post PI
        ↓
Bước 6: Nếu hóa đơn đã TT trước → Post PI xong → vào Vendor → Apply clear khoản TT
```

### 5.3 Quy trình tạo PIM (Hóa đơn nhập khẩu máy móc)

```
Bước 1: Thanh tìm kiếm → "Purchase Invoices" → Chọn New
        ↓
Bước 2: Chọn P-PIM ở ô No. (click chuột 2 lần để số tự động nhảy)
        ↓
Bước 3: Nhập các thông tin ở mục General:
   - Vendor No / Vendor Name → chọn NCC theo trên tờ khai
   - Document Date → ngày tờ khai thông quan
   - Vendor Invoice No: TK + [số tờ khai đã thông quan] + [số hóa đơn] + [Mã loại hình]
   - Posting Description → copy paste vào Vietnam Description + VAT Description
     VD: "NK máy [tên] + nội dung Vendor Invoice No + theo HĐ số [X] + PIM [số tự nhảy]"
        ↓
Bước 4: Kiểm tra tỷ giá:
   - Nếu đã thanh toán trước (ngoại tệ) → vào Invoice Details → Currency Code
   - Chọn đơn vị tiền tệ USD → điều chỉnh tỷ giá cho khớp với tỷ giá thanh toán
   - Công thức: Tỷ giá TT = Số tiền VNĐ đã TT ÷ Số tiền USD
     VD: 25.000.000 VNĐ ÷ 3.000 USD = 8.333 VNĐ/USD
   ⚠️ Kiểm tra tờ khai có thêm phí vận chuyển không → hạch toán không để sót
        ↓
Bước 5: Nhập dòng Lines (tương tự PI: Type = Fix Asset, No. = mã TS vừa tạo)
        ↓
Bước 6: In PIM → Post PIM
```

### 5.4 Các thông tin bắt buộc trên PIM (nhập khẩu)

| Trường              | Nội dung                                                   | Nguồn dữ liệu               |
| ------------------- | ---------------------------------------------------------- | ---------------------------- |
| **Vendor No**       | NCC theo tờ khai hải quan                                  | Tờ khai hải quan             |
| **Document Date**   | Ngày tờ khai thông quan                                    | Tờ khai hải quan             |
| **Vendor Invoice No** | TK + số tờ khai + số hóa đơn + mã loại hình             | Tờ khai hải quan             |
| **Số Invoice**      | Số invoice nước ngoài                                      | Hóa đơn thương mại (CI)      |
| **Mã máy / Serial** | Serial trên tờ khai                                        | Tờ khai hải quan             |
| **Model sản phẩm**  | Model máy                                                  | Hóa đơn thương mại           |
| **Tỷ giá**          | Tỷ giá tại thời điểm thanh toán (nếu đã TT trước)        | Kế toán Thanh Toán cung cấp  |
| **Currency Code**   | USD (hoặc ngoại tệ tương ứng)                             | Hóa đơn / tờ khai            |
| **Phí vận chuyển**  | Nếu có trên tờ khai → hạch toán bổ sung                   | Tờ khai hải quan             |

### 5.5 Quy trình tạo PC (Purchase Credit Memo – Điều chỉnh / Hủy)

```
Bước 1: Departments → Financial Management → Payables → Purchase Credit Memos
        ↓
Bước 2: Chọn New → Chọn số thứ tự PC ở No.
        ↓
Bước 3: Nhập thông tin tương tự PI/PIM
   - VAT Description: nhập theo hóa đơn điều chỉnh hoặc PI cần hủy
     VD: "Điều chỉnh tăng/giảm HĐ số [X] do [lý do]"
         "Hủy PI [số] do sai [lý do]"
   - Copy paste xuống Vietnamese Descriptions và dòng Lines
```

---

## 6. KẾT CHUYỂN TÀI KHOẢN 241/242 SANG MÃ TSCĐ

### 6.1 Thời điểm thực hiện

Cuối mỗi tháng, trước khi chạy khấu hao:

```
Xác nhận với Bảo Trì và Dự án:
   → Các máy móc / dự án / dịch vụ đang treo 241* đã được đưa vào sử dụng chưa?
        ↓
Nếu đã lắp đặt và đưa vào sử dụng:
   → Tạo mã TSCĐ / mã phân bổ CCDC
   → Bổ sung hồ sơ còn thiếu
   → Tiến hành kết chuyển 241* → mã TS / mã phân bổ
        ↓
Trên thanh tìm kiếm → "FA G/L Journals"
   → Nhập bút toán kết chuyển
```

---

## 7. QUY TRÌNH CHẠY KHẤU HAO CUỐI THÁNG

### 7.1 Sơ đồ chạy khấu hao

```
Bước 1: Trước khi chạy → Check với Thu Mua và hóa đơn điện tử
        → Có bộ TS / phân bổ nào đã có HĐ nhưng chưa nhập không?
        ↓
Bước 2: Vào "Calculate Depreciation"
        ↓
Bước 3: Điền thông tin:
   - Mô tả:  TSCĐ: "Khấu hao TSCĐ + tháng.%1"
             CCDC:  "Phân bổ chi phí trả trước + tháng.%1"
   - Document No: TSCĐ bắt đầu bằng "FAJNL..." | CCDC bắt đầu bằng "TOLJNL..."
   - Posting Date: Ngày cuối cùng của tháng muốn chạy khấu hao
   - Chọn "Brand" nếu là TSCĐ | Chọn "CCDC" nếu là mã phân bổ
        ↓
Bước 4: Bấm "Yes" → Tự động nhảy sang màn hình Fix Asset G/L Journals
        ↓
Bước 5: Xuất Excel → Lưu lại
        → Check với bảng khấu hao tháng trước (xem mã có khấu hao bất thường không)
        ↓
Bước 6: Nếu check OK:
   - Xóa nội dung "SERV" trong Gen.Prod Group
   - Xóa "DOMESTIC" trong VAT Bus.Posting Group
        ↓
Bước 7: Bấm POST → Hoàn tất chạy khấu hao
```

### 7.2 Lưu ý quan trọng về ngày bắt đầu khấu hao

| Tình huống                                                         | Xử lý ngày bắt đầu KH                                    |
| ------------------------------------------------------------------ | --------------------------------------------------------- |
| Nhận bộ chứng từ **trong tháng hiện tại**, máy đã sử dụng        | Nhập ngày thực tế bắt đầu sử dụng                        |
| Nhận bộ chứng từ **sau khi đã chạy KH tháng trước** (ví dụ: hóa đơn tháng 06 nhưng nhận tháng 07) | Ngày bắt đầu KH = **ngày 01 của tháng mới** (01/07) `[CONFIRMED]` |
| Hóa đơn tháng hiện tại nhưng máy **chưa được sử dụng**           | Giữ nguyên, chờ xác nhận đưa vào sử dụng                 |

---

## 8. ĐỐI CHIẾU VÀ XUẤT SỔ TSCĐ

### 8.1 Quy trình xuất sổ và đối chiếu

```
Bước 1: Sau khi POST khấu hao xong →
        Vào xuất sổ "Fix Assets Depreciation Book"
        → Điền thông tin → Xuất Excel ra
        ↓
Bước 2: Xuất thêm sổ "FA Book Value 01"
        ↓
Bước 3: Vào "Chart of Account" → Xuất filter tương ứng
        ↓
Bước 4: Check giữa sổ TSCĐ / CCDC với số dư trên Chart of Account
        (Dùng file Excel check mẫu chi tiết đã được hướng dẫn)
        ↓
Bước 5: Check OK → Tải file lên folder chung để team theo dõi
```

### 8.2 In thẻ tài sản lưu hồ sơ

```
Vào Fix Asset Card → Điền thông tin:
   - Mã tài sản cần in
   - Ngày Posting Date
→ In thẻ → Lưu vào hồ sơ tài sản
```

---

## 9. MA TRẬN TRÁCH NHIỆM (RACI)

| Quy trình                              | Chị Trân | Chị Hạnh | Bộ phận XNK | Thu Mua | Bảo Trì / DA | KT Thanh Toán |
| -------------------------------------- | -------- | -------- | ----------- | ------- | ------------ | ------------- |
| Tiếp nhận chứng từ từ XNK             | R/A      | —        | I           | —       | —            | —             |
| Xác định ngày bắt đầu KH              | R/A      | C        | —           | C       | C            | —             |
| Tạo mã TSCĐ / CCDC trên ERP          | R/A      | C        | —           | —       | —            | —             |
| Nhập thông tin Dimension               | R/A      | C        | —           | —       | —            | —             |
| Nhập PI (hóa đơn nội địa)             | R/A      | C        | —           | —       | —            | —             |
| Nhập PIM (tờ khai nhập khẩu)          | R/A      | C        | I           | —       | —            | C             |
| Xác nhận tỷ giá thanh toán ngoại tệ  | I        | —        | —           | —       | —            | R/A           |
| Xác nhận máy đã đưa vào sử dụng      | I        | —        | —           | C       | R/A          | —             |
| Kết chuyển 241* → mã TS / phân bổ   | R/A      | C        | —           | —       | —            | —             |
| Chạy khấu hao cuối tháng              | R/A      | —        | —           | —       | —            | —             |
| Xuất sổ và đối chiếu Chart of Account | R/A      | —        | —           | —       | —            | —             |
| Tải file lên folder chung             | R/A      | —        | —           | —       | —            | —             |

> **Chú thích:** R = Responsible, A = Accountable, C = Consulted, I = Informed

---

## 10. KIỂM SOÁT NỘI BỘ VÀ ĐIỂM RỦI RO

### 10.1 Điểm kiểm soát chính

| # | Điểm kiểm soát                                                     | Người kiểm soát | Rủi ro nếu thiếu                                             | Mức độ        |
| - | -------------------------------------------------------------------- | --------------- | ------------------------------------------------------------ | -------------- |
| 1 | Xác định máy sử dụng trong kỳ **trước khi** nhập ngày bắt đầu KH   | Chị Trân        | Khấu hao sai tháng, lệch sổ sách                           | 🔴 Cao         |
| 2 | Nhập tỷ giá PIM khớp với tỷ giá thanh toán thực tế                 | Chị Trân        | Chênh lệch tỷ giá không được ghi nhận đúng                  | 🔴 Cao         |
| 3 | Check bộ chứng từ trước khi chạy KH (hóa đơn có nhưng chưa nhập)  | Chị Trân        | Bỏ sót tài sản, không khấu hao đúng kỳ                     | 🔴 Cao         |
| 4 | Mã phân bổ CCDC: nhập Depreciation Book TRƯỚC FA Class code        | Chị Trân        | Lỗi hệ thống, sai luồng dữ liệu ERP                        | 🔴 Cao         |
| 5 | Xóa "SERV" (Gen.Prod Group) và "DOMESTIC" (VAT Bus.Posting) trước POST | Chị Trân    | Hạch toán sai tài khoản VAT                                 | 🟡 Trung bình |
| 6 | Xác nhận với Bảo Trì / Dự án về tình trạng 241* trước khi kết chuyển | Chị Trân      | Kết chuyển nhầm tài sản chưa đưa vào sử dụng              | 🟡 Trung bình |
| 7 | Kiểm tra phí vận chuyển trên tờ khai nhập khẩu                     | Chị Trân        | Bỏ sót chi phí, giá trị tài sản ghi nhận thiếu             | 🟡 Trung bình |
| 8 | Check sổ TSCĐ / CCDC với Chart of Account sau mỗi tháng            | Chị Trân        | Chênh lệch số dư không phát hiện kịp thời                   | 🟡 Trung bình |

### 10.2 Rủi ro và đề xuất cải thiện

| Rủi ro                                                              | Mức độ        | Đề xuất                                                       |
| -------------------------------------------------------------------- | -------------- | -------------------------------------------------------------- |
| Nhận bộ chứng từ trễ → nhập sai ngày bắt đầu KH                   | 🔴 Cao         | Quy định ngày cut-off nhận chứng từ từ XNK hàng tháng        |
| Tỷ giá PIM nhập tay → dễ sai nếu không hỏi KT Thanh Toán          | 🔴 Cao         | Lập bảng tỷ giá thanh toán chia sẻ chung giữa các bộ phận    |
| Máy đưa vào sử dụng mà chưa thông báo → treo 241* kéo dài         | 🟡 Trung bình | Quy trình xác nhận bắt buộc hàng tháng với Bảo Trì / Dự án  |
| Bộ chứng từ XNK về kho nhưng không thông báo kịp cho KT TSCĐ      | 🟡 Trung bình | Thiết lập email/thông báo tự động khi XNK nhập kho            |
| Quên xóa "SERV" / "DOMESTIC" trước khi POST khấu hao              | 🟡 Trung bình | Lập checklist bước cuối trước khi POST                        |

---

## 11. DANH SÁCH NỘI DUNG CẦN XÁC NHẬN

| STT | Nội dung                                                                   | Trạng thái                     |
| --- | -------------------------------------------------------------------------- | ------------------------------ |
| 1   | Ngày bắt đầu KH = ngày máy được đưa vào sử dụng (xem HĐ / biên bản NT)  | ✅ Đã xác nhận                |
| 2   | Tờ khai nhập muộn (HĐ tháng trước) → ngày KH = ngày 01 tháng mới          | ✅ Đã xác nhận                |
| 3   | FAM – Posting Group = "Machine1" cho máy móc sản xuất                     | ✅ Đã xác nhận                |
| 4   | CCDC ngắn hạn SX → Posting Group = "TOOL-PRO-S"                           | ✅ Đã xác nhận                |
| 5   | Mã phân bổ CCDC: nhập Depreciation Book trước FA Class code               | ✅ Đã xác nhận                |
| 6   | PIM tỷ giá: lấy VNĐ đã TT ÷ USD để tính tỷ giá nhập                      | ✅ Đã xác nhận                |
| 7   | Vendor Invoice No của PIM: TK + số tờ khai + số HĐ + mã loại hình        | ✅ Đã xác nhận                |
| 8   | Xóa "SERV" + "DOMESTIC" trước khi POST khấu hao                           | ✅ Đã xác nhận                |
| 9   | Danh sách đầy đủ FA Class code: FAA, FAO, FAK, FAL, FAM và ý nghĩa cụ thể | ⚠️ Cần xác nhận chi tiết    |
| 10  | Posting Group tương ứng cho FAA, FAO, FAK, FAL                            | ⚠️ Cần xác nhận chi tiết    |
| 11  | Quy trình xử lý tài sản nhập khẩu có thuế NK và thuế VAT nhập khẩu       | ⚠️ Cần xác nhận chi tiết    |
| 12  | Quy trình áp dụng khi có hóa đơn điều chỉnh hoặc hủy (PC) cho PIM        | ⚠️ Cần xác nhận chi tiết    |
| 13  | Danh sách mã Workcenter tương ứng với từng khâu sản xuất tại MP3          | ⚠️ Cần cập nhật danh mục    |
| 14  | Danh sách mã Expense (B003 / B005 / B006 ...) và ý nghĩa từng mã          | ⚠️ Cần cập nhật danh mục    |
| 15  | Quy trình xử lý tài sản thanh lý / điều chuyển nội bộ                    | ⚠️ Cần xác nhận chi tiết    |

---

## PHỤ LỤC – THUẬT NGỮ

| Thuật ngữ      | Tiếng Anh / Viết tắt            | Ý nghĩa                                              |
| -------------- | -------------------------------- | ----------------------------------------------------- |
| TSCĐ           | Fixed Asset                      | Tài sản cố định                                      |
| CCDC           | —                                | Công cụ dụng cụ                                      |
| PI             | Purchase Invoice                 | Hóa đơn mua hàng trong nước                          |
| PIM            | Purchase Invoice Import          | Hóa đơn / tờ khai hàng nhập khẩu                    |
| PC             | Purchase Credit Memo             | Hóa đơn điều chỉnh / hủy                             |
| FA Class code  | Fixed Asset Class Code           | Mã phân loại tài sản (FAA, FAM, FAL, v.v.)           |
| Posting Group  | —                                | Nhóm hạch toán – xác định tài khoản kế toán tương ứng |
| Dimension      | —                                | Thông tin phân tích (Department, Expense, Workcenter) |
| Workcenter     | —                                | Khâu / công đoạn sản xuất sử dụng tài sản            |
| Department     | —                                | Bộ phận sử dụng tài sản                              |
| Depreciation   | —                                | Khấu hao                                             |
| KH             | —                                | Khấu hao (viết tắt)                                  |
| XNK            | —                                | Xuất Nhập Khẩu                                       |
| NCC            | —                                | Nhà Cung Cấp                                         |
| NT             | —                                | Nghiệm Thu                                           |
| TT             | —                                | Thanh Toán                                           |
| GL / CoA       | General Ledger / Chart of Account | Sổ Cái / Danh mục tài khoản kế toán                |
| NAV            | Microsoft Dynamics NAV           | Hệ thống ERP đang sử dụng                            |
| MP3            | Mỹ Phước 3                       | Chi nhánh / nhà máy                                  |
| FAM            | Fixed Asset – Machine            | Mã tài sản: Máy móc sản xuất                         |
| FAJNL          | —                                | Document No. prefix khi chạy khấu hao TSCĐ           |
| TOLJNL         | —                                | Document No. prefix khi chạy phân bổ CCDC            |

---

*Báo cáo này được tổng hợp từ Biên bản bàn giao công việc Kế toán TSCĐ – MP3, ghi chú nghiệp vụ trực tiếp và hướng dẫn thực tế trên hệ thống ERP NAV. Mọi thay đổi về quy trình cần được cập nhật vào tài liệu này và thông báo cho các bên liên quan.*

**Phân loại thông tin:**

- `[CONFIRMED]` – Đã xác nhận từ nguồn tài liệu gốc (biên bản bàn giao)
- `[INFERRED]` – Suy luận hợp lý dựa trên logic kế toán / ERP
- `[TO BE CONFIRMED]` – Chưa rõ, cần xác nhận thêm
- `[RECOMMENDATION]` – Đề xuất cải tiến quy trình
