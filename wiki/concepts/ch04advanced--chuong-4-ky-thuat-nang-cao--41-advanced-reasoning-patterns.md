# Tree of Thoughts (ToT)

Thay vì đi theo một luồng suy luận duy nhất, agent khám phá nhiều hướng suy luận song song rồi chọn hướng tốt nhất. Cơ chế:

- Sinh ra k "thought" khác nhau tại mỗi bước
- Đánh giá "độ hứa hẹn" của từng thought
- Mở rộng những thought tốt, loại bỏ những thought kém
- Phù hợp: bài toán tìm kiếm, lập kế hoạch, sáng tạo

Ví dụ áp dụng: Thiết kế kiến trúc hệ thống

Root: "Xây dựng hệ thống e-commerce cho 1M user"
├── Thought A: Monolith + cache mạnh
│   ├── A1: PostgreSQL + Redis
│   └── A2: MySQL + Memcached   ← bị loại (điểm thấp)
├── Thought B: Microservices
│   ├── B1: Kubernetes + Kafka  ← được mở rộng tiếp
│   └── B2: Docker Swarm
└── Thought C: Serverless       ← bị loại (chi phí cao)  

[[Tree of Thoughts]]
Một số khái niệm liên quan:

* [[Kubernetes]] là một hệ thống quản lý ứng dụng để phát triển, xây dựng, thử nghiệm và vận hành các ứng dụng. 
* [[Microservices]] là mô hình thiết kế phân tán ứng dụng dựa trên việc chia nhỏ ứng dụng thành nhiều đơn vị nhỏ hơn, mỗi đơn vị có thể được phát triển, cập nhật và quản lý độc lập.

[[Least-to-Most Prompting]]
Chia bài toán phức tạp thành bài toán con đơn giản hơn:

"Trước tiên, hãy liệt kê các câu hỏi con cần trả lời để giải quyết bài toán gốc, rồi trả lời từng câu."