# CHỈ MỤC CHỦNG TỘC (RACES DIRECTORY)

> **Mục tiêu:** Chỉ mục tra cứu toàn bộ các đại chủng tộc sinh sống trên đại lục Primordia và các nhánh nhân tộc.  
> **Nguyên tắc:** Thiết kế sinh học, văn hóa và tương tác bám sát hệ sinh thái Nguyên Mana. Hệ thống gồm 8 chủng tộc cốt lõi, dễ dàng bổ sung hoặc tinh chỉnh theo tiến độ câu chuyện.

---

## 👥 I. TỔNG QUAN CHỦNG TỘC
* [[canon/races/master_races|Master Races]] — Bảng so sánh 8 đại chủng tộc, quan hệ chủng tộc, định kiến xã hội và tương tác với Nguyên Mana / Trái Đất.
* [[canon/races/naming|Naming Conventions]] — Quy tắc đặt tên, ngữ âm, tiền tố/hậu tố và danh hiệu theo từng chủng tộc.

---

## 🌿 II. DANH SÁCH HỒ SƠ CHỦNG TỘC CHI TIẾT
1. [[canon/races/elf|Elf (Tiên Tộc)]] — Cao quý, bất lão, ma thuật bẩm sinh, tuổi thọ ngàn năm, sinh khí gắn liền với ma mạch rừng già.
2. [[canon/races/dwarf|Dwarf (Người Lùn)]] — Bậc thầy luyện kim & cơ khí lòng đất, sức bền vô địch, kháng tâm trí, không biết bơi.
3. [[canon/races/orc|Orc (Thú Tộc Du Mục)]] — Da xanh/xám, cơ bắp áp đảo, sinh sôi cực nhanh, tôn thờ luật kẻ mạnh, dễ bị cuồng máu.
4. [[canon/races/human|Human (Nhân Tộc)]] — Thích nghi cao, tiềm năng phân nhánh vô hạn; gồm Nhân tộc Primordia (pháp sư & đấu sĩ) và Nhân tộc Trái Đất (Hạch Mana & Quirk).
5. [[canon/races/dragonborn|Dragonborn / Lizardfolk (Long Nhân / Dực Nhân)]] — Thân bò sát vảy cứng, hơi thở nguyên tố, máu lạnh, trung thành với di tích cổ của tổ tiên rồng.
6. [[canon/races/beastfolk|Beastfolk / Therianthrope (Thú Nhân / Dị Nhân Thú)]] — Bán nhân bán thú (sói, báo, gấu, cáo...), giác quan siêu phàm, bộc phát cự ly ngắn, trật tự lãnh thổ mùi hương.
7. [[canon/races/undead|Undead (Vong Linh Tộc / Xác Sống)]] — Xác thối, xương khô, tàn hồn; không mệt mỏi/đau đớn, sợ thánh thuật & mặt trời, kẻ thù chung của muôn loài.
8. [[canon/races/merfolk|Merfolk / Siren (Hải Nhân / Người Cá)]] — Có mang và đuôi cá, chịu áp suất đáy biển, tiếng hát Siren mê hoặc, làm chủ 70% đại dương, bất lực trên cạn.

---

## 🔍 TRUY VẤN TỰ ĐỘNG (DATAVIEW)

```dataview
TABLE file.name AS "Chủng tộc", file.mtime AS "Cập nhật lần cuối"
FROM "canon/races"
SORT file.name ASC
```
