# LlamaIndex - RAG và Knowledge Agent

Chuyên về xây dựng hệ thống RAG và agent tương tác với dữ liệu.

## 3.6 Điểm mạnh
- **Data connectors**: tải dữ liệu từ 100+ nguồn (PDF, web, DB, API)
- **Advanced RAG**: chunk strategy, reranking, hybrid search
- **Query engines**: trả lời câu hỏi về dữ liệu phức tạp

## Ví dụ: Agent trả lời câu hỏi từ tài liệu

```python
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader
from llama_index.core.agent import ReActAgent
from llama_index.core.tools import QueryEngineTool  

# Load và index tài liệu
documents = SimpleDirectoryReader("./docs").load_data()
index = VectorStoreIndex.from_documents(documents)
query_engine = index.as_query_engine()  

# Tạo tool từ query engine
doc_tool = QueryEngineTool.from_defaults(
    query_engine=query_engine,
    description="Tìm kiếm thông tin trong tài liệu công ty"
)  

agent = ReActAgent.from_tools([doc_tool], llm=llm, verbose=True)
response = agent.chat("Chính sách nghỉ phép năm 2025 là gì?")
```

[[LlamaIndex]] là một công cụ hỗ trợ xây dựng hệ thống RAG và agent tương tác với dữ liệu.

[[RAG]] (Reactive Agent Framework) là một framework để tạo ra cácagent tương tác với dữ liệu, cho phép các ứng dụng tương tác với dữ liệu phức tạp một cách linh hoạt.

[[Query Engine]] là một công cụ giúp trả lời câu hỏi về dữ liệu phức tạp, cho phép các ứng dụng tìm kiếm và trả lời câu hỏi về dữ liệu một cách nhanh chóng và hiệu quả.

[[Data Connectors]] là các công cụ hỗ trợ tải dữ liệu từ nhiều nguồn khác nhau (PDF, web, DB, API), cho phép các ứng dụng tích hợp dữ liệu từ nhiều nguồn vào hệ thống RAG.