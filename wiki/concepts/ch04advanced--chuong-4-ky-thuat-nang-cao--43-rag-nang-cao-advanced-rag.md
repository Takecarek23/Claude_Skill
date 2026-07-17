# RAG Nâng cao (Advanced RAG)

RAG cơ bản là embed → store → retrieve → generate. RAG nâng cao thêm nhiều kỹ thuật tối ưu:

### 4.3.1 Chunking Strategy

(a) Fixed-size chunking : đơn giản nhưng cắt giữa câu
(b) Sentence splitting   : tôn trọng ranh giới câu
(c) Semantic chunking    : tách theo ý nghĩa (dùng embedding)
(d) Hierarchical chunking: lưu cả đoạn lớn và đoạn nhỏ

### 4.3.2 Retrieval Methods

(a) Dense retrieval    : vector similarity (cosine, dot product)
(b) Sparse retrieval   : BM25, TF-IDF (tốt cho từ khóa chính xác)
(c) Hybrid retrieval   : kết hợp dense + sparse (tốt nhất)
(d) Multi-query        : sinh nhiều câu hỏi tương đương, merge kết quả
(e) HyDE               : sinh "câu trả lời giả định" → embed → tìm kiếm

### 4.3.3 Reranking

Sau khi retrieve top-k chunks, dùng cross-encoder để sắp xếp lại theo độ phù hợp thực sự:

- Cohere Rerank API
- BGE Reranker (open-source)
- FlashRank (nhẹ, chạy local)  

### 4.3.4 Query Transformation

- Query expansion   : thêm từ đồng nghĩa, context
- Query decomposition: tách câu hỏi phức thành câu đơn
- Step-back prompting: tổng quát hóa câu hỏi trước khi tìm  

### 4.3.5 RAPTOR (Recursive Abstractive Processing)

- Cluster các chunk tương tự nhau
- Tóm tắt từng cluster
- Lưu cả chunk gốc lẫn tóm tắt
→ Tốt cho câu hỏi cần hiểu tổng thể tài liệu

### 4.3.6 Khái niệm liên quan

- **RAG**: Recursive Autoencoder-based Generator
- **Chunking**: tách văn bản thành các đoạn nhỏ
- **Retrieve**: tìm kiếm trong cơ sở dữ liệu
- **Generate**: tạo ra văn bản mới
- **Hybrid**: kết hợp nhiều kỹ thuật để tối ưu hóa hiệu suất