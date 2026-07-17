# wiki

Build a persistent, compounding knowledge base where the LLM writes and maintains all wiki pages from raw sources. Based on Karpathy's LLM Wiki pattern: raw sources are immutable, the LLM owns the `wiki/` layer entirely.

## Files in this skill

Do NOT read these files now. Read only when the operation below requires it.

| File | Contents | Read when |
| :--- | :--- | :--- |
| `references/bootstrap.md` | Initialize a new wiki from scratch | Operation = bootstrap |
| `references/ingest.md` | Process a new source into the wiki | Operation = ingest |
| `references/query.md` | Answer questions from wiki, optionally file answers | Operation = query |
| `references/lint.md` | Health-check: orphans, contradictions, broken links | Operation = lint |
| `references/update.md` | Reconcile pages when a source changes | Operation = update |
| `references/page-templates.md` | Frontmatter + markdown templates for all page types | When creating any new wiki page |
| `scripts/wiki_stats.py` | Orphan detection, broken links, link stats | During lint |
| `scripts/wiki_search.py` | Full-text search over wiki pages | During query when index is large |

## Operation dispatch

Determine the operation from user intent, then read the corresponding reference:

| User says | Operation | Read |
| :--- | :--- | :--- |
| "tạo wiki mới", "khởi tạo", "bootstrap" | bootstrap | `references/bootstrap.md` |
| "ingest", "thêm source", "đọc bài này", URL, file path, pasted text | ingest | `references/ingest.md` |
| "hỏi", "tìm kiếm", "wiki nói gì về", query | query | `references/query.md` |
| "lint", "kiểm tra wiki", "health check" | lint | `references/lint.md` |
| "cập nhật", "source thay đổi", "update" | update | `references/update.md` |

## Key invariants

- `raw/` is **immutable** — LLM reads only, never modifies
- LLM **owns** all files in `wiki/` — creates, updates, cross-references
- All input (file / URL / pasted text) is **saved to `raw/`** before processing
- Cross-links use **Obsidian wikilink format**: `[[page-name]]` or `[[page-name|Display Text]]`
- `index.md` is the navigation hub — updated on every ingest/update
- `log.md` is **append-only** — entries prefixed `## [YYYY-MM-DD] <op> | <title>`
- `SCHEMA.md` defines wiki-specific conventions — read it at session start if present

=== THÔNG TIN ĐOẠN VĂN BẢN ===
File đích sẽ được lưu tại: wiki/concepts/ch02foundations--chuong-2-nen-tang-ky-thuat--22-hieu-llm-o-muc-ky-thuat.md
Chương: CHƯƠNG 2: NỀN TẢNG KỸ THUẬT
Mục: 2.2 Hiểu LLM ở mức kỹ thuật

=== NỘI DUNG GỐC ===
## 2.2 Hiểu LLM ở mức kỹ thuật  
2.2.1 Tokenization
- LLM không đọc từ, mà đọc token (mảnh từ)
- 1 token ≈ 0.75 từ tiếng Anh, tiếng Việt thường nhiều token hơn
- Context window: giới hạn số token LLM xử lý được mỗi lần
- Ảnh hưởng đến: chi phí, tốc độ, khả năng nhớ của agent

2.2.2 Temperature & Sampling
- temperature=0   : tất định, tái lặp được (dùng cho agent logic)
- temperature=0.7 : cân bằng sáng tạo/ổn định
- temperature=1.0+: sáng tạo cao, không ổn định
→ Với agent cần ra quyết định chính xác: dùng temperature thấp (0–0.2)

2.2.3 System Prompt vs User Prompt
- System: định nghĩa vai trò, hành vi, quy tắc của agent
- User  : đầu vào từ người dùng hoặc từ agent khác
- Assistant: lịch sử phản hồi (dùng cho multi-turn)