# wiki

## Tokenization

LLM không đọc từ, mà đọc token (mảnh từ). 1 token ≈ 0.75 từ tiếng Anh, tiếng Việt thường nhiều token hơn. Context window: giới hạn số token LLM xử lý được mỗi lần. Ảnh hưởng đến: chi phí, tốc độ, khả năng nhớ của agent.

## Temperature & Sampling

- temperature=0   : tất định, tái lặp được (dùng cho agent logic)
- temperature=0.7 : cân bằng sáng tạo/ổn định
- temperature=1.0+: sáng tạo cao, không ổn định
→ Với agent cần ra quyết định chính xác: dùng temperature thấp (0–0.2)

## System Prompt vs User Prompt

- System: định nghĩa vai trò, hành vi, quy tắc của agent
- User  : đầu vào từ người dùng hoặc từ agent khác
- Assistant: lịch sử phản hồi (dùng cho multi-turn)