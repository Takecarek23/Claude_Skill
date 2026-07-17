# Page Templates

Templates cho tất cả loại page trong wiki. Dùng làm khung — xóa các section không cần thiết cho source cụ thể.

Naming convention (từ SCHEMA.md):
- Lowercase, dấu gạch ngang, không dấu tiếng Việt
- Ví dụ: `nguyen-van-a.md`, `machine-learning.md`, `vnuhcm-hcmus.md`

---

## Source summary page — `wiki/sources/<slug>.md`

```markdown
---
type: source
source_type: <article | blog-post | facebook-post | note | book-chapter | paper | video | podcast | other>
author: <tên tác giả hoặc "unknown">
date: <YYYY-MM-DD>
url: <url gốc hoặc bỏ dòng này nếu không có>
tags: [<tag1>, <tag2>]
---

# <Tiêu đề source>

## Tóm tắt
<2-4 câu tóm tắt nội dung chính>

## Điểm chính
- <claim hoặc fact quan trọng 1>
- <claim hoặc fact quan trọng 2>
- <...>

## Trích dẫn đáng chú ý
> "<quote>" — <tác giả>

## Liên kết
- Entities: [[entity-1]], [[entity-2]]
- Concepts: [[concept-1]], [[concept-2]]
```

---

## Entity page — `wiki/entities/<slug>.md`

Dùng cho: người, tổ chức, sản phẩm, địa điểm, sự kiện cụ thể.

```markdown
---
type: entity
entity_type: <person | organization | product | place | event>
aliases: [<tên khác nếu có>]
tags: [<tag1>, <tag2>]
---

# <Tên entity>

## Overview
<1-3 câu mô tả entity này là gì>

## Mentions
- [[source-slug-1]] — <mô tả ngắn về vai trò trong source này>, <YYYY-MM-DD>
- [[source-slug-2]] — <mô tả>, <YYYY-MM-DD>

## Ghi chú
<thông tin thêm, context, không fit vào Overview>

## Contradictions
- [[source-a]] cho rằng X — mâu thuẫn với [[source-b]] (claim Y)
```

---

## Concept page — `wiki/concepts/<slug>.md`

Dùng cho: ý tưởng, kỹ thuật, framework, chủ đề trừu tượng.

```markdown
---
type: concept
tags: [<tag1>, <tag2>]
---

# <Tên concept>

## Definition
<1-3 câu định nghĩa concept này>

## Key claims
- <claim quan trọng> — nguồn: [[source-slug]]
- <claim quan trọng> — nguồn: [[source-slug]]

## Related
- [[concept-liên-quan-1]] — <lý do liên quan>
- [[entity-liên-quan]] — <lý do liên quan>

## Contradictions
- [[source-a]] cho rằng X — mâu thuẫn với [[source-b]] (claim Y)

## Ghi chú
<synthesis, insight, câu hỏi mở>
```

---

## Stub page (broken link placeholder)

Tạo nhanh khi lint phát hiện broken link:

```markdown
---
type: <entity | concept>
stub: true
---

# <Tên>

_Trang chưa có nội dung. Được tạo tự động từ wikilink trong [[source-slug]]._

## Mentions
- [[source-slug]] — <context>
```

---

## index.md

```markdown
# Index

Wiki về: <domain>
Tạo: <YYYY-MM-DD> | Cập nhật: <YYYY-MM-DD>
Sources: <N> | Pages: <N>

## Sources
| Page | Tóm tắt | Ngày |
| :--- | :--- | :--- |
| [[source-slug]] | <tóm tắt 1 dòng> | YYYY-MM-DD |

## Entities
| Page | Loại | Tóm tắt |
| :--- | :--- | :--- |
| [[entity-slug]] | person / org / product | <mô tả ngắn> |

## Concepts
| Page | Tóm tắt |
| :--- | :--- |
| [[concept-slug]] | <mô tả ngắn> |
```

---

## log.md entry format

```markdown
## [YYYY-MM-DD] <operation> | <title>
- <key: value>
- <key: value>
```

Operations: `bootstrap` | `ingest` | `query` | `lint` | `update`

Ví dụ:
```markdown
## [2024-03-15] ingest | GPT-4 Review của Nguyễn Văn A
- Raw: `raw/articles/facebook-post-gpt4-review-2024-03-15.md`
- Pages created: `sources/facebook-post-gpt4-review-2024-03-15`, `entities/gpt-4`
- Pages updated: `entities/nguyen-van-a`, `concepts/llm-evaluation`
- Contradictions: [[facebook-post-gpt4-review-2024-03-15]] vs [[techcrunch-benchmark-2024]] trên topic benchmark
```
