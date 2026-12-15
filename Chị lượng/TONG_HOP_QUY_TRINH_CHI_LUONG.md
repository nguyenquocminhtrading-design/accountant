# TỔNG HỢP QUY TRÌNH KẾ TOÁN AR & HÓA ĐƠN VAT (CHỊ LƯỢNG)

> **Nguồn tài liệu tổng hợp (4 file `.docx` trong thư mục `Chị lượng`):**
> 1. `DOF_User Manual_VAT Invoice version 1.3 (Xuất hoá đơn VAT cho kế toán).docx` (v1.3 — cập nhật 31/12/2025 theo Nghị định 70)
> 2. `Huong dan xuat hoa don noi dia.docx`
> 3. `Huong dan xuat hoa don xuat khau.docx`
> 4. `Huong dan lam phieu thu tien.docx`

---

## 1. Tổng quan Workflow AR & Hóa đơn VAT

```mermaid
flowchart TD
    A[Đơn hàng / Giao hàng - SO & Shipment] --> B{Phân loại Hóa đơn}
    B -->|Nội địa| C["Sales Invoice: S-SI-TDO-78<br/>Get Shipment Lines -> Chọn SO"]
    B -->|Xuất khẩu| D["Sales Invoice: S-SI-TDE-78<br/>Đối chiếu Tờ khai XNK & Sheet BK-HD"]
    C --> E[Kiểm tra & Nhập thông tin VAT / Posting]
    D --> E
    E --> F["Release & Post (F9) -> Tạo Open VAT<br/>Nội địa: EI-V2-DO | Xuất khẩu: EI-V2-DE"]
    F --> G[Preview & Send phát hành Viettel e-Invoice]
    G --> H["Kiểm tra CQT: EI Printed Invoices -> Verify Invoice"]
    G --> I{Xử lý sau phát hành nếu có}
    I -->|Điều chỉnh tăng / giảm / Chiết khấu| J[Sales Invoice / Sales Credit Memo -> Open VAT]
    I -->|Thay thế hóa đơn| K[Sales Return Order -> SCM -> SO mới -> SI Replace]
    H --> L[Ghi nhận Công nợ Phải thu - AR]
    L --> M{Thu tiền Khách hàng}
    M -->|KH thường / XK| N[Kiểm tra nội dung CK theo HĐ / EX]
    M -->|Aeon / Lotte / Big C| O[Tải Payment Advice trên cổng B2B / Email]
    N --> P[Lập Phiếu thu tiền trên NAV - Cash Receipt Journals]
    O --> P
```

### Bảng mã chứng từ & ký hiệu chính
| Loại nghiệp vụ | Mã Sales Invoice / Chứng từ | Ký hiệu Open VAT (`Template No`) | Ghi chú |
| :--- | :--- | :--- | :--- |
| **Hóa đơn Nội địa (TT78 v2)** | `S-SI-TDO-78` | `EI-V2-DO` | Chỉ 1 loại VAT trên 1 hóa đơn |
| **Hóa đơn Xuất khẩu (TT78 v2)** | `S-SI-TDE-78` | `EI-V2-DE` | Đối chiếu Tờ khai XNK & sheet `BK-HD` |
| **Hóa đơn Trả hàng (khi Thay thế)** | `SCM` (Sales Credit Memo) | *(Bỏ tick Auto Create Open)* | Đảo doanh thu, thuế GTGT, công nợ |

---

## 2. Cấu hình Hệ thống & Hóa đơn điện tử VAT (User Manual v1.3)

### 2.1. Cấu hình hệ thống
- **VAT BRANCH LIST — `Authorization Type`:**
  - `Basic`: Người dùng nhập diễn giải điều chỉnh tăng/giảm, thay thế thủ công (manual).
  - `Bear Token`: Viettel tự sinh diễn giải điều chỉnh.
- **VAT TEMPLATE LIST — `V2 FreeText Mandatory`:**
  - Nếu `Authorization Type = Basic`: Bắt buộc nhập diễn giải điều chỉnh tăng/giảm.
  - Nếu `Authorization Type = Bear Token`: Không bắt buộc nhập diễn giải điều chỉnh tăng/giảm.
- **VAT INVOICE SETUP:**
  - Tick chọn `Using Export Invoice Template`.
  - `Notes for Invoice`: Mô tả (bổ sung) trên Sales Credit Memo và Purchase Credit Memo.
- **EI LOG ENTRIES:**
  - Hàng hoá, dịch vụ: `selection = 1`.
  - Chiết khấu: `selection = 3`.
- **AUTO CREATE OPEN VAT (trên `Customer Card`):**
  - `VAT Template`: Chọn template tương ứng.
  - `Auto Create Open`: Tick chọn.
- **CẬP NHẬT CCCD / PASSPORT (trên `Customer Card`):**
  - `Buyer ID Type`: Loại chứng từ.
  - `Buyer ID`: Số CCCD hoặc Passport.

### 2.2. Các trường thông tin chính trên màn hình `Open VAT Invoice` (`Tab General`)
- `No.`: Số phiếu Open VAT (hệ thống tự động sinh).
- `Template No.`: Mã mẫu hóa đơn điện tử được áp dụng.
- `Type`: Loại hóa đơn.
- `Bill-to Customer No.` / `Bill-to Vendor No.` / `Bill-to Contact No.` / `Ship-to Address`.
- `VAT Company Name`, `VAT Company Address`, `VAT Description`, `VAT Email`, `VAT Phone No.`, `VAT Registration No.`, `VAT Bank Account No.`.
- `Payer/Receiver`, `Payment Method`, `Document Date`, `Print Date`, `Currency Code`.
- `EI Time`, `EI DateTime`, `FreeText`, `No. of Pages`, `Status`, `Document No.`, `Customer Order No.`.
- **Các checkbox phân loại:**
  - `Increate Invoice`: Tick khi lập hóa đơn chiết khấu.
  - `Increate Adjust. Invoice`: Tick khi lập hóa đơn điều chỉnh tăng (hoặc thay thế).
  - `Adjust Quantity`: Tick khi lập hóa đơn trả hàng.

### 2.3. Lập Hóa đơn Điều chỉnh Tăng (Charge Item)
1. Tạo `Sales Invoice` (điều chỉnh tăng), tại tab `EVAT Setup` chọn `Adjustment Type = Amount`.
2. Thực hiện `Release` và `Post` phiếu `Sales Invoice` -> Hệ thống tự động khởi tạo phiếu `Open VAT`.
3. Mở `Open VAT Invoice`, chọn `Edit`, kiểm tra `[Tab General]` và tick chọn `Increate Adjust. Invoice`.
4. Tại `[Tab Ajust Info]`:
   - `Negative Invoice Type`: Trống.
   - `Adjustment Type`: Chọn `Amount`.
   - `Original E-Invoice`: Nhập số hoá đơn gốc.
   - `Original Invoice Issue Date`: Nhập ngày trên số hoá đơn gốc.
   - `Additional Reference Desc` & `Additional Reference Date`: Thông tin & ngày văn bản thỏa thuận giữa bên mua và bên bán (nếu có).
   - `Original Adjustment Type`: Chọn Thông tư 78 (`TT78`).
   - `Original Template Code`: Nhập `1`.
5. Nhấn `Preview` để xem trước -> Nhấn `Send` để xuất hoá đơn điều chỉnh tăng.

### 2.4. Lập Hóa đơn Điều chỉnh Giảm (Charge Item)
1. Tạo `Sales Credit Memo` (điều chỉnh giảm), tại tab `EVAT Setup` chọn:
   - `Posted Sales InvNo`: Chọn số PSI cần điều chỉnh giảm.
   - `Adjustment Type`: Chọn `Amount`.
   - `Negative Invoice Type`:
     - `Adj – Neg. Qty`: Âm số lượng.
     - `Adj – Price. Qty`: Âm đơn giá.
     - `Adj – Neg. Qty & Price`: Âm số lượng và đơn giá.
2. Thực hiện `Release` và `Post` phiếu `Credit Memo` -> Hệ thống tự động khởi tạo phiếu `Open VAT`.
3. Mở `Open VAT Invoice`, kiểm tra `[Tab General]` và `[Tab Ajust Info]` (điền đầy đủ `Negative Invoice Type`, `Adjustment Type = Amount`, `Original E-Invoice`, `Original Invoice Issue Date`, `Additional Reference Desc/Date`, `Original Adjustment Type = TT78`, `Original Template Code = 1`).
4. Nhấn `Preview` -> Nhấn `Send` để xuất hoá đơn điều chỉnh giảm.

### 2.5. Lập Hóa đơn Chiết khấu Thương mại
1. Tạo `Sales Credit Memo` (chiết khấu), tại tab `EVAT Setup` chọn `Negative Invoice Type`:
   - `Discount – Show Qty & Price`: Hiển thị hóa đơn chiết khấu có cả số lượng và đơn giá (hoặc tùy chọn ẩn số lượng và đơn giá tương ứng).
2. Thực hiện `Release` và `Post` -> Hệ thống tự động khởi tạo phiếu `Open VAT`.
3. Mở `Open VAT Invoice`, kiểm tra `[Tab General]` và tick chọn `Increate Invoice`.
4. Tại `[Tab Ajust Info]`: `Negative Invoice Type` (chọn loại Discount), `Adjustment Type` (trống), điền `Original E-Invoice`, `Original Invoice Issue Date`, `Additional Reference Date`, `Original Adjustment Type = TT78`, `Original Template Code = 1`.
5. Nhấn `Preview` -> Nhấn `Send` để xuất hoá đơn chiết khấu thương mại.

### 2.6. Thay thế Hóa đơn
> **Khái niệm:** Hóa đơn thay thế là hóa đơn điện tử được lập để thay thế hoàn toàn cho hóa đơn điện tử đã phát hành nhưng phát hiện có sai sót. Sau khi phát hành hợp lệ, hóa đơn gốc không còn giá trị pháp lý.

1. **B1 — Tạo `Sales Return Order`:** Dựa trên hóa đơn bán hàng có sai sót -> `Release` và thực hiện nhập kho hàng trả về.
2. **B2 — Lập `Sales Credit Memo` (`No. = SCM`):** Tạo từ `Sales Return Order`, **bỏ tick `Auto Create Open`**, sau đó `Post` chứng từ để đảo doanh thu, thuế GTGT và công nợ.
3. **B3 — Tạo `Sales Order` mới:** Nhập thông tin đã điều chỉnh chính xác và thực hiện xuất bán hàng thành phẩm.
4. **B4 (B7) — Lập `Sales Invoice` mới:** Tại tab `EVAT Setup`, chọn `Adjustment Type = Replace`, `Posted Sales Inv No` = số PSI gốc cần thay thế -> `Post`.
5. **B5 (B8) — Lập `Open VAT` cho hóa đơn thay thế:** Mở phiếu `Open VAT` tự động sinh, tick chọn `Increate Adjust. Invoice`. Tại `[Tab Ajust Info]`: `Negative Invoice Type` (trống), `Adjustment Type = Replace`, điền `Original E-Invoice`, `Original Invoice Issue Date`, `Additional Reference Desc/Date`, `Original Adjustment Type = TT78`, `Original Template Code = 1`.
6. **B6 (B9–B10):** Nhấn `Preview` -> Nhấn `Send` để xuất hoá đơn thay thế.

---

## 3. Quy trình Xuất Hóa đơn Nội địa

1. **Tạo Sales Invoice:**
   - Vào `Sales Invoice` -> `New` -> Chọn dấu `...` -> Chọn **HĐ nội địa TT78 (Version 2)** mã `S-SI-TDO-78`.
   - Tại `Customer No`: Chọn mã khách hàng cần xuất hóa đơn.
   - Vào `Line` -> `Functions` -> `Get Shipment Lines` -> Bôi chọn tất cả các dòng thuộc SO cần xuất -> `OK`.
2. **Điền & kiểm tra thông tin:**
   - Điền diễn giải `"Bán TP SODO..."` vào `Posting Description`, `Vietnamese Description` và `VAT Description`.
   - Điền số đơn hàng (nếu có) vào `Customer Order No`.
   - Kiểm tra mã hàng tại `Cross-Reference No`; đồng bộ tên hàng đầy đủ quy cách ở `Description` và `Vietnamese Description` (VD: *Hạt điều chiên có muối 12/50g*).
   - Kiểm tra đơn giá (`Unit Price Excl. VAT`) và thuế suất (`VAT Prod. Posting Group`). **Lưu ý: Chỉ có 1 loại VAT trên 1 hóa đơn.**
   - `Ship-to`: Chọn `Alternate Shipping Address` -> chọn chi nhánh cần xuất hóa đơn.
   - `Bill-to`: Chọn `Custom Address` -> Copy/Paste tên chi nhánh qua `Bill-to Contact` và `Contact` ở phần `General` (hiển thị tại mục *Họ tên người mua hàng trên hóa đơn*).
3. **Post & Phát hành Open VAT:**
   - Kiểm tra lại -> Chọn `Release` -> Bấm `F9` để `Post` (kiểm tra lại tại `Posted Sales Invoice`).
   - Vào `Open VAT Invoices` -> `New` -> Bấm `Enter` để hiện số OP -> Tại `Template No` chọn `EI-V2-DO`.
   - Chọn `Bill-to Customer No` -> Chọn `SO` -> Chọn số `PSI` cần phát hành -> `OK`.
   - Kiểm tra lại -> `Preview` -> Bấm `F9` để `SEND`.
4. **Kiểm tra & In hóa đơn:**
   - Vào `VAT Invoice Management` -> `EI Printed Invoices`.
   - Chọn `Verify Invoice` để kiểm tra tình trạng cấp mã của CQT.
   - Chọn `View Invoice` để mở và in; nếu KH yêu cầu chuyển đổi thì chọn `Exchange Invoice`.

---

## 4. Quy trình Xuất Hóa đơn Xuất khẩu

1. **Tạo Sales Invoice:**
   - Vào `Sales Invoices` -> `New` -> Chọn dấu `...` -> Chọn `S-SI-TDE-78` (kí hiệu hóa đơn xuất khẩu) -> Chọn `Customers No`.
2. **Đối chiếu Tờ khai XNK:**
   - Xem tờ khai từ XNK và bảng kê chi tiết tờ khai (lưu tờ khai vào ổ đĩa chung `//192.168.15.5`).
   - Đơn giá, số lượng, mã hàng xem tại sheet `BK-HD` của từng tờ khai.
3. **Điền thông tin chi tiết:**
   - `Posting Description`: Điền số EX.
   - `Contact`: Điền số EX, số SO, số đơn hàng/hợp đồng, chi nhánh (nếu có).
   - `Your Reference (SO TO KHAI)` & `VAT Description`: Điền `Số tờ khai|Loại hình tờ khai` (VD: `305496032830|E62`).
   - `Vietnamese Description`: Điền số EX, số đơn hàng/hợp đồng.
   - `Customer Order No`: Điền số EX, số SO.
   - `External Document No`: Điền số đơn hàng/hợp đồng.
   - `Document Date`: Ngày đăng ký trên tờ khai.
   - `Posting Date`: Ngày hiện tại (ngày xuất hóa đơn).
   - `B/L Date`: Ngày hàng đi dự kiến trên tờ khai.
4. **Get SO & Post:**
   - Get SO, kiểm tra số lượng, đơn giá, thành tiền, tiền tệ đối chiếu với tờ khai -> `Post` Sales Invoice.
5. **Phát hành Open VAT:**
   - Vào `Open VAT` -> `New` -> `Enter` để hiện số OP -> Chọn `EI-V2-DE`.
   - Chọn mã KH -> Chọn `SO` để get Sales Invoice vừa post -> **Xóa `Document Date`** để hiện tất cả Sales Invoice đã post -> Chọn đúng phiếu cần phát hành.
   - **Xóa hết email ở `VAT Email`**; ở `Payer/Receiver` chỉ để lại 1 tên sau dấu `/`.
   - `Preview` -> Bấm `Send` hoặc `F9` -> Kiểm tra tình trạng cấp mã CQT tại `EI Printed Invoices` tương tự hóa đơn nội địa.

---

## 5. Quy trình Lập Phiếu thu tiền & Đối chiếu thanh toán

### 5.1. Thu thập Chi tiết thanh toán theo từng nhóm Khách hàng
- **Khách hàng thông thường (trong & ngoài nước):** Kiểm tra nội dung chuyển khoản (số hóa đơn, số EX, hoặc công nợ tháng). Nếu thiếu thông tin, liên hệ KT công nợ phụ trách.
- **Aeon Mall:**
  - Cổng B2B: `https://aeonvn.b2b.com.my/esupplier/pages/login/login.do` (User: `DANONFOODS_VN`, ID: `LUONGHUYNH`, Pass: `********`).
  - Thao tác: *Chứng từ -> Payment advice -> download -> chọn Sheet 2 và Sheet gần cuối*.
  - Tải hóa đơn & chứng từ thu của Aeon tại: `http://hddt.aeon.com.vn/danh-sach-hoa-don` (User: `3700313821`, Pass: `********`).
  - **Hạch toán các khoản cấn trừ:**
    - `1 - DC Charges`, `2 - Listing Fee`, `3 - Aeon Card Support`, `4 - Advertisement Support`: Aeon xuất hóa đơn -> đưa vào **Vendor `V19999`**.
    - `5 - Operation Support` (Phí hỗ trợ điều hành DC): Aeon gửi Chứng từ thu -> đưa vào **G/L `641701`**.
- **Lotte Mart:**
  - Cổng B2B: `http://edilottemart.vn/security/securityOuForm` (User: `quynhtld@danonfoods.com`, Pass: `********`). *Lưu ý: IT chặn trên mạng nội bộ, cần chuyển sang Wifi khi truy cập.*
  - **Hạch toán:**
    - `Vendor V199999`: Các chi phí Lotte cấn trừ -> đòi đủ hóa đơn và nhập PI.
    - `Customer`: Chiết khấu doanh số / cơ bản mỗi Quý -> dựa vào Thông báo chiết khấu -> Xuất hóa đơn cho Lotte và apply phần cấn trừ.
- **Big C:**
  - Tự động gửi mail (`2519`); nếu không nhận được, liên hệ `chau.ngocminh.nguyen@vn.centralretail.com` hoặc `hiep.thithanh.pham@vn.centralretail.com`.
  - **Hạch toán:**
    - `1 - Phí hỗ trợ và Phí dịch vụ`: Big C xuất hóa đơn cho Dân Ôn -> đưa vào **Vendor `V100394`** (apply với PI).
    - `2 - Chiết khấu bán hàng hằng tháng`: Dân Ôn xuất hóa đơn cho Big C dựa trên Debit Note Big C gửi.

### 5.2. Các bước lập Phiếu thu trên NAV (`Cash Receipt Journals`)
1. Vào `Cash Receipt Journals` -> Chọn Ngân hàng cần thu.
2. Điền thông tin dòng hạch toán:
   - `Posting Date`: Ngày tiền vào bank.
   - `Account Type`: `Bank Account` | `Account No.`: Ngân hàng cần thu.
   - `Bal. Account Type`:
     - `Customer`: Nếu thu tiền khách hàng.
     - `Vendor`: Nếu cấn trừ chi phí có PI.
     - `G/L`: Nếu cấn trừ không có PI (`641*`, `711*`, `811*`).
   - `Bal. Account No.`: Chọn Mã KH / Mã Vendor / Tài khoản G/L.
   - Vào `Apply Entries` để apply hóa đơn cần thu.
   - Điền `Description` & `Vietnamese Description`; điền `Amount`.
   - `Cash Flow Code`: `1` (nếu thu), `7` (nếu cấn trừ).
   - `Department Code`: Bộ phận (VD: thu tiền bán nội địa -> `D14`).
   - `Expense`: Loại chi phí (thường là `D011` — Phí bán hàng).
3. Chọn `Cash Receipt Note` -> `Preview` kiểm tra số tiền, ngày, hạch toán -> `Print` in phiếu thu.
4. **Hồ sơ đính kèm:** Chi tiết thanh toán, Hóa đơn được thanh toán, Debit Note (nếu có), Phiếu báo có ngân hàng.

### 5.3. Lưu ý riêng đối với Phiếu thu tiền Nước ngoài (Phí ngân hàng trung gian)
- Không hạch toán chi phí trực tiếp vào Bank như nội địa. Thực hiện tách dòng hạch toán phí:
  - Dòng 1: Thực thu số tiền ghi có tại ngân hàng vào `Bank Account` (VD: `5.962$`).
  - Dòng 2: `Account Type = G/L Account`, `Account No. = 642715 – Phí ngân hàng`, `Bal. Account Type = Customer`, `Bal. Account No. = Mã KH`, số tiền phí (VD: `38$`).
- Sau khi **chị Tâm** post phiếu thu, vào `Customer` để apply các khoản tiền đang treo lại với nhau.
