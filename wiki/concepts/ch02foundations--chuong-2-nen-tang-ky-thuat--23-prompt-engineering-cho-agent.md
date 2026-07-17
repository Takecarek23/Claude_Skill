# Prompt Engineering cho Agent

### 2.3 Prompt Engineering cho Agent
2.3.1 Chain-of-Thought (CoT)
Yêu cầu LLM "suy nghĩ từng bước" trước khi trả lời:
Ví dụ:
"Hãy giải quyết bài toán sau từng bước một.
Bước 1: Xác định thông tin đã cho
Bước 2: Xác định thông tin cần tìm
Bước 3: Lập kế hoạch giải
Bước 4: Thực hiện
Bước 5: Kiểm tra kết quả"
[2.3.1 Chain-of-Thought (CoT)](https://en.wikipedia.org/wiki/Chain_of_thought)

### 2.3.2 ReAct Pattern (Reason + Act)
Agent luân phiên giữa suy luận và hành động:
Thought: Tôi cần tìm giá cổ phiếu VNM hôm nay
Action : search_web("VNM stock price today")
Observation: Giá VNM = 72,500 VND
Thought: Đã có dữ liệu, tôi cần so sánh với hôm qua
Action : search_web("VNM stock price yesterday")
Observation: Giá hôm qua = 71,000 VND
Thought: Tăng 2.1%, tôi có thể trả lời
Answer : Cổ phiếu VNM tăng 2.1% so với hôm qua...
[2.3.2 ReAct Pattern (Reason + Act)](https://en.wikipedia.org/wiki/ReAct_pattern)

### 2.3.3 Few-shot Prompting
Cung cấp ví dụ mẫu cho agent:
Input : "Phân loại email: 'Hóa đơn tháng 5 đã sẵn sàng'"
Output: {"category": "billing", "priority": "medium"}
[2.3.3 Few-shot Prompting](https://en.wikipedia.org/wiki/Few_shot_learning)
Input : "Phân loại email: 'Server sập khẩn cấp!'"
Output: {"category": "incident", "priority": "critical"}
[2.3.3 Few-shot Prompting](https://en.wikipedia.org/wiki/Few_shot_learning)

### 2.3.4 System Prompt template cho Agent
----------------------------------------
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
----------------------------------------
[2.3.4 System Prompt template cho Agent](https://en.wikipedia.org/wiki/Prompt_engineering)