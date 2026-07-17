# 3.6 LlamaIndex – RAG và Knowledge Agent

Chuyên về xây dựng hệ thống RAG và agent tương tác với dữ liệu.

## Điểm mạnh
- Data connectors: tải dữ liệu từ 100+ nguồn (PDF, web, DB, API)
- Advanced RAG   : chunk strategy, reranking, hybrid search
- Query engines  : trả lời câu hỏi về dữ liệu phức tạp

## Ví dụ: Agent trả lời câu hỏi từ tài liệu
```markdown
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

[[LlamaIndex]] là một hệ thống RAG giúp xây dựng và tương tác với dữ liệu. Nó cung cấp các công cụ nâng cao như Data connectors, Advanced RAG và Query engines.

[[RAG]] là một loại máy học có thể tìm kiếm thông tin trong các nguồn khác nhau như PDF, web, DB, API. [[LlamaIndex]] sử dụng công nghệ này để tạo ra một hệ thống tìm kiếm tự động hóa.

[[Knowledge Agent]] là một loại agent được thiết kế để tương tác với dữ liệu và trả lời câu hỏi của người dùng. [[LlamaIndex]] cung cấp công cụ xây dựng Knowledge Agent giúp người dùng tạo ra các agent có thể trả lời câu hỏi về dữ liệu phức tạp.

[[Data Connectors]] là một phần quan trọng của [[LlamaIndex]]. Nó cung cấp khả năng tải dữ liệu từ nhiều nguồn khác nhau, giúp người dùng dễ dàng tích hợp dữ liệu vào hệ thống.