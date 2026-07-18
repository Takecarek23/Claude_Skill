# 4.5 Agent Observability & Production

## 4.5.1 Tracing
Ghi lại toàn bộ "luồng suy nghĩ" của agent:
- Mỗi LLM call: input, output, latency, cost
- Mỗi tool call: tên, tham số, kết quả
- Toàn bộ conversation history  
[[Tracing]] là quá trình thu thập và phân tích dữ liệu về các hoạt động diễn ra trong hệ thống. Trong ngữ cảnh của agent observability, tracing giúp hiểu rõ hơn về luồng suy nghĩ của agent, bao gồm cả LLM call và tool call.

## 4.5.2 Cost Optimization
Agent tiêu thụ nhiều token hơn chatbot thông thường:
Chiến lược tiết kiệm:
(a) Dùng model nhỏ cho subtask đơn giản
(b) Cache kết quả tool call (nếu idempotent)
(c) Tóm tắt conversation history thay vì lưu full
(d) Giới hạn max_iterations của agent
(e) Dùng batching cho xử lý bulk  
[[Cost Optimization]] là quá trình tìm kiếm và thực hiện các chiến lược để giảm thiểu chi phí sử dụng agent. Các chiến lược này bao gồm dùng model nhỏ hơn cho subtask đơn giản,.cache kết quả tool call,...