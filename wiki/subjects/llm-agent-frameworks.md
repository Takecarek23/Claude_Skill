# Các Framework Agent LLM

## Tổng quan
Các framework agent LLM cung cấp cấu trúc và công cụ để xây dựng các ứng dụng sử dụng mô hình ngôn ngữ lớn (LLM), đặc biệt là các hệ thống đa tác nhân (multi-agent) hoặc Retrieval-Augmented Generation (RAG). Chúng giúp quản lý quy trình làm việc phức tạp, điều phối tương tác giữa các tác nhân và tích hợp hiệu quả với các nguồn dữ liệu bên ngoài.

## Các khái niệm chính
- [[concepts/langgraph]] — Framework cho phép định nghĩa các workflow của agent dưới dạng đồ thị, hỗ trợ quản lý trạng thái và luồng điều khiển chi tiết, cũng như các tính năng như [[human-in-the-loop]] và [[checkpointing]].
- [[concepts/crewai]] — Framework tạo đội ngũ agent với vai trò, mục tiêu và công cụ riêng biệt, hoạt động theo quy trình tuần tự (sequential) hoặc phân cấp (hierarchical) để giải quyết các tác vụ phức tạp.
- [[concepts/autogen]] — Framework cho phép các agent "trò chuyện" với nhau thông qua tin nhắn để hợp tác giải quyết vấn đề, hỗ trợ tương tác với người dùng (Human Proxy) và thực thi code tích hợp.
- [[concepts/llamaindex]] — Chuyên về xây dựng hệ thống [[RAG]] và agent tương tác với dữ liệu, với khả năng kết nối dữ liệu từ hơn 100 nguồn, kỹ thuật RAG nâng cao và [[query engines]] mạnh mẽ.

## Kiến trúc / Quy trình
- **LangGraph**: Định nghĩa các bước xử lý và chuyển tiếp trạng thái trong một workflow bằng cách xây dựng một đồ thị. Các agent và công cụ được nhúng vào các node của đồ thị, cho phép kiểm soát luồng thực thi chính xác.
- **CrewAI**: Người dùng định nghĩa các [[Agent]] với `role`, `goal`, `backstory` và `tools` cụ thể. Các [[Task]] được giao cho từng agent, và một [[Crew]] tập hợp các agent và task này, cùng với `Process` (sequential hoặc hierarchical) để điều phối.
- **AutoGen**: Các agent giao tiếp với nhau bằng cách gửi và nhận tin nhắn, tương tự như một cuộc trò chuyện. [[UserProxyAgent]] cho phép người dùng hoặc code thực thi tham gia vào cuộc hội thoại, phản hồi và giám sát.
- **LlamaIndex**: Tập trung vào việc tải dữ liệu từ `Data connectors`, lập chỉ mục dữ liệu (thường vào `VectorStoreIndex`), và sử dụng các [[Query engines]] hoặc [[ReActAgent]] để truy vấn thông tin từ tài liệu đã lập chỉ mục, cung cấp ngữ cảnh cho LLM.

## Điểm nổi bật
- **LangGraph**: Kiểm soát luồng chính xác, [[human-in-the-loop]], [[checkpointing]], [[streaming]] từng bước thực thi, hỗ trợ nhúng [[subgraph]]. Thích hợp khi cần quản lý trạng thái và luồng điều khiển phức tạp.
- **CrewAI**: Mô hình multi-agent rõ ràng, phân công vai trò chuyên biệt, code dễ đọc và dễ bảo trì. Lý tưởng cho các bài toán có thể chia thành nhiều vai trò tương tác.
- **AutoGen**: Khả năng giao tiếp agent dạng chat tự do, hỗ trợ [[code execution]] tích hợp, và cho phép người dùng tham gia vào quy trình (Human Proxy). Phù hợp cho các tình huống cần tương tác linh hoạt giữa các agent.
- **LlamaIndex**: Mạnh về quản lý và tương tác với dữ liệu, đặc biệt là [[RAG]]. Cung cấp các tính năng [[advanced-rag]] như chunk strategy, reranking, hybrid search, và đa dạng các kết nối dữ liệu.

## Liên kết
- Chủ đề liên quan: [[subjects/phat-trien-ung-dung-llm]]
- Xem thêm: [[insights/so-sanh-chon-llm-framework]]

## Nguồn
- raw/ch03_frameworks.txt