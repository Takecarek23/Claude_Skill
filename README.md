# Não bộ số 2 — LLM Wiki

## 1. Khái niệm

**Não bộ số 2** là một kho kiến thức cá nhân bên ngoài, do AI quản lý, dựa trên mô hình **LLM Wiki** của Andrej Karpathy. Khác với việc hỏi ChatGPT thông thường, hệ thống này tích lũy và kết nối kiến thức theo thời gian — càng dùng càng thông minh.

## 2. Kiến trúc hệ thống

Hệ thống gồm hai lớp tách biệt:
- Lớp Nguồn gốc: `raw/` chứa tài liệu thô, bất biến, chỉ đọc.
- Lớp Diễn giải: `wiki/` chứa kiến thức đã xử lý, có liên kết hai chiều.

Skill (`SKILL.md`) đóng vai trò **meta-prompt** — bản hướng dẫn cho AI, đặt trong `.claude/skills/llm-wiki/`.

## 3. Vai trò của từng Claude Desktop và Obsidian

### Claude Desktop
Đóng vai trò **bộ não xử lý** — nhận tài liệu thô, áp dụng skill, và sinh ra các trang wiki có cấu trúc. Cụ thể:
- Đọc và phân loại tài liệu trong `raw/`
- Tạo trang wiki theo đúng template (concepts, subjects, problems, insights)
- Tạo liên kết `[[...]]` hai chiều giữa các trang
- Cập nhật `index.md` (mục lục) và `log.md` (nhật ký)
- Trả lời câu hỏi dựa trên nội dung wiki đã xây

### Obsidian
Đóng vai trò **giao diện trực quan** — không xử lý AI, chỉ đọc các file `.md` và hiển thị. Cụ thể:
- Vẽ **Graph view** từ các liên kết `[[...]]` → thấy được hình hài não bộ
- Cho phép điều hướng xuyên suốt wiki bằng cách bấm vào liên kết
- Phát hiện **trang mồ côi** (điểm lẻ loi trên graph) — gợi ý kiến thức chưa được kết nối

## 4. Quy trình hoạt động

```
Tài liệu thô (raw/)
       ↓  Claude đọc, tóm tắt, phân loại
Trang wiki (.md) có liên kết [[...]]
       ↓  Obsidian đọc các liên kết
Đồ thị kiến thức (Graph view)
       ↓
Truy vấn bằng ngôn ngữ tự nhiên
```

## 5. Các bước xây dựng

**Bước 1 — Chuẩn bị cấu trúc**
Tạo thư mục `data/` với hai thư mục con `raw/` và `wiki/`. Đặt `SKILL.md` vào `.claude/skills/llm-wiki/`. Chép tài liệu cá nhân vào `raw/`.

**Bước 2 — Kết nối Claude Desktop**
Mở Claude Desktop, tạo Project mới, kết nối thư mục `data/`. Kiểm tra bằng cách hỏi: *"Bạn thấy những file nào trong thư mục data?"*

***Bước này đang gặp khó khăn do tính năng Cowork yêu cầu Claude Pro**
Giải pháp: Dùng ollama

**Bước 3 — Tùy chỉnh skill**
Cung cấp ngữ cảnh và mục tiêu của skill vào file `SKILL.md`.

**Bước 4 — Ingest dữ liệu**
Chạy file `ingest.py` đọc các file trong `raw` và thực thi theo các prompt cố định trong `SKILL.md`.
Ollama sẽ tự đọc, phân loại, viết trang wiki và cập nhật index, log.

**Bước 5 — Mở Obsidian xem kết quả**
Mở thư mục `wiki/` làm Vault trong Obsidian. Nhấn `Ctrl+G` để xem Graph view.
![alt text](Graphview.png)
Từ các tài liệu ban đầu trong `raw`, sau khi qua `SKILL.md` và các prompt đã tự động tạo và tóm tắt tài liệu thành các file trong `wiki`, Obsidian dựa trên các tài liệu này và các liên kết trong các tệp `.md` để hình thành bộ não.
## 6. Kiểm thử

### Kiểm thử bằng câu hỏi (qua Claude)
Sau khi ingest xong, hỏi Claude các câu để đánh giá chất lượng wiki:
![alt text](Chatbot_result.png)

**Wiki tốt** khi: trả lời đúng trọng tâm, trích dẫn tên trang wiki cụ thể (`[[concepts/...]]`), và biết nối các thông tin liên quan.

## 7. Khó khăn và giải pháp

**1. Không dùng được Cowork của Claude do chưa có bản Pro**
Giải pháp: Chuyển sang dùng ollama phải viết thêm file `ingest.md` để tác động đến các file dựa vào `SKILL.md` và prompt
**2. Quá tải context window**
Giải pháp: Chia thành các trunk, 4000 kí tự vào một trunk để phù hợp với ollama 3.2
**3. Nếu chạy lại với các file cũ vẫn tạo ra các tài liệu mới, mô hình bị nhiễu**
Giải pháp: Mỗi lần chạy xong, cắt các file trong `raw` sang thư mục `raw_done`, khi có file mới thì để trong thư mục `raw`
**4. Trong quá trình tạo file vào wiki còn bịa ra một vài file rác và các khái niệm không liên quan**
Do mô hình nhỏ, dữ liệu bị nhiễu. Hiện tại chưa đề xuất được giải pháp, cố gắng cải thiện bằng các tối ưu prompt
 
