# wiki

## Khái niệm và Mục đích

wiki là một công cụ quản lý kiến thức dựa trên trí tuệ nhân tạo (LLM) được sử dụng để xây dựng và duy trì một cơ sở kiến thức persistent. Wiki hoạt động dựa trên Karpathy's LLM Wiki pattern, trong đó các nguồn gốc (file / URL / văn bản đã dán) là không thay đổi, và LLM sở hữu toàn bộ lớp `wiki/`.

## Các Operation

Các operation sau được hỗ trợ:

- **bootstrap**: Tạo một wiki mới từ đầu
- **ingest**: Thêm một nguồn gốc vào wiki
- **query**: Trả lời câu hỏi từ wiki, có thể trả lời từ file
- **lint**: Kiểm tra sức khỏe của wiki (vệ sinh, không còn liên kết bị hỏng)
- **update**: Vận động lại các trang khi nguồn gốc thay đổi

## Khái niệm và Mục đích

- **raw/ là vô cùng không thay đổi** — LLM đọc chỉ, không làm thay đổi
- LLM **chỉ sở hữu toàn bộ`wiki/`** — tạo ra, cập nhật, liên kết cựu
- Tất cả đầu vào (file / URL / văn bản đã dán) sẽ được **lưu trữ ở `raw/`** trước khi xử lý
- Cross-links sử dụng **Obsidian wikilink format**: `[[page-name]]` hoặc `[[page-name|Display Text]]`
- `index.md là hub điều hướng` — được cập nhật sau mỗi ingest/update
- `log.md là file ghi lại` — các giao dịch được ghi ở đầu dòng trước khi đánh dấu `## [YYYY-MM-DD] <op> | <title>`
- `SCHEMA.md` định nghĩa các quy định chung của wiki — đọc vào đầu phiên làm việc nếu có

== References ==

- [[Lưu trữ nguồn gốc]] 
- [[Quản lý sức khỏe]]