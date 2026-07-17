# Bootstrap — Khởi tạo wiki mới

Chạy một lần duy nhất để tạo wiki từ đầu.

## Bước 1 — Hỏi user

Dùng `mcp_Question` nếu có, hoặc hỏi trực tiếp:

1. **Tên/domain của wiki** — ví dụ: "Nghiên cứu AI", "Đọc sách Clean Code", "Theo dõi startup Việt Nam"
2. **Ngôn ngữ chính** — Tiếng Việt / English / cả hai
3. **Mục đích** — research / đọc sách / personal notes / business / khác
4. **Thư mục gốc** — user muốn tạo wiki ở đâu? Ví dụ: `~/Documents/my-wiki`

Defaults nếu user không chỉ định:
- Ngôn ngữ → Tiếng Việt
- Thư mục → `./wiki` trong working directory hiện tại

## Bước 2 — Tạo directory structure

```
<wiki-root>/
├── raw/
│   ├── articles/       ← web articles, blog posts
│   ├── notes/          ← pasted text, personal notes
│   └── assets/         ← images, PDFs, attachments
├── wiki/
│   ├── sources/        ← summary page cho mỗi source đã ingest
│   ├── entities/       ← người, tổ chức, sản phẩm, địa điểm
│   └── concepts/       ← ý tưởng, chủ đề, kỹ thuật
├── index.md
├── log.md
└── SCHEMA.md
```

Tạo bằng Bash:
```bash
mkdir -p <wiki-root>/raw/{articles,notes,assets}
mkdir -p <wiki-root>/wiki/{sources,entities,concepts}
```

## Bước 3 — Viết SCHEMA.md

`SCHEMA.md` là config file — LLM đọc đầu mỗi session để hiểu conventions của wiki này.

Nội dung tối thiểu:
```markdown
# Wiki Schema

## Domain
<tên wiki và mục đích>

## Ngôn ngữ
<ngôn ngữ chính>

## Page types
- `wiki/sources/` — summary của mỗi source đã ingest
- `wiki/entities/` — người, tổ chức, sản phẩm, địa điểm, sự kiện cụ thể
- `wiki/concepts/` — ý tưởng, chủ đề, kỹ thuật, framework

## Naming convention
- File names: lowercase, dùng dấu gạch ngang, không dấu tiếng Việt
- Ví dụ: `nguyen-van-a.md`, `machine-learning.md`, `facebook-post-2024-03-15.md`

## Cross-link format
Dùng Obsidian wikilinks: [[page-name]] hoặc [[page-name|Display Text]]

## Tags chuẩn
<user định nghĩa — để trống nếu chưa biết, bổ sung sau>

## Ghi chú thêm
<bất kỳ convention nào đặc thù cho domain này>
```

## Bước 4 — Viết index.md

```markdown
# Index

Wiki về: <domain>
Tạo: <YYYY-MM-DD>
Sources: 0 | Pages: 0

## Sources
| Page | Tóm tắt | Ngày |
| :--- | :--- | :--- |

## Entities
| Page | Loại | Tóm tắt |
| :--- | :--- | :--- |

## Concepts
| Page | Tóm tắt |
| :--- | :--- |
```

## Bước 5 — Viết log.md

```markdown
# Log

Append-only. Format mỗi entry: `## [YYYY-MM-DD] <operation> | <title>`

---

## [<ngày hôm nay>] bootstrap | <tên wiki>
- Tạo wiki tại: `<wiki-root>`
- Domain: <domain>
- Ngôn ngữ: <ngôn ngữ>
```

## Bước 6 — Báo cáo

Thông báo cho user:
- Đường dẫn wiki root
- Các thư mục đã tạo
- Gợi ý bước tiếp theo: "Để bắt đầu, hãy ingest source đầu tiên bằng cách đưa cho tôi một URL, file, hoặc paste nội dung bất kỳ."
