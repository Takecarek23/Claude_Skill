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

== LangGraph ==

LangGraph là extension của LangChain, dùng để xây dựng agent dưới dạng đồ thị có hướng (directed graph). Triết lý: Agent = Graph (đỉnh = action, cạnh = điều kiện chuyển trạng thái)

### Khái niệm cốt lõi
- State    : trạng thái được chia sẻ giữa các node
- Node     : một bước xử lý (gọi LLM, gọi tool, xử lý kết quả)
- Edge     : kết nối giữa các node, có thể có điều kiện
- Graph    : toàn bộ luồng xử lý

### Ví dụ: Agent với vòng lặp ReAct
```python
from langgraph.graph import StateGraph, END
from typing import TypedDict, Annotated
import operator

class AgentState(TypedDict):
    messages: Annotated[list, operator.add]
    next_action: str

def call_llm(state: AgentState):
    # Gọi LLM, trả về action tiếp theo
    pass

def execute_tool(state: AgentState):
    # Thực thi tool được chỉ định
    pass

def should_continue(state: AgentState):
    if state["next_action"] == "end":
        return END
    return "execute_tool"

workflow = StateGraph(AgentState)
workflow.add_node("llm", call_llm)
workflow.add_node("tool", execute_tool)
workflow.add_edge("tool", "llm")
workflow.add_conditional_edges("llm", should_continue)
workflow.set_entry_point("llm")

app = workflow.compile()
```
### Tính năng nổi bật
- Human-in-the-loop : dừng agent để chờ người dùng xác nhận
- Checkpointing      : lưu và khôi phục trạng thái agent
- Streaming          : stream từng bước thực thi
- Subgraph           : nhúng graph nhỏ vào graph lớn