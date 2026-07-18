# Fine-tuning và Custom Models

Fine-tuning là quá trình cải thiện hiệu suất của mô hình ngôn ngữ sâu (LLM) cho một nhiệm vụ cụ thể bằng cách huấn luyện nó trên dữ liệu có sẵn. Quá trình này khác với việc prompt engineering, trong đó tạo ra các câu hỏi hoặc yêu cầu cụ thể để lấy ra thông tin từ LLM.

## Khi nào nên fine-tune thay vì prompt engineer?

- Cần format output rất đặc thù
- Domain knowledge rất chuyên biệt
- Chi phí inference quá cao (fine-tune model nhỏ hơn)
- Không nên: khi prompt engineering đã đủ tốt

## Phương pháp fine-tuning

(a) Full fine-tuning: tốn GPU, rủi ro catastrophic forgetting

(b) LoRA / QLoRA: nhẹ hơn, phổ biến nhất hiện tại

(c) PEFT (Parameter-Efficient Fine-Tuning framework): hiệu suất cao với chi phí inference thấp

(d) RLHF (Căn chỉnh theo feedback con người): cải thiện hiệu suất bằng cách sử dụng phản hồi từ con người

## Dataset cho Agent fine-tuning

Thu thập:

- Ghi lại các agent trajectory tốt (input → steps → output)
- Có thể dùng GPT-4 để synthetic data

Format:

{"messages": [
{"role": "system", "content": "Bạn là agent..."},
{"role": "user",   "content": "Nhiệm vụ..."},
{"role": "assistant", "content": "<thought>...</thought><action>...</action>"}
]}

[Fine-tuning và Custom Models](https://en.wikipedia.org/wiki/LLM)