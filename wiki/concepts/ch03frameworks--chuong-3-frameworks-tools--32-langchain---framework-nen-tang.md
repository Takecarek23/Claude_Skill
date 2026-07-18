# LangChain – Framework nền tảng

Phiên bản hiện tại: LangChain v0.3+ (2025)

Cài đặt: pip install langchain langchain-anthropic

## 3.2.1 Các khái niệm cốt lõi

### a) Chain
Chuỗi các bước xử lý nối tiếp nhau:
- prompt_template | llm | output_parser  

### b) Runnable Interface
Mọi thành phần đều implement .invoke(), .stream(), .batch()
→ dễ kết hợp và thay thế  

### c) LCEL (LangChain Expression Language)
Dùng ký hiệu | để nối components:  
- from langchain_anthropic import ChatAnthropic
- from langchain_core.prompts import ChatPromptTemplate
- from langchain_core.output_parsers import StrOutputParser  

prompt = ChatPromptTemplate.from_template(
"Dịch câu sau sang tiếng Anh: {text}"
)
model = ChatAnthropic(model="claude-sonnet-4-6")
parser = StrOutputParser()  
chain = prompt | model | parser
result = chain.invoke({"text": "Xin chào thế giới"})  

### d) Memory trong LangChain
- ConversationBufferMemory    : lưu toàn bộ lịch sử
- ConversationSummaryMemory   : tóm tắt khi quá dài
- VectorStoreRetrieverMemory  : tìm kiếm ngữ nghĩa  

## 3.2.2 Agents trong LangChain
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.tools import tool  
@tool
def search_web(query: str) -> str:
"""Tìm kiếm thông tin trên web."""
# implement thực tế ở đây
return f"Kết quả tìm kiếm cho: {query}"  
agent = create_tool_calling_agent(llm, tools=[search_web], prompt=prompt)
executor = AgentExecutor(agent=agent, tools=[search_web], verbose=True)
executor.invoke({"input": "Thời tiết Sài Gòn hôm nay thế nào?"})  

## 3.2.3 Khi nào dùng LangChain?
✓ Cần prototype nhanh
✓ Tích hợp nhiều loại LLM khác nhau
✓ Cần hệ sinh thái integrations phong phú (100+ connector)
✗ Không phù hợp cho logic agent phức tạp → dùng LangGraph