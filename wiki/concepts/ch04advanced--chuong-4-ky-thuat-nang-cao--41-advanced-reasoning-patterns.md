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

[[Thiết kế kiến trúc]] [[Cơ chế suy luận song song]] [[Độ hứa hẹn]]