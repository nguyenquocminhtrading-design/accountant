# BÁO CÁO QUY TRÌNH THANH TOÁN – A HIẾU (NAV ERP)

> **Phiên bản:** 1.0
> **Nguồn dữ liệu:** Ghi chú quy trình nội bộ + Biên bản trao đổi nghiệp vụ + Bản tổng hợp SOP
> **Ngày lập:** 2025
> **Mục tiêu:** Tái dựng toàn bộ luồng dữ liệu tài chính từ sự kiện nghiệp vụ → ghi sổ ERP → đối chiếu ngân hàng → báo cáo tài chính

---

## MỤC LỤC

1. [Tổng quan chức năng Accounts Payable](#1-tổng-quan)
2. [Kiến trúc quy trình End-to-End](#2-kiến-trúc-quy-trình-end-to-end)
3. [Quy trình mua hàng và thanh toán (Procure-to-Pay)](#3-quy-trình-mua-hàng-và-thanh-toán)
4. [Bộ chứng từ và luồng tài liệu](#4-bộ-chứng-từ-và-luồng-tài-liệu)
5. [Quy trình thanh toán công nợ](#5-quy-trình-thanh-toán-công-nợ)
6. [Quy trình chi tiền – Phiếu chi](#6-quy-trình-chi-tiền--phiếu-chi)
7. [Quy trình ngân hàng và lệnh thanh toán](#7-quy-trình-ngân-hàng-và-lệnh-thanh-toán)
8. [Quản lý Trade Finance – LC &amp; DP](#8-quản-lý-trade-finance--lc--dp)
9. [Quản lý khoản vay và hạn mức tín dụng](#9-quản-lý-khoản-vay-và-hạn-mức-tín-dụng)
10. [Ma trận trách nhiệm (RACI)](#10-ma-trận-trách-nhiệm-raci)
11. [Kiểm soát nội bộ và điểm rủi ro](#11-kiểm-soát-nội-bộ-và-điểm-rủi-ro)
12. [Danh sách nội dung cần xác nhận](#12-danh-sách-nội-dung-cần-xác-nhận)

---

## 1. TỔNG QUAN

### 1.1 Phạm vi chức năng

Bộ phận Kế toán Thanh toán (A Hiếu) chịu trách nhiệm quản lý toàn bộ chu trình **Procure-to-Pay (P2P)**, bao gồm:

- Tiếp nhận và xử lý chứng từ thanh toán từ bộ phận Mua hàng và Kế toán Công nợ (Chị Linh).
- Lập và kiểm soát **Phiếu Chi** (Payment Voucher).
- Thực hiện **Lệnh Thanh Toán** lên Ngân Hàng.
- Theo dõi **Thanh Toán Công Nợ** theo lịch T2–T4.
- Quản lý **Trade Finance** (LC xuất, DP nhập) qua HSBC.
- Theo dõi **Hạn Mức Tín Dụng** và **Vay Vốn Ngân Hàng**.
- Thực hiện **Đối Chiếu Ngân Hàng** (Bank Reconciliation).

### 1.2 Các bên liên quan chính

| Vai trò                            | Trách nhiệm chính                                                       |
| ----------------------------------- | -------------------------------------------------------------------------- |
| **A Hiếu**                   | Kế toán Thanh toán – lập phiếu chi, lệnh ngân hàng, quản lý vay |
| **Chị Linh**                 | Kế toán Công nợ – quản lý bộ PI, nhập hóa đơn vào ERP         |
| **Chị Nguyên / Chị Xuân** | Kiểm tra chứng từ trước khi chi                                       |
| **Anh Nghĩa**                | Phê duyệt PO và phê duyệt chi tiền                                   |
| **TBP**                       | Trưởng bộ phận – phê duyệt PRS                                      |
| **Bộ phận Thu Mua**         | Tạo PO, thực hiện mua hàng                                             |
| **Ngân Hàng**               | HSBC (Trade Finance), Techcombank (công nợ nhanh)                        |

---

## 2. KIẾN TRÚC QUY TRÌNH END-TO-END

```
SỰ KIỆN NGHIỆP VỤ (Nhu cầu mua hàng)
        ↓
CHỨNG TỪ GỐC (PRS – Purchase Request)
        ↓
PHÊ DUYỆT NỘI BỘ (TBP → Thu Mua → PO → Anh Nghĩa)
        ↓
BỘ PI – CÔNG NỢ (Chị Linh tập hợp toàn bộ hồ sơ)
        ↓
KIỂM TRA CHỨNG TỪ (Chị Nguyên & Chị Xuân)
        ↓
LẬP PHIẾU CHI (A Hiếu)
        ↓
PHÊ DUYỆT CHI (Anh Nghĩa ký)
        ↓
LẬP LỆNH NGÂN HÀNG
        ↓
NGÂN HÀNG THỰC THI – TIỀN ĐI
        ↓
```

> **Lưu ý quan trọng:** Ngày Posting Date trên ERP **phải khớp** với ngày ngân hàng cắt tiền thực tế. Đây là điểm kiểm soát bắt buộc. `[CONFIRMED]`

---

## 3. QUY TRÌNH MUA HÀNG VÀ THANH TOÁN

### 3.1 Sơ đồ quy trình chi tiết

```
Bước 1: Các phòng ban lập PRS (Purchase Request)
        ↓
Bước 2: TBP (Trưởng bộ phận) phê duyệt PRS
        ↓
Bước 3: Gửi sang Bộ phận Thu Mua
        ↓
Bước 4: Thu Mua lập PO (Purchase Order)
        ↓
Bước 5: Anh Nghĩa phê duyệt PO
        ↓
Bước 6: Hàng về → Nhập kho → Lập Phiếu Nhập Kho
        ↓
Bước 7: NCC gửi Hóa Đơn GTGT → Chị Linh nhận, lập bộ PI
        ↓
Bước 8: Lập Giấy Đề Nghị Thanh Toán (PRS) → Chị Linh phê duyệt
        ↓
Bước 9: Chị Nguyên & Chị Xuân kiểm tra toàn bộ bộ chứng từ
        ↓
Bước 10: A Hiếu lập Phiếu Chi
        ↓
Bước 11: Anh Nghĩa ký Phiếu Chi
        ↓
Bước 12: A Hiếu lập Lệnh Ngân Hàng → Tiền đi
```

### 3.2 Bảng quy trình chi tiết

| Bước | Giai đoạn             | Người thực hiện      | Chứng từ đầu vào    | Hoạt động            | Chứng từ đầu ra    | Phê duyệt          | Điểm kiểm soát               |
| ------ | ----------------------- | ------------------------ | ------------------------ | ----------------------- | ---------------------- | -------------------- | -------------------------------- |
| 1      | Khởi tạo yêu cầu    | Các phòng ban          | Nhu cầu nội bộ        | Lập PRS                | PRS                    | —                   | Nhu cầu có hợp lệ?           |
| 2      | Phê duyệt yêu cầu   | TBP                      | PRS                      | Review & approve        | PRS đã duyệt        | TBP                  | Ngân sách có đủ?            |
| 3      | Tiếp nhận thu mua     | Bộ phận Thu Mua        | PRS đã duyệt          | Tiếp nhận, xử lý    | —                     | —                   | —                               |
| 4      | Lập đơn hàng        | Thu Mua                  | PRS                      | Tạo PO                 | Purchase Order         | —                   | Nhà cung cấp đúng?           |
| 5      | Phê duyệt PO          | Anh Nghĩa               | PO                       | Review & approve        | PO đã duyệt         | Anh Nghĩa           | Giá, điều khoản              |
| 6      | Nhận hàng & nhập kho | Kho                      | PO, hàng thực tế      | Kiểm đếm, nhập kho  | Phiếu Nhập Kho (×2) | —                   | 3-way match: PO–GRN–Inv        |
| 7      | Nhận hóa đơn        | Chị Linh                | HĐGTGT từ NCC          | Nhập vào ERP, lập PI | Bộ PI                 | —                   | Hóa đơn hợp lệ?             |
| 8      | Lập đề nghị TT      | Chị Linh                | Bộ PI                   | Tạo Payment Request    | Giấy ĐNTT            | Chị Linh            | Ghép PRS với PI                |
| 9      | Kiểm tra chứng từ    | Chị Nguyên, Chị Xuân | Toàn bộ bộ chứng từ | Kiểm tra, xác nhận   | Chứng từ đã duyệt | Chị Nguyên / Xuân | HCV khớp vendor?                |
| 10     | Lập phiếu chi         | A Hiếu                  | Giấy ĐNTT + PI         | Lập Phiếu Chi         | Phiếu Chi             | —                   | —                               |
| 11     | Ký phiếu chi          | Anh Nghĩa               | Phiếu Chi               | Ký duyệt              | Phiếu Chi đã ký    | Anh Nghĩa           | —                               |
| 12     | Lập lệnh ngân hàng  | A Hiếu                  | Phiếu Chi đã ký      | Tạo lệnh TT, gửi NH  | Lệnh ngân hàng      | —                   | Ngày posting = ngày cắt tiền |
| 13     | Thực thi thanh toán   | Ngân hàng              | Lệnh TT                 | Chuyển tiền           | Bank Statement         | —                   | Xác nhận từ NH                |

---

## 4. BỘ CHỨNG TỪ VÀ LUỒNG TÀI LIỆU

### 4.1 Cấu trúc 1 bộ hóa đơn hoàn chỉnh `[CONFIRMED]`

Một bộ hồ sơ thanh toán hoàn chỉnh bao gồm:

| STT | Chứng từ                        | Số lượng | Lưu tại           |
| --- | --------------------------------- | ----------- | ------------------- |
| 1   | PRS (Purchase Request)            | 1           | Bộ PI – Chị Linh |
| 2   | Phiếu Nhập Kho                  | 2           | Bộ PI – Chị Linh |
| 3   | Hóa Đơn GTGT                   | 2           | Bộ PI – Chị Linh |
| 4   | Giấy Đề Nghị Thanh Toán      | 1           | Bộ PI – Chị Linh |
| 5   | Phiếu Chi                        | 1           | Hồ sơ A Hiếu     |
| 6   | Hợp Đồng (nếu có)            | 1           | Bộ PI – Chị Linh |
| 7   | Biên Bản Nghiệm Thu (nếu có) | 1           | Bộ PI – Chị Linh |
| 8   | Lệnh Ngân Hàng                 | 1           | Hồ sơ A Hiếu     |

### 4.2 Phân biệt hồ sơ của A Hiếu và Chị Linh

| Bộ hồ sơ                            | Chứa gì                                                                                   | Mục đích                                              |
| -------------------------------------- | ------------------------------------------------------------------------------------------- | -------------------------------------------------------- |
| **Hồ sơ A Hiếu** (Phiếu chi) | Giấy ĐNTT + Hóa đơn + Lệnh NH                                                         | Căn cứ để chi tiền                                  |
| **Bộ PI – Chị Linh**          | Toàn bộ hồ sơ gốc: HĐ, PRS, PO, Phiếu Nhập Kho, HĐGTGT, Biên bản NT, Hợp đồng | Hồ sơ pháp lý đầy đủ, lưu cho kiểm toán/thuế |

> **Quy tắc:** Tất cả chứng từ gốc đều nằm trong **Bộ PI của Chị Linh**. Hồ sơ của A Hiếu chỉ cần đủ để làm **căn cứ chi tiền** (hóa đơn + điều kiện TT + lệnh thực hiện). `[CONFIRMED]`

### 4.3 Vai trò của bộ PI

> **PI đóng vai trò là một document tổng hợp, bao gồm toàn bộ quá trình từ việc mua hàng → nhập kho → tất cả các giấy tờ liên quan tới sản phẩm.** `[CONFIRMED]`

```
PI = Container tổng hợp bao gồm:
  ├── Purchase Request (PRS)
  ├── Purchase Order (PO)
  ├── Goods Receipt Note (Phiếu Nhập Kho)
  ├── Hóa Đơn GTGT
  ├── Giấy Đề Nghị Thanh Toán
  ├── Hợp Đồng (nếu có)
  ├── Biên Bản Nghiệm Thu (nếu có)
  └── Báo Nợ Ngân Hàng (nếu có)
```

### 4.4 Posting Date – Quy tắc bắt buộc `[CONFIRMED]`

Một PI có thể có **2 ngày posting date**:

| Ngày                                                 | Ý nghĩa                                        |
| ----------------------------------------------------- | ------------------------------------------------ |
| **Ngày chi của hóa đơn**                   | Ngày thực tế giao dịch / hóa đơn          |
| **Ngày nhập lên hệ thống (A Hiếu nhập)** | Luôn là ngày ngân hàng cắt tiền thực tế |

> Ví dụ: Chị Linh nhận hóa đơn ngày 25, nhưng đến ngày 3 hoặc ngày 20 mới bổ sung hóa đơn → vẫn có 2 ngày khác nhau trên hệ thống. `[CONFIRMED]`

---

## 5. QUY TRÌNH THANH TOÁN CÔNG NỢ

### 5.1 Lịch thanh toán `[CONFIRMED]`

| Tham số                         | Giá trị                                     |
| -------------------------------- | --------------------------------------------- |
| Thời gian thanh toán công nợ | Thứ 2 – Thứ 4 (T2–T4) hàng tuần         |
| Ngân hàng thực hiện          | HSBC (chính) / Techcombank (công nợ nhanh) |

### 5.2 Quy trình lọc công nợ

Chu kỳ lọc công nợ được chia làm **2 khoảng thời gian** trong tháng:

```
Khoảng 1: Ngày đầu tháng → Ngày thanh toán (T2–T4)
Khoảng 2: Ngày tiếp theo sau ngày TT → Ngày cuối tháng
```

### 5.3 Ghép chứng từ trong Payment Journals `[CONFIRMED]`

Hệ thống NAV thực hiện ghép:

```
Payment Request (PRS) ←→ PI
Trong: Payment Journals của ERP
```

> **Quy tắc kiểm soát:** 1 HCV (Hóa đơn / chứng từ chi) chỉ được ghép với **1 vendor duy nhất**. Không được phép 1 HCV đi với 2 vendor. `[CONFIRMED]`

### 5.4 Phân biệt hai loại chứng từ chi

| Loại                 | Tên                         | Ý nghĩa                                            |
| --------------------- | ---------------------------- | ---------------------------------------------------- |
| **Giấy ĐNTT** | Giấy Đề Nghị Thanh Toán | Yêu cầu chi tiền công nợ nhà cung cấp         |
| **Phiếu Chi**  | Payment Voucher              | Chứng từ thực chi tiền mặt hoặc chuyển khoản |

> Đây là **2 chứng từ khác nhau**, không được nhầm lẫn. `[CONFIRMED]`

---

## 6. QUY TRÌNH CHI TIỀN – PHIẾU CHI

### 6.1 Luồng phiếu chi

```
Lập Phiếu Chi (A Hiếu)
        ↓
Chị Nguyên & Chị Xuân kiểm tra
        ↓
Anh Nghĩa ký duyệt
        ↓
In Phiếu Chi
        ↓
Lập Lệnh Ngân Hàng
        ↓
Tiền đi
```

### 6.2 Nội dung hồ sơ Phiếu Chi của A Hiếu

| Chứng từ               | Vai trò                             |
| ------------------------ | ------------------------------------ |
| Giấy ĐNTT              | Căn cứ yêu cầu chi               |
| Hóa đơn GTGT          | Chứng từ pháp lý chi tiền       |
| Điều kiện thanh toán | Xác nhận điều khoản hợp đồng |
| Lệnh thực hiện        | Căn cứ chuyển tiền ngân hàng   |

> Sau khi PI được thanh toán, bộ PI được trả về ngay cho Chị Linh. A Hiếu chỉ lưu lại bộ hồ sơ Phiếu Chi riêng. `[CONFIRMED]`

### 6.3 Trường hợp đặc biệt: Thanh toán trước (Advance Payment)

```
Quy trình: A Hiếu trả tiền trước
        ↓
Chờ hóa đơn / chứng từ bổ sung
        ↓
Chị Linh nhập PI khi có hóa đơn
        ↓
Posting date = Ngày ngân hàng cắt tiền (ngày trả tiền trước)
        ↓
Hợp đồng lưu tại Phiếu Chi → Khi tính vào PI mới lấy ra
```

---

## 7. QUY TRÌNH NGÂN HÀNG VÀ LỆNH THANH TOÁN

### 7.1 Quy trình tạo lệnh ngân hàng `[CONFIRMED]`

```
In Phiếu Chi
        ↓
Tạo Lệnh Ngân Hàng (từ Phiếu Chi)
        ↓
Kiểm tra lệnh: theo giấy HOẶC theo file
        ↓
Gửi từng lệnh lên ngân hàng (gửi từng cái một)
        ↓
Ngân hàng thực thi
        ↓
Tiền đi
```

### 7.2 Phương thức gửi lệnh ngân hàng

| Phương thức       | Đặc điểm                                                       |
| -------------------- | ------------------------------------------------------------------ |
| **Theo giấy** | Kiểm tra và gửi từng lệnh thủ công                          |
| **Theo file**  | Upload file nhưng vẫn kiểm tra từng lần `[TO BE CONFIRMED]` |

> A Hiếu thực hiện kiểm tra từng lệnh một (không gộp batch) để đảm bảo thông tin chính xác. Nếu có lỗi thì sửa từng cái, không trả về hết. `[CONFIRMED]`

### 7.3 Các loại tiền tệ và nghiệp vụ ngoại tệ `[CONFIRMED]`

| Nghiệp vụ         | Chi tiết                               |
| ------------------- | --------------------------------------- |
| Bán USD → VND     | Thực hiện tại ngân hàng            |
| Bán CAD → VND     | Thực hiện tại ngân hàng            |
| Sau khi đổi tiền | In Phiếu Chi → Tạo Lệnh Ngân Hàng |

### 7.4 Xác minh thông tin thanh toán `[CONFIRMED]`

Trước khi thực hiện thanh toán, A Hiếu:

1. Dựa trên **hóa đơn chứng từ NCC** để đánh giá nhà cung cấp.
2. In giấy ra, sau đó **liên hệ xác nhận lại** điều kiện thanh toán và thông tin tài khoản.
3. Những thông tin đã thanh toán trước đó được **lưu sẵn trong hệ thống** (số tài khoản, tên người thụ hưởng, ngân hàng).

> **Kiểm soát:** Thông tin nào chưa thanh toán lần nào thì chưa có trong hệ thống → cần xác minh thủ công. `[CONFIRMED]`

---

## 8. QUẢN LÝ TRADE FINANCE – LC & DP

### 8.1 Tổng quan

| Nghiệp vụ | Thuật ngữ         | Ngân hàng | Hướng     |
| ----------- | ------------------- | ----------- | ----------- |
| LC xuất    | Letter of Credit    | HSBC        | Xuất khẩu |
| DP nhập    | Document of Payment | HSBC        | Nhập khẩu |

### 8.2 Chứng từ tái cấp hạn mức `[CONFIRMED]`

```
MP3 và DO dùng chung dịch vụ ngân hàng
        ↓
DO trình chứng từ cấp hạn mức với các ngân hàng liên quan → Chị Xuân
        ↓
Hồ sơ của A Hiếu → Ngân hàng chuẩn bị toàn bộ
        ↓
Một số ngân hàng: gửi hồ sơ cho A Hiếu check
Một số ngân hàng: làm việc trực tiếp với Chị Xuân
```

> Đa số các ngân hàng sẽ tự soạn hồ sơ. A Hiếu không cần soạn, chỉ cần **check và xác nhận**. `[CONFIRMED]`

### 8.3 Vòng quay hạn mức (Credit Revolving)

| Loại hạn mức                  | Cơ chế                              |
| -------------------------------- | ------------------------------------- |
| **UP, FC, Phí công ban** | MP3 tự quay vòng (tự revolve)      |
| **DC, KT, K3, SC, CN**     | MP3 quay vòng ra ban bộ dùng chung |

### 8.4 Giao dịch nội bộ (Intercompany)

```
DO vay hộ MP3
        ↓
Phân loại: Inter Transfer
        ↓
Loại khỏi AR mỗi tháng (loại AR elimination)
```

---

## 9. QUẢN LÝ KHOẢN VAY VÀ HẠN MỨC TÍN DỤNG

### 9.1 Quy trình vay vốn

```
Bước 1: Kiểm tra hạn mức tín dụng (Credit Limit) trong Financial Management
        ↓
Bước 2: Kiểm tra lãi suất hiện hành (cập nhật theo tuần)
        ↓
Bước 3: Liên hệ ngân hàng trao đổi điều kiện tín dụng
        ↓
Bước 4: Gửi hồ sơ vay → Ngân hàng xét duyệt
        ↓
Bước 5: Nhận giải ngân (Paper-based hoặc Online)
        ↓
Bước 6: Ghi nhận khoản vay vào ERP
```

### 9.2 Các thông tin theo dõi trong Financial Management

| Thông tin      | Ý nghĩa                         |
| --------------- | --------------------------------- |
| Bank            | Ngân hàng cấp tín dụng       |
| Credit Limit    | Hạn mức tín dụng được cấp |
| Utilized Limit  | Hạn mức đã sử dụng          |
| Available Limit | Hạn mức còn khả dụng         |

### 9.3 Ghi nhận thu tiền vay `[CONFIRMED]`

```
Nhận giải ngân từ ngân hàng
= Ngân hàng ghi CÓ (Credit)
= Mình ghi NỢ (Debit) vào tài khoản tiền vay
```

> Thu tiền vay = khoản Deposit nhận từ ngân hàng. `[CONFIRMED]`

### 9.4 Lãi suất

| Tham số              | Giá trị     |
| --------------------- | ------------- |
| Tần suất cập nhật | Hàng tuần   |
| Hình thức           | Theo kỳ hạn |

---

## 10. MA TRẬN TRÁCH NHIỆM (RACI)

| Quy trình            | Phòng Ban | TBP | Thu Mua | Chị Linh | A Hiếu | Chị Nguyên / Xuân | Anh Nghĩa | Ngân Hàng |
| --------------------- | ---------- | --- | ------- | --------- | ------- | -------------------- | ---------- | ----------- |
| Lập PRS              | R          | A   | —      | —        | —      | —                   | —         | —          |
| Phê duyệt PRS       | I          | R/A | —      | —        | —      | —                   | —         | —          |
| Lập PO               | —         | —  | R       | —        | —      | —                   | —         | —          |
| Phê duyệt PO        | —         | —  | I       | —        | —      | —                   | R/A        | —          |
| Lập bộ PI           | —         | —  | —      | R/A       | —      | —                   | —         | —          |
| Lập Giấy ĐNTT      | —         | —  | —      | R/A       | —      | —                   | —         | —          |
| Kiểm tra chứng từ  | —         | —  | —      | I         | I       | R/A                  | —         | —          |
| Lập Phiếu Chi       | —         | —  | —      | —        | R       | —                   | —         | —          |
| Ký Phiếu Chi        | —         | —  | —      | —        | I       | C                    | A          | —          |
| Lập Lệnh NH         | —         | —  | —      | —        | R       | —                   | —         | —          |
| Thực thi TT          | —         | —  | —      | —        | I       | —                   | —         | R/A         |
| Quản lý hạn mức   | —         | —  | —      | —        | R       | —                   | —         | C           |
| Trade Finance (LC/DP) | —         | —  | —      | —        | R       | C                    | —         | A           |

> **Chú thích:** R = Responsible, A = Accountable, C = Consulted, I = Informed

---

## 11. KIỂM SOÁT NỘI BỘ VÀ ĐIỂM RỦI RO

### 11.1 Điểm kiểm soát chính

| # | Điểm kiểm soát                             | Người kiểm soát            | Rủi ro nếu thiếu                                  | Mức độ      |
| - | ---------------------------------------------- | ------------------------------ | ---------------------------------------------------- | -------------- |
| 1 | 1 HCV chỉ đi với 1 vendor                   | Chị Nguyên / Xuân / A Hiếu | Thanh toán nhầm vendor                             | 🔴 Cao         |
| 2 | Posting Date = Ngày NH cắt tiền             | A Hiếu                        | Sai kỳ kế toán, lệch sổ sách                   | 🔴 Cao         |
| 3 | Ghép PRS với PI trong Payment Journals       | Hệ thống NAV                 | Thanh toán trùng                                   | 🔴 Cao         |
| 4 | Xác minh thông tin tài khoản thụ hưởng  | A Hiếu                        | Chuyển tiền sai                                    | 🔴 Cao         |
| 5 | 3-way match: PO – Phiếu Nhập Kho – HĐGTGT | Chị Linh                      | Nhận hàng không đủ nhưng vẫn thanh toán đủ | 🟡 Trung bình |
| 6 | Phê duyệt 2 cấp (Chị Linh + Anh Nghĩa)    | Chị Linh, Anh Nghĩa          | Vượt quyền phán quyết                           | 🟡 Trung bình |
| 7 | Lưu chứng từ gốc tại Bộ PI (Chị Linh)   | Chị Linh                      | Mất hồ sơ kiểm toán                             | 🟡 Trung bình |
| 8 | Hạn mức tín dụng cập nhật tuần          | A Hiếu                        | Vay vượt hạn mức                                 | 🟡 Trung bình |

### 11.2 Rủi ro và đề xuất cải thiện

| Rủi ro                                            | Mức độ      | Đề xuất                                           |
| -------------------------------------------------- | -------------- | ---------------------------------------------------- |
| Nhập tay Posting Date có thể sai                | 🔴 Cao         | Tự động lấy ngày từ bank statement             |
| Kiểm tra lệnh NH từng cái thủ công           | 🟡 Trung bình | Upload batch file, hệ thống tự validate           |
| Thông tin NCC chưa có trong hệ thống          | 🟡 Trung bình | Yêu cầu NCC điền form chuẩn khi onboard         |
| Hồ sơ tái cấp hạn mức phụ thuộc thủ công | 🟡 Trung bình | Checklist chuẩn hóa hồ sơ theo từng ngân hàng |
| Không rõ quy trình loại AR intercompany        | 🟡 Trung bình | Lập SOP riêng cho giao dịch DO vay hộ MP3        |

---

## 12. DANH SÁCH NỘI DUNG CẦN XÁC NHẬN

| STT | Nội dung                                           | Trạng thái                    |
| --- | --------------------------------------------------- | ------------------------------- |
| 1   | Posting Date của Phiếu Chi = ngày NH cắt tiền  | ✅ Đã xác nhận              |
| 2   | 1 HCV không đi với 2 vendor                      | ✅ Đã xác nhận              |
| 3   | Bộ PI chứa toàn bộ hồ sơ gốc tại Chị Linh  | ✅ Đã xác nhận              |
| 4   | Giấy ĐNTT ≠ Phiếu Chi (2 chứng từ khác nhau) | ✅ Đã xác nhận              |
| 5   | Thanh toán công nợ T2–T4                        | ✅ Đã xác nhận              |
| 6   | HSBC là ngân hàng Trade Finance chính           | ✅ Đã xác nhận              |
| 7   | Lãi suất cập nhật theo tuần                    | ✅ Đã xác nhận              |
| 8   | DO vay hộ MP3 → loại AR mỗi tháng              | ✅ Đã xác nhận              |
| 9   | Quy trình upload file batch lên ngân hàng       | ⚠️ Cần xác nhận chi tiết  |
| 10  | Quy trình loại AR intercompany cụ thể           | ⚠️ Cần xác nhận chi tiết  |
| 11  | Financial Management module trên NAV               | ⚠️ Cần tìm hiểu hệ thống |
| 12  | Chuyển đổi khoản vay VND → USD                 | ⚠️ Cần xác nhận chi tiết  |
| 13  | Quy trình theo dõi và thanh toán lãi vay       | ⚠️ Cần xác nhận chi tiết  |
| 14  | Hạn mức tín dụng từng ngân hàng cụ thể     | ⚠️ Cần cập nhật số liệu  |
| 15  | Lộ trình đào tạo D1–D3, 4–6 (Excel, Math)    | ⚠️ Cần xác nhận            |

---

## PHỤ LỤC – THUẬT NGỮ

| Thuật ngữ | Tiếng Anh                         | Ý nghĩa                           |
| ----------- | ---------------------------------- | ----------------------------------- |
| PRS         | Purchase Request                   | Giấy đề nghị mua hàng          |
| PO          | Purchase Order                     | Đơn đặt hàng                   |
| PI          | Purchase Invoice / Package Invoice | Bộ chứng từ công nợ tổng hợp |
| ĐNTT       | —                                 | Giấy Đề Nghị Thanh Toán        |
| HCV         | —                                 | Hóa đơn / Chứng từ chi         |
| HĐGTGT     | —                                 | Hóa đơn Giá Trị Gia Tăng      |
| GRN         | Goods Receipt Note                 | Phiếu Nhập Kho                    |
| LC          | Letter of Credit                   | Thư tín dụng xuất khẩu         |
| DP          | Document of Payment                | Chứng từ thanh toán nhập khẩu  |
| AR          | Accounts Receivable                | Phải thu khách hàng              |
| AP          | Accounts Payable                   | Phải trả nhà cung cấp           |
| GL          | General Ledger                     | Sổ Cái                            |
| NCC         | —                                 | Nhà Cung Cấp                      |
| TBP         | —                                 | Trưởng Bộ Phận                  |
| NH          | —                                 | Ngân Hàng                         |
| NAV         | Microsoft Dynamics NAV             | Hệ thống ERP đang sử dụng      |

---

*Báo cáo này được tổng hợp từ ghi chú quy trình nội bộ, biên bản trao đổi nghiệp vụ trực tiếp và bản tổng hợp SOP. Mọi thay đổi về quy trình cần được cập nhật vào tài liệu này và thông báo cho các bên liên quan.*

**Phân loại thông tin:**

- `[CONFIRMED]` – Đã xác nhận từ nguồn tài liệu gốc
- `[INFERRED]` – Suy luận hợp lý dựa trên logic kế toán/ERP
- `[TO BE CONFIRMED]` – Chưa rõ, cần xác nhận thêm
- `[RECOMMENDATION]` – Đề xuất cải tiến quy trình
