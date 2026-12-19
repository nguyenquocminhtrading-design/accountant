# QUY TRÌNH SẢN XUẤT NHÀ MÁY – WORKFLOW CHUẨN HÓA

> **Nguồn:** transcript buổi đi thực tế nhà máy (chị Chung hướng dẫn 2 bạn làm báo cáo, có anh Quân, anh Vương đi cùng), thời lượng ~41 phút.
> **Lưu ý quan trọng:** transcript là bản tự động chuyển giọng nói, có rất nhiều lỗi phiên âm. Các thuật ngữ đã được **suy luận và chuẩn hóa** (xem [Phụ lục A](#phụ-lục-a--bảng-chuẩn-hóa-thuật-ngữ-phiên-âm)). Những chỗ **không chắc chắn** được đánh dấu ⚠️ và liệt kê ở [Phụ lục B](#phụ-lục-b--các-điểm-chưa-rõ-cần-xác-nhận). Mốc `[mm:ss]` là vị trí trong transcript để đối chiếu.
> **Ghi chú của người hướng dẫn:** chị Chung yêu cầu báo cáo phải gửi lại cho chị duyệt trước khi gửi đi; phần nào chị thấy không nên báo cáo thì sẽ được bỏ ra `[16:08–16:40]`.

---

## 1. TỔNG QUAN

### 1.1. Phạm vi
Mô tả quy trình đang chạy ở **Nhà máy 1** (khu vực tham quan chính), gồm: sấy hạt → (tạo hỗn hợp theo tỷ lệ) → chiết rót vào hũ → xả nitơ → đậy nắp/dán màng bạc → in/dán tem → xoay tem → xếp tray → robot xếp pallet → kho. Kèm quy trình phụ trợ: sản xuất phôi/nắp nhựa, thổi hũ, và thông tin về Nhà máy 2, 3.

### 1.2. Các nhà máy được nhắc đến

| Nhà máy | Nội dung nhắc đến | Mốc |
|---|---|---|
| **Nhà máy 1** | Khu vực tham quan: sấy hạt, chiết hũ, đóng nắp, xếp pallet, làm phôi/nắp | toàn bộ buổi |
| **Nhà máy 2** | Nấu kẹo, lăn bột; có đóng gói nhưng chủ yếu **đóng phim ron** (film cuộn tạo túi kiểu snack); có **3 máy đóng túi zip** giống bên Nhà máy 1; **1–2 máy đóng hạt dẻ "1913" của Sam**; làm nhiều hàng **thủ công, nhỏ lẻ**. Lúc tham quan (hơn 10h) công nhân đã đi ăn cơm nên không xem được. | `[39:26–40:23]` |
| **Nhà máy 3** | Chỉ nhắc: máy thổi bụi ở cửa vào **thổi mạnh hơn** Nhà máy 1 | `[09:47]` |

### 1.3. Sơ đồ tổng thể

```mermaid
flowchart TD
    A[Sơ chế - bên chị Hậu<br/>Nhận NL, lựa, phân loại, Xray NL] --> B[Sấy hạt - 7 máy]
    B --> B1{Có muối?}
    B1 -- Không muối --> B3[Sấy]
    B1 -- Có muối --> B2[Pha dung dịch muối<br/>2 bồn → phun tự động → trộn áo đều] --> B3
    B3 --> C{Đạt chuẩn?}
    C -- Không đạt độ giòn --> B3
    C -- Không đạt màu/hạt xấu --> C1[Chuyển mục đích sử dụng<br/>khách khác / hạ code / làm bột]
    C -- Đạt --> D[Lựa tạp chất, Xray thành phẩm]
    D --> E[Nhân viên qua air shower<br/>vào khu chiết rót]
    E --> F[Phối hỗn hợp theo tỷ lệ cài đặt<br/>→ chiết vào hũ]
    F --> G[Vệ sinh hũ → xả nitơ → đậy nắp có màng bạc]
    G --> H[Hàn/siêu màng bạc + kiểm tra điểm nóng]
    H --> I[In date / dán tem]
    I --> J[Xoay hũ: tem chính ra ngoài ≥50%]
    J --> K[Máy xếp tray + dán băng keo / ráp góc]
    K --> L[Robot xếp pallet]
    L --> M[Kho / giao khách]
    P[Hạt nhựa → sấy → ép phôi + nắp] --> Q[Thổi phôi thành hũ] --> F
    P --> G
```

---

## 2. VAI TRÒ / NGƯỜI LIÊN QUAN

| Người / Bộ phận | Vai trò được nhắc đến | Mốc |
|---|---|---|
| **Chị Chung** | Người dẫn tham quan, phụ trách khâu **sấy** (nhận hàng đã sơ chế để sấy), nắm tình hình sản xuất, điều tra/giải trình hao hụt; đi xuống xưởng khoảng 1–2 lần/ngày (1 lần là nhiều); thường xuyên tăng ca đêm khi đơn gấp | `[38:51–39:01]`, `[35:09–35:35]`, `[40:55–41:25]` |
| **Chị Hậu** | Phụ trách **sơ chế** (nhận nguyên liệu, lựa, phân loại, Xray nguyên liệu); là người hỏi để biết số pallet/container 20ft–40ft | `[38:51]`, `[21:13]` |
| **Anh Trí** | Cung cấp số **công suất máy bình quân** (tính theo quý/năm) – là số chuẩn để dùng trong báo cáo | `[07:07–07:16]` |
| **Bé Linh** | Kế toán: khi lô có hao hụt vượt định mức, chị Chung phải giải trình với bằng chứng | `[05:45]` |
| **Anh Hên / Anh Danh** | Bên bảo trì: nắm kế hoạch bảo trì tổng thể 1 năm cho tất cả máy | `[28:19–28:24]` |
| **2 nhân viên kiểm màng bạc** | Đứng cuối đường hàn nắp: kiểm màng bạc không bung/cháy, kiểm tem (đủ/đúng/sai), kiểm date in trên hũ, xoay lại hũ cho đúng chiều | `[25:52–26:31]` |
| **Nhân viên xoay tem** | Xoay hũ để tem chính hướng ra ngoài trước khi lên robot | `[19:00]`, `[23:33–23:47]` |
| **Nhân viên đứng cuối chuyền (gỡ tem / soát nắp)** | Soát lại nắp/tem; nhắc nhở bạn làm nắp khi phát hiện lỗi | `[36:35–36:52]` |
| **Nhân viên thay thế khi robot/máy lỗi** | Bảo trì chuyền xuống xử lý, thay phụ tùng ngay | `[25:03]` |

---

## 3. QUY TRÌNH CHI TIẾT THEO CÔNG ĐOẠN

### CÔNG ĐOẠN 0 – SƠ CHẾ NGUYÊN LIỆU (đầu nguồn, bên chị Hậu)

- Nhận nguyên liệu đầu vào, **lựa, phân loại**, **Xray nguyên liệu**, kiểm màu – **đều do bên chị Hậu** `[39:05–39:16]`.
- Bên chị Chung **chỉ Xray thành phẩm** để kiểm tra lại `[39:16–39:19]`.
- Chị Chung nhận hàng sau sơ chế để **chuyên sấy** `[38:54–39:01]`.

---

### CÔNG ĐOẠN 1 – SẤY HẠT

#### 1.1. Thiết bị & chủng loại
- Có **7 máy sấy** `[00:03–00:10]`.
- Các loại hạt có công suất lớn chạy trên các máy này: **hạt điều, hạnh nhân, mắc ca, hồ đào** `[00:13–00:34]`.
- **Hạt dẻ** không được tính trong nhóm 7 máy này (⚠️ transcript chỉ nói chung chung là để chỗ khác) `[00:21]`.
- **2 máy bên này** có thể sấy **cả hạnh nhân và điều**; **có muối / không muối** đều chạy được trên các máy này `[00:34–00:43]`.

#### 1.2. Nhánh KHÔNG MUỐI
1. Lấy nguyên liệu lên máy.
2. Đưa đi sấy `[00:43]`.

#### 1.3. Nhánh CÓ MUỐI
1. **Pha dung dịch muối** – dùng **2 bồn nước** để pha (pha trước khi chạy) `[00:43–01:51]`.
2. Dung dịch muối được **máy phun tự động** (con người không phun tay) `[01:11]`.
3. Muối chảy dài vào trong, rồi **trộn liên tục** để muối **áo đều lên bề mặt hạt** `[01:27–01:33]`.
4. Hạt **tự động chạy lên**, đi cắt liệu vào máy **sấy** `[01:35]`.

#### 1.4. Thông số kiểm soát
| Thông số | Giá trị | Ghi chú | Mốc |
|---|---|---|---|
| **Độ ẩm nguyên liệu đầu vào** | Chuẩn khống chế **5,5%** | Có lô cao hơn, ví dụ **6%** → hao hụt ẩm nhiều hơn | `[02:34]` |
| **Độ ẩm thành phẩm sau sấy** | Dao động **1,8 – 2,5%** (chị nói chưa nhớ chuẩn xác) | **2,5% là mức tối đa**; thực tế thường chỉnh **1,8 / 1,9 / 2,0**, không chỉnh lên 2,5 | `[02:34–03:04]` |
| **Dao động "3% trở lên"** | ⚠️ Chưa rõ áp cho thông số nào (câu hỏi ở đoạn muối); chị trả lời: *"không nói là maximum, chỉ nói là pha thôi"* | Xem Phụ lục B | `[02:14–02:32]` |
| **Hao hụt sấy bình thường** | **~3%** | Hàng đẹp, đầu vào khô: có thể chỉ **~2,5%** | `[07:28–07:35]` |
| **Công suất 1 ca (12 giờ)** | Hạnh nhân ~**8–9 tấn**; điều ~**8 tấn** (có lúc 7,x tấn hoặc 6 tấn) | Hàng đẹp chạy được nhiều; hàng mềm/xấu thì thấp (ví dụ sấy bã hạnh nhân loại mềm chỉ 7–8 tấn) | `[06:21–06:55]` |
| **Số dùng cho báo cáo** | Lấy **công suất bình quân của anh Trí** (cả quý/cả năm), **không lấy số chị Chung đọc miệng** | Chị Chung sẽ về lấy số chuẩn gửi sau | `[06:41–07:16]` |

#### 1.5. Yếu tố ảnh hưởng đến hao hụt & điều chỉnh
- **Độ ẩm đầu vào cao** → hao hụt ẩm tăng.
- **Lô sấy dưới độ ẩm chuẩn** (hiện nhiều lô như vậy) → thêm một phần hao hụt `[03:17–03:29]`.
- **Sấy quá khô** xảy ra khi hàng **độ giòn không tốt** → bắt buộc cân chỉnh lại `[03:30–03:41]`.
- **Hạt dẻ (sấy cho xanh):** thường hao hụt nhiều, nhưng gần đây **tăng tỷ lệ muối** thì hao hụt **giảm còn ~2,5%**. Lý do: lượng muối bám trên hạt nhiều hơn nên trọng lượng tăng (không phải do độ ẩm). Đảm bảo độ mặn khi ăn cũng là mục đích tăng muối `[07:35–08:12]`.
- Các máy này **mới chạy thử, mới chỉnh lại**, nên chưa ra được số liệu chính thức; chị chưa chạy thử xong `[08:17–08:25]`.

#### 1.6. Xử lý khi sản phẩm KHÔNG ĐẠT (điểm rẽ nhánh)

| Lỗi | Hướng xử lý | Mốc |
|---|---|---|
| **Không đạt độ giòn** | **Sấy lại** | `[03:55–03:59]` |
| **Không đồng màu, hạt xấu** | **Chuyển mục đích sử dụng**: chuyển cho khách hàng khác | `[04:00–04:08]` |
| Ví dụ: hàng dự định vào **hũ 1.1** (đứng riêng, bắt buộc **chuẩn Code B**) nhưng **lẫn xấu nhiều** | Hạ chuẩn: chuyển sang ⚠️ "mít đít" (có thể là *mix*) → vào **chuẩn Code C** | `[04:08–04:22]` |
| **Cục (vón cục)** mà kho không lấy hết | Không trực tiếp dùng, **chuyển mục đích → làm bột** | `[05:13–05:25]` |

> Chị Chung nhấn mạnh: *"Linh hoạt trong sản xuất"* – chuyển mục đích sử dụng là chuyện thường `[04:23–04:29]`.

#### 1.7. Hao hụt & kiểm soát định mức
1. **Công đoạn lựa** (sau sấy) cam kết chỉ **lựa tạp chất**, nhưng thực tế hàng nhiều khuyết tật: có ngày lựa ra **7–8 kg hoặc 8–9 kg** `[04:41–04:54]`.
2. Hao hụt phát sinh → ⚠️ có đề cập chuyện **hao hụt tăng thêm thì tính tiền thêm ở công đoạn sau** (ý không rõ) `[04:54–05:03]`.
3. **Cục** phát sinh nhiều → hao hụt ở công đoạn này tính vào hao hụt; **đầu dưới (công đoạn sau) cũng phát sinh thêm nếu nhiều cục** `[05:26–05:38]`.
4. **Khi lô có hao hụt vượt định mức:** Kế toán (bé Linh) yêu cầu → chị Chung **điều tra → giải trình** kèm **bằng chứng** về nguyên nhân phát sinh `[05:45–06:03]`.

---

### CÔNG ĐOẠN 2 – QUA KHU VỰC THỔI BỤI (AIR SHOWER) TRƯỚC KHI VÀO XƯỞNG

- **Bắt buộc** đi qua các buồng đứng thổi bụi trước khi xuống xưởng `[09:53–09:56]`.
- Mục đích: thổi bụi, sợi tóc... dính trên áo; đứng **ngay các lỗ thổi**, thổi lại lần nữa `[09:27–09:36]`.
- Máy ở Nhà máy 1 thổi **không mạnh**; Nhà máy 3 thổi mạnh hơn `[09:47]`.

---

### CÔNG ĐOẠN 3 – CHIẾT RÓT VÀO HŨ (TẠO "TỔ HỢP")

> ⚠️ Đoạn `[08:40–12:00]` transcript rất lộn xộn. Phần dưới chỉ ghi những gì rút ra được.

1. Thành phẩm sau sấy được đưa tới khu chiết; ví dụ trong buổi xem có **mắc ca** và **hạt dẻ** `[10:56]`.
2. Các loại hạt được **phối thành "tổ hợp"** (hỗn hợp) theo **tỷ lệ cài đặt sẵn** trên máy; hỗn hợp tự động vào **một hũ** `[12:10–12:21]`.
   - Ví dụ nhắc: hạnh nhân khoảng **30%** (⚠️ chị không nhớ chính xác, phải đối chiếu lại tài liệu) `[12:22–12:29]`.
3. Hũ ra khỏi máy chiết → **vệ sinh lại hũ** → **xả nitơ** → **đậy nắp** `[12:30–12:38]`.

#### Xả nitơ (thay cho gói hút ẩm)
- Nitơ dùng để **đẩy oxy trong hũ ra**, bảo quản sản phẩm `[12:40–12:44]`.
- **Không dùng gói hút ẩm**; gói hút ẩm gây ô nhiễm môi trường, còn đẩy nitơ thì không `[12:47–13:00]`.
- **Hướng dẫn người dùng:** sau khi mở nắp, phải **bảo quản nơi mát** (⚠️ có thể là ngăn mát), nếu để ngoài sẽ nhanh hỏng; với gói hút ẩm thì thời gian giữ được lâu hơn / khác nhau `[13:04–13:18]`.

#### Cung cấp nitơ – tình trạng thiết bị
- **Bình/bồn chứa không đủ công suất.** Đã mua bồn mới nhưng **chưa có thời gian ngưng máy để thay** `[16:58–17:04]`.
- **Giải pháp tạm:** thỉnh thoảng nhân viên phải **xả (dạng nước/lỏng) ra để đẩy khí qua**, dùng **khí thừa** tăng áp suất sang bên kia `[17:04–17:20]`. (⚠️ chuyển ngữ không chắc)

---

### CÔNG ĐOẠN 4 – ĐẬY NẮP, HÀN MÀNG BẠC, KIỂM TRA

#### 4.1. Nắp
- **Nắp đã được tráng/lót màng bạc sẵn** (nắp nằm ở khu bên kia) `[14:09–14:18]`.
- Nắp được đổ vào phễu cấp nắp; máy **cắt/gài nắp tự động** `[28:35–28:42]`, `[27:20]`.
- Mỗi máy có **model khác nhau**; ví dụ có máy của **ABB**, máy kia của nhà cung cấp khác → **cơ chế khác nhau** dù đều là đậy nắp `[27:20–27:41]`.

#### 4.2. Hàn màng bạc ("siêu bạc") và kiểm tra điểm nóng
- Sau khi đậy nắp, hũ qua máy hàn màng bạc (transcript ghi "siêu").
- **Kiểm tra bằng tay:** hũ đóng **đúng** thì **nóng đều nguyên vòng** khi sờ; nếu có **chỗ không nóng** → hàn lỗi `[30:53–31:31]`.
- Việc kiểm bạc **dựa vào kinh nghiệm**, chưa có tiêu chuẩn cụ thể (chị Chung: *"có kinh nghiệm thôi, không có tiêu chuẩn gì để nói"*) `[26:08–26:15]`, `[31:31–31:40]`.
- **Hai nhân viên cuối đoạn** kiểm màng bạc **không bị bung, không bị cháy** `[25:52–26:04]`.
- Có tình huống thực tế trong buổi tham quan: phát hiện **nắp bị lỗi siêu** (nóng không đều) trong đống hũ, phải **giở từng hũ** lên kiểm để tìm `[29:53–30:53]`. Chị Chung chia sẻ thỉnh thoảng đi xuống là **bắt được lỗi** `[32:45–32:58]`.

#### 4.3. Sự cố khiếu nại khách hàng (bài học)
- Vừa rồi có **khiếu nại**: bên trong có **miếng băng keo** (băng keo dùng **nối/ráp mí cuộn màng bạc**) `[37:51–37:58]`.
- **Cuộn màng bạc sắp hết → chỗ nối** có độ nóng khi hàn **chênh lệch rất ít**, mắt thường nhân viên không nhìn ra → dễ lọt `[37:58–38:08]`.
- ⚠️ Ngoài ra chị nhắc **bị khiếu nại vì "nói nóng"** (hàn không nóng đều) nên khâu này **rất quan trọng, phải chú ý chuyên môn** `[37:00–37:12]`.
- Khi **cuộn bạc hết**, nắp mới ra có thể **không có màng**, nên phải để ý thay cuộn kịp và soát lại `[37:36–37:50]`.

#### 4.4. Sự cố nắp (lỗi vận hành)
- Nắp bị **gãy** ở phễu/đường dẫn; nguyên nhân là **cung cầu không kịp**: máy chạy liên tục nhưng cấp nắp không đủ → luôn bị thiếu, chạy ngược `[28:42–29:14]`.
- Cấu tạo thiết kế nắp: khi xoay thẳng vào, không có điểm tựa nên rớt `[29:35–29:53]`.
- **Chi tiết hao mòn:** các **cục nhựa hút (giống cái muỗng)** thao tác lên nắp/hũ **phải thay định kỳ** vì bị giãn, bị hư `[24:29–24:57]`.
- Khi hư, **bảo trì chuyền xuống thay ngay** `[25:03–25:05]`.

---

### CÔNG ĐOẠN 5 – IN DATE, DÁN TEM, XOAY HŨ

1. **Máy in** in date lên hũ (⚠️ "máy in lót gốc") `[14:36–14:43]`.
2. **Tem** được dán; có **tem chính** và **tem phụ** (transcript ghi "tem chín/kem chín") `[18:40–18:52]`.
3. **Yêu cầu của khách hàng:** trên **bề mặt pallet, tem chính phải chiếm ≥ 50%** (tem chính hướng ra ngoài). Lý do: khách (siêu thị) **để nguyên cả pallet** ngoài khu bán và người mua **bốc từng hũ**, nếu để mặt phụ hướng ra thì nhìn không đẹp `[18:19–19:38]`.
4. **Trước đây không có yêu cầu này**, nay có nên phải thêm bước xoay `[18:19]`.
5. **Xoay hũ 100% cho tem chính ra ngoài** trước khi lên robot (vì hũ có "gót" nên máy không tự xoay được như người) `[18:52–19:11]`.
6. **Nếu không đạt**, khách hàng **không đồng ý nhận** `[19:18]`.
7. Nhân viên kiểm tra: **tem có đủ không, đúng hay sai, date in trên hũ** `[26:15–26:31]`.

---

### CÔNG ĐOẠN 6 – XẾP TRAY, DÁN BĂNG KEO, ĐỊNH HÌNH

- Hũ chạy vào máy **xếp tray**; máy **dán băng keo để định hình** rồi đưa vào để định hình `[18:12–19:50]`.
- Ngay sau đó là khu vực **vệ sinh/làm sạch** bằng máy `[20:03–20:11]`.

| Dòng | Cách xếp tray | Ghi chú | Mốc |
|---|---|---|---|
| **Hũ 01** | **Có dùng keo** để dán tray | Máy **cũ**, mua từ lúc công ty thành lập | `[21:55–22:22]`, `[24:15–24:22]` |
| **Hũ 03** | **Không dùng keo** – dùng cơ chế **gài/ráp vào góc, có khe** | Máy **mới** hơn, công nghệ tiến bộ, đỡ dơ, đỡ tốn chi phí keo | `[22:03–22:28]`, `[24:04–24:11]` |

- Cả hai dòng đều **cần người xoay tem** trước khi lên robot `[23:33–23:47]`.

---

### CÔNG ĐOẠN 7 – ROBOT XẾP PALLET

- **Robot** xếp tray lên pallet `[23:56]`.
- Một robot có thể **làm 2 pallet / 2 sản phẩm khác nhau cùng lúc**; đóng hũ và đóng gói có thể làm **song song** `[22:54–23:20]`.
- Nhược điểm: khi robot **gặp sự cố ("trứng")** thì rất vất vả xử lý `[23:20–23:28]`.
- **Một dòng có 2 máy xếp nối tiếp** `[20:15]`.

#### Năng suất dòng đóng hũ
| Chỉ số | Giá trị | Mốc |
|---|---|---|
| Chạy ổn định (thực tế tối đa) | khoảng **3.275** (chị quên chữ số cuối: "3.275 hay 57") | `[20:27–20:41]` |
| **Số báo cáo** | **2.800 chai/hũ** mỗi ngày – **đừng báo trên 3.000** | `[20:41–20:54]` |
| Số pallet trong container 20ft / 40ft | ⚠️ Chị Chung chưa chắc (nói "20 pallet / 40 pallet"), **hỏi chị Hậu** | `[21:07–21:24]` |
| Yếu tố ảnh hưởng số pallet | Kho còn **chèn thêm, chồng 2 lớp**; **chiều cao sản phẩm** (ví dụ 1 lớp 48, tổng 48 + 48 ...) | `[21:24–21:46]` |

---

### CÔNG ĐOẠN 8 – ĐÓNG TÚI (MÁY ĐÓNG TÚI, KHÁCH DOLLARAMA)

- Có máy **đóng túi** (nhắc khách **Dollarama**) `[26:40–26:44]`.
- **Ngày tham quan không chạy** vì **thiếu túi** `[26:34]`.

---

### CÔNG ĐOẠN 9 – SẢN XUẤT PHÔI, NẮP NHỰA VÀ THỔI HŨ (QUY TRÌNH PHỤ TRỢ)

1. **Hạt nhựa được sấy** trước (sấy ở khu riêng) `[37:18]`.
2. Hệ thống tự **châm hạt nhựa** vào máy `[37:25]`.
3. Nhựa được **gia nhiệt/đun chảy**, đưa vào **khuôn định hình** thành **phôi** và **nắp** `[37:27–38:34]`.
4. **Màu sắc:** tùy màu cần → **phối màu theo yêu cầu** `[38:39–38:43]`.
5. **Thổi hũ:** **phôi** được **gia nhiệt → thổi trong khuôn → làm lạnh** thành hũ `[33:22–33:38]`.
6. **Mỗi loại hũ/màu dùng một khuôn riêng** (hũ khác thì khuôn khác) `[33:38–33:56]`.
7. Phôi/nắp ra được mang đến máy chiết; nắp có thể lấy tay vào phễu `[28:35]`.

---

## 4. LẬP KẾ HOẠCH SẢN XUẤT & GIAO HÀNG

| Nội dung | Mô tả | Mốc |
|---|---|---|
| **Sản xuất theo đơn hàng** | Lịch sản xuất phụ thuộc đơn đang chuẩn bị; ngày sản xuất và ngày chạy/giao **lệch nhau 1–2 ngày** | `[14:45–14:57]` |
| **Tồn kho** | Chênh lệch này do **làm tồn kho** | `[15:04]` |
| **Chạy lùi** | Đơn lớn (ví dụ tháng 12 đặt khoảng **40–50 công** – ⚠️ có thể là container) mà 1 tháng không kịp → **phải sản xuất sớm hơn**, "chạy lùi" theo thời hạn sử dụng | `[15:15–15:45]` |
| **Giới hạn thời gian tồn** | Quy định nội bộ: từ lúc sản xuất tới khi giao khách **không quá 30 ngày hoặc 15 ngày** (⚠️ tùy khách) | `[15:15–15:24]` |
| **Rủi ro chạy sớm** | Chạy quá sớm → ⚠️ "màu bị lây / bị lớn" (chất lượng/màu sản phẩm thay đổi theo thời gian) | `[15:10–15:15]` |
| **Cam kết** | Chỉ là **cam kết nội bộ** | `[15:45]` |
| **Làm thêm giờ** | Khi đơn gấp, hàng về trễ phải làm lãi tới khuya/sáng cho kịp; tuần này ngày mai vẫn đi làm; sau nghỉ lễ thông báo nghỉ ngày mộc (mùng 1?) nhưng sản xuất có thể đi làm ngày 2, 3 | `[40:30–41:25]` |

---

## 5. BẢO TRÌ & THIẾT BỊ

- Bảo trì theo **kế hoạch** (không theo số hũ/công suất): chu kỳ **3 tháng hoặc 6 tháng** tùy vị trí máy `[27:58–28:13]`.
- Muốn có **kế hoạch bảo trì tổng thể 1 năm cho tất cả máy** → hỏi **anh Hên hoặc anh Danh** `[28:13–28:24]`.
- **Chi tiết hao mòn, thay định kỳ:** cục nhựa hút (kiểu muỗng) vì bị giãn, hư `[24:46–24:57]`.
- **Máy cũ / máy mới:** máy mua từ khi thành lập (dùng keo) vs máy mua sau (không keo) `[22:09–22:28]`.
- **Hệ thống nitơ:** bồn chứa chưa đủ công suất, đã mua bồn mới nhưng chưa ngưng máy để thay `[16:58]`.

---

## 6. SO SÁNH TRƯỚC & SAU TỰ ĐỘNG HÓA

| Khía cạnh | Trước đây | Hiện tại |
|---|---|---|
| Xếp pallet | **Thủ công**, nhiều người thay nhau, "chai tay" | **Robot** |
| Bật nắp | Thủ công | Máy |
| Nhân lực | Phải **mượn nhân viên văn phòng** xuống phụ | Không còn phải mượn |
| Quy trình | Chưa tự động ("kiểu nướng") | Đã đầu tư tự động; công nhân chủ yếu kiểm soát |

`[25:10–25:49]`

---

## 7. KIỂM SOÁT CHẤT LƯỢNG – TỔNG HỢP CHECKLIST

| # | Điểm kiểm tra | Tiêu chí | Nếu không đạt |
|---|---|---|---|
| 1 | Độ ẩm đầu vào | ~5,5% (có thể 6%) | Hao hụt ẩm tăng, điều chỉnh sấy |
| 2 | Độ ẩm thành phẩm | 1,8–2,5% (max 2,5%) | Chỉnh lại; thường đặt 1,8–2,0 |
| 3 | Độ giòn | Đạt chuẩn | **Sấy lại** |
| 4 | Màu sắc, hạt xấu, lẫn tạp | Đồng màu | **Chuyển mục đích sử dụng** (khách khác / hạ code / làm bột) |
| 5 | Tạp chất | Lựa tạp chất | Loại bỏ |
| 6 | Xray thành phẩm | Không có dị vật | Loại / xử lý |
| 7 | Vệ sinh cá nhân | Qua air shower | Bắt buộc |
| 8 | Tỷ lệ hỗn hợp trong hũ | Theo cài đặt (ví dụ hạnh nhân ~30%) | Chỉnh máy |
| 9 | Xả nitơ | Đẩy oxy trong hũ | – |
| 10 | Màng bạc | Không bung, không cháy, **nóng đều quanh miệng hũ** | Loại hũ lỗi, soát cả lô |
| 11 | Cuộn màng bạc / chỗ nối | Không lọt băng keo nối vào hũ | Thay cuộn kịp, soát lại |
| 12 | Tem & date | Đủ, đúng, rõ | Xử lý lại |
| 13 | Hướng tem | **≥ 50% tem chính hướng ra ngoài** (xoay 100%) | Khách không nhận |
| 14 | Hao hụt lô | Trong định mức | **Điều tra, giải trình** với kế toán kèm bằng chứng |

---

## PHỤ LỤC A – BẢNG CHUẨN HÓA THUẬT NGỮ PHIÊN ÂM

| Transcript ghi | Hiểu là | Độ chắc |
|---|---|---|
| thấy / xấy | **sấy** (rang/sấy hạt) | Cao |
| chưng dịch muối | **dung dịch muối** | Cao |
| khôi / khô | **phôi** (khi nói thổi hũ), **khuôn** (khi nói mỗi hũ khác) | Trung bình |
| kem chín / tem chín | **tem chính** | Trung bình |
| tem phụ | tem phụ | Cao |
| bạc | **màng bạc / màng nhôm hàn miệng hũ** | Cao |
| siêu / siêu bạc | **hàn màng (cảm ứng)** | Trung bình |
| cái cục | **cục / vón cục** | Trung bình |
| đi liền bột | **chuyển làm bột** | Trung bình |
| pin ron / phim ron | **phim cuộn (film) tạo túi** | Cao |
| xếp tray | xếp **khay** | Cao |
| công | **container** (khối lượng đơn hàng) | Thấp |
| lipstick | ⚠️ không rõ (có thể xếp chồng 2 lớp) | Thấp |
| máy đệ / đệ tử | ⚠️ không rõ ("tương tác") | Thấp |
| mít đít | ⚠️ có thể là **mix** | Thấp |
| Code B / Code C | Mã chuẩn chất lượng sản phẩm (B cao hơn C) | Trung bình |

---

## PHỤ LỤC B – CÁC ĐIỂM CHƯA RÕ CẦN XÁC NHẬN

1. **"3% trở lên" `[02:14–02:21]`:** chưa rõ áp dụng cho nồng độ muối, độ ẩm hay hao hụt.
2. **Hạt dẻ `[00:21]`:** có nơi sấy riêng không, và đoạn "thịt/giang hồ/tủ" chưa rõ nghĩa.
3. **Số hũ/ngày:** "3.275 hay 57" – chữ số cuối chưa chắc; số báo cáo chuẩn là **2.800**.
4. **Số pallet/container 20ft–40ft:** cần hỏi chị Hậu.
5. **Tỷ lệ hạnh nhân ~30% trong tổ hợp:** chị không nhớ, cần tra tài liệu công thức.
6. **Chuyện "hao hụt tăng → tính thêm tiền" `[04:54–05:13]`:** ý chưa rõ giữa các bộ phận nào.
7. **Hệ thống bồn/bình chứa** (nitơ?) và cách "xả – đẩy khí" `[16:58–17:20]`.
8. **"Mít đít"** trong ví dụ chuyển Code B → Code C.
9. **"Đóng lốp, đóng ổ bên tay" `[10:41]`** và đoạn `[11:40–12:05]` về "bụi / chảy / bám dính": nghe không rõ.
10. **Công đoạn "nắp mới không có khối lượng/xưng khổ lượng" `[37:36–37:50]`.**
11. **Thời hạn tồn 15/30 ngày** áp cho khách nào.
12. **Các từ "máy xay" `[09:01–09:04]`** (có thể chỉ máy xay/nghiền hạt hay máy khác).
13. **Công đoạn nằm giữa Xray và đóng hũ**: transcript không nói rõ trình tự lựa → Xray → chiết.

---

## PHỤ LỤC C – DANH SÁCH VIỆC CẦN LÀM SAU BUỔI THAM QUAN

- [ ] Xin **công suất bình quân từ anh Trí**.
- [ ] Hỏi **chị Hậu**: số pallet trong container 20ft/40ft, chiều cao xếp.
- [ ] Hỏi **anh Hên / anh Danh**: kế hoạch bảo trì 1 năm.
- [ ] Xin **tỷ lệ phối hỗn hợp** từng sản phẩm.
- [ ] Xin **chuẩn độ ẩm** và **định mức hao hụt** chính xác.
- [ ] Gửi **báo cáo cho chị Chung duyệt** trước khi gửi đi.
- [ ] Hẹn tham quan **Nhà máy 2** vào giờ làm việc.
