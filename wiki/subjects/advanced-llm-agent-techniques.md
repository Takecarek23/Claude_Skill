# Advanced LLM Agent Techniques

## Tổng quan
Chủ đề này khám phá các kỹ thuật nâng cao để cải thiện hiệu suất, độ an toàn, khả năng quan sát và tối ưu hóa trong quá trình phát triển và triển khai [[subjects/llm-agents]] và các hệ thống [[subjects/retrieval-augmented-generation]] (RAG) phức tạp. Nó bao gồm các chiến lược cho retrieval, reranking, biến đổi truy vấn, xử lý tài liệu, cũng như các biện pháp bảo vệ chống lại tấn công, giảm thiểu hallucination, và quản lý trong môi trường sản xuất.

## Các khái niệm chính
- [[concepts/hybrid-retrieval]] — Kỹ thuật kết hợp cả phương pháp truy xuất dense và sparse để tối ưu hóa kết quả.
- [[concepts/reranking]] — Quá trình sắp xếp lại các chunks được truy xuất bằng cross-encoder để tăng độ phù hợp thực sự với câu hỏi.
- [[concepts/query-transformation]] — Các chiến lược biến đổi câu hỏi (expansion, decomposition, step-back prompting) nhằm cải thiện hiệu quả tìm kiếm.
- [[concepts/raptor]] — Phương pháp xử lý tài liệu đệ quy (Recursive Abstractive Processing) bằng cách cluster và tóm tắt các chunks tương tự.
- [[concepts/prompt-injection-attacks]] — Nguy cơ khi dữ liệu bên ngoài chứa lệnh độc hại, làm thay đổi hành vi của LLM.
- [[concepts/hallucination-mitigation]] — Các phương pháp giảm thiểu hiện tượng LLM tạo ra thông tin không chính xác (Grounding, Citation checking, Self-verification, Confidence scoring).
- [[concepts/human-in-the-loop]] — Thiết kế hệ thống cho phép con người can thiệp và phê duyệt các hành động quan trọng của agent.
- [[concepts/guardrails]] — Lớp bảo vệ bao quanh agent, lọc prompt đầu vào, kiểm tra output và giới hạn sử dụng tool.
- [[concepts/tracing-llm-agents]] — Ghi lại toàn bộ luồng suy nghĩ và hoạt động của agent để giám sát, gỡ lỗi và phân tích hiệu suất.
- [[concepts/cost-optimization-llm]] — Các chiến lược để giảm chi phí hoạt động của agent, bao gồm dùng model nhỏ, cache, tóm tắt history và giới hạn max_iterations.

## Kiến trúc / Quy trình
1.  **Cải thiện Retrieval:** Sử dụng [[concepts/hybrid-retrieval]], Multi-query, HyDE.
2.  **Reranking:** Áp dụng cross-encoder (ví dụ: Cohere Rerank API, BGE Reranker) sau bước retrieval.
3.  **Query Transformation:** Thực hiện Query expansion, Query decomposition, hoặc Step-back prompting.
4.  **Xử lý Tài liệu:** Sử dụng RAPTOR để tổ chức và tóm tắt kiến thức từ chunks.
5.  **An toàn và Độ tin cậy của Agent:**
    -   Phòng chống [[concepts/prompt-injection-attacks]] bằng cách phân tách context, validate input, sandboxed LLM calls.
    -   [[concepts/hallucination-mitigation]] thông qua grounding, trích dẫn nguồn, self-verification.
    -   Triển khai [[concepts/human-in-the-loop]] cho các hành động quan trọng hoặc khi agent có độ tự tin thấp.
    -   Sử dụng [[concepts/guardrails]] (ví dụ: NeMo Guardrails, Guardrails.ai) cho input, output và tool.
6.  **Quan sát và Vận hành trong Sản xuất:**
    -   [[concepts/tracing-llm-agents]] với LangSmith, Langfuse để ghi lại luồng hoạt động.
    -   [[concepts/cost-optimization-llm]] bằng cách dùng model nhỏ, cache, tóm tắt lịch sử, giới hạn vòng lặp.
    -   Sử dụng Async và Concurrency để chạy nhiều agent song song.
    -   Áp dụng các Deployment Patterns phù hợp (Serverless, Containerized, Dedicated GPU, Queue-based).
7.  **Fine-tuning:** Cân nhắc khi cần định dạng output rất đặc thù hoặc kiến thức domain rất chuyên biệt.

## Điểm nổi bật
-   Sự kết hợp giữa các kỹ thuật retrieval (hybrid, multi-query, HyDE) cùng với reranking là rất quan trọng để đạt được chất lượng RAG cao.
-   An toàn (Prompt Injection, Hallucination, Guardrails) và khả năng kiểm soát (Human-in-the-Loop) là yếu tố sống còn cho các LLM agent trong môi trường sản xuất.
-   Tracing là công cụ thiết yếu để hiểu, gỡ lỗi và tối ưu hóa "luồng suy nghĩ" phức tạp của agent.
-   Tối ưu hóa chi phí đòi hỏi một chiến lược tổng thể, từ việc lựa chọn mô hình đến cách triển khai và quản lý tài nguyên.

## Liên kết
- Chủ đề liên quan: [[subjects/retrieval-augmented-generation]]
- Chủ đề liên quan: [[subjects/llm-agents]]
- Xem thêm: [[insights/productionizing-llm-applications]]

## Nguồn
- raw/ch04_advanced.txt