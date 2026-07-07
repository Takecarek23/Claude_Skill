# LLM Framework Selection

## Tổng quan
Chủ đề này tổng hợp các framework và công cụ quan trọng trong phát triển ứng dụng LLM, đưa ra hướng dẫn so sánh, lựa chọn và lộ trình học tập đề xuất. Việc lựa chọn framework phù hợp phụ thuộc vào mục tiêu dự án cụ thể, từ prototyping nhanh đến xây dựng các agent phức tạp hoặc hệ thống RAG chuyên sâu.

## Các khái niệm chính
- [[concepts/langchain]] — Hệ sinh thái lớn, thích hợp cho prototype và tích hợp nhanh.
- [[concepts/langgraph]] — Kiểm soát luồng tốt, dùng cho agent phức tạp, stateful, human-in-the-loop.
- [[concepts/crewai]] — Dễ dùng cho các workflow multi-agent.
- [[concepts/autogen]] — Hỗ trợ agent chat và code execution, thích hợp cho pair programming, debate giữa các agent.
- [[concepts/llamaindex]] — Chuyên sâu về RAG (Retrieval Augmented Generation), dùng cho Q&A trên tài liệu lớn.
- [[concepts/agno]] — Framework nhẹ, hiệu năng cao, hướng tới production và scale.
- [[concepts/tavily-search-api]] — API tìm kiếm tối ưu cho AI agent, có structured output.
- [[concepts/e2b]] — Sandbox an toàn cho LLM chạy code.
- [[concepts/zapier]] / [[concepts/make]] — Công cụ kết nối hàng ngàn ứng dụng không cần code.

## Kiến trúc / Quy trình
**Lộ trình học framework đề xuất:**
1.  **Tuần 1-2**: [[concepts/langchain]] cơ bản (chains, tools, memory).
2.  **Tuần 3-4**: [[concepts/langgraph]] (stateful agent, human-in-the-loop).
3.  **Tuần 5**: [[concepts/crewai]] (multi-agent workflow).
4.  **Tuần 6**: [[concepts/llamaindex]] (RAG nâng cao).
5.  **Tuần 7+**: Dự án kết hợp nhiều framework.

**Lựa chọn framework theo mục đích:**
-   **Bắt đầu học**: LangChain + LangGraph.
-   **Multi-agent**: CrewAI.
-   **Tài liệu/RAG**: LlamaIndex.
-   **Code agent**: AutoGen.

## Điểm nổi bật
-   Học framework hiệu quả nhất bằng cách **xây dự án**, không chỉ đọc tài liệu.
-   Luôn cần hiểu "framework đang làm gì" ở tầng thấp hơn.
-   Không cần học tất cả các framework; hãy chọn 1-2 và thành thạo chúng.

## Liên kết
- Chủ đề liên quan: [[subjects/llm-development]]
- Xem thêm: [[subjects/agent-design]]

## Nguồn
- raw/ch03_frameworks.txt