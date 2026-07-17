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