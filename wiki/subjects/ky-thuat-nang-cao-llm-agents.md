# Kỹ thuật nâng cao cho LLM Agents

## Tổng quan
Chủ đề này khám phá các phương pháp và mô hình tiên tiến trong việc phát triển LLM Agents, bao gồm các kỹ thuật fine-tuning để tối ưu hóa hiệu suất, các chuẩn giao tiếp mới nổi giữa các mô hình và agent, khả năng điều khiển máy tính, cùng với một lộ trình học tập ưu tiên cho các kỹ thuật này.

## Các khái niệm chính
- [[concepts/fine-tuning]] — Quy trình điều chỉnh mô hình ngôn ngữ lớn cho các nhiệm vụ cụ thể của agent, bao gồm các phương pháp như Full fine-tuning, LoRA/QLoRA, PEFT và RLHF.
- [[concepts/lora]] — Low-Rank Adaptation, một phương pháp fine-tuning hiệu quả về tham số.
- [[concepts/qlora]] — Quantized LoRA, phiên bản tối ưu hơn của LoRA.
- [[concepts/peft]] — Parameter-Efficient Fine-Tuning framework, tập hợp các phương pháp fine-tuning hiệu quả tham số.
- [[concepts/rlhf]] — Reinforcement Learning from Human Feedback, phương pháp căn chỉnh mô hình theo phản hồi của con người.
- [[concepts/model-context-protocol]] (MCP) — Chuẩn giao tiếp mở cho phép LLM kết nối chuẩn hóa với data source và tools.
- [[concepts/agent-to-agent-protocol]] (A2A) — Chuẩn giao tiếp giữa các AI agent của các nhà cung cấp khác nhau.
- [[concepts/computer-use-agent]] — Agent có khả năng điều khiển máy tính thông qua giao diện người dùng đồ họa (GUI).
- [[concepts/long-running-agents]] — Agent được thiết kế để hoạt động liên tục trong thời gian dài, yêu cầu quản lý trạng thái và khả năng phục hồi.
- [[concepts/react]] — Phương pháp kết hợp Reasoning và Acting cho agent.
- [[concepts/cot]] — Chain of Thought, kỹ thuật gợi ý cho mô hình suy luận từng bước.
- [[concepts/rag-nang-cao]] — Các kỹ thuật Advanced RAG bao gồm chunking, hybrid search và reranking.
- [[concepts/tree-of-thoughts]] — Kỹ thuật mở rộng suy luận của agent theo dạng cây.
- [[concepts/reflexion]] — Kỹ thuật cho phép agent tự phản tỉnh và cải thiện.

## Kiến trúc / Quy trình
### Phương pháp Fine-tuning
-   **Full fine-tuning**: Điều chỉnh toàn bộ trọng số mô hình, tốn GPU, rủi ro catastrophic forgetting.
-   **LoRA / QLoRA**: Nhẹ hơn, phổ biến, điều chỉnh một tập nhỏ tham số bổ sung.
-   **PEFT**: Khung tổng quát hỗ trợ nhiều kỹ thuật fine-tuning hiệu quả tham số.
-   **RLHF**: Căn chỉnh mô hình dựa trên phản hồi chất lượng từ con người.

### Dataset cho Agent Fine-tuning
-   **Thu thập**: Ghi lại các agent trajectory tốt (input → steps → output) hoặc dùng GPT-4 để tạo synthetic data.
-   **Format**: JSON với cấu trúc `{"messages": [{"role": "system", "content": "..."}, {"role": "user", "content": "..."}, {"role": "assistant", "content": "<thought>...</thought><action>...</action>"}]}`

### Emerging Patterns (2025-2026)
-   **Model Context Protocol (MCP)**: Chuẩn giao tiếp mở cho phép LLM kết nối với data source và tools một cách chuẩn hóa. Thay thế custom tool integration.
-   **Agent-to-Agent Protocol (A2A)**: Chuẩn giao tiếp giữa các AI agent của các nhà cung cấp khác nhau, cho phép tương tác giữa các agent đa nền tảng.
-   **Computer Use Agent**: Agent điều khiển máy tính như người dùng thực thông qua chụp screenshot → phân tích → click/type → lặp lại, tự động hóa bất kỳ tác vụ GUI nào.
-   **Long-running Agents**: Agent chạy hàng giờ, hàng ngày. Cần state persistence mạnh, recovery sau crash, checkpoint và resume, cùng với async notification khi hoàn thành.

## Điểm nổi bật
### Lộ trình học tập ưu tiên cho kỹ thuật nâng cao
-   **Mức 1 (quan trọng nhất)**: [[concepts/react]], [[concepts/cot]] nâng cao, [[concepts/rag-nang-cao]] (chunking, hybrid search, reranking), Agent safety basics (prompt injection, guardrails), Observability và tracing.
-   **Mức 2 (sau khi có project thực tế)**: Multi-agent coordination, Cost optimization, Production deployment.
-   **Mức 3 (chuyên sâu / research)**: [[concepts/tree-of-thoughts]], [[concepts/reflexion]], [[concepts/fine-tuning]], [[concepts/model-context-protocol]] (MCP), [[concepts/computer-use-agent]].

## Liên kết
- Chủ đề liên quan: [[subjects/phat-trien-llm-agents-co-ban]]
- Xem thêm: [[insights/toi-uu-chi-phi-cho-llm-agents]]

## Nguồn
- raw/ch04_advanced.txt