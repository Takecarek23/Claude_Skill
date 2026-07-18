# Đánh giá Agent (Evaluation)

Không thể cải thiện cái không đo lường được!

## 2.6.1 Các metric cơ bản
- Task completion rate : tỷ lệ hoàn thành nhiệm vụ
- Step efficiency      : số bước thực tế / số bước tối ưu
- Tool usage accuracy  : gọi đúng tool, đúng tham số
- Hallucination rate   : tỷ lệ sinh thông tin sai
- Latency              : thời gian hoàn thành
- Cost per task        : chi phí token trung bình mỗi task  

## 2.6.2 Framework đánh giá
- LangSmith  : tracing, monitoring cho LangChain
- Weights & Biases : MLOps, log experiment
- Custom eval set : tự xây dựng bộ test case

[[Đánh giá Agent]] là một khái niệm quan trọng trong việc cải thiện hiệu suất của các hệ thống trí tuệ nhân tạo. Nó liên quan đến việc đo lường và đánh giá các chỉ tiêu khác nhau để đánh giá hiệu suất của hệ thống.

[[Task completion rate]] là tỷ lệ hoàn thành nhiệm vụ, giúp chúng ta đo lường được mức độ hoàn thành của hệ thống. [[Step efficiency]] là số bước thực tế / số bước tối ưu, giúp chúng ta đo lường được mức độ hiệu quả của hệ thống.

[[Tool usage accuracy]] là tỷ lệ gọi đúng tool, đúng tham số, giúp chúng ta đo lường được mức độ chính xác của hệ thống. [[Hallucination rate]] là tỷ lệ sinh thông tin sai, giúp chúng ta đo lường được mức độ sai sót của hệ thống.

[[Latency]] là thời gian hoàn thành, giúp chúng ta đo lường được tốc độ của hệ thống. [[Cost per task]] là chi phí token trung bình mỗi task , giúp chúng ta đo lường được mức độ hiệu quả của hệ thống.

Ngoài ra, còn có các framework đánh giá như [[LangSmith]], [[Weights & Biases]], và [[Custom eval set]].