# Fine-tuning và Custom Models

Fine-tuning là kỹ thuật nâng cao hiệu suất của mô hình ngôn ngữ sâu (LLM) trên một dataset cụ thể. Khi nào nên sử dụng fine-tuning thay vì prompt engineering?

- Cần format output rất đặc thù
- Domain knowledge rất chuyên biệt
- Chi phí inference quá cao (fine-tune model nhỏ hơn)
- Không nên: khi prompt engineering đã đủ tốt

### Phương pháp Fine-tuning

#### a) Full fine-tuning

Tốn GPU, rủi ro catastrophic forgetting.

#### b) LoRA / QLoRA

Nhẹ hơn, phổ biến nhất hiện tại.

#### c) PEFT

Parameter-Efficient Fine-Tuning framework

#### d) RLHF

Căn chỉnh theo feedback con người

### Dataset cho Agent fine-tuning

Thu thập:

- Ghi lại các agent trajectory tốt (input → steps → output)
- Có thể dùng GPT-4 để synthetic data

Format:
```
{
  "messages": [
    {
      "role": "system",
      "content": "Bạn là agent..."
    },
    {
      "role": "user",
      "content": "Nhiệm vụ..."
    },
    {
      "role": "assistant",
      "content": "<thought>...</thought><action>...</action>"
    }
  ]
}
```

[[Fine-tuning và Custom Models]] là một kỹ thuật nâng cao hiệu suất của mô hình ngôn ngữ sâu (LLM) trên một dataset cụ thể.