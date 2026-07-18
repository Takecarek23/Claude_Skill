# Memory trong AI Agent

## 2.5 Memory trong AI Agent

### Bốn loại memory

(a) In-context memory (ngắn hạn)
- Là messages[] trong API call
- Giới hạn bởi context window
- Mất khi kết thúc session  

(b) External memory (dài hạn)
- Lưu vào database, file, vector store
- Truy xuất khi cần qua RAG
- Không giới hạn kích thước  

(c) Episodic memory
- Ghi nhớ các sự kiện đã xảy ra
- "Lần trước người dùng hỏi về X, tôi đã làm Y"  
(d) Semantic memory
- Kiến thức domain được embed vào vector store
- Truy xuất bằng similarity search  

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

### Yêu cầu

Viết MỘT trang wiki từ nội dung trên.
- Dùng đúng template trong skill (concepts / subjects / problems / insights)
- Thêm liên kết [[...]] tới ít nhất 2 khái niệm liên quan
- CHỈ trả về nội dung file .md, KHÔNG giải thích, KHÔNG thêm lời mở đầu, KHÔNG thêm tiêu đề FILE: