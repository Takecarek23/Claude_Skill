---
name: wiki
description: "Build and maintain a persistent LLM-managed knowledge base (wiki) from raw sources. This skill should be used when bootstrapping a new wiki, ingesting sources (file/URL/pasted text), querying the wiki, linting for health issues, or updating pages when sources change."
---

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
