# BỘ CÔNG CỤ TRA CỨU & KIỂM ĐỊNH 0-TOKEN (`99_Archive/tool`)

> **Mục tiêu:** Đưa mức tiêu thụ token của Agent chính về sát **0** khi tìm kiếm, xác nhận thông tin hoặc kiểm tra lỗi cơ học, đồng thời tận dụng `jcode` + `omniroute` làm tầng nén ngữ cảnh khi cần suy luận sâu.

---

## 🛠️ DANH SÁCH CÔNG CỤ HIỆN CÓ

### 1. `novel_search.py` — Tra cứu nhanh 0-Token (Zero-Token Search)
* **Chức năng:** Tìm kiếm từ khóa hoặc regex tiếng Việt trên toàn bộ dự án mà **không tốn 1 token nào**, xuất ra kết quả siêu nén (tên file + số dòng + số lần xuất hiện).
* **Mặc định an toàn:** Tự động bỏ qua `_drafts/`, `99_Archive/`, `.git/`, `.agents/` và `canon/References/` (trừ khi bật cờ riêng).
* **Cách dùng:**
  ```bash
  # Tìm trong chương chính thức (mặc định)
  python3 99_Archive/tool/novel_search.py "Rita" --scope chapters

  # Tìm kèm 1 dòng ngữ cảnh trên Canon
  python3 99_Archive/tool/novel_search.py "Aegon Vance" --scope canon --context 1

  # Tìm trên toàn bộ dự án (chính truyện + canon + outline), chỉ đếm số lần xuất hiện
  python3 99_Archive/tool/novel_search.py "Pendelton" --scope all --count-only

  # Chỉ bật khi tác giả yêu cầu kiểm tra bản nháp
  python3 99_Archive/tool/novel_search.py "từ khóa" --scope chapters --include-drafts
  ```

### 2. `novel_audit.py` — Kiểm định cơ học 0-Token (Word Count & AI Cliché Scan)
* **Chức năng:** Đếm chính xác số từ, kiểm tra đoạn văn vượt ngưỡng 600 từ, quét toàn bộ danh sách từ cấm/sáo ngữ AI (`story_editing.md` & `description_rules.md`), đại từ cấm (`mày - tao`), cấu trúc ngụy biện (`không phải... mà là...`) và tượng thanh in hoa.
* **Cách dùng:**
  ```bash
  python3 99_Archive/tool/novel_audit.py "chapters/Hoi_1/Arc_01/_drafts/chapter_013.md"
  ```

### 3. `yaml_sync.py` — Lọc Metadata & Sinh Chỉ Mục 0-Token
* **Chức năng:** Lọc nhanh nhân vật, địa danh, chương chính thức theo trường YAML (`status`, `location`, `faction`, `world`, `last_updated_chapter`) với **0 token**, áp YAML cho chương mới và tự động tạo lại bảng tra cứu 1 dòng tại [00_Index/Entity_Index.md](file:///mnt/E/Study/Syllabus/Orther/Something%20Special/Novel/00_Index/Entity_Index.md).
* **Cách dùng:**
  ```bash
  # Lọc nhân vật đang ở Silva (0 token)
  python3 99_Archive/tool/yaml_sync.py filter --type character --where location=Silva

  # Cập nhật lại bảng 00_Index/Entity_Index.md sau khi thêm/sửa YAML
  python3 99_Archive/tool/yaml_sync.py index
  ```

### 4. `jcode_query.sh` — Trợ lý nén ngữ cảnh qua `jcode` + `omniroute`
* **Chức năng:** Gọi `jcode` bằng model nhanh (`auto/best-fast`) kèm cơ chế **tự động chuyển sang model liền kề** (`auto/best-reasoning` $\rightarrow$ `auto/best-coding`) nếu gặp lỗi quá tải. Ép `jcode` trả về tối đa 5 gạch đầu dòng (< 150 chữ), không đọc `_drafts/` theo mặc định.
* **Cách dùng:**
  ```bash
  bash 99_Archive/tool/jcode_query.sh "Tóm tắt tình trạng vết thương và đồ dùng của Trường Sinh ở cuối chương 12"
  ```
