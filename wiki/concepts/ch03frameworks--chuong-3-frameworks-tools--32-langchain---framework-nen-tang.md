# LangChain – Framework nền tảng
LangChain là một framework nền tảng cho phép phát triển các ứng dụng AI mạnh mẽ và linh hoạt. Phiên bản hiện tại của LangChain là v0.3+ (2025) và có thể cài đặt được thông qua pip install langchain langchain-anthropic.

## 3.2.1 Các khái niệm cốt lõi
- **Chuỗi các bước xử lý** (Chain): Là một chuỗi các bước xử lý nối tiếp nhau, bao gồm prompt_template, llm, và output_parser.
  - **prompt_template**: Là một mẫu mã đề xuất cho AI.
  - **llm**: Là mô hình ngôn ngữ lớn được sử dụng để xử lý thông tin.
  - **output_parser**: Là một lớp phân tích thông tin ra từ kết quả của AI.

- **Runnable Interface**: Là một giao diện chạy được cho các thành phần trong LangChain, bao gồm cả chain và các tool khác.
  - Mọi thành phần đều implement .invoke(), .stream(), .batch() để dễ dàng kết hợp và thay thế.

- **LCEL (LangChain Expression Language)**: Là một ngôn ngữ biểu thị dùng để nối các component trong LangChain.
  - Sử dụng ký hiệu | để nối components:

- **Memory trong LangChain**: Có ba loại memory, bao gồm:
    - **ConversationBufferMemory**: Lưu toàn bộ lịch sử cuộc trò chuyện.
    - **ConversationSummaryMemory**: Tóm tắt khi quá dài.
    - **VectorStoreRetrieverMemory**: Tìm kiếm ngữ nghĩa.

- **Agents trong LangChain**: Là các thực thể độc lập có khả năng thực hiện các hành động nhất định, bao gồm cả việc gọi tool và xử lý thông tin.
  - Sử dụng từ khóa `@tool` để tạo một tool mới.
  - Sử dụng từ khóa `create_tool_calling_agent` để tạo một agent mới.

- **Khi nào dùng LangChain?**: Dùng khi cần phải prototype nhanh, tích hợp nhiều loại LLM khác nhau, hoặc có hệ sinh thái integrations phong phú.Không phù hợp cho logic agent phức tạp → dùng LangGraph.

# Khái niệm liên quan
[[LangChain]], [[Framework nền tảng]], [[API]]