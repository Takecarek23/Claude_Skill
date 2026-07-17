# Update — Cập nhật wiki khi source thay đổi

Dùng khi: file trong `raw/` đã được chỉnh sửa, hoặc một URL cần fetch lại nội dung mới.

## Bước 0 — Xác định source cần update

User cung cấp:
- File path trong `raw/` — dùng trực tiếp
- URL — fetch lại bằng `WebFetch`, ghi đè file raw cũ (giữ nguyên tên file)

Khi ghi đè file raw, thêm vào frontmatter:
```markdown
updated_at: <YYYY-MM-DD>
update_notes: "<lý do update>"
```

## Bước 1 — Đọc source mới

Đọc file raw đã update. Không sửa file này thêm nữa.

## Bước 2 — Đọc wiki/sources/<slug>.md cũ

Đọc summary page hiện tại của source đó.

## Bước 3 — Xác định thay đổi (diff)

So sánh source mới với summary page cũ:

- **Thông tin mới** — facts/claims không có trong summary cũ
- **Thông tin đã thay đổi** — claim cũ bị sửa hoặc bác bỏ
- **Thông tin bị xóa** — nội dung không còn trong source mới
- **Entities/concepts mới** — được đề cập trong source mới nhưng chưa có trong wiki

## Bước 4 — Cập nhật source summary page

Viết lại `wiki/sources/<slug>.md`:
- Cập nhật frontmatter: thêm `updated_at: <YYYY-MM-DD>`
- Cập nhật tóm tắt và điểm chính theo nội dung mới
- Giữ nguyên wikilinks cũ còn hợp lệ, thêm links mới, xóa links không còn phù hợp

## Bước 5 — Propagate thay đổi sang entity/concept pages

Với mỗi thay đổi xác định ở Bước 3:

**Thông tin mới** → append vào Mentions/Key claims của trang liên quan

**Thông tin đã thay đổi** → cập nhật nội dung, thêm contradiction note nếu mâu thuẫn với source khác:
```markdown
## Contradictions
- [[<source-slug>]] (updated <date>) đổi claim từ X → Y
```

**Thông tin bị xóa** → đánh dấu hoặc xóa khỏi Mentions nếu mention đó chỉ dựa vào source này

**Entities/concepts mới** → chạy Bước 4-5 của `ingest.md` cho các entities/concepts mới đó

## Bước 6 — Cập nhật index.md

Nếu có entity/concept page mới tạo → thêm vào bảng tương ứng trong index.md.
Cập nhật dòng đếm `Pages: N`.

## Bước 7 — Append log.md

```markdown
## [<YYYY-MM-DD>] update | <tên source>
- Raw: `raw/<subdir>/<filename>`
- Changes: <mô tả ngắn — thông tin mới, thay đổi, xóa>
- Pages updated: <list>
- Pages created: <list nếu có>
- Contradictions introduced: <nếu có>
```
