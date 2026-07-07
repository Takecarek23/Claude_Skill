# AI Agent Foundations

## Tổng quan
Chương này tổng hợp các kiến thức nền tảng quan trọng cần nắm vững trước khi đi sâu vào các framework và công cụ xây dựng [[subjects/ai-agents|AI Agent]]. Các chủ đề chính bao gồm [[concepts/tool-calling]], các loại [[concepts/ai-agent-memory]], quy trình [[concepts/retrieval-augmented-generation|RAG]] sử dụng [[concepts/vector-database]], và phương pháp [[concepts/agent-evaluation]].

## Các khái niệm chính
- [[concepts/tool-calling]] — Kỹ năng cho phép [[concepts/llm|LLM]] "sử dụng công cụ" bằng cách sinh ra lời gọi tool với tên và tham số.
- [[concepts/ai-agent-memory]] — Tập hợp các chiến lược để lưu trữ và truy xuất thông tin, bao gồm In-context memory (ngắn hạn), External memory (dài hạn), Episodic memory (ghi nhớ sự kiện), và Semantic memory (kiến thức domain).
- [[concepts/retrieval-augmented-generation|RAG]] — Quy trình sử dụng [[concepts/vector-database]] để truy xuất và đưa thông tin từ nguồn bên ngoài vào context của [[concepts/llm|LLM]], cung cấp [[concepts/long-term-memory]] cho Agent.
- [[concepts/agent-evaluation]] — Các phương pháp và metric để đo lường hiệu suất, độ chính xác, và chi phí của [[subjects/ai-agents|AI Agent]].

## Kiến trúc / Quy trình

### Cơ chế hoạt động của Tool Calling
1. Developer định nghĩa tool với tên, mô tả, và schema tham số.
2. LLM đọc danh sách tool và mô tả.
3. Khi cần, LLM sinh ra lời gọi tool (tên + tham số).
4. Developer thực thi tool thực sự.
5. Kết quả trả lại cho LLM tiếp tục xử lý.

### Vòng lặp Tool-Calling đầy đủ
```python
while True:
    response = llm.call(messages=messages, tools=tools)

    if response.stop_reason == "end_turn":
        break  # Agent hoàn thành

    if response.stop_reason == "tool_use":
        for tool_call in response.tool_calls:
            result = execute_tool(tool_call.name, tool_call.input)
            messages.append(tool_result_message(tool_call.id, result))
```

### Quy trình RAG cơ bản
1. Chunk văn bản thành đoạn nhỏ (~500 tokens).
2. Embed mỗi chunk thành vector (dùng embedding model).
3. Lưu vào [[concepts/vector-database]].
4. Khi agent cần thông tin: embed query → tìm chunk gần nhất.
5. Đưa chunk vào context → LLM trả lời.

## Điểm nổi bật
- **[[concepts/tool-calling|Tool Calling]] (Function Calling)** là kỹ năng cốt lõi của [[subjects/ai-agents|AI Agent]], cho phép [[concepts/llm|LLM]] tương tác với môi trường bên ngoài.
- **Bốn loại memory** cung cấp các phương pháp khác nhau để [[subjects/ai-agents|AI Agent]] duy trì thông tin:
    - **In-context memory:** Giới hạn bởi [[concepts/context-window]], mất khi kết thúc session.
    - **External memory:** Lưu vào database, file, [[concepts/vector-database]], truy xuất qua [[concepts/retrieval-augmented-generation|RAG]].
    - **Episodic memory:** Ghi nhớ các sự kiện đã xảy ra.
    - **Semantic memory:** Kiến thức domain được embed vào [[concepts/vector-database]].
- **[[concepts/vector-database]]** là công cụ quan trọng cho [[concepts/long-term-memory]] qua [[concepts/retrieval-augmented-generation|RAG]]. Các công cụ phổ biến bao gồm Chroma, Pinecone, Weaviate, Qdrant, FAISS.
- **[[concepts/agent-evaluation]]** là thiết yếu: "Không thể cải thiện cái không đo lường được!". Các metric cơ bản bao gồm Task completion rate, Step efficiency, Tool usage accuracy, Hallucination rate, Latency, và Cost per task.
- Nền tảng vững chắc cho việc xây dựng [[subjects/ai-agents|AI Agent]] bao gồm: Python vững, hiểu [[concepts/tokenization]], [[concepts/temperature]], [[concepts/context-window]], biết viết [[concepts/prompt-engineering]] hiệu quả (CoT, ReAct, few-shot), khả năng implement tool calling từ scratch, hiểu rõ 4 loại memory, và biết cách đo lường hiệu quả agent.

## Liên kết
- Chủ đề liên quan: [[subjects/ai-agents]]
- Xem thêm: [[insights/importance-of-evaluation-in-ai]]

## Nguồn
- raw/ch02_foundations.txt