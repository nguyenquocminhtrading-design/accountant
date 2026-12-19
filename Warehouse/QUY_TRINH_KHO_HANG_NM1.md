# QUY TRÌNH TIẾP NHẬN, XỬ LÝ VÀ BẢO QUẢN NGUYÊN LIỆU – NHÀ MÁY 1 (NM1)

> **Phiên bản:** 1.0  
> **Bộ phận:** Kho hàng – Nhà máy 1 (NM1)  
> **Năm:** 2026  
> **Nguồn dữ liệu:** Ghi chú buổi hướng dẫn quy trình Kho hàng NM1 trong file `Kho hàng NM1 (1).docx`  
> **Phạm vi:** Tiếp nhận nguyên liệu nhập khẩu và trong nước; kiểm tra, cân, xử lý bất thường, xả hàng, bảo quản và điều phối nguyên liệu giữa các nhà máy.  
> **Mục tiêu:** Hệ thống hóa các bước nghiệp vụ kho và các điểm kiểm soát được ghi nhận trong buổi hướng dẫn.

> **Quy ước**
> - Nội dung dưới đây tổng hợp theo ghi chú buổi hướng dẫn.
> - Các điều kiện và lựa chọn xử lý được giữ theo mô tả nguồn; không suy diễn thành quy định chung ngoài phạm vi đã ghi nhận.

---

## MỤC LỤC

1. [Tổng quan hoạt động kho NM1](#1-tổng-quan-hoạt-động-kho-nm1)
2. [Luồng tiếp nhận và xử lý nguyên liệu](#2-luồng-tiếp-nhận-và-xử-lý-nguyên-liệu)
3. [Tiếp nhận hàng nhập khẩu và phiếu cân](#3-tiếp-nhận-hàng-nhập-khẩu-và-phiếu-cân)
4. [Kiểm tra QC và xử lý hàng bất thường](#4-kiểm-tra-qc-và-xử-lý-hàng-bất-thường)
5. [Xả hàng, bảo quản và điều phối sản xuất](#5-xả-hàng-bảo-quản-và-điều-phối-sản-xuất)
6. [Nhận hàng trong nước và chênh lệch số lượng](#6-nhận-hàng-trong-nước-và-chênh-lệch-số-lượng)
7. [Điều kiện kho và nhận diện nguyên liệu](#7-điều-kiện-kho-và-nhận-diện-nguyên-liệu)
8. [Vai trò phối hợp](#8-vai-trò-phối-hợp)
9. [Điểm kiểm soát và rủi ro](#9-điểm-kiểm-soát-và-rủi-ro)
10. [Thuật ngữ](#10-thuật-ngữ)

---

## 1. TỔNG QUAN HOẠT ĐỘNG KHO NM1

Kho tiếp nhận, kiểm đếm, cân, bảo quản và điều phối nguyên liệu phục vụ sản xuất tại NM1 và các nhà máy liên quan. Hàng có thể được đưa về NM1, NM2 hoặc NM3 tùy loại nguyên liệu, cách dỡ hàng, hướng xử lý và nhu cầu sản xuất.

### 1.1. Nguyên tắc tiếp nhận

- Mọi lô hàng đầu vào đều được QC kiểm tra; cách kiểm tra có thể thực hiện trực tiếp trên container hoặc lấy mẫu theo tỷ lệ và quy định QC.
- Khi có dấu hiệu bất thường, giữ nguyên hiện trường và dừng xử lý phần hàng bị ảnh hưởng để chờ hướng dẫn.
- Chỉ tiếp tục xử lý phần hàng còn lại khi QC xác nhận đạt.
- Thứ tự xả hàng được cân đối theo nhu cầu sản xuất và mức độ ưu tiên, nhằm hạn chế nguy cơ thiếu nguyên liệu làm gián đoạn máy móc hoặc dây chuyền.

### 1.2. Các bên liên quan

| Bộ phận / Vai trò | Trách nhiệm được ghi nhận |
|---|---|
| Kho | Tiếp nhận, chụp ảnh, kiểm đếm, cân, lập phiếu cân, xả và bảo quản nguyên liệu; phối hợp điều chuyển hàng. |
| QC | Kiểm tra chất lượng đầu vào, xác định phần hàng bị ảnh hưởng, thông báo kết quả và xác nhận hướng xử lý về mặt chất lượng. |
| XNK | Phối hợp xử lý sự cố hàng nhập khẩu và làm việc với bên thứ ba hoặc bảo hiểm khi cần. |
| Bộ phận mua hàng / thương mua | Trao đổi với nhà cung cấp; quyết định nhận hàng theo nhượng bộ hay trả hàng sau khi nhận kết quả QC; phối hợp xử lý dịch vụ bốc xếp. |
| Sản xuất và các nhà máy liên quan | Cung cấp nhu cầu, phối hợp lịch nhận, ưu tiên xả và điều phối nguyên liệu giữa các địa điểm. |
| Nhà cung cấp / tài xế | Cung cấp chứng từ hàng trong nước; xác nhận số lượng thực nhận khi giao thiếu. |

---

## 2. LUỒNG TIẾP NHẬN VÀ XỬ LÝ NGUYÊN LIỆU

### 2.1. Luồng hàng nhập khẩu

```text
NHẬN CONTAINER VÀ KIỂM TRA THÔNG TIN LÔ HÀNG
        ↓
CHỤP SEAL, CONTAINER VÀ TEM TRÊN BAO / THÙNG
        ↓
QC KIỂM TRA HÀNG ĐẦU VÀO
        ↓
KIỂM ĐẾM, GHI DẤU CÔNG VÀ LẬP PHIẾU CÂN
        ↓
ĐỐI CHIẾU SỐ LƯỢNG VỚI CHỨNG TỪ VÀ HỆ THỐNG
        ↓
XẢ HÀNG, ĐÓNG BAO / HÚT CHÂN KHÔNG HOẶC CHUYỂN XỬ LÝ
        ↓
BẢO QUẢN VÀ ĐIỀU PHỐI THEO NHU CẦU SẢN XUẤT
```

Khi phát hiện container hoặc hàng hóa bất thường, dừng bước dỡ hàng hoặc xử lý phần bị ảnh hưởng, cô lập nếu cần và chờ chỉ thị theo hướng dẫn tại Mục 4.

### 2.2. Luồng hàng trong nước

```text
NHẬN HÀNG KÈM BO, PHIẾU GIAO HÀNG VÀ HÓA ĐƠN
        ↓
QC GIỮ COA VÀ KIỂM TRA CHẤT LƯỢNG
        ↓
KHO KIỂM ĐẾM VÀ ĐỐI CHIẾU SỐ LƯỢNG THỰC NHẬN
        ↓
GHI NHẬN / XỬ LÝ CHÊNH LỆCH NẾU CÓ
        ↓
NHẬP, BẢO QUẢN VÀ CẤP NGUYÊN LIỆU THEO NHU CẦU
```

---

## 3. TIẾP NHẬN HÀNG NHẬP KHẨU VÀ PHIẾU CÂN

### 3.1. Ghi nhận tình trạng container và hàng hóa

Khi nhận hàng nhập khẩu, kho chụp ảnh để lưu lại tình trạng lô hàng:

- Chụp rõ toàn bộ seal và số seal.
- Chụp ảnh tổng thể container.
- Chụp tem trên từng bao hoặc thùng.
- Sau khi dỡ hàng, chụp container rỗng để xác nhận hàng đã được dỡ hết.

Sau khi kiểm đếm đạt, kho ghi dấu “công” cho hàng nhập khẩu và lập phiếu cân để xác nhận hàng về kho, đồng thời đối chiếu với hệ thống.

### 3.2. Mã lô nhập kho

Mã lô được mô tả gồm thông tin năm, ngày thứ tự trong năm, mã nhà cung cấp và thứ tự công trong cùng lô. Ví dụ trong ghi chú:

| Thành phần ví dụ | Diễn giải |
|---|---|
| Số đầu mã | Năm: năm 2025 bắt đầu bằng số 5; năm 2026 bắt đầu bằng số 6. |
| `338` | Ngày thứ 338 trong năm. |
| `58` | Mã nhà cung cấp. |
| `01` | Công thứ nhất trong lô. |

Ví dụ này giải thích cấu trúc được nêu trong buổi hướng dẫn; việc tạo mã cần đối chiếu quy tắc mã lô áp dụng cho giao dịch thực tế.

### 3.3. Nội dung phiếu cân

Phiếu cân hàng nhập khẩu ghi nhận các thông tin được nêu trong buổi hướng dẫn:

- Ngày nhập kho.
- Nhà cung cấp và mã nhà cung cấp.
- Số lô.
- Thời gian kiểm tra và cắt seal.
- Kết quả kiểm tra.
- Người thực hiện cắt seal.

Đối với hàng trong nước, ghi chú cho biết thường cần mặt trước và tổng cân phía sau.

---

## 4. KIỂM TRA QC VÀ XỬ LÝ HÀNG BẤT THƯỜNG

### 4.1. Kiểm tra chất lượng đầu vào

- QC kiểm tra tất cả hàng đầu vào.
- Việc kiểm tra có thể thực hiện ngay trên container hoặc bằng cách lấy mẫu ngẫu nhiên theo tỷ lệ và quy định QC.
- Với hàng cần xử lý gấp, QC kiểm tra cảm quan trước, bao gồm ngửi và nếm. Chỉ tiếp tục xả khi không có dấu hiệu bất thường.

### 4.2. Container hoặc lô hàng có dấu hiệu bất thường

Nếu container bị thủng, bị ướt, có kiến hoặc hàng có dấu hiệu bất thường:

1. Kho báo bộ phận phụ trách và dừng dỡ hàng; giữ nguyên hiện trường.
2. Các bên phụ trách phối hợp với XNK để làm việc với bên thứ ba hoặc bảo hiểm khi cần.
3. Chờ hướng dẫn trước khi tiếp tục xử lý.

Nếu chỉ một phần lô hàng có vấn đề:

- QC xác định và cô lập riêng phần bị ảnh hưởng.
- Dán tem hồng cho phần hàng cần cách ly.
- Thông tin được chuyển cho bộ phận mua hàng để làm việc với nhà cung cấp.
- Phần còn lại có thể tiếp tục xử lý nếu QC xác nhận đạt.

Nếu hàng xử lý gấp có mùi lạ hoặc dấu hiệu không đạt, phải cô lập và không tiếp tục xử lý chỉ vì nhu cầu sản xuất gấp.

### 4.3. Quyết định nhận hàng hay trả hàng

- QC thông báo lỗi và kết quả kiểm tra.
- Bộ phận mua hàng quyết định nhận hàng theo nhượng bộ hay trả hàng.
- Nếu hàng được nhận, kho tiếp tục xả, đóng bao và hút chân không theo hướng xử lý được ghi nhận.
- Nếu trả hàng, kho phối hợp thực hiện việc trả nhà cung cấp.

---

## 5. XẢ HÀNG, BẢO QUẢN VÀ ĐIỀU PHỐI SẢN XUẤT

### 5.1. Thứ tự xả và nhân công

- Kho sắp xếp thứ tự xả linh hoạt theo nhu cầu sản xuất và mức độ ưu tiên; không nhất thiết phải xử lý xong toàn bộ lô này mới chuyển sang lô khác.
- Việc sắp xếp cần hạn chế nguy cơ máy sản xuất dừng do thiếu nguyên liệu.
- Nhân công bốc xếp thuê ngoài được điều động theo nhu cầu và tính phí theo tấn; bộ phận phụ trách mua hàng xử lý thanh toán với nhà cung cấp dịch vụ.

### 5.2. Hướng xử lý sau khi xả

Tùy tình trạng hàng và nhu cầu sử dụng, nguyên liệu sau khi xả có thể:

- Được hút chân không để bảo quản.
- Được chuyển sang NM2 để lựa rồi mới hút chân không.
- Được chuyển giữa các nhà máy theo lịch sản xuất sau khi xả, hút chân không và kiểm tra.
- Được đưa ra ngoài hạ nhiệt trước khi vào máy sấy nếu nguyên liệu cần sấy.

Hạnh nhân, hạt dẻ và các loại hạt có nguy cơ phát sinh sâu hoặc gắt dầu được lưu ý cần xử lý bảo quản. Ghi chú nêu hạt điều phải qua khử trùng và chờ ít nhất 7 ngày mới được sử dụng.

Hồ đào và mắc ca thường nhập dạng thùng, sau đó được xả sang bao để đưa vào sản xuất. Thông thường không lựa; nếu QC phát hiện sót bỏ thì khiếu nại nhà cung cấp và lựa để sử dụng.

### 5.3. Điều phối giữa các nhà máy

- Hàng có thể được nhập về NM1, NM2 hoặc NM3 tùy nhu cầu, dạng hàng, cách dỡ và hướng xử lý; các bên liên quan trao đổi để cân đối lịch và khả năng tiếp nhận.
- Lịch hàng trong nước và hàng không ngoại quan cần được phối hợp để tránh tập trung quá nhiều chuyến trong cùng ngày so với khả năng dỡ và diện tích kho.
- Hàng sau khi lựa tại NM2 có thể ở lại để sấy hoặc chiên, chuyển về NM1 hoặc chuyển sang Dân Ưu, tùy lịch sản xuất và nhu cầu tại thời điểm đó.
- Điều, hạnh nhân, hồ đào, mắc ca và óc chó được ưu tiên xả theo nhu cầu sản xuất; thứ tự có thể thay đổi để tránh gián đoạn máy sấy hoặc dây chuyền đang chạy.

---

## 6. NHẬN HÀNG TRONG NƯỚC VÀ CHÊNH LỆCH SỐ LƯỢNG

### 6.1. Chứng từ nhận hàng

Hàng giao trong nước thường đi kèm:

- Đơn đặt hàng (BO).
- Phiếu giao hàng.
- Hóa đơn.
- COA do QC giữ để kiểm tra chất lượng.

### 6.2. Hàng giao thiếu hoặc dư

- Nếu nhà cung cấp giao thiếu, kho ghi số lượng thực nhận và yêu cầu tài xế xác nhận để làm căn cứ trao đổi với nhà cung cấp.
- Nếu giao dư tem hoặc khay với số lượng đáng kể, kho báo bộ phận mua hàng để tạo dòng hàng dư không có hóa đơn.
- Với số dư nhỏ như 2–3 cái, ghi chú cho biết có thể không nhận.
- Nếu cân thực tế lệch với chứng từ hải quan, số lượng nhập hệ thống cần khớp tờ khai; ghi chú nêu có thể điều chỉnh giao dịch nhập hoặc sửa tờ khai để bảo đảm khớp.

---

## 7. ĐIỀU KIỆN KHO VÀ NHẬN DIỆN NGUYÊN LIỆU

### 7.1. Điều kiện nhiệt độ và chuyển kho

| Khu vực / bước xử lý | Điều kiện được ghi nhận |
|---|---|
| Kho đông | Duy trì khoảng -15°C; ưu tiên mắc ca, hồ đào, óc chó và hàng có nguy cơ gắt dầu hoặc phát sinh sâu. |
| Rã đông | Chuyển lần lượt từ -15°C sang kho dưới 10°C rồi mới ra kho thường để tránh sốc nhiệt. |
| Kho chờ sử dụng | Kho dưới 20°C được dùng cho hàng đang chờ sử dụng. |
| Trước khi sấy | Hàng cần sấy phải được hạ nhiệt bên ngoài kho trước khi đưa vào máy sấy. |

### 7.2. Nhận diện và phân khu

- Bao màu kem là bán thành phẩm đã chiên, sấy; bao màu trắng là nguyên liệu thô.
- Hai loại cần được phân khu, không để xen lẫn. Ghi chú cho biết diện tích kho hiện còn hạn chế nên việc bố trí chưa hoàn toàn đáp ứng yêu cầu này.
- Thẻ kho đổi màu theo từng tháng.
- Navision thể hiện thông tin nguyên liệu có hoặc không có chất gây dị ứng theo danh mục do ISO và QC ban hành; đậu phộng là nguyên liệu dị ứng cần đặc biệt lưu ý.

---

## 8. VAI TRÒ PHỐI HỢP

| Công việc | Kho | QC | XNK | Mua hàng / thương mua | Sản xuất / nhà máy liên quan |
|---|---|---|---|---|---|
| Tiếp nhận, chụp ảnh, kiểm đếm và cân hàng | Thực hiện | Phối hợp kiểm tra | — | — | Cung cấp nhu cầu nhận |
| Kiểm tra chất lượng và xác định hàng bị ảnh hưởng | Phối hợp | Thực hiện | — | Nhận kết quả | — |
| Xử lý sự cố hàng nhập khẩu | Giữ hiện trường, dừng xử lý | Đánh giá chất lượng | Phối hợp làm việc với bên liên quan | Phối hợp khi cần | — |
| Quyết định nhận theo nhượng bộ hoặc trả hàng | Phối hợp thực hiện | Báo lỗi, kết quả | Phối hợp khi cần | Quyết định | — |
| Điều phối lịch nhận, thứ tự xả và nơi xử lý | Phối hợp | — | Phối hợp khi cần | Phối hợp lịch hàng | Cung cấp nhu cầu sản xuất |
| Xử lý thiếu / dư hàng trong nước | Ghi nhận số thực nhận, phối hợp tài xế | Giữ COA và kiểm tra chất lượng | — | Trao đổi với nhà cung cấp | — |
| Bảo quản và chuyển nguyên liệu | Thực hiện | Kiểm tra theo quy trình QC | — | — | Phối hợp lịch sử dụng |

Bảng trên tổng hợp các vai trò được nhắc trong ghi chú hướng dẫn; không thay thế ma trận phân quyền chính thức của doanh nghiệp.

---

## 9. ĐIỂM KIỂM SOÁT VÀ RỦI RO

| STT | Điểm kiểm soát | Rủi ro nếu không thực hiện |
|---|---|---|
| 1 | Chụp seal, container, tem bao/thùng và container rỗng sau khi dỡ | Thiếu căn cứ đối chiếu tình trạng hàng và việc dỡ hàng |
| 2 | QC kiểm tra mọi lô đầu vào theo phương thức phù hợp | Hàng bất thường có thể được đưa vào xử lý hoặc sản xuất |
| 3 | Dừng xử lý, giữ hiện trường và cô lập phần hàng có vấn đề | Tình trạng bất thường có thể lan rộng hoặc mất dấu vết |
| 4 | Ghi số lượng thực nhận và lấy xác nhận của tài xế khi giao thiếu | Thiếu căn cứ làm việc với nhà cung cấp |
| 5 | Đối chiếu lượng nhập hệ thống với tờ khai khi cân lệch | Số liệu hàng nhập không khớp chứng từ hải quan |
| 6 | Phân khu bán thành phẩm và nguyên liệu thô | Nguy cơ để lẫn hai nhóm nguyên liệu |
| 7 | Tuân thủ trình tự nhiệt độ khi rã đông và hạ nhiệt trước khi sấy | Nguyên liệu có thể bị sốc nhiệt hoặc xử lý không đúng điều kiện được hướng dẫn |
| 8 | Theo dõi thông tin chất gây dị ứng và lưu ý đậu phộng | Có thể bỏ sót thông tin dị ứng khi bảo quản hoặc sử dụng |
| 9 | Phối hợp lịch nhận và thứ tự xả theo khả năng kho, nhu cầu sản xuất | Quá tải khu vực dỡ hàng hoặc thiếu nguyên liệu làm gián đoạn sản xuất |

---

## 10. THUẬT NGỮ

| Thuật ngữ | Ý nghĩa |
|---|---|
| NM1 / NM2 / NM3 | Nhà máy 1 / Nhà máy 2 / Nhà máy 3 |
| QC | Bộ phận kiểm tra chất lượng |
| BO | Đơn đặt hàng được nhắc đến trong ghi chú nhận hàng trong nước |
| COA | Chứng từ chất lượng do QC giữ để kiểm tra theo ghi chú |
| Navision | Hệ thống thể hiện thông tin nguyên liệu có hoặc không có chất gây dị ứng |
| Công | Lần / thứ tự công trong cùng lô hàng, theo ví dụ mã lô trong buổi hướng dẫn |

---

*Báo cáo được tổng hợp từ ghi chú buổi hướng dẫn Kho hàng NM1; các tình huống và điều kiện xử lý được trình bày theo nội dung nguồn.*
