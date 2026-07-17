# LangGraph – Agent có trạng thái phức tạp

LangGraph là extension của LangChain, dùng để xây dựng agent dưới dạng đồ thị có hướng (directed graph). Triết lý: Agent = Graph (đỉnh = action, cạnh = điều kiện chuyển trạng thái)

## 3.3.1 Khái niệm cốt lõi
- **State**: trạng thái được chia sẻ giữa các node
- **Node**: một bước xử lý (gọi LLM, gọi tool, xử lý kết quả)
- **Edge**: kết nối giữa các node, có thể có điều kiện
- **Graph**: toàn bộ luồng xử lý

## 3.3.2 Ví dụ: Agent với vòng lặp ReAct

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

## 3.3.3 Tính năng nổi bật

- **Human-in-the-loop**: dừng agent để chờ người dùng xác nhận
- **Checkpointing**: lưu và khôi phục trạng thái agent
- **Streaming**: stream từng bước thực thi
- **Subgraph**: nhúng graph nhỏ vào graph lớn