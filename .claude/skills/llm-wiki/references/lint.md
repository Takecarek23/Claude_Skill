# Lint — Health-check wiki

## Bước 1 — Chạy wiki_stats.py

```bash
python3 <SKILL_DIR>/scripts/wiki_stats.py <wiki-root>/wiki
```

Script trả về:
- Tổng số pages, tổng số links
- **Orphan pages**: trang có 0 inbound links
- **Broken links**: `[[target]]` được link đến nhưng file không tồn tại
- Top 10 most-linked pages (hubs)

Ghi lại kết quả để xử lý ở các bước sau.

## Bước 2 — Xử lý orphan pages

Với mỗi orphan page trong danh sách:

1. Đọc nội dung trang đó
2. Xác định có trang nào trong wiki nên link đến nó không
3. Nếu có → thêm `[[orphan-page]]` vào trang phù hợp nhất (thường là concept page liên quan hoặc index.md)
4. Nếu không có trang phù hợp → báo cáo cho user, hỏi có muốn xóa không

## Bước 3 — Xử lý broken links

Với mỗi broken link `[[target]]`:

1. Xác định target có phải là entity/concept thực sự cần trang riêng không
2. Nếu có → tạo stub page tối thiểu tại `wiki/entities/<target>.md` hoặc `wiki/concepts/<target>.md`
   - Stub chỉ cần frontmatter + heading + 1 dòng mô tả + section Mentions rỗng
3. Nếu là typo → sửa wikilink trong trang gốc

## Bước 4 — Scan contradictions

Tìm tất cả section `## Contradictions` trong wiki:
```bash
grep -rl "## Contradictions" <wiki-root>/wiki
```

Đọc từng section tìm được. Tổng hợp danh sách contradictions hiện tại, báo cáo cho user:
- Contradiction đó đã được resolve chưa?
- Có cần ingest thêm source để làm rõ không?

## Bước 5 — Phát hiện missing pages

Scan toàn bộ wiki để tìm entities/concepts được nhắc đến nhiều lần trong nội dung (không phải wikilinks) nhưng chưa có trang riêng.

Dấu hiệu: tên xuất hiện ≥3 lần trong text nhưng không có `[[wikilink]]` và không có file tương ứng.

Báo cáo danh sách → hỏi user có muốn tạo các trang này không.

## Bước 6 — Gợi ý gaps

Dựa trên nội dung wiki hiện tại, gợi ý:
- Chủ đề chưa được cover đủ
- Câu hỏi thú vị chưa có câu trả lời trong wiki
- Loại source nên tìm thêm để làm giàu wiki

## Bước 7 — Append log.md

```markdown
## [<YYYY-MM-DD>] lint | health-check
- Orphans: <N> trang (<list ngắn nếu ít>)
- Broken links: <N> links
- Contradictions active: <N>
- Stubs created: <N>
- Actions taken: <tóm tắt>
```
