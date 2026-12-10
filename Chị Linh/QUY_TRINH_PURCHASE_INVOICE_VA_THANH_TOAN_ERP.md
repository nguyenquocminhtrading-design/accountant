# TÀI LIỆU QUY TRÌNH KẾ TOÁN CÔNG NỢ & PURCHASE INVOICE – NAV ERP

> **Phiên bản:** 2.1 (Tập trung chuyên sâu nghiệp vụ thực thi)  
> **Người thực hiện chính:** Chị Linh – Kế toán Công nợ (Accounts Payable / Purchase Invoice)  
> **Công ty:** Dan On Foods / Dan-D Pak  
> **Năm ban hành:** 2025  
> **Mục tiêu:** Mô tả chi tiết nghiệp vụ kiểm tra đối chiếu chứng từ mua hàng (3-way match), phân loại chi phí/tài sản, nhập và ghi sổ Purchase Invoice (PI) trên hệ thống Microsoft Dynamics NAV, lập Giấy đề nghị thanh toán (ĐNTT), ma trận trách nhiệm RACI và điểm kiểm soát rủi ro.

---

## MỤC LỤC

1. [Tổng quan chức năng Kế toán Công nợ](#1-tổng-quan-chức-năng-kế-toán-công-nợ)
2. [Quy trình kiểm tra & đối chiếu chứng từ mua hàng (3-Way Match)](#2-quy-trình-kiểm-tra--đối-chiếu-chứng-từ-mua-hàng-3-way-match)
3. [Nghiệp vụ nhập Purchase Invoice & Phân loại chi phí / tài sản trên ERP NAV](#3-nghiệp-vụ-nhập-purchase-invoice--phân-loại-chi-phí--tài-sản-trên-erp-nav)
4. [Lập Giấy đề nghị thanh toán (ĐNTT) & Bàn giao thanh toán](#4-lập-giấy-đề-nghị-thanh-toán-đntt--bàn-giao-thanh-toán)
5. [Ma trận trách nhiệm (RACI Matrix) & Điểm kiểm soát rủi ro của PI](#5-ma-trận-trách-nhiệm-raci-matrix--điểm-kiểm-soát-rủi-ro-của-pi)
6. [Phụ lục thuật ngữ nghiệp vụ NAV ERP](#6-phụ-lục-thuật-ngữ-nghiệp-vụ-nav-erp)

---

## 1. TỔNG QUAN CHỨC NĂNG KẾ TOÁN CÔNG NỢ

### 1.1 Vị trí và phạm vi công việc của Chị Linh
Trong chu trình **Procure-to-Pay (P2P)** của Dan On Foods, Kế toán Công nợ (Chị Linh) giữ vai trò then chốt tại điểm giao thoa giữa hoạt động mua sắm hàng hóa/dịch vụ thực tế và ghi nhận nghĩa vụ tài chính trên hệ thống NAV ERP:

- **Tiếp nhận & kiểm soát chứng từ đầu vào:** Hóa đơn GTGT từ nhà cung cấp (NCC), Phiếu nhập kho từ Bộ phận Kho, Purchase Order (PO) từ Thu Mua, và Hợp đồng/Biên bản nghiệm thu từ các phòng ban yêu cầu.
- **Thực hiện đối chiếu 3 chiều (3-Way Match):** Đảm bảo sự khớp đúng tuyệt đối giữa Đơn đặt hàng (PO) – Phiếu nhập kho (GRN) – Hóa đơn tài chính.
- **Xác định bản chất giao dịch:** Phân loại chính xác giữa chi phí phát sinh trong kỳ, chi phí nguyên vật liệu/hàng hóa nhập kho, hay mua sắm tài sản cố định/công cụ dụng cụ.
- **Thiết lập mã hạch toán & tài sản trên NAV:** Lựa chọn đúng mã tài khoản chi phí hoặc tạo mã tài sản và gán mã phân bổ thời gian (ngắn hạn PRS vs dài hạn PRL).
- **Khởi tạo đề nghị thanh toán:** Lập Giấy Đề Nghị Thanh Toán (ĐNTT) trong Payment Journals theo lịch định kỳ T2–T4 và bàn giao hồ sơ sang bộ phận Kế toán Thanh toán (A Hiếu).

### 1.2 Các mối liên kết nghiệp vụ

| Đối tượng liên kết | Vai trò phối hợp trong quy trình của Chị Linh |
|---|---|
| **Bộ phận Thu Mua** | Cung cấp đơn đặt hàng Purchase Order (PO) đã được duyệt và hỗ trợ làm rõ sai lệch giá/số lượng với NCC. |
| **Bộ phận Kho** | Cung cấp Phiếu Nhập Kho (Goods Receipt Note – GRN x2 bản) có đầy đủ chữ ký xác nhận số lượng thực nhập. |
| **Phòng ban yêu cầu (PRS)** | Cung cấp Hợp đồng kinh tế, Biên bản nghiệm thu dịch vụ hoàn thành và hồ sơ giải trình chi phí. |
| **Nhà Cung Cấp (Vendor)** | Cung cấp Hóa đơn GTGT hợp pháp, bảng kê chi tiết và thông tin định danh/tài khoản ngân hàng. |
| **Kế toán Thanh toán (A Hiếu)** | Tiếp nhận Giấy ĐNTT và hồ sơ căn cứ chi tiền do Chị Linh bàn giao để thực hiện lập Phiếu chi và Lệnh thanh toán ngân hàng. |
| **Kiểm soát viên (Chị Nguyên / Chị Xuân)** | Rà soát tính hợp pháp, hợp lệ và đúng quy chế của bộ chứng từ trước khi phê duyệt chi. |
| **Cấp phê duyệt (Anh Nghĩa / TBP)** | Phê duyệt đơn đặt hàng PO và phê duyệt tờ trình thanh toán. |

---

## 2. QUY TRÌNH KIỂM TRA & ĐỐI CHIẾU CHỨNG TỪ MUA HÀNG (3-WAY MATCH)

### 2.1 Cơ chế kiểm tra 3 chiều (3-Way Matching)
Chị Linh là chốt chặn quan trọng nhất ngăn ngừa thất thoát tài chính thông qua việc đối chiếu khớp đúng 3 thành phần:
1. **Purchase Order (PO):** Hàng hóa/dịch vụ này có được đặt mua chính thức và phê duyệt bởi cấp thẩm quyền (Anh Nghĩa) không? Giá thỏa thuận là bao nhiêu?
2. **Goods Receipt Note (GRN):** Hàng hóa thực tế đã về kho của Dan On Foods chưa? Thủ kho đã kiểm đếm đủ số lượng, đạt quy cách chất lượng chưa?
3. **VAT Invoice (Hóa đơn GTGT):** Nhà cung cấp xuất hóa đơn có đúng số lượng đã nhận, đúng đơn giá đã thỏa thuận trên PO, và đúng thông tin pháp nhân công ty không?

### 2.2 Bảng Checklist 13 nội dung kiểm tra chứng từ PI chi tiết

| STT | Nội dung kiểm tra | Phương pháp kiểm tra cụ thể | Điều kiện đạt / Đầu ra chuẩn |
|---|---|---|---|
| 1 | **Nhà cung cấp (Vendor)** | Đối chiếu tên công ty, địa chỉ, mã số thuế (MST) trên hóa đơn GTGT với thông tin trên PO và hợp đồng | Thông tin pháp nhân NCC đồng nhất hoàn toàn |
| 2 | **Mã Vendor trên ERP** | Kiểm tra Vendor đã có mã định danh trên NAV chưa; nếu là NCC vãng lai thì áp dụng quy tắc mã chung | Chọn đúng mã Vendor theo phân quyền quản lý |
| 3 | **Số đơn hàng (PO No.)** | Kiểm tra số PO ghi chú trên hóa đơn/bộ hồ sơ đối chiếu với PO điện tử trên hệ thống | Số PO hợp lệ và trạng thái PO là Approved |
| 4 | **Đơn giá (Unit Price)** | So sánh đơn giá từng mã hàng trên hóa đơn với đơn giá đã duyệt trên PO | Đơn giá khớp 100% (mọi chênh lệch phải có duyệt phê duyệt) |
| 5 | **Số lượng (Quantity)** | Đối chiếu số lượng xuất trên hóa đơn với số lượng thực nhận trên Phiếu Nhập Kho (GRN) | Số lượng HĐ ≤ Số lượng thực nhập; không xuất vượt GRN |
| 6 | **Giá trị & Tiền thuế** | Kiểm tra phép nhân (Số lượng × Đơn giá), tiền thuế GTGT và tổng giá trị thanh toán | Khớp từng đồng, thuế suất GTGT đúng quy định |
| 7 | **Phí nhập kho đính kèm** | Kiểm tra các khoản phí vận chuyển, bốc xếp, lưu kho phát sinh kèm theo lô hàng | Có hóa đơn phí hợp pháp và đối chiếu với PO mua |
| 8 | **Phiếu Nhập Kho (GRN)** | Kiểm tra sự hiện diện của Phiếu Nhập Kho (2 bản) đối với mọi hàng hóa/nguyên vật liệu | **Bắt buộc có GRN** mới được ghi sổ hóa đơn hàng hóa |
| 9 | **Hợp đồng kinh tế** | Đối chiếu phạm vi hàng hóa/dịch vụ, tiến độ giao hàng và điều khoản thanh toán trong HĐ | Phù hợp với điều khoản trong hợp đồng đã ký |
| 10 | **Thời hạn thực hiện** | Kiểm tra ngày hoàn thành bàn giao dịch vụ/hàng hóa so với thời hạn thỏa thuận trong HĐ | Đúng thời hạn cam kết hoặc có phụ lục gia hạn |
| 11 | **Biên bản nghiệm thu** | Kiểm tra chữ ký xác nhận của đại diện Dan On Foods và NCC đối với các dịch vụ/hạng mục hoàn thành | Có biên bản nghiệm thu hợp lệ đối với dịch vụ bắt buộc |
| 12 | **Bản chất khoản mua** | Đánh giá khoản mua là Chi phí trong kỳ, Hàng tồn kho hay Tài sản cố định/CCDC | Xác định phân loại chính xác trước khi mở PI |
| 13 | **Tài khoản / Mã tài sản** | Xác định tài khoản chi phí tương ứng hoặc tạo mã tài sản kèm lịch phân bổ | Mã tài khoản hợp lệ hoặc mã tài sản được khởi tạo chuẩn |

### 2.3 Kiểm tra hợp đồng và điều kiện nghiệm thu
Đối với các hợp đồng dịch vụ, gia công, xây dựng, bảo trì máy móc thiết bị:
- **Rà soát điều khoản thanh toán:** Kiểm tra tỷ lệ thanh toán theo từng đợt (ví dụ: tạm ứng 30%, nghiệm thu đợt 1 thanh toán 40%, nghiệm thu quyết toán thanh toán 30%).
- **Kiểm tra biên bản nghiệm thu:** Biên bản phải có đầy đủ ngày nghiệm thu, nội dung công việc hoàn thành đạt yêu cầu kỹ thuật, chữ ký và con dấu của hai bên.
- **Nguyên tắc:** Không mặc định mọi hợp đồng đều phải có biên bản nghiệm thu, nhưng **bất kỳ hợp đồng nào có điều khoản ràng buộc nghiệm thu thì bắt buộc phải có biên bản mới được lập ĐNTT**.

---

## 3. NGHIỆP VỤ NHẬP PURCHASE INVOICE & PHÂN LOẠI CHI PHÍ / TÀI SẢN TRÊN ERP NAV

### 3.1 Phân loại 4 nhóm khoản mua hàng hóa & dịch vụ

| Nhóm khoản mua | Ví dụ thực tế tại Dan On Foods | Cách thức xử lý trên NAV ERP | Bộ chứng từ căn cứ |
|---|---|---|---|
| **Chi phí dịch vụ** | Cước vận chuyển, thuê ngoài, kiểm định chất lượng, dịch vụ IT | Ghi nhận trực tiếp vào chi phí phát sinh trong kỳ; xem xét mã tài khoản tương ứng (như TK 642 cho chi phí quản lý theo ghi chú nội bộ) | Hóa đơn GTGT, PO dịch vụ, Hợp đồng & Biên bản nghiệm thu |
| **Nguyên vật liệu / hàng hóa** | Hạt điều thô, hạnh nhân, bao bì đóng gói Dan-D Pak | Hạch toán vào tài khoản hàng tồn kho (TK 152, 156); liên kết trực tiếp với dòng chứng từ nhập kho | PO mua hàng, Hóa đơn GTGT, Phiếu Nhập Kho (GRN x2 bản) |
| **Mua sắm tài sản / CCDC** | Máy móc chế biến, băng chuyền đóng gói, máy tính văn phòng | **Bắt buộc tạo mã tài sản (Fixed Asset / CCDC)** trên hệ thống trước khi hạch toán; thiết lập kế hoạch phân bổ | Hóa đơn, PO, Biên bản bàn giao tài sản, Hồ sơ kỹ thuật |
| **Phí nhập kho & phụ phí** | Chi phí bốc dỡ cảng, phí hải quan, phí cẩu hàng | Ghi nhận bổ sung vào giá trị lô hàng nhập hoặc chi phí phát sinh tùy theo tính chất chi phí | PO phí, Hóa đơn phí, Chứng từ giao nhận liên quan |

> **Lưu ý nghiệp vụ tài khoản:** Mã tài khoản 642 được nêu trong ghi chú nội bộ dành cho chi phí quản lý phát sinh trong kỳ. Tuyệt đối không tự động gán mã 642 cho mọi dịch vụ hay nguyên vật liệu. Phải tuân thủ theo danh mục hệ thống tài khoản NAV của doanh nghiệp. `[CONFIRMED]`

### 3.2 Xử lý tài sản và quy tắc phân bổ (Mã PRS / PRL)
Khi khoản mua được xác định là tài sản hoặc công cụ dụng cụ cần theo dõi phân bổ:
1. Chị Linh tiến hành khởi tạo **Mã tài sản (Asset Code)** trên phân hệ Quản lý tài sản của NAV.
2. Căn cứ vào thời gian phân bổ dự kiến để thiết lập mã quy ước phân loại:

| Thời gian phân bổ | Mã quy ước nghiệp vụ | Hành động bắt buộc của Chị Linh |
|---|---|---|
| **Dưới 1 năm (< 1 năm)** | **PRS** | Tạo mã tài sản ngắn hạn / CCDC; thiết lập phân bổ đều trong năm tài chính. |
| **Trên 1 năm (> 1 năm)** | **PRL** | Tạo mã tài sản dài hạn / TSCĐ; thiết lập lịch trích khấu hao / phân bổ dài hạn trên ERP. |

> `[CẦN XÁC NHẬN]` Cần đối chiếu với Kế toán trưởng để chuẩn hóa ý nghĩa chính thức của PRS và PRL trên cấu hình NAV (mã nhóm tài sản, mã loại phân bổ hay quy ước định danh), tiêu chí ngưỡng giá trị phân định tài sản, và cách thức xử lý trường hợp đúng tròn 1 năm.

### 3.3 Quản lý nhà cung cấp không thường xuyên (Mã Vendor chung)
Trong thực tế phát sinh các nhà cung cấp nhỏ lẻ, dịch vụ phát sinh một lần:
- Theo thông tin nghiệp vụ, các nhà cung cấp không thường xuyên có thể được gom vào một **Mã Vendor dùng chung (Generic Vendor Code)** trên hệ thống NAV để giảm tải danh mục đối tượng.
- **Nguyên tắc kiểm soát bắt buộc:** Việc dùng mã Vendor chung **tuyệt đối không được làm mất dấu vết pháp lý** của từng NCC. Chị Linh phải:
  1. Thu thập và lưu trữ đầy đủ tên công ty, mã số thuế, địa chỉ thực tế của NCC trên bộ chứng từ gốc.
  2. Ghi chú rõ tên người thụ hưởng và số tài khoản ngân hàng thực tế của NCC trên tờ trình ĐNTT.
  3. Chỉ áp dụng mã chung cho những NCC đạt tiêu chí vãng lai theo quy chế kế toán nội bộ.

### 3.4 Ma trận quyết định xử lý Purchase Invoice (Decision Matrix)

```text
                                  BẮT ĐẦU XỬ LÝ PI
                                         │
                    ┌────────────────────┴────────────────────┐
           [Khoản mua có nhập kho?]                 [Dịch vụ hoặc Tài sản?]
                    │                                         │
         ┌──────────┴──────────┐                   ┌──────────┴──────────┐
       (CÓ)                  (KHÔNG)             (Tài sản)             (Dịch vụ)
         │                     │                   │                     │
 Bắt buộc kiểm tra      Chuyển sang phân     Khởi tạo Mã Tài Sản   Xác định đúng mã TK
 Phiếu Nhập Kho (GRN)   loại chi phí / TS     trên hệ thống NAV     chi phí phù hợp
         │                     │                   │                     │
 Số lượng HĐ ≤ GRN     Kiểm tra HĐ & Nghiệm  Gán mã phân bổ:       Kiểm tra Biên bản
        thực                   thu            <1 năm → PRS         Nghiệm thu (nếu HĐ
         │                     │              >1 năm → PRL          có điều khoản yêu cầu)
         └─────────────────────┼───────────────────┘                     │
                               │                                         │
                   [Kiểm tra Vendor trên ERP]                            │
                               │                                         │
               ┌───────────────┴───────────────┐                         │
          (Vendor thường)                 (Vendor vãng lai)              │
               │                               │                         │
     Chọn đúng mã Vendor             Kiểm tra điều kiện dùng             │
     định danh trên NAV               mã chung + Lưu MST/STK             │
               │                               │                         │
               └───────────────┬───────────────┘                         │
                               │                                         │
                    HOÀN TẤT NHẬP DÒNG PI & POSTING ◄────────────────────┘
                               │
                    LẬP GIẤY ĐỀ NGHỊ THANH TOÁN (ĐNTT)
```

---

## 4. LẬP GIẤY ĐỀ NGHỊ THANH TOÁN (ĐNTT) & BÀN GIAO THANH TOÁN

### 4.1 Phân biệt rõ ràng giữa Giấy ĐNTT và Phiếu Chi
Đây là hai chứng từ thuộc hai giai đoạn và hai người thực hiện hoàn toàn độc lập:

| Đặc điểm so sánh | Giấy Đề Nghị Thanh Toán (ĐNTT) | Phiếu Chi (Payment Voucher) |
|---|---|---|
| **Người lập** | **Chị Linh (Kế toán Công nợ)** | **A Hiếu (Kế toán Thanh toán)** |
| **Giai đoạn phát sinh** | Sau khi nhập và kiểm tra hoàn tất bộ PI | Sau khi Giấy ĐNTT được kiểm tra và duyệt chi |
| **Bản chất nghiệp vụ** | Đề xuất xin duyệt chi tiền cho công nợ đến hạn | Chứng từ kế toán thực tế xuất quỹ tiền mặt/ngân hàng |
| **Nơi lưu trữ gốc** | Lưu tại **Hồ sơ công nợ Chị Linh** | Lưu tại **Hồ sơ Phiếu chi của A Hiếu** |

> **Quy định kiểm soát:** Không bao giờ được nhầm lẫn giữa Giấy ĐNTT và Phiếu Chi. Giấy ĐNTT là căn cứ đầu vào để A Hiếu lập Phiếu Chi. `[CONFIRMED]`

### 4.2 Quy tắc ghép chứng từ trong Payment Journals
Trong phân hệ thanh toán của NAV ERP:
- Chị Linh thực hiện ghép: **Payment Request (Giấy ĐNTT) <—> Purchase Invoice (PI)**.
- **Quy tắc kiểm soát nghiêm ngặt 1:1:** Mỗi một Hóa đơn/chứng từ chi (HCV) **chỉ được phép ghép với duy nhất 1 Vendor**. Tuyệt đối không được phép 1 HCV đi với 2 Vendor khác nhau trên hệ thống. `[CONFIRMED]`

### 4.3 Lịch chuyển đề nghị thanh toán (Chu kỳ T2–T4)
- **Lịch thanh toán định kỳ:** Các khoản công nợ nhà cung cấp được thanh toán tập trung vào **Thứ Hai đến Thứ Tư (T2–T4)** hàng tuần. `[CONFIRMED]`
- **Chu kỳ lọc công nợ của Chị Linh:**
  - *Đợt 1:* Lọc các hóa đơn đến hạn từ đầu tháng đến ngày thanh toán định kỳ.
  - *Đợt 2:* Lọc các hóa đơn đến hạn từ sau ngày thanh toán đến cuối tháng.
- **Quy trình bàn giao hồ sơ:** Sau khi hoàn thiện Giấy ĐNTT, Chị Linh bàn giao hồ sơ cho Chị Nguyên/Chị Xuân kiểm tra, trình Anh Nghĩa ký duyệt trước khi chuyển giao cho A Hiếu làm lệnh chuyển tiền.

---

## 5. MA TRẬN TRÁCH NHIỆM (RACI MATRIX) & ĐIỂM KIỂM SOÁT RỦI RO CỦA PI

### 5.1 Ma trận trách nhiệm (RACI Matrix) chuyên biệt cho chu trình Công nợ & PI
*(Chú thích: **R** = Thực hiện chính; **A** = Phê duyệt / Chịu trách nhiệm cuối; **C** = Tham vấn / Cung cấp thông tin; **I** = Nhận thông tin)*

| Nghiệp vụ cụ thể | Phòng Ban | Thu Mua | Bộ Phận Kho | Chị Linh (AP) | Nguyên / Xuân | Anh Nghĩa | A Hiếu (Thanh toán) |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Khởi tạo nhu cầu mua (PRS) | **R** | — | — | — | — | **A** | — |
| Tạo đơn đặt hàng (PO) | — | **R** | — | — | — | **A** | — |
| Tiếp nhận hàng & Lập Phiếu Nhập Kho (GRN) | — | — | **R** | **I** | — | — | — |
| Tiếp nhận HĐGTGT & Tập hợp chứng từ | — | — | — | **R / A** | — | — | — |
| Đối chiếu 3 chiều (3-Way Match) | — | **C** | **C** | **R** | **C** | — | — |
| Phân loại chi phí / Tạo mã tài sản (PRS/PRL) | — | — | — | **R** | — | **A** | — |
| Ghi sổ Purchase Invoice trên NAV | — | — | — | **R / A** | — | — | **I** |
| Lập Giấy Đề Nghị Thanh Toán (ĐNTT) | — | — | — | **R** | **I** | — | — |
| Kiểm tra hồ sơ trước thanh toán | — | — | — | **I** | **R / A** | — | **I** |
| Phê duyệt đề nghị thanh toán | — | — | — | — | — | **R / A** | — |
| Bàn giao hồ sơ căn cứ chi tiền | — | — | — | **R** | — | — | **R (Tiếp nhận)** |

### 5.2 Bảng điểm kiểm soát then chốt của Chị Linh

| # | Điểm kiểm soát chốt chặn | Rủi ro nếu bỏ qua | Biện pháp kiểm soát bắt buộc | Mức độ |
|---|---|---|---|:---:|
| 1 | **3-Way Match: PO – GRN – HĐGTGT** | Thanh toán hàng chưa nhập, sai số lượng hoặc đơn giá | Đối chiếu khớp từng dòng chi tiết trước khi ghi sổ PI | 🔴 Cao |
| 2 | **1 HCV chỉ đi với 1 Vendor duy nhất** | Ghi nhận nhầm công nợ sang đối tác khác, sai lệch AP | Chặn trên ERP; kiểm soát thủ công khi ghép Payment Journal | 🔴 Cao |
| 3 | **Phiếu Nhập Kho (GRN x2) đối với hàng hóa** | Ghi nhận hóa đơn khống khi hàng chưa về kho | Bắt buộc đính kèm đủ 2 bản GRN có chữ ký thủ kho | 🔴 Cao |
| 4 | **Biên bản nghiệm thu với dịch vụ có hợp đồng** | Thanh toán dịch vụ chưa hoàn thành hoặc chưa đạt chuẩn | Rà soát điều khoản HĐ, bắt buộc có biên bản ký nhận | 🟡 Trung bình |
| 5 | **Phân loại Tài sản vs Chi phí (PRS / PRL)** | Sai bản chất tài sản trên Báo cáo tài chính, sai khấu hao | Kiểm tra thời gian phân bổ, tạo đúng mã tài sản NAV | 🟡 Trung bình |
| 6 | **Quản lý danh tính Vendor dùng chung** | Mất dấu vết NCC thực tế, rủi ro chuyển sai tài khoản | Lưu trữ MST, tên và STK thực tế trên tờ trình ĐNTT | 🟡 Trung bình |

### 5.3 Danh mục nội dung cần làm rõ với Kế toán trưởng về cấu hình ERP NAV

| STT | Nội dung cần xác nhận | Tác động nghiệp vụ trên hệ thống |
|---|---|---|
| 1 | **Phạm vi áp dụng tài khoản chi phí 642** | Chuẩn hóa danh mục tài khoản chi phí theo từng loại dịch vụ, tránh áp dụng một mã chung. |
| 2 | **Tài khoản ghi nhận NVL & hàng tồn kho** | Xác định tài khoản chi tiết (152, 156) và thiết lập định tuyến kho tự động trên NAV. |
| 3 | **Cách hạch toán phí nhập kho** | Xác nhận phí nhập kho được nhập gộp trên cùng PI hay tách PI riêng để phân bổ vào giá vốn lô hàng. |
| 4 | **Bản chất hệ thống của mã PRS và PRL** | Xác nhận PRS và PRL là mã loại tài sản, mã nhóm phân bổ hay quy ước mã hóa quy trình trên NAV. |
| 5 | **Trường hợp tài sản phân bổ đúng tròn 1 năm** | Quy định rõ trường hợp đúng 12 tháng áp dụng mã PRS hay PRL. |
| 6 | **Ngưỡng giá trị bắt buộc tạo mã tài sản** | Quy định mức giá trị tối thiểu (ví dụ: trên 30 triệu là TSCĐ, dưới 30 triệu là CCDC phân bổ). |
| 7 | **Quy định mã Vendor dùng chung** | Ban hành danh mục các trường hợp được phép dùng mã chung và quy trình kiểm soát tài khoản thụ hưởng. |
| 8 | **Quy trình ngoại lệ khi mua hàng không có PO** | Quy định rõ thẩm quyền phê duyệt đặc biệt và hồ sơ thay thế đối với các khoản chi khẩn cấp. |

---

## 6. PHỤ LỤC THUẬT NGỮ NGHIỆP VỤ NAV ERP

| Thuật ngữ | Tên tiếng Anh đầy đủ | Ý nghĩa nghiệp vụ trong chu trình Công nợ |
|:---:|---|---|
| **P2P** | Procure-to-Pay | Chu trình mua hàng từ khi đề xuất đến khi hoàn tất thanh toán |
| **PRS** | Purchase Request | Giấy đề nghị mua hàng do các phòng ban nội bộ khởi tạo |
| **PO** | Purchase Order | Đơn đặt hàng chính thức gửi cho Nhà cung cấp |
| **GRN** | Goods Receipt Note | Phiếu Nhập Kho xác nhận hàng hóa đã về kho thực tế |
| **PI** | Purchase Invoice / Package Invoice | Hóa đơn mua hàng / Bộ chứng từ công nợ tổng hợp |
| **ĐNTT** | Payment Request | Giấy Đề Nghị Thanh Toán do Chị Linh lập đề xuất chi tiền |
| **HCV** | Voucher / Invoice Receipt | Hóa đơn / Chứng từ chi được quản lý trong hệ thống ERP |
| **HĐGTGT** | Value Added Tax (VAT) Invoice | Hóa đơn Giá Trị Gia Tăng hợp pháp từ Nhà cung cấp |
| **AP** | Accounts Payable | Phân hệ Kế toán Công nợ phải trả Nhà cung cấp |
| **GL** | General Ledger | Sổ Cái Kế Toán tổng hợp |
| **NCC / Vendor** | Supplier / Vendor | Nhà Cung Cấp hàng hóa, dịch vụ cho doanh nghiệp |
| **3-Way Match** | Three-Way Matching | Nguyên tắc đối chiếu khớp đúng 3 chiều: PO – GRN – Invoice |
| **PRS (Asset)** | Short-term Allocation Code | Mã phân bổ tài sản ngắn hạn dưới 1 năm trên hệ thống |
| **PRL (Asset)** | Long-term Allocation Code | Mã phân bổ tài sản dài hạn trên 1 năm trên hệ thống |
| **NAV** | Microsoft Dynamics NAV | Hệ thống phần mềm ERP đang vận hành tại Dan On Foods |

---
*Tài liệu này được tinh chỉnh chuyên sâu dành riêng cho nghiệp vụ của Kế toán Công nợ (Chị Linh). Mọi điều chỉnh về luồng công việc hoặc cấu hình ERP cần được thông qua Kế toán trưởng trước khi ban hành chính thức.*
