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

---

## 3. Kinh nghiệm phối hợp công cụ (`jcode` + `omniroute`)
- **Nguyên tắc phân vai:** Dùng `jcode` (kết hợp `omniroute` luân phiên mô hình miễn phí) cho các tác vụ đọc nặng, tóm tắt chương cũ, đếm từ, soi AI cliché, kiểm tra từ cấm và đối chiếu Beat hợp đồng.
- **Giới hạn cứng:** Tuyệt đối **không** giao `jcode` viết văn xuôi (prose) chương chính thức hay tự ý thay đổi cốt truyện/Canon.
