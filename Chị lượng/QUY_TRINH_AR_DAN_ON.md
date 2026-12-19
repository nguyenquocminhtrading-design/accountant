# QUY TRÌNH KẾ TOÁN CÔNG NỢ PHẢI THU (AR) – DAN ON

> **Phiên bản:** 1.0  
> **Nguồn dữ liệu:** Transcript trao đổi nghiệp vụ AR và ghi chú bổ sung của người dùng  
> **Phạm vi:** Quy trình bán hàng nội địa, xuất khẩu, xuất hóa đơn, ghi nhận công nợ, thu tiền và theo dõi công nợ quá hạn  
> **Mục tiêu:** Hệ thống hóa luồng nghiệp vụ từ khi tiếp nhận PO/đơn hàng đến khi xuất hóa đơn, ghi nhận khoản phải thu, thu tiền và đối chiếu số dư công nợ.

> **Quy ước độ tin cậy**
> - `[CONFIRMED]`: Nội dung được nêu rõ trong transcript hoặc ghi chú bổ sung.
> - `[NOTE]`: Ghi chú diễn giải để người đọc hiểu quy trình; không phải quy định bổ sung.

---

## MỤC LỤC

1. [Tổng quan chức năng AR](#1-tổng-quan-chức-năng-ar)
2. [Kiến trúc quy trình End-to-End](#2-kiến-trúc-quy-trình-end-to-end)
3. [Quy trình bán hàng nội địa](#3-quy-trình-bán-hàng-nội-địa)
4. [Quy trình bán hàng xuất khẩu](#4-quy-trình-bán-hàng-xuất-khẩu)
5. [Xuất hóa đơn và ghi nhận công nợ](#5-xuất-hóa-đơn-và-ghi-nhận-công-nợ)
6. [Theo dõi và thu hồi công nợ phải thu](#6-theo-dõi-và-thu-hồi-công-nợ-phải-thu)
7. [Ghi nhận thu tiền và lập phiếu thu](#7-ghi-nhận-thu-tiền-và-lập-phiếu-thu)
8. [Theo dõi số dư và công nợ quá hạn](#8-theo-dõi-số-dư-và-công-nợ-quá-hạn)
9. [Chi phí liên quan đến bán hàng](#9-chi-phí-liên-quan-đến-bán-hàng)
10. [Phân công trách nhiệm](#10-phân-công-trách-nhiệm)
11. [Điểm kiểm soát và rủi ro](#11-điểm-kiểm-soát-và-rủi-ro)
12. [Thuật ngữ](#12-thuật-ngữ)

---

## 1. TỔNG QUAN CHỨC NĂNG AR

### 1.1. Phạm vi công việc

Bộ phận **Accounts Receivable (AR) – Kế toán công nợ phải thu** theo dõi các khoản khách hàng phải thanh toán phát sinh từ hoạt động bán hàng. Các công việc được đề cập trong buổi trao đổi gồm:

- Tiếp nhận thông tin đơn hàng và chứng từ bán hàng từ Sales hoặc bộ phận liên quan.
- Theo dõi quy trình từ PO (Purchase Order) đến SO (Sales Order), lịch giao hàng và chứng từ giao hàng.
- Lập hóa đơn bán hàng theo chứng từ phù hợp với từng loại giao dịch.
- Ghi nhận công nợ phải thu theo hóa đơn và điều khoản thanh toán trong hợp đồng.
- Theo dõi thời hạn thanh toán của từng khách hàng.
- Ghi nhận tiền khách hàng thanh toán, lựa chọn ngân hàng/loại tiền phù hợp và lập phiếu thu.
- Theo dõi công nợ chưa đến hạn và công nợ quá hạn.
- Đối chiếu các khoản phí, chiết khấu và chi phí liên quan đến bán hàng theo hợp đồng.

### 1.2. Các bên liên quan

| Bộ phận / Vai trò | Trách nhiệm được đề cập |
|---|---|
| **Sales** | Tiếp nhận PO/đơn hàng, tạo SO và phối hợp sắp xếp lịch giao hàng; tham gia làm việc với khách hàng. |
| **Kho** | Soạn và chuẩn bị hàng theo yêu cầu của từng khách hàng/siêu thị và lịch giao hàng. |
| **AR** | Xuất hóa đơn theo chứng từ, ghi nhận và theo dõi công nợ, ghi nhận thu tiền, lập phiếu thu, đối chiếu chi phí bán hàng. |
| **XNK** | Cung cấp/phối hợp chứng từ xuất khẩu; hỗ trợ thu hồi các khoản công nợ quá hạn theo trao đổi. |
| **Khách hàng** | Thanh toán theo thời hạn và điều kiện được quy định trong hợp đồng. |

---

## 2. KIẾN TRÚC QUY TRÌNH END-TO-END

### 2.1. Luồng bán hàng nội địa

```text
KHÁCH HÀNG GỬI PO / ĐƠN ĐẶT HÀNG
        ↓
SALES TIẾP NHẬN PO
        ↓
SALES TẠO SALES ORDER (SO)
        ↓
SẮP XẾP LỊCH GIAO HÀNG
        ↓
CHUYỂN THÔNG TIN ĐƠN HÀNG CHO KHO
        ↓
KHO SOẠN HÀNG THEO YÊU CẦU TỪNG KHÁCH HÀNG
        ↓
XÁC NHẬN HÀNG GIAO / CHỨNG TỪ GIAO HÀNG
        ↓
AR LẬP HÓA ĐƠN BÁN HÀNG
        ↓
GHI NHẬN CÔNG NỢ PHẢI THU
        ↓
THEO DÕI HẠN THANH TOÁN THEO HỢP ĐỒNG
        ↓
NHẬN TIỀN – GHI NHẬN THU TIỀN – LẬP PHIẾU THU
        ↓
ĐỐI CHIẾU VÀ CẬP NHẬT SỐ DƯ CÔNG NỢ
```

### 2.2. Luồng bán hàng xuất khẩu

```text
SALES / BỘ PHẬN LIÊN QUAN TIẾP NHẬN ĐƠN HÀNG
        ↓
GHI NHẬN THÔNG TIN SO, PO VÀ MÃ EXPORT
        ↓
BỘ PHẬN XNK THỰC HIỆN KHAI BÁO HẢI QUAN
        ↓
CHỜ TỜ KHAI XNK ĐƯỢC HOÀN TẤT / THÔNG QUAN
        ↓
AR CĂN CỨ TỜ KHAI VÀ THÔNG TIN ĐƠN HÀNG ĐỂ XUẤT HÓA ĐƠN
        ↓
XUẤT HÓA ĐƠN ĐIỆN TỬ QUA VIETTEL SALES INVOICE
        ↓
GHI NHẬN CÔNG NỢ PHẢI THU
        ↓
THEO DÕI THANH TOÁN VÀ THU HỒI CÔNG NỢ
```

> **Lưu ý:** Luồng xuất khẩu cần có tờ khai từ bộ phận XNK trước khi lập hóa đơn. Thời điểm xuất hóa đơn phải tuân thủ mốc thời gian được trao đổi tại Mục 4.2.

---

## 3. QUY TRÌNH BÁN HÀNG NỘI ĐỊA

### 3.1. Tiếp nhận đơn hàng và tạo SO

1. Khách hàng gửi PO/đơn đặt hàng.
2. Sales tiếp nhận thông tin đơn hàng.
3. Sales tạo **Sales Order (SO)** trên hệ thống.
4. Từ SO, Sales sắp xếp lịch giao hàng.
5. Thông tin đơn hàng và lịch giao được chuyển cho kho để chuẩn bị hàng.

`[CONFIRMED]` Theo transcript, luồng vận hành bắt đầu từ Sales nhận PO, tạo SO, sắp xếp lịch giao hàng rồi chuyển thông tin cho kho.

### 3.2. Soạn hàng và lập hóa đơn

1. Kho căn cứ lịch giao hàng và yêu cầu riêng của từng siêu thị/khách hàng để soạn hàng.
2. Hàng được chuẩn bị theo từng đơn.
3. AR căn cứ chứng từ/số liệu giao hàng được cung cấp để lập hóa đơn.
4. Hóa đơn được sử dụng làm căn cứ ghi nhận khoản phải thu từ khách hàng.

### 3.3. Đặc điểm bán hàng nội địa

- Dan On được mô tả là thực hiện hoạt động bán hàng nội địa.
- Đơn hàng nội địa được khởi tạo từ DO do Sales cung cấp/khởi tạo theo ghi chú bổ sung.
- Công nợ nội địa được theo dõi theo từng khách hàng và điều khoản hợp đồng.
- Việc thu hồi tiền khách hàng có thể do Sales hoặc bộ phận liên quan phối hợp thực hiện.

---

## 4. QUY TRÌNH BÁN HÀNG XUẤT KHẨU

### 4.1. Căn cứ lập hóa đơn

Đối với hàng xuất khẩu:

- Hóa đơn được lập căn cứ trên **tờ khai xuất nhập khẩu/hải quan** do bộ phận XNK thực hiện.
- Thông tin liên quan đến đơn hàng cần được đối chiếu gồm:
  - Khách hàng.
  - Sales Order (SO).
  - Mã Export.
  - Mã PO.
  - Tờ khai XNK/hải quan.
- AR phải chờ bộ phận XNK hoàn tất khai báo và cung cấp tờ khai trước khi thực hiện xuất hóa đơn.

`[CONFIRMED]` Theo ghi chú bổ sung, hóa đơn xuất khẩu dựa trên tờ khai XNK và thông tin khách hàng, SO, mã Export, mã PO.

### 4.2. Thời hạn xuất hóa đơn

Theo nội dung trao đổi trong transcript:

- Ngày trên tờ khai là căn cứ quan trọng để xác định thời điểm xuất hóa đơn.
- Người phụ trách lưu ý việc xuất hóa đơn chậm có thể dẫn đến rủi ro bị xử phạt.

### 4.3. Công cụ xuất hóa đơn

- Sử dụng phần mềm hóa đơn điện tử **Viettel – Sales Invoice** theo ghi chú bổ sung.
- Thông tin hóa đơn được lập dựa trên chứng từ XNK và thông tin đơn hàng.
- Sau khi xuất hóa đơn, AR ghi nhận công nợ phải thu tương ứng.

---

## 5. XUẤT HÓA ĐƠN VÀ GHI NHẬN CÔNG NỢ

### 5.1. Nguyên tắc ghi nhận

- Hóa đơn bán hàng là căn cứ ghi nhận khoản phải thu từ khách hàng.
- Công nợ được theo dõi theo từng khách hàng và từng hóa đơn.
- Thời hạn thanh toán được xác định theo điều khoản hợp đồng của từng khách hàng.
- Số dư công nợ phản ánh số tiền khách hàng còn phải thanh toán tại thời điểm tra cứu.

### 5.2. Điều khoản thanh toán

Thời hạn thanh toán được xác định theo điều khoản hợp đồng của từng khách hàng.

### 5.3. Thông tin cần theo dõi trên công nợ

| Trường thông tin | Ý nghĩa |
|---|---|
| Customer / Khách hàng | Đối tượng phải thanh toán |
| Invoice No. | Số hóa đơn phát sinh công nợ |
| Invoice Date | Ngày hóa đơn |
| Due Date | Ngày đến hạn thanh toán theo điều khoản |
| Original Amount | Giá trị công nợ phát sinh ban đầu |
| Amount Paid | Số tiền khách hàng đã thanh toán |
| Outstanding Balance | Số dư còn phải thu tại thời điểm tra cứu |
| Aging / Overdue | Tình trạng tuổi nợ hoặc quá hạn |

`[NOTE]` Các trường trên là danh sách thông tin quản trị công nợ nên theo dõi; transcript không xác nhận toàn bộ tên trường hiển thị trên màn hình phần mềm.

---

## 6. THEO DÕI VÀ THU HỒI CÔNG NỢ PHẢI THU

### 6.1. Theo dõi công nợ định kỳ

- AR theo dõi công nợ hằng tháng theo hợp đồng.
- Cần kiểm tra thời hạn thanh toán của từng khách hàng.
- Theo dõi các hóa đơn chưa đến hạn và các hóa đơn đã quá hạn.
- Khi khách hàng chưa thanh toán đúng hạn, bộ phận liên quan phối hợp nhắc nợ/thu hồi công nợ.

### 6.2. Phân công hỗ trợ thu hồi công nợ

Theo ghi chú bổ sung:

| Nhóm giao dịch | Bộ phận được đề cập trong việc thu hồi tiền |
|---|---|
| Hàng nội địa | Sales tham gia đòi/thu hồi tiền khách hàng |
| Hàng quốc tế / xuất khẩu | XNK tham gia đòi/thu hồi tiền khách hàng |
| Công nợ quá hạn | XNK hỗ trợ thu hồi các tài khoản quá hạn theo trao đổi |

### 6.3. Điều khoản thanh toán và rủi ro chậm trả

- Một số hợp đồng có điều khoản thanh toán hoặc điều khoản xử lý chậm trả riêng.
- Transcript ghi nhận có trường hợp khách hàng chậm thanh toán nhưng hợp đồng không có điều khoản phạt rõ ràng, khiến việc thu hồi công nợ khó khăn.
- Do đó, cần kiểm tra điều khoản thanh toán và điều khoản xử lý chậm trả ngay từ khi thiết lập hợp đồng.

---

## 7. GHI NHẬN THU TIỀN VÀ LẬP PHIẾU THU

### 7.1. Quy trình ghi nhận tiền khách hàng thanh toán

```text
KHÁCH HÀNG THỰC HIỆN THANH TOÁN
        ↓
AR KIỂM TRA SỐ TIỀN VÀ THÔNG TIN THANH TOÁN
        ↓
XÁC ĐỊNH LOẠI TIỀN / NGÂN HÀNG NHẬN TIỀN
        ↓
GHI NHẬN KHOẢN THU TRÊN HỆ THỐNG
        ↓
HỆ THỐNG TẠO / GHI NHẬN PHIẾU THU
        ↓
ĐỐI CHIẾU KHOẢN THU VỚI HÓA ĐƠN / CÔNG NỢ
        ↓
CẬP NHẬT SỐ DƯ CÔNG NỢ KHÁCH HÀNG
```

### 7.2. Loại tiền và ngân hàng

- Đối với khoản thu bằng USD hoặc VND, việc lựa chọn ngân hàng/loại tiền được thực hiện theo thông tin tài khoản nhận tiền và giao dịch thực tế.
- Sau khi nhập thông tin thu tiền trên hệ thống, hệ thống sẽ tạo/ghi nhận phiếu thu theo luồng thao tác được mô tả trong buổi hướng dẫn.

`[CONFIRMED]` Ghi chú bổ sung nêu việc chọn ngân hàng tùy theo khoản thu bằng USD hay VND, sau đó hệ thống tạo phiếu thu.

---

## 8. THEO DÕI SỐ DƯ VÀ CÔNG NỢ QUÁ HẠN

### 8.1. Ý nghĩa Balance

**Balance** được giải thích trong buổi trao đổi là **số dư nợ tại thời điểm hiện tại**.

- Balance không phải tổng giá trị hợp đồng.
- Balance thể hiện số tiền khách hàng còn nợ tại thời điểm xem báo cáo.
- Chi tiết công nợ có thể được xem theo từng hóa đơn.
- Báo cáo có thể phân loại khoản nợ chưa đến hạn và các khoản nợ theo nhóm thời gian.

### 8.2. Theo dõi tuổi nợ

Trong transcript có đề cập các mốc 15 ngày, 30 ngày và 60 ngày để theo dõi tình trạng công nợ. Cần căn cứ điều khoản hợp đồng và ngày đến hạn của từng hóa đơn để xác định tình trạng thực tế.

| Nhóm theo dõi | Diễn giải |
|---|---|
| Chưa đến hạn | Khoản phải thu chưa đến ngày thanh toán |
| Đến hạn | Khoản phải thu đến ngày thanh toán theo hợp đồng |
| Quá hạn | Khoản phải thu đã vượt ngày đến hạn |

### 8.3. Kiểm tra báo cáo công nợ

Khi kiểm tra báo cáo, cần phân biệt:

1. **Chi tiết theo hóa đơn:** Xác định hóa đơn nào phát sinh khoản phải thu, ngày hóa đơn và tình trạng thanh toán.
2. **Số dư công nợ (Balance):** Xác định tổng số tiền khách hàng còn nợ tại thời điểm hiện tại.
3. **Tình trạng quá hạn:** Xác định khoản nào đã vượt thời hạn thanh toán để phối hợp thu hồi.

---

## 9. CHI PHÍ LIÊN QUAN ĐẾN BÁN HÀNG

Ngoài việc ghi nhận công nợ từ hóa đơn bán hàng, AR còn thực hiện đối chiếu và nhập các khoản chi phí liên quan đến hoạt động bán hàng theo yêu cầu/chứng từ từ khách hàng.

Các khoản được nhắc đến trong transcript gồm:

- Phí trưng bày.
- Chiết khấu dựa trên doanh số.
- Phí giao hàng.
- Các khoản phí khác có liên quan đến điều khoản hợp đồng.

### 9.1. Nguyên tắc xử lý

- Kiểm tra hợp đồng và yêu cầu/chứng từ từ khách hàng.
- Đối chiếu khoản phí với điều khoản hoặc thỏa thuận bán hàng.
- Ghi nhận/nhập khoản phí theo quy trình nội bộ.
- Theo dõi ảnh hưởng của các khoản phí đến công nợ và số tiền thực thu.

---

## 10. PHÂN CÔNG TRÁCH NHIỆM

Bảng dưới đây tổng hợp trách nhiệm theo nội dung được đề cập; không thay thế ma trận phân quyền chính thức.

| Công việc | Sales | Kho | AR | XNK |
|---|---|---|---|---|
| Tiếp nhận PO/đơn hàng | R | — | I | C (nếu xuất khẩu) |
| Tạo SO | R | — | I | C (nếu xuất khẩu) |
| Sắp xếp lịch giao hàng | R | C | I | C (nếu xuất khẩu) |
| Soạn hàng theo đơn | I | R | — | — |
| Thực hiện khai báo/tờ khai xuất khẩu | C | — | I | R |
| Cung cấp tờ khai làm căn cứ xuất hóa đơn xuất khẩu | I | — | C | R |
| Lập hóa đơn bán hàng | I | Cung cấp thông tin giao hàng | R | C |
| Ghi nhận và theo dõi công nợ | I | — | R | C |
| Thu hồi tiền hàng nội địa | R/C | — | C | — |
| Thu hồi tiền hàng xuất khẩu | C | — | C | R/C |
| Hỗ trợ xử lý công nợ quá hạn | C | — | R/C | R/C |
| Ghi nhận tiền và lập phiếu thu | — | — | R | — |
| Đối chiếu phí bán hàng theo hợp đồng | C | — | R | C |

**Chú thích:** R = Thực hiện chính; A = Chịu trách nhiệm cuối cùng; C = Phối hợp/tham vấn; I = Được thông tin.  

---

## 11. ĐIỂM KIỂM SOÁT VÀ RỦI RO

| STT | Điểm kiểm soát | Rủi ro nếu không thực hiện |
|---|---|---|
| 1 | Đối chiếu PO, SO, mã Export và thông tin khách hàng trước khi lập hóa đơn | Xuất hóa đơn sai thông tin đơn hàng/khách hàng |
| 2 | Chỉ lập hóa đơn xuất khẩu sau khi nhận được tờ khai XNK phù hợp | Thiếu căn cứ chứng từ hoặc sai thời điểm lập hóa đơn |
| 3 | Theo dõi thời hạn xuất hóa đơn so với ngày thông quan | Xuất hóa đơn trễ, phát sinh rủi ro tuân thủ |
| 4 | Kiểm tra chứng từ giao hàng trước khi lập hóa đơn nội địa | Hóa đơn không khớp số lượng hàng giao |
| 5 | Kiểm tra điều khoản thanh toán của từng hợp đồng | Theo dõi sai hạn thanh toán, phân loại sai nợ quá hạn |
| 6 | Theo dõi Balance và chi tiết từng hóa đơn | Bỏ sót khoản phải thu hoặc không xác định được hóa đơn còn nợ |
| 7 | Đối chiếu khoản thu với hóa đơn/công nợ | Ghi nhận thu tiền sai khách hàng hoặc sai hóa đơn |
| 8 | Chọn đúng ngân hàng và loại tiền USD/VND | Sai thông tin thu tiền hoặc khó đối chiếu ngân hàng |
| 9 | Kiểm tra phí trưng bày, chiết khấu, phí giao hàng theo hợp đồng | Ghi nhận thiếu/sai chi phí liên quan đến bán hàng |
| 10 | Theo dõi và phối hợp xử lý công nợ quá hạn | Tăng thời gian thu hồi và rủi ro nợ khó đòi |

### 11.1. Các điểm cần lưu ý trong quản lý hợp đồng

- Điều khoản thanh toán nên được xác định rõ theo từng khách hàng.
- Các điều khoản phí trưng bày, chiết khấu doanh số và phí giao hàng cần có căn cứ đối chiếu.
- Trường hợp hợp đồng không quy định rõ chế tài chậm thanh toán, việc thu hồi công nợ có thể gặp khó khăn theo phản ánh trong transcript.

---

## 12. THUẬT NGỮ

| Thuật ngữ | Tiếng Anh / Viết tắt | Ý nghĩa |
|---|---|---|
| AR | Accounts Receivable | Kế toán công nợ phải thu |
| PO | Purchase Order | Đơn đặt hàng của khách hàng |
| SO | Sales Order | Đơn bán hàng được tạo từ thông tin đơn hàng |
| XNK | Xuất Nhập Khẩu | Bộ phận phụ trách nghiệp vụ xuất nhập khẩu |
| Export code | Mã Export | Mã liên quan đến đơn hàng xuất khẩu |
| Sales Invoice | Sales Invoice | Hóa đơn bán hàng |
| Balance | Outstanding Balance | Số dư nợ còn phải thu tại thời điểm hiện tại |
| Due Date | Due Date | Ngày đến hạn thanh toán |
| Aging | Accounts Receivable Aging | Báo cáo phân loại công nợ theo tuổi nợ |
| Overdue | Overdue Receivable | Khoản phải thu quá hạn |
| Collection | Debt Collection | Hoạt động thu hồi công nợ |
| Viettel Sales Invoice | — | Phần mềm hóa đơn điện tử được ghi nhận trong ghi chú bổ sung |
| USD | United States Dollar | Đô la Mỹ |
| VND | Vietnamese Dong | Đồng Việt Nam |

---

*Tài liệu được tổng hợp từ transcript trao đổi nghiệp vụ AR và các ghi chú bổ sung.*
