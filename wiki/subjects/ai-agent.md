# AI Agent

## Tổng quan
AI Agent (tác nhân trí tuệ nhân tạo) là một hệ thống phần mềm có khả năng tự động [[concepts/perception|nhận thức]] môi trường, đưa ra quyết định ([[concepts/reasoning|suy luận]]) và thực hiện hành động để đạt được mục tiêu được giao mà không cần sự can thiệp liên tục của con người.
Công thức định nghĩa chính thức: Agent = Perception + Reasoning + Action.
Khác biệt so với chatbot thông thường ở chỗ chatbot chỉ phản xạ đơn thuần (nhận input → sinh output), trong khi AI Agent nhận mục tiêu → lập kế hoạch → thực thi nhiều bước → đánh giá kết quả, thể hiện khả năng tự chủ cao hơn.

## Các khái niệm chính
- [[concepts/perception]] — Khả năng của Agent để thu thập và xử lý thông tin từ môi trường.
- [[concepts/reasoning]] — Khả năng của Agent để xử lý thông tin, đưa ra quyết định và lập kế hoạch.
- [[concepts/action]] — Khả năng của Agent để thực hiện các thao tác trong môi trường sau khi đã suy luận và lập kế hoạch.
- [[concepts/tool-calling]] — Cho phép Large Language Model (LLM) gọi các hàm hoặc API bên ngoài để tương tác với thế giới thực.
- [[concepts/memory-management]] — Hệ thống quản lý thông tin mà Agent đã thu thập được, bao gồm Short-term, Long-term, Episodic và Semantic Memory.
- [[concepts/planning-and-reasoning]] — Các kỹ thuật như Chain-of-Thought (CoT), ReAct, Tree-of-Thoughts được sử dụng để Agent lập kế hoạch và suy luận phức tạp.

## Kiến trúc / Quy trình
Kiến trúc tổng quát của một LLM-based Agent bao gồm các thành phần chính sau:
1.  **LLM Core (Brain – Reasoning Engine):** Là "bộ não" của Agent, nơi thực hiện các quá trình suy luận phức tạp.
2.  **Memory:** Lưu trữ thông tin cần thiết cho Agent, có thể bao gồm:
    *   Short-term memory: Ngữ cảnh hiện tại.
    *   Long-term memory: Kiến thức tích lũy theo thời gian.
    *   Episodic memory: Các sự kiện cụ thể đã xảy ra.
    *   Semantic memory: Kiến thức khái niệm.
3.  **Tools:** Các công cụ bên ngoài mà Agent có thể sử dụng để tương tác với môi trường, ví dụ:
    *   Web search (Tìm kiếm web)
    *   Code executor (Thực thi mã)
    *   File I/O (Đọc/ghi file)
    *   API calls (Gọi API)
4.  **Planning Module:** Xử lý việc lập kế hoạch và thực thi nhiệm vụ, bao gồm:
    *   Task decompose (Phân rã nhiệm vụ)
    *   ReAct / CoT (Kết hợp hành động và suy nghĩ)
    *   Self-reflection (Tự phản chiếu để cải thiện)

## Điểm nổi bật
-   Sự bùng nổ của AI Agent (2023-2026) được thúc đẩy bởi sự mạnh mẽ của [[concepts/large-language-model|LLM]] (GPT-4, Claude 3, Gemini Ultra), khả năng [[concepts/tool-calling|Tool use]], [[concepts/long-context|Long context]], các Frameworks trưởng thành (LangChain, LlamaIndex, CrewAI, AutoGen) và nhu cầu thực tế về tự động hóa workflow.
-   Ứng dụng đa dạng trong nhiều lĩnh vực: lập trình (Devin, GitHub Copilot Workspace), nghiên cứu (Perplexity Deep Research, Elicit), kinh doanh (tự động hóa email, CRM), y tế (hỗ trợ chẩn đoán), giáo dục (gia sư cá nhân hóa), tài chính (phân tích thị trường).
-   Tóm lại, AI Agent = LLM + Memory + Tools + Planning, khác biệt với chatbot ở khả năng tự chủ, thực hiện đa bước và duy trì trạng thái.

## Liên kết
- Chủ đề liên quan: [[subjects/large-language-models-fundamentals]]
- Khái niệm liên quan: [[concepts/chatbot]]

## Nguồn
- raw/ch01_introduction.txt