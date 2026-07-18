# wiki

## 2.4 Tool Calling (Function Calling)

Đây là kỹ năng cốt lõi của AI Agent – cho phép LLM "sử dụng công cụ".

### Cơ chế hoạt động

1. Developer định nghĩa tool với tên, mô tả, và schema tham số
2. LLM đọc danh sách tool và mô tả
3. Khi cần, LLM sinh ra lời gọi tool (tên + tham số)
4. Developer thực thi tool thực sự
5. Kết quả trả lại cho LLM tiếp tục xử lý

### Ví dụ định nghĩa tool với Anthropic SDK

tools = [
{
"name": "get_weather",
"description": "Lấy thông tin thời tiết hiện tại tại một thành phố",
"input_schema": {
"type": "object",
"properties": {
"city": {
"type": "string",
"description": "Tên thành phố, ví dụ: 'Ho Chi Minh City'"
}
},
"required": ["city"]
}
]

### Vòng lặp tool-calling đầy đủ

while True:
response = llm.call(messages=messages, tools=tools)
if response.stop_reason == "end_turn":
break  # Agent hoàn thành
if response.stop_reason == "tool_use":
for tool_call in response.tool_calls:
result = execute_tool(tool_call.name, tool_call.input)
messages.append(tool_result_message(tool_call.id, result))

### Thảo luận

Tool calling là một kỹ năng quan trọng cho AI Agent, giúp chúng có thể tương tác với môi trường bên ngoài và thực hiện các hành động cụ thể. Điều này giúp AI Agent trở nên linh hoạt và có thể xử lý nhiều loại tình huống khác nhau. Tuy nhiên, cũng cần lưu ý rằng tool calling cũng có thể tạo ra sự phức tạp và khó kiểm soát nếu không được sử dụng đúng cách.

### Liên kết

- [[Kỹ năng cốt lõi]]: Đây là kỹ năng cốt lõi của AI Agent.
- [[Anthropic SDK]]: Đây là một trong những công cụ phổ biến nhất cho việc phát triển AI Agent.