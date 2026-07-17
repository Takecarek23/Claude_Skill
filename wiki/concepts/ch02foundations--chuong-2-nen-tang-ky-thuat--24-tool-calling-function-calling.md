# wiki

### Tool Calling (Function Calling)

#### Cơ chế hoạt động

1. Developer định nghĩa tool với tên, mô tả, và schema tham số
2. LLM đọc danh sách tool và mô tả
3. Khi cần, LLM sinh ra lời gọi tool (tên + tham số)
4. Developer thực thi tool thực sự
5. Kết quả trả lại cho LLM tiếp tục xử lý

#### Ví dụ định nghĩa tool với Anthropic SDK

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

#### Vòng lặp tool-calling đầy đủ

while True:
response = llm.call(messages=messages, tools=tools)  
if response.stop_reason == "end_turn":
break  # Agent hoàn thành  
if response.stop_reason == "tool_use":
for tool_call in response.tool_calls:
result = execute_tool(tool_call.name, tool_call.input)
messages.append(tool_result_message(tool_call.id, result))

### Khái niệm liên quan

* **Tool**: Một công cụ hoặc chức năng được định nghĩa bởi một người phát triển.
* **LLM**: Một mô hình ngôn ngữ sâu rộng được sử dụng để thực hiện các tác vụ như gọi tool.
* **Anthropic SDK**: Một bộ giải pháp cho phép phát triển các tool và các mô hình ngôn ngữ.

### Liên kết

[[Tool-calling]] [[LLM]] [[Anthropic SDK]]

### Notes

* Việc gọi tool là một kỹ năng cốt lõi của AI Agent, cho phép LLM "sử dụng công cụ" để thực hiện các tác vụ phức tạp.
* Anthropic SDK là một bộ giải pháp mạnh mẽ cho việc phát triển các tool và các mô hình ngôn ngữ.