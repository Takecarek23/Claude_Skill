# Multi-Agent Coordination

## 4.2 Multi-Agent Coordination

Multi-agent coordination là một kỹ thuật được sử dụng trong nhiều lĩnh vực để các agent độc lập phối hợp với nhau để đạt được mục tiêu chung. Có nhiều mô hình phối hợp khác nhau, bao gồm:

### Các mô hình phối hợp

(a) **Orchestrator – Worker**

Một agent chính (orchestrator) phân công công việc cho các agent chuyên biệt (workers):

* Orchestrator:
	+ Research Agent: tìm kiếm thông tin
	+ Writer Agent: viết nội dung
	+ Critic Agent: review và cải thiện
* Workers:
	+ Research Agent: thực hiện nghiên cứu để cung cấp thông tin cho Writer Agent
	+ Writer Agent: sử dụng thông tin từ Research Agent để viết nội dung
	+ Critic Agent: đánh giá nội dung được viết bởi Writer Agent

### (b) Peer-to-Peer (Debate)

Các agent tranh luận với nhau để đạt đồng thuận:

* Agent A đưa ra luận điểm → Agent B phản bác →
* Agent A điều chỉnh → Moderator agent tổng hợp

### (c) Pipeline

Output của agent này là input của agent kế tiếp:

* Data Collector: thu thập dữ liệu
* Preprocessor: xử lý dữ liệu
* Analyzer: phân tích dữ liệu
* Reporter: báo cáo kết quả

### (d) Blackboard

Các agent chia sẻ "bảng trắng" chung:

* Agent ghi kết quả của mình lên blackboard
* Các agent khác đọc và tiếp tục từ đó

## 4.2.2 Thách thức trong Multi-Agent

- **Communication overhead**: quá nhiều tin nhắn giữa agents
- **Deadlock**: agents chờ nhau không có ai chạy
- **Hallucination cascade**: agent A hallucinate → agent B tin và khuếch đại
- **Cost management**: mỗi agent call đều tốn token

## 4.2.3 Best practices

→ Xác định rõ vai trò và ranh giới trách nhiệm từng agent
→ Dùng structured output để agents giao tiếp rõ ràng
→ Giới hạn số lượng "rounds" để tránh vòng lặp vô hạn
→ Log tất cả inter-agent communication để debug

[[Multi-Agent Coordination]]