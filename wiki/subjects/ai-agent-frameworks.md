# AI Agent Frameworks

## Tổng quan
Chủ đề này tổng hợp các framework và công cụ chính yếu được sử dụng trong việc phát triển và triển khai AI Agents. Nó bao gồm một bản đồ hệ sinh thái phân tầng, từ các nhà cung cấp mô hình ngôn ngữ lớn (LLM Providers) đến hạ tầng hỗ trợ, tập trung vào hai framework nền tảng là [[concepts/langchain]] và [[concepts/langgraph]].

## Các khái niệm chính
- [[concepts/langchain]] — Một framework nền tảng để prototype nhanh và tích hợp nhiều loại LLM khác nhau.
- [[concepts/langgraph]] — Một extension của LangChain, dùng để xây dựng các agent có trạng thái phức tạp dưới dạng đồ thị có hướng.
- [[concepts/llm-providers]] — Các nhà cung cấp chính của các mô hình ngôn ngữ lớn như OpenAI, Anthropic, Google, Mistral, Meta, và Ollama.
- [[concepts/orchestration-frameworks]] — Các framework giúp quản lý và điều phối luồng xử lý cho agent, bao gồm LangChain, LlamaIndex, Haystack, DSPy.
- [[concepts/agent-frameworks]] — Các framework chuyên biệt để xây dựng agent, như LangGraph, CrewAI, AutoGen, Semantic Kernel, Agno.
- [[concepts/infrastructure-ai-agent]] — Các thành phần hạ tầng cần thiết như Vector DB (Chroma, Pinecone), công cụ Tracing (LangSmith) và nền tảng Deploy (Modal, Fly.io).

## Kiến trúc / Quy trình
Hệ sinh thái frameworks được chia thành các tầng chức năng:

- **Tầng 1 – LLM Providers**: Cung cấp các mô hình ngôn ngữ nền tảng.
    - Ví dụ: OpenAI, Anthropic, Google, Mistral, Meta (Llama), Ollama (local)
- **Tầng 2 – Orchestration Frameworks**: Quản lý và kết nối các thành phần.
    - Ví dụ: LangChain, LlamaIndex, Haystack, DSPy
- **Tầng 3 – Agent Frameworks**: Cung cấp cấu trúc và logic để xây dựng các AI Agent.
    - Ví dụ: LangGraph, CrewAI, AutoGen, Semantic Kernel, Agno
- **Tầng 4 – Infrastructure**: Hỗ trợ lưu trữ, theo dõi và triển khai.
    - Ví dụ: Vector DB (Chroma, Pinecone), Tracing (LangSmith), Deploy (Modal, Fly.io)

## Điểm nổi bật
- Hệ sinh thái phát triển mạnh mẽ, cung cấp nhiều lựa chọn cho từng tầng phát triển.
- [[concepts/langchain]] là một framework linh hoạt, phù hợp cho việc prototype nhanh và tận dụng hệ sinh thái integrations rộng lớn.
- [[concepts/langgraph]] giải quyết vấn đề logic agent phức tạp bằng cách mô hình hóa agent dưới dạng đồ thị có trạng thái.

## Liên kết
- Xem thêm: [[concepts/langchain]]
- Xem thêm: [[concepts/langgraph]]

## Nguồn
- raw/ch03_frameworks.txt