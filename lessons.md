# LESSONS — BÀI HỌC, KINH NGHIỆM & CÁC LỖI ĐÃ SỬA

> **Mục đích:** Lưu lại các sai sót, lần bị tác giả nhắc nhở hoặc chỉnh sửa, kèm nguyên nhân và cách phòng tránh để không tái phạm.
> **Khuyến khích:** Đọc lại file này khi bị nhắc nhở, chê hoặc vừa mắc lỗi logic/văn phong.

---

## 1. Lỗi Canon & Tính nhất quán (Continuity)

### [2026-11] Nhầm lẫn thân phận "người mới" của Caelia ở Chương 12
- **Sai sót:** Trong bản nháp Chương 12, viết Caelia như người mới đi cùng Trường Sinh khi qua trạm kiểm soát Khu Ổn Định.
- **Lý do / Tác giả sửa:** Caelia thực chất đã làm chân sai vặt đi cùng đội từ Chương 8, lính gác Bardon đã quen mặt cô. Chỉ duy nhất Trường Sinh (Lucien) là người mới phải thử nước ma tinh và nhận thẻ lưu dân.
- **Cách phòng tránh:** Trước khi viết cảnh có nhân vật phụ/cũ xuất hiện, phải đối chiếu lại `chapters/session_state/session_state.md` và chương liền trước (hoặc giao `jcode` quét nhanh).

### [2026-11] Độ cảnh giác của lính gác Khu Ổn Định chưa đủ gắt (Chương 12)
- **Sai sót:** Phản ứng kiểm tra người mới của lính gác còn hơi nhẹ tay.
- **Lý do / Tác giả sửa:** Đặc thù của khu vực này là người mới dạt tới thường là kẻ bị đày hoặc tội phạm lẩn trốn, đa phần không phải hạng hiền lành. Lính gác bắt buộc phải có thái độ dè chừng, cảnh giác cao độ.
- **Cách phòng tránh:** Khi viết cảnh tiếp xúc với lực lượng canh phòng/quần chúng bản địa, luôn đặt tâm lý nhân vật vào đúng hoàn cảnh sinh tồn khắc nghiệt của bối cảnh.

### [2026-12] Lưu ý phân tách tên gọi giữa Lời kể ("Trường Sinh") và Lời thoại ("Lucien")
- **Vấn đề nhận diện:** Từ Chương 11 trở đi, nam chính dùng tên giả **Lucien Varetti** khi giao tiếp với người Primordia, nhưng trong lời kể của tác giả vẫn đang gọi bằng tên thật **Trường Sinh**.
- **Quy tắc xử lý khi viết:**
  - **Lời thoại của nhân vật Primordia & giấy tờ/thẻ lưu dân:** Tuyệt đối chỉ dùng **"Lucien"** / **"Lucien Varetti"** (cấm để lọt "Trường Sinh").
  - **Lời kể (Narration) & nội tâm:** Giữ thống nhất cách gọi **Trường Sinh** (hoặc dùng đại từ *"cậu"* ở các đoạn chuyển sát lời thoại gọi *"Lucien"* để tránh cảm giác khựng tên cho người đọc).

---

## 2. Lỗi Văn phong, Từ cấm & Hành vi cấm

### [2026-11] Sử dụng đại từ "mày - tao" trong hội thoại
- **Sai sót:** Để lọt cách xưng hô "mày - tao" vào lời thoại nhân vật.
- **Lý do / Tác giả sửa:** Vi phạm quy tắc thoại chuẩn hóa (`canon/dialouge_rules.md` — Quyết định 13 cấm tuyệt đối "mày - tao").
- **Cách phòng tránh:** Chạy `jcode` hoặc grep kiểm tra từ khóa `mày`, `tao` trên toàn bộ file `_drafts/` trước khi bàn giao.

### [2026-11] Lạm dụng hành động "nhổ nước bọt / nhổ toẹt"
- **Sai sót:** Cho nhân vật thực hiện hành động nhổ nước bọt để thể hiện thái độ thô kệch/khinh khỉnh.
- **Lý do / Tác giả sửa:** Tác giả nhắc hạn chế tối đa hành động nhổ nước bọt vì gây phản cảm và lặp khuôn.
- **Cách phòng tránh:** Thay bằng cử chỉ khác tự nhiên hơn (nhếch mép, hất cằm, liếc xéo, gõ ngón tay...). Luôn quét từ khóa `nhổ nước bọt`, `nhổ toẹt` trước khi chốt chương.

### [2026-12] Hạn chế dùng từ "nửa nhịp" trong cảnh đời thường & lời thoại
- **Sai sót:** Đưa cụm *"nửa nhịp"* vào hội thoại sinh hoạt bình thường (ví dụ: *"Chậm thêm nửa nhịp nữa..."*, *"Cái bụng đói làm đầu óc chậm đi nửa nhịp đấy"*).
- **Lý do / Tác giả sửa:** Cụm *"nửa nhịp"* chỉ hợp với cảnh chiến đấu/hành động căng thẳng cần đo phản xạ; đưa vào đời sống thường ngày và lời nói cửa miệng nghe bị gượng và sáo kiểu AI.
- **Cách phòng tránh:** Trong đời thường và đối thoại tự nhiên, thay bằng cách nói đời thực (*"một chút"*, *"một lát"*, *"một tích tắc"*, *"kịp"*...). Chỉ giữ *"nửa nhịp"* khi thật sự cần tả độ trễ phản xạ trong giao tranh.

### [2026-12] Tránh phủ định thừa ("không dùng X mà chỉ dùng Y") & Lặp cử chỉ ("hất cằm")
- **Sai sót (Chương 14):**
  - Viết *"Ông ta không dùng đá mài loại lớn mà chỉ cầm một mẩu đá mịn..."* — vế phủ định *"không dùng đá mài loại lớn"* thừa thãi, không mang lại thông tin gì.
  - Lạm dụng cử chỉ *"hất cằm"* lặp đi lặp lại trong cùng một chương.
- **Cách phòng tránh:** Tả thẳng hành động nhân vật đang làm, bỏ vế so sánh/phủ định vô nghĩa; luân phiên đa dạng cử chỉ chỉ hướng/ra hiệu (đảo mắt, nghiêng đầu, chỉ mũi kiếm, gõ ngón tay, nhướng mày...) thay vì cứ dùng *"hất cằm"*.

### [2026-12] Ranh giới công nghệ hai thế giới (Trái Đất vs Primordia)
- **Trái Đất:** Hiện đại (thế kỷ 21, có smartphone, mạng, công nghệ cao).
- **Primordia:** Cận đại / Steampunk tiền hiện đại (đèn măng-sông, đường ống đồng, nỏ cơ khí, tàu hơi nước bánh xích — trình độ kỹ thuật dưới năm 1900, tuyệt đối không lọt khái niệm hay đồ dùng hiện đại vào).

### [2026-12] Không dùng in đậm (`**...**`) trong văn xuôi tiểu thuyết
- **Sai sót:** Dùng `**in đậm**` để nhấn mạnh thuật ngữ hoặc chi tiết hành động trong bản thảo chương (ví dụ `**Lõi Tụ Năng**`, `**khiên vỏ cây**`, `**móng vuốt dài**`).
- **Cách phòng tránh:** Văn xuôi tiểu thuyết chỉ dùng chữ thường, dấu câu và tối đa *in nghiêng* cho âm thanh/nội tâm; tuyệt đối không dùng `**in đậm**` trong nội dung chương.

### [2026-12] Thống nhất tên gọi năng lượng hoang dã: "Prima"
- **Quyết định Canon (từ Chương 17):** Thứ năng lượng nguyên thủy hoang dã chưa thuần hóa mà Lucien dùng trực tiếp (mang tính ăn mòn & anti-heal) được các nhân vật tại Primordia (Edor Vance...) gọi là **Prima** (tách biệt với ma pháp 4 hệ đã qua câu chú lọc của pháp sư).

### [2026-12] Hạn chế lặp lại địa danh "Dầu Tiếng" khi đang ở Primordia
- **Sai sót:** Nhét tên thị trấn *"Dầu Tiếng"* quá nhiều lần vào suy nghĩ của nam chính lúc đang ở Primordia.
- **Cách phòng tránh:** Khi nhân vật hồi tưởng về cuộc sống cũ tại Trái Đất, dùng cách gọi tự nhiên (*"ở nhà"*, *"hồi còn đi học"*, *"bên kia"*, *"quê nhà"*...), chỉ nhắc tên riêng *"Dầu Tiếng"* khi thật sự cần định vị không gian cụ thể.

---

## 3. Kinh nghiệm phối hợp công cụ (`jcode` + `omniroute`)
- **Nguyên tắc phân vai:** Dùng `jcode` (kết hợp `omniroute` luân phiên mô hình miễn phí) cho các tác vụ đọc nặng, tóm tắt chương cũ, đếm từ, soi AI cliché, kiểm tra từ cấm và đối chiếu Beat hợp đồng.
- **Giới hạn cứng:** Tuyệt đối **không** giao `jcode` viết văn xuôi (prose) chương chính thức hay tự ý thay đổi cốt truyện/Canon.
