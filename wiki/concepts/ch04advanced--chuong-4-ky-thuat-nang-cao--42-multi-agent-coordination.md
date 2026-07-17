# Multi-Agent Coordination

## 4.2 Multi-Agent Coordination  

### 4.2.1 Các mô hình phối hợp  
(a) Orchestrator – Worker

Một agent chính (orchestrator) phân công công việc cho các agent chuyên biệt (workers): 

| Agent | Vai trò |
| :--- | :----: |
| Orchestrator | Phân công công việc |
| Research Agent | Tìm kiếm thông tin |
| Writer Agent | Viết nội dung |
| Critic Agent | Review và cải thiện |

(b) Peer-to-Peer (Debate)

Các agent tranh luận với nhau để đạt đồng thuận:

* Agent A đưa ra luận điểm → Agent B phản bác →
* Agent A điều chỉnh → Moderator agent tổng hợp

(c) Pipeline

Output của agent này là input của agent kế tiếp:

| Step | Agent |
| :--- | :----: |
| Data Collector | Thu thập dữ liệu |
| Preprocessor | Chuẩn bị dữ liệu |
| Analyzer | Phân tích dữ liệu |
| Reporter | Báo cáo kết quả |

(d) Blackboard

Các agent chia sẻ "bảng trắng" chung:

- Agent ghi kết quả của mình lên blackboard
- Các agent khác đọc và tiếp tục từ đó

### 4.2.2 Thách thức trong Multi-Agent

- Communication overhead : quá nhiều tin nhắn giữa agents
- Deadlock               : agents chờ nhau không có ai chạy
- Hallucination cascade  : agent A hallucinate → agent B tin và khuếch đại
- Cost management        : mỗi agent call đều tốn token  

### 4.2.3 Best practices

→ Xác định rõ vai trò và ranh giới trách nhiệm từng agent
→ Dùng structured output để agents giao tiếp rõ ràng
→ Giới hạn số lượng "rounds" để tránh vòng lặp vô hạn
→ Log tất cả inter-agent communication để debug