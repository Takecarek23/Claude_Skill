import os
import sys
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import errors

# 1. Tải biến môi trường từ file .env
load_dotenv()

# Lấy API Key
API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    print("Lỗi: Không tìm thấy GEMINI_API_KEY. Hãy tạo file .env và thêm key vào nhé!")
    sys.exit(1)

# Khởi tạo client của Gemini
client = genai.Client(api_key=API_KEY)

# Sử dụng model nhanh và tiết kiệm
MODEL = "models/gemini-2.5-flash"
WIKI_DIR = Path("wiki")

def load_knowledge_base() -> dict:
    """Tải toàn bộ nội dung wiki vào bộ nhớ."""
    knowledge = {}
    if not WIKI_DIR.exists():
        print(f"Không tìm thấy thư mục {WIKI_DIR}. Hãy chạy ingest.py trước.")
        sys.exit(1)
        
    for file_path in WIKI_DIR.rglob("*.md"):
        if file_path.is_file() and file_path.name not in ["index.md", "log.md"]:
            try:
                knowledge[file_path.name] = file_path.read_text(encoding="utf-8")
            except Exception:
                pass
    return knowledge

def search_relevant_pages(query: str, knowledge: dict, top_k: int = 3) -> list:
    """Thuật toán tìm kiếm đếm từ khóa đơn giản"""
    words = [w.lower() for w in query.split() if len(w) > 2]
    scores = {}
    
    for filename, content in knowledge.items():
        score = sum(content.lower().count(word) for word in words)
        if score > 0:
            scores[filename] = score
            
    sorted_files = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    
    results = []
    for filename, _ in sorted_files[:top_k]:
        results.append(f"--- BÀI VIẾT: {filename} ---\n{knowledge[filename]}\n")
        
    return results

def main():
    print("KHỞI ĐỘNG NÃO BỘ SỐ 2")
    knowledge = load_knowledge_base()
    print(f"Đã nạp {len(knowledge)} bài viết vào bộ nhớ.")
    print("Gõ 'exit' hoặc 'quit' để thoát.\n")

    while True:
        try:
            user_input = input("\nUser: ")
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
                print(f"Đã tìm thấy {len(relevant_docs)} tài liệu tham khảo...")
            else:
                print("Không tìm thấy thông tin trong Wiki. AI sẽ trả lời bằng kiến thức tự do...")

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

            # 3. Gọi Gemini và hiển thị dạng Streaming (chữ chạy ra từ từ)
            print("AI: ", end="", flush=True)
            
            # Sử dụng hàm generate_content_stream của thư viện mới
            response_stream = client.models.generate_content_stream(
                model=MODEL,
                contents=prompt,
            )

            # In từng đoạn chữ (chunk) ngay khi AI vừa suy nghĩ ra
            for chunk in response_stream:
                if chunk.text:
                    print(chunk.text, end='', flush=True)
            print("\n")

        except KeyboardInterrupt:
            print("\nTạm biệt!")
            break
        except errors.APIError as e:
            print(f"\nLỗi API Gemini: {e.message}")
        except Exception as e:
            print(f"\nLỗi hệ thống: {e}")

if __name__ == "__main__":
    main()