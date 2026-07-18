# Prompt Engineering cho Agent

## Chain-of-Thought (CoT)

Hãy giải quyết bài toán sau từng bước một.

Bước 1: Xác định thông tin đã cho
- Xác định vấn đề cần giải quyết
- Lập kế hoạch giải quyết

Bước 2: Xác định thông tin cần tìm
- Tìm kiếm dữ liệu liên quan
- Xác định mục tiêu

Bước 3: Lập kế hoạch giải
- Xác định chiến lược giải quyết
- Lập kế hoạch hành động

Bước 4: Thực hiện
- Thực hiện kế hoạch giải quyết
- Kiểm tra kết quả

Bước 5: Kiểm tra kết quả
- Kiểm tra hiệu suất của phương pháp giải quyết
- Cập nhật kế hoạch cho lần giải quyết tiếp theo

## ReAct Pattern (Reason + Act)

Agent luân phiên giữa suy luận và hành động.

Thought: Tôi cần tìm giá cổ phiếu VNM hôm nay
Action : search_web("VNM stock price today")
Observation: Giá VNM = 72,500 VND
Thought: Đã có dữ liệu, tôi cần so sánh với hôm qua
Action : search_web("VNM stock price yesterday")
Observation: Giá hôm qua = 71,000 VND
Thought: Tăng 2.1%, tôi có thể trả lời
Answer : Cổ phiếu VNM tăng 2.1% so với hôm qua...

## Few-shot Prompting

Cung cấp ví dụ mẫu cho agent.

Input : "Phân loại email: 'Hóa đơn tháng 5 đã sẵn sàng'"
Output: {"category": "billing", "priority": "medium"}
Input : "Phân loại email: 'Server sập khẩn cấp!'"
Output: {"category": "incident", "priority": "critical"}
Input : [email mới của người dùng]
Output: ???  

## System Prompt template cho Agent

Bạn là [TÊN_AGENT], một [VAI_TRÒ].  
NHIỆM VỨ:
[Mô tả rõ ràng nhiệm vụ]  
CÔNG CỤ BẠN CÓ:
- [tool_1]: [mô tả]
- [tool_2]: [mô tả]  
QUY TẮC:
1. Luôn kiểm tra dữ liệu trước khi hành động
2. Nếu không chắc, hỏi người dùng
3. Không thực hiện hành động không thể hoàn tác nếu chưa xác nhận  

ĐỊNH DẠNG OUTPUT:
[Chỉ rõ format JSON, markdown, hoặc plain text]