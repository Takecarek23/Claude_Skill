"""
LLM Wiki Chat Pipeline
Mảnh ghép thứ 2: Chat với Não bộ số 2 dựa trên dữ liệu đã ingest
"""

import ollama
from pathlib import Path
import sys

WIKI_DIR = Path("wiki")
MODEL = "llama3.2"

def load_knowledge_base() -> dict:
    """Tải toàn bộ nội dung wiki vào bộ nhớ."""
    knowledge = {}
    if not WIKI_DIR.exists():
        print(f"❌ Không tìm thấy thư mục {WIKI_DIR}. Hãy chạy ingest.py trước.")
        sys.exit(1)
        
    for file_path in WIKI_DIR.rglob("*.md"):
        if file_path.is_file() and file_path.name not in ["index.md", "log.md"]:
            try:
                knowledge[file_path.name] = file_path.read_text(encoding="utf-8")
            except Exception:
                pass
    return knowledge

def search_relevant_pages(query: str, knowledge: dict, top_k: int = 3) -> list:
    """
    Thuật toán tìm kiếm đơn giản: 
    Đếm số từ khóa trong câu hỏi xuất hiện trong các bài wiki.
    (Trong hệ thống thực tế lớn hơn, người ta sẽ dùng Vector Database như ChromaDB)
    """
    words = [w.lower() for w in query.split() if len(w) > 2] # Bỏ qua từ quá ngắn
    scores = {}
    
    for filename, content in knowledge.items():
        score = sum(content.lower().count(word) for word in words)
        if score > 0:
            scores[filename] = score
            
    # Sắp xếp bài viết có điểm cao nhất lên đầu
    sorted_files = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    
    # Trả về nội dung của top_k bài viết liên quan nhất
    results = []
    for filename, _ in sorted_files[:top_k]:
        results.append(f"--- BÀI VIẾT: {filename} ---\n{knowledge[filename]}\n")
        
    return results

def main():
    print("🧠 KHỞI ĐỘNG NÃO BỘ SỐ 2...")
    knowledge = load_knowledge_base()
    print(f"✅ Đã nạp {len(knowledge)} bài viết vào bộ nhớ.")
    print("💡 Gõ 'exit' hoặc 'quit' để thoát.\n")
    print("-" * 50)

    while True:
        try:
            user_input = input("\n🧑 Bạn: ")
            if user_input.lower() in ['exit', 'quit']:
                print("Tạm biệt!")
                break
            if not user_input.strip():
                continue

            # 1. Tìm kiếm tài liệu liên quan trong Wiki
            relevant_docs = search_relevant_pages(user_input, knowledge)
            
            context = ""
            if relevant_docs:
                context = "\n".join(relevant_docs)
                print(f"🔍 Đã tìm thấy {len(relevant_docs)} tài liệu tham khảo...")
            else:
                print("🔍 Không tìm thấy thông tin trong Wiki. AI sẽ trả lời bằng kiến thức tự do...")

            # 2. Xây dựng Prompt ép AI phải trả lời dựa trên tài liệu
            prompt = f"""Bạn là một trợ lý thông minh quản lý Não bộ số 2 (Wiki) của tôi.
Dưới đây là các tài liệu trích xuất từ Wiki của tôi:
{context}

CÂU HỎI CỦA TÔI: {user_input}

YÊU CẦU:
1. Hãy trả lời câu hỏi dựa TRÊN CÁC TÀI LIỆU được cung cấp ở trên.
2. Nếu tài liệu không có thông tin, hãy nói rõ "Tôi không tìm thấy thông tin này trong Wiki của bạn" trước khi đưa ra ý kiến cá nhân.
3. Trả lời bằng tiếng Việt, ngắn gọn, súc tích.
"""

            # 3. Gọi Ollama và hiển thị dạng Streaming (chữ chạy ra từ từ)
            print("🤖 Não bộ số 2: ", end="", flush=True)
            stream = ollama.chat(
                model=MODEL,
                messages=[{'role': 'user', 'content': prompt}],
                stream=True,
            )

            for chunk in stream:
                print(chunk['message']['content'], end='', flush=True)
            print("\n")

        except KeyboardInterrupt:
            print("\nTạm biệt!")
            break
        except Exception as e:
            print(f"\n❌ Lỗi: {e}")

if __name__ == "__main__":
    main()