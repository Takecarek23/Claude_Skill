# 4.3 RAG Nâng cao (Advanced RAG)

RAG cơ bản: embed → store → retrieve → generate
RAG nâng cao thêm nhiều kỹ thuật tối ưu:

### Chunking Strategy

(a) **Fixed-size chunking**: đơn giản nhưng cắt giữa câu
(b) **Sentence splitting**: tôn trọng ranh giới câu
(c) **Semantic chunking**: tách theo ý nghĩa (dùng embedding)
(d) **Hierarchical chunking**: lưu cả đoạn lớn và đoạn nhỏ

### Retrieval Methods

(a) **Dense retrieval**: vector similarity (cosine, dot product)
(b) **Sparse retrieval**: BM25, TF-IDF (tốt cho từ khóa chính xác)
(c) **Hybrid retrieval**: kết hợp dense + sparse (tốt nhất)
(d) **Multi-query**: sinh nhiều câu hỏi tương đương, merge kết quả
(e) **HyDE**: sinh "câu trả lời giả định" → embed → tìm kiếm

### Reranking

Sau khi retrieve top-k chunks, dùng cross-encoder để sắp xếp lại theo độ phù hợp thực sự:
- Cohere Rerank API
- BGE Reranker (open-source)
- FlashRank (nhẹ, chạy local)

### Query Transformation

- **Query expansion**: thêm từ đồng nghĩa, context
- **Query decomposition**: tách câu hỏi phức thành câu đơn
- **Step-back prompting**: tổng quát hóa câu hỏi trước khi tìm

### RAPTOR (Recursive Abstractive Processing)

- Cluster các chunk tương tự nhau
- Tóm tắt từng cluster
- Lưu cả chunk gốc lẫn tóm tắt
→ Tốt cho câu hỏi cần hiểu tổng thể tài liệu