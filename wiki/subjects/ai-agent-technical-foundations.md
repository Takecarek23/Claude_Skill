# Nền tảng Kỹ thuật cho AI Agent

## Tổng quan
Chủ đề này tổng hợp các kiến thức và kỹ năng kỹ thuật thiết yếu cần có để bắt đầu học và phát triển AI Agent. Nó bao gồm nền tảng Python cần thiết, cách hiểu và tương tác với Large Language Models (LLM) ở mức kỹ thuật, và các kỹ thuật Prompt Engineering chuyên biệt để xây dựng các agent hiệu quả.

## Các khái niệm chính
- [[concepts/python-foundations-for-ai-agent]] — Các kỹ năng Python cơ bản và thư viện cần thiết như OOP, async/await, type hints, pydantic.
- [[concepts/llm-technical-understanding]] — Hiểu về cách LLM hoạt động từ góc độ kỹ thuật, bao gồm [[concepts/tokenization]], [[concepts/temperature-sampling]], [[concepts/system-user-prompts]], và [[concepts/structured-output]].
- [[concepts/prompt-engineering-for-agents]] — Các kỹ thuật tối ưu hóa lời nhắc để điều khiển hành vi của agent, như [[concepts/chain-of-thought]], [[concepts/react-pattern]], và [[concepts/few-shot-prompting]].

## Kiến trúc / Quy trình
Để xây dựng một AI Agent vững chắc, cần theo lộ trình sau:
1.  **Nền tảng Python:** Vững vàng các kỹ năng lập trình Python cơ bản (OOP, async/await, type hints) và quen thuộc với các thư viện như `requests`, `pydantic`, `json`, `logging`.
2.  **Hiểu biết về LLM:** Nắm vững các khái niệm kỹ thuật của LLM như [[concepts/tokenization]], [[concepts/context-window]], [[concepts/temperature-sampling]] để điều khiển và tối ưu hóa hiệu suất của agent.
3.  **Tương tác có cấu trúc:** Áp dụng các phương pháp như [[concepts/structured-output]] (JSON mode, Function calling, Pydantic parsing) để đảm bảo LLM trả về dữ liệu mà agent có thể xử lý tự động.
4.  **Kỹ thuật Prompt Engineering:** Sử dụng các mẫu prompt chuyên biệt như [[concepts/chain-of-thought]] và [[concepts/react-pattern]] để nâng cao khả năng suy luận và ra quyết định của agent.

## Điểm nổi bật
-   [[concepts/python-programming]] với [[concepts/async-await]] và [[concepts/type-hints]] là rất quan trọng cho hiệu suất và tính rõ ràng của code agent.
-   [[concepts/tokenization]] và [[concepts/context-window]] ảnh hưởng trực tiếp đến chi phí và khả năng xử lý của LLM.
-   [[concepts/temperature-sampling]] cần được điều chỉnh cẩn thận (thường là thấp) khi agent cần ra quyết định chính xác.
-   [[concepts/structured-output]] là yếu tố then chốt giúp agent tự động hóa việc xử lý phản hồi từ LLM.
-   [[concepts/chain-of-thought]] và [[concepts/react-pattern]] là các kỹ thuật mạnh mẽ để cải thiện khả năng suy luận và thực hiện hành động của agent.

## Liên kết
-   Chủ đề liên quan: [[subjects/ai-agent-development-roadmap]]
-   Xem thêm: [[insights/choosing-llm-temperature]]

## Nguồn
-   raw/ch02_foundations.txt