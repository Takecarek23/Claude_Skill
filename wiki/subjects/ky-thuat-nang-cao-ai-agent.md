# Kỹ thuật Nâng cao AI Agent

## Tổng quan
Chủ đề này khám phá các kỹ thuật tiên tiến được sử dụng để phát triển và tối ưu hóa [[subjects/ai-agent]] phức tạp. Nó bao gồm các mẫu suy luận nâng cao, chiến lược phối hợp đa agent, và các phương pháp cải tiến [[concepts/retrieval-augmented-generation]] (RAG).

## Các khái niệm chính
- [[concepts/tree-of-thoughts]] — Một kỹ thuật suy luận giúp agent khám phá nhiều hướng suy luận song song.
- [[concepts/reflexion]] — Cơ chế cho phép agent tự phản tư và học hỏi từ những thất bại trước đó.
- [[concepts/self-consistency]] — Phương pháp tăng độ chính xác của LLM bằng cách lấy câu trả lời xuất hiện nhiều nhất qua nhiều lần gọi.
- [[concepts/least-to-most-prompting]] — Chiến lược chia bài toán phức tạp thành các bài toán con đơn giản hơn để giải quyết tuần tự.
- [[concepts/multi-agent-coordination]] — Các mô hình và thách thức khi nhiều agent tương tác và làm việc cùng nhau để hoàn thành một nhiệm vụ.
- [[concepts/advanced-rag]] — Các kỹ thuật tối ưu hóa quy trình Retrieval-Augmented Generation ngoài RAG cơ bản.
- [[concepts/chunking-strategy]] — Các phương pháp chia nhỏ tài liệu để tìm kiếm và truy xuất thông tin hiệu quả hơn.
- [[concepts/retrieval-methods]] — Các cách thức để trích xuất thông tin liên quan, bao gồm Dense retrieval và Sparse retrieval.

## Kiến trúc / Quy trình
### Mô hình phối hợp Multi-Agent
- **Orchestrator – Worker**: Một agent chính phân công việc cho các agent chuyên biệt.
- **Peer-to-Peer (Debate)**: Các agent tranh luận để đạt đồng thuận.
- **Pipeline**: Output của agent này là input của agent kế tiếp.
- **Blackboard**: Các agent chia sẻ thông tin trên một "bảng trắng" chung.

### Quy trình RAG Nâng cao
Bổ sung các chiến lược [[concepts/chunking-strategy]] và [[concepts/retrieval-methods]] tinh vi vào luồng RAG cơ bản (embed → store → retrieve → generate) để cải thiện độ chính xác và liên quan của thông tin được truy xuất.

## Điểm nổi bật
- Các mẫu suy luận nâng cao giúp [[subjects/ai-agent]] đưa ra quyết định tốt hơn và học hỏi từ kinh nghiệm.
- Phối hợp đa agent cho phép giải quyết các nhiệm vụ phức tạp bằng cách phân chia trách nhiệm, nhưng cần quản lý thách thức về giao tiếp và trùng lặp.
- RAG nâng cao cải thiện đáng kể khả năng truy xuất thông tin, dẫn đến đầu ra của LLM chính xác và đầy đủ hơn.
- Việc xác định rõ vai trò và sử dụng structured output là chìa khóa cho multi-agent coordination hiệu quả.

## Liên kết
- Chủ đề cha: [[subjects/ai-agent]]
- Khái niệm liên quan: [[concepts/retrieval-augmented-generation]]

## Nguồn
- raw/ch04_advanced.txt