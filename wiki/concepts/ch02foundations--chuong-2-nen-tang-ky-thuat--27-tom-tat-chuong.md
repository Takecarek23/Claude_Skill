# wiki

Nền tảng cần có trước khi học framework:

*   **Python vững (OOP, async, type hints)**
*   **Hiểu tokenization, temperature, context window**
*   **Biết viết prompt hiệu quả (CoT, ReAct, few-shot)**
*   **Implement tool calling từ scratch**
*   **Hiểu 4 loại memory và khi nào dùng loại nào**
*   **Biết đo lường hiệu quả agent**

Hướng dẫn xây dựng wiki từ những khái niệm cơ bản này:

1.  **Khái niệm cơ bản**: Tokenization, nhiệt độ (temperature), cửa sổ ngữ cảnh (context window) là các khái niệm cần hiểu trước khi học framework.
2.  **Viết prompt hiệu quả**:
    *   CoT: Có thể viết như một câu hỏi hoặc yêu cầu thực hiện task cụ thể
    *   ReAct: Có thể sử dụng để mô tả hành vi của người dùng
    *   few-shot: Sử dụng cho các trường hợp cần thiết chỉ cần vài ví dụ mới.
3.  **Giả lập tool calling từ đầu**:
    *   Đây là một bước quan trọng giúp hiểu rõ cách thực hiện task từ đầu
4.  **Hiểu về 4 loại memory**:
    *   **Short-term memory**: short-term memory chỉ dùng để lưu giữ thông tin tạm thời trong quá trình xử lý dữ liệu.
    *   **Working memory**: Đây chính là nơi tạm giữ các giá trị cần xử lý trước khi chúng được đưa vào làm việc với bộ nhớ ngắn hạn.
    *   **Long-term memory**: Là bộ nhớ lâu dài có khả năng lưu trữ một lượng thông tin khổng lồ
    *   **External memory**: Bộ nhớ ngoài dùng để chứa dữ liệu lớn không thể chứa trong bộ nhớ RAM, giúp tăng tốc độ xử lý và giảm thiểu sự cố.
5.  **Biết đo lường hiệu quả agent**:
    *   Đây là những gì bạn nên làm sau khi tạo một chương trình AI

**Các mối liên hệ quan trọng giữa các khái niệm trên:**

*   Tokenization và nhiệt độ (temperature) đều ảnh hưởng trực tiếp đến hiệu suất của model
*   Cửa sổ ngữ cảnh (context window) giúp model có thể hiểu toàn bộ nội dung bài viết, từ đó đưa ra câu trả lời chính xác.
*   Viết prompt hiệu quả là bước tiên quyết để đánh giá hiệu quả của agent.