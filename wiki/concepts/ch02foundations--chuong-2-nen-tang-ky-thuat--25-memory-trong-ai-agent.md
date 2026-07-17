# Memory trong AI Agent

## 2.5 Memory trong AI Agent
### Bốn loại memory
(a) In-context memory (ngắn hạn)
Là messages[] trong API call
Giới hạn bởi context window
Mất khi kết thúc session

(b) External memory (dài hạn)
Lưu vào database, file, vector store
T truy xuất khi cần qua RAG
Không giới hạn kích thước

(c) Episodic memory
Ghi nhớ các sự kiện đã xảy ra
"Лần trước người dùng hỏi về X, tôi đã làm Y"

(d) Semantic memory
Kiến thức domain được embed vào vector store
Tuyết bằng similarity search

### Vector Database cho long-term memory
Công cụ phổ biến:
- Chroma   : đơn giản, chạy local, phù hợp học tập
- Pinecone : cloud, production-ready
- Weaviate : open-source, tính năng phong phú
- Qdrant   : hiệu năng cao, hỗ trợ filter tốt
- FAISS    : của Meta, chạy local, rất nhanh

Quy trình RAG cơ bản:
1. Chunk văn bản thành đoạn nhỏ (~500 tokens)
2. Embed mỗi chunk thành vector (dùng embedding model)
3. Lưu vào vector DB
4. Khi agent cần thông tin: embed query → tìm chunk gần nhất
5. Đưa chunk vào context → LLM trả lời

[[Long-term memory|Kiến thức dài hạn]] là một phần quan trọng của trí nhớ trong các ứng dụng AI, đặc biệt là trong việc học tập và đánh giá từ ngữ.

Khi sử dụng long-term memory, các hệ thống AI sẽ lưu trữ thông tin một cách bền vững và có thể truy cập lại khi cần thiết. Tuy nhiên, việc quản lý và cập nhật kiến thức trong long-term memory đòi hỏi sự phức tạp về mặt kỹ thuật và logic.

Trong thực tế, việc áp dụng long-term memory trong AI thường liên quan đến việc sử dụng các cơ sở dữ liệu vector (vector database) để lưu trữ và truy xuất thông tin. Các công cụ như Chroma, Pinecone, Weaviate, Qdrant và FAISS là một số ví dụ về những công cụ này.

Tóm lại, long-term memory là một thành phần quan trọng của trí nhớ trong AI, giúp các hệ thống có thể học tập và đánh giá từ ngữ một cách hiệu quả hơn.