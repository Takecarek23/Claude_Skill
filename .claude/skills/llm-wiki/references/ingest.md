# Ingest — Xử lý source mới vào wiki

Đọc `SCHEMA.md` của wiki trước nếu chưa đọc trong session này.
Đọc `references/page-templates.md` trước khi tạo bất kỳ page mới nào.

## Bước 0 — Input normalization

Xác định loại input và lưu vào `raw/` trước khi làm bất cứ điều gì:

### Input là file path
```
raw/ file đã tồn tại → dùng trực tiếp, không cần làm gì thêm
```

### Input là URL
1. Dùng `WebFetch` tool để fetch nội dung, convert sang Markdown
2. Tạo tên file từ domain + slug + ngày: `<domain>-<slug>-<YYYY-MM-DD>.md`
   - Ví dụ: `openai-com-gpt4-announcement-2024-03-15.md`
3. Lưu vào `raw/articles/<filename>` với frontmatter:
```markdown
---
source_url: <url gốc>
fetched_at: <YYYY-MM-DD>
---
<nội dung đã fetch>
```

### Input là pasted text
1. Hỏi user (nếu không rõ): tác giả, nguồn gốc, ngày
2. Tạo tên file: `pasted-note-<YYYY-MM-DD>-<slug-ngắn>.md`
3. Lưu vào `raw/notes/<filename>` với frontmatter:
```markdown
---
source_type: pasted-text
author: <nếu biết, không thì "unknown">
date: <YYYY-MM-DD>
notes: "<mô tả ngắn từ user nếu có>"
---
<nội dung paste>
```

---

## Bước 1 — Đọc source

Đọc file raw vừa xác định. Không sửa file này.

Xác định:
- Tác giả, ngày, URL gốc (nếu có)
- Ngôn ngữ, chủ đề chính
- Các **entities**: người, tổ chức, sản phẩm, địa điểm, sự kiện cụ thể
- Các **concepts/claims** nổi bật
- Có điểm gì mâu thuẫn với kiến thức hiện tại trong wiki không?

## Bước 2 — Thảo luận với user (nếu cần)

Skip bước này nếu source đơn giản và rõ ràng.

Hỏi khi source:
- Phức tạp hoặc có nhiều khía cạnh → hỏi user muốn tập trung vào đâu
- Mâu thuẫn rõ ràng với trang wiki hiện tại → báo trước để user quyết định
- Ngôn ngữ hoặc domain không quen → xin thêm context

## Bước 3 — Tạo source summary page

Tạo `wiki/sources/<slug>.md` theo template trong `page-templates.md`.

Slug = tên file raw không có extension, ví dụ: `openai-com-gpt4-announcement-2024-03-15`

Nội dung bắt buộc:
- Frontmatter đầy đủ (type, source_type, author, date, url, tags)
- Tóm tắt 2-4 câu
- Điểm chính (bullet list, 3-7 điểm)
- Section Liên kết với wikilinks đến tất cả entities và concepts được đề cập

## Bước 4 — Cập nhật entity pages

Với mỗi entity xác định ở Bước 1:

**Nếu page chưa tồn tại** → tạo `wiki/entities/<entity-slug>.md` theo template.
Ghi thông tin cơ bản biết được từ source + thêm mention vào section Mentions.

**Nếu page đã tồn tại** → đọc file đó, rồi:
- Append vào section `## Mentions`: `- [[<source-slug>]] — <mô tả ngắn 1 dòng>, <ngày>`
- Nếu source có thông tin mới về entity → cập nhật section Overview
- Nếu source **mâu thuẫn** với nội dung hiện tại → thêm vào section `## Contradictions`

## Bước 5 — Cập nhật concept pages

Tương tự Bước 4 nhưng cho `wiki/concepts/`.

Concept page có thêm section `## Key claims` — append claim mới từ source nếu có gì đáng ghi.

Flag contradiction rõ ràng nếu source có claim ngược với claim đang có trong page:
```markdown
## Contradictions
- [[<source-slug>]] cho rằng X — mâu thuẫn với [[<source-cũ>]] (claim Y)
```

## Bước 6 — Cập nhật index.md

Đọc `index.md`, thêm các dòng mới:

Vào bảng **Sources**:
```
| [[<source-slug>]] | <tóm tắt 1 dòng> | <YYYY-MM-DD> |
```

Vào bảng **Entities** (chỉ các entity mới tạo):
```
| [[<entity-slug>]] | <loại: người/tổ chức/sản phẩm/...> | <mô tả ngắn> |
```

Vào bảng **Concepts** (chỉ các concept mới tạo):
```
| [[<concept-slug>]] | <mô tả ngắn> |
```

Cập nhật dòng đếm ở đầu file: `Sources: N | Pages: M`

## Bước 7 — Append log.md

```markdown
## [<YYYY-MM-DD>] ingest | <tên source>
- Raw: `raw/<subdir>/<filename>`
- Pages created: `sources/<slug>` [, `entities/<x>`, `concepts/<y>`]
- Pages updated: `entities/<a>`, `concepts/<b>`
- Contradictions: <nếu có, mô tả ngắn; nếu không có thì bỏ dòng này>
```

---

## Tổng kết số pages bị touch

| Loại | Số lượng thông thường |
| :--- | :--- |
| Source summary (tạo mới) | 1 |
| Entity pages (tạo hoặc update) | 2–5 |
| Concept pages (tạo hoặc update) | 1–3 |
| index.md | 1 |
| log.md | 1 |
