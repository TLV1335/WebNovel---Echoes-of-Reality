# Ý TƯỞNG TRIỂN KHAI ARC 1 SILVA: CHẶNG CHỮA LÀNH, NHIỆM VỤ VÙNG NGUY HIỂM & KHÁNG CHIẾN (CH. 13+)

> **Trạng thái:** Bản tổng hợp ý tưởng & kiểm soát logic từ Hội đồng 5 AI Web (Dùng để Tác giả và Agent chính tham khảo, tinh chỉnh vào Outline).
> **Nguồn tham khảo:** `team_Agent/shared_memory/CONSENSUS_PLAN.md`

---

## 1. Mạch Diễn Biến Cốt Lõi (Đề Xuất Của Tác Giả)
1. **Ch. 13 (Khu Ổn Định & Áp lực Quý tộc):** Giữ nhịp sống đời thường ấm áp ở Khu Ổn Định nhưng để **phe Quý tộc xuất hiện**, làm căng thẳng toàn bộ không gian và giới thiệu sơ bộ phe Quý tộc.
2. **Nhiệm vụ chết người:** Tiêu Trường Sinh cùng đội nhận nhiệm vụ thám thính một vùng nguy hiểm *(chưa chốt nguyên nhân cố định — xem 3 phương án đề xuất bên dưới)*.
3. **Thể hiện Ăn Mòn & Bi kịch Kaelen Voss:** Trường Sinh bộc phát năng lực **Ăn Mòn**; ngay sau đó, trong khoảnh khắc cả đội đang trao đổi nhẹ nhõm ("tám chuyện"), quái vật xuất hiện tập kích bất ngờ $\rightarrow$ **Kaelen Voss chết đột ngột, tức tưởi** (không anh hùng ca).
4. **Trầm tư & Edor xuất hiện:** Trường Sinh và Rita rơi vào trầm tư (lúc này đã nhận biết năng lực Ăn Mòn của Trường Sinh). **Edor (0 Mana tuyệt đối)** tới giúp đỡ, cảnh báo/giải thích về thứ năng lực này dưới góc nhìn thực chiến.
5. **Kết nối Kháng chiến & Huấn luyện:** Edor giao tiếp với phe Kháng chiến, nhận ra tiềm năng của Trường Sinh $\rightarrow$ đưa Trường Sinh sang bên Kháng chiến để **Aegon Vance** rèn giũa cả về tư tưởng lẫn kỹ năng, đồng thời giới thiệu bộ máy Kháng chiến.
6. **Các phân đoạn/chương rời mở rộng:** Giới thiệu sâu hơn về **phe Quý tộc**, **Đại Pháp Sư Lich** (ngưỡng Bán Huyền Thoại), và gieo **hint về phe Ghost** do **mẹ của Caelia** lãnh đạo *(giữ nguyên tắc Caelia chỉ gài hint ở đầu, đến Hồi 3 mới lộ diện đột ngột)*.

---

## 2. Đề Xuất Lý Do Vùng Thám Thính Nguy Hiểm (Tham Khảo Từ 5 AI Web)
* **Phương án 1 — Vành Đai Lọc Sương / Hầm Mục Nát *(Ưu tiên)*:** Trạm trung chuyển năng lượng cũ dưới chân nội thành, nơi Nguyên Mana thô kết tủa thành *Bụi Mana Rỉ Sét* và các lớp **Kén Nấm Đá (Mana Crust)**. Vũ khí thường (kiếm của Voss, búa của Edor) đánh vào đều nảy ngược lại $\rightarrow$ **buộc Trường Sinh phải dùng Ăn Mòn để phá**. Bụi mana gây nhiễu loạn mạnh lên *Thính giác Cộng hưởng* của Rita. Phe Quý tộc ép đội cảm tử đi lấy *Lõi Tụ Năng* còn sót vì tiếc mạng lính chính quy.
* **Phương án 2 — Hành Lang Vọng Âm:** Tuyến cống vòm/tàu điện sập một nửa chứa túi áp suất Mana khuếch đại âm thanh $\rightarrow$ tiếng động/nổ nhỏ từ đòn của Trường Sinh gây dội âm làm Rita ù tai, tạo sai số nửa nhịp khiến Voss chết.
* **Phương án 3 — Ranh Giới Sương Xám:** Vùng đệm giao thoa giữa kết giới cũ của Quý tộc và tử khí của Lich, rải đầy mảnh kết giới vỡ ẩn xen xác sống.

---

## 3. Các Điểm Kiểm Soát Logic & Nhịp Độ Cần Lưu Ý (`qc1_logic` & Hội đồng)
1. **Cảnh *"Đang tám chuyện → Kaelen Voss chết"* (Chống hạ IQ nhân vật):**
   * Kaelen Voss có kỷ luật thép nên không thể đứng tán gẫu lơi lỏng vô lý giữa vùng chết.
   * *Cách vá logic:* Sau khi Trường Sinh kích hoạt **Ăn Mòn** phá giáp quái (kèm cái giá **bỏng/rách da mu bàn tay** do Hirra ép luồng mana thô vào nắm đấm), cả đội ngồi bệt xuống để Rita băng bó tay cho Main và có **15–20 giây trao đổi nhẹ nhõm xả hơi** (giữ đúng ý "tám chuyện"). Chính âm thanh đó + dư chấn Mana vừa nổ làm màng nhĩ Rita bị dội âm (chậm nửa nhịp), kéo mối nguy thứ hai lao ra đoạt mạng Voss lập tức.
2. **Vai trò *"Edor (0 Mana) giải thích năng lực Ăn Mòn"* (Chống NPC làm loa phát thanh):**
   * Edor là đấu sĩ/thợ rèn phế kinh mạch, không phải học giả ma pháp. Ông chỉ nên nhìn vào **vết bỏng rách trên tay Trường Sinh và vết ăn rã trên giáp/xác quái**, dùng trải nghiệm xương máu 0 Mana cảnh báo cái giá hủy hoại cơ thể nếu mất kiểm soát, rồi **vác lại tấm khiên hợp kim Runes** thay vị trí chốt hậu của Voss.
3. **Giữ cầu nối tuyến Caelia khi Main qua Kháng chiến:**
   * Cần giữ một điểm giao hậu cần giữa căn cứ Kháng chiến và Khu Ổn Định (hoặc để Caelia nằm trong đội tiếp tế) để Trường Sinh vẫn chạm mặt Caelia hàng ngày, duy trì chuỗi vi hành vi giằng xé trước Hồi 3.
4. **Tỷ lệ các phân đoạn rời Quý tộc – Lich – Ghost & Giấu bài Caelia:**
   * Theo `premise.md`, giữ 85–90% POV Trường Sinh và 10–15% cắt cảnh ngoài (Interlude). Nên gộp góc nhìn Quý tộc, Lich và thủ lĩnh Ghost thành **2–3 Interlude ngắn (300–500 chữ)** thay vì nhiều chương rời dài dễ làm đứt mạch chính.
   * Ở đoạn hint thủ lĩnh Ghost, **tuyệt đối không nêu tên Elara Solavane hay nhắc chữ "con gái"** — chỉ tả một cử chỉ đồng bộ kỳ dị (ví dụ: bàn tay xương xẩu khựng lại xoay theo nhịp điệu cổ tay giống hệt điệu múa của Caelia) để bảo toàn cú lật Hồi 3.
5. **Cảnh báo cân bằng sức mạnh (`power_arbiter`):**
   * Khi sang Kháng chiến, Aegon Vance cần dặn Trường Sinh **giấu kín đặc tính Ăn Mòn** trước mặt trinh sát/lính Quý tộc để tránh bị săn lùng như dị giáo hoặc vật thí nghiệm.
