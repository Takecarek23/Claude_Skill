# AutoGen – Conversational Agent Framework

AutoGen (Microsoft) cho phép các agent "trò chuyện" với nhau.  
3.5.1 Đặc điểm
- Agent giao tiếp qua tin nhắn (giống chat)
- Có thể có người dùng thực tham gia (Human Proxy)
- Hỗ trợ code execution tích hợp sẵn  

## Ví dụ: Pair programming agents

from autogen import AssistantAgent, UserProxyAgent  
coder = AssistantAgent(
name="Coder",
system_message="Bạn là lập trình viên Python chuyên nghiệp.",
llm_config={"model": "claude-sonnet-4-6"}
)  

reviewer = AssistantAgent(
name="Reviewer",
system_message="Bạn review code và tìm bug.",
llm_config={"model": "claude-sonnet-4-6"}
)  

user = UserProxyAgent(
name="User",
human_input_mode="TERMINATE",
code_execution_config={"work_dir": "coding"}
)  

user.initiate_chat(
coder,
message="Viết hàm tính số Fibonacci dùng dynamic programming"
)

### Liên kết

- [[Pair programming agents]]: một công cụ hỗ trợ cho phép các agent được thiết kế để tương tác với nhau.
- [[AssistantAgent]], [[UserProxyAgent]] : 2 loại đối tượng cơ bản trong autogen.