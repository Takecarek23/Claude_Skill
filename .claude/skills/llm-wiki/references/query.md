# Query — Trả lời câu hỏi từ wiki

## Bước 1 — Đọc index.md

Đọc `index.md` để có bức tranh toàn cảnh về nội dung wiki.
Xác định các pages có khả năng liên quan đến câu hỏi của user.

Nếu index lớn (>50 pages) và cần tìm nhanh hơn, chạy:
```bash
python3 <SKILL_DIR>/scripts/wiki_search.py <wiki-root>/wiki "<query>"
```
Output là ranked list — đọc các file có score cao nhất.

## Bước 2 — Đọc các pages liên quan

Đọc các pages xác định ở Bước 1. Ưu tiên:
1. Concept pages trực tiếp liên quan
2. Source pages có claims liên quan
3. Entity pages nếu câu hỏi về một entity cụ thể

Không cần đọc tất cả — dừng khi đã có đủ thông tin để trả lời.

## Bước 3 — Tổng hợp câu trả lời

Viết câu trả lời với:
- Nội dung rõ ràng, có cấu trúc
- **Citations** dưới dạng wikilinks: `[[page-name]]` hoặc `[[page-name|tên hiển thị]]`
- Nếu có contradictions liên quan → nêu rõ các quan điểm mâu thuẫn
- Nếu wiki chưa có đủ thông tin → nói thẳng, gợi ý ingest thêm source

## Bước 4 — Hỏi user có muốn lưu câu trả lời không

> "Câu trả lời này có giá trị lưu lại vào wiki không? Tôi có thể tạo một trang mới tại `wiki/concepts/<slug>.md`."

**Nếu user đồng ý** → tiếp tục Bước 5.
**Nếu không** → kết thúc, không lưu gì.

Gợi ý lưu khi câu trả lời:
- Là một phân tích tổng hợp không có sẵn trong wiki
- Là một so sánh giữa nhiều entities/concepts
- Là một insight mới từ việc kết nối nhiều pages

## Bước 5 — Lưu câu trả lời vào wiki (nếu user đồng ý)

Tạo `wiki/concepts/<query-slug>.md`:
- Frontmatter: `type: concept`, `generated_by: query`, `date: <hôm nay>`, `query: "<câu hỏi gốc>"`
- Nội dung: câu trả lời đã tổng hợp ở Bước 3
- Section `## Sources used`: list wikilinks đến các pages đã đọc

Cập nhật `index.md` — thêm vào bảng Concepts.

Append `log.md`:
```markdown
## [<YYYY-MM-DD>] query | <câu hỏi ngắn gọn>
- Query: "<câu hỏi gốc>"
- Pages read: [[p1]], [[p2]], ...
- Filed to: `concepts/<slug>` (hoặc "not filed")
```
