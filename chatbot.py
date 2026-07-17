import os
import re
import sys
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

PROVIDER = os.getenv("MODEL_PROVIDER", "gemini").strip().lower()
MODEL = os.getenv("MODEL_NAME", "gemini-2.0-flash-lite")


class LLMError(RuntimeError):
    def __init__(self, message, code=None):
        super().__init__(message)
        self.message = message
        self.code = code


# ═══════════════════════════ #ifdef GEMINI ═══════════════════════════════
if PROVIDER == "gemini":
    from google import genai
    from google.genai import errors as genai_errors

    API_KEY = os.getenv("GEMINI_API_KEY")
    if not API_KEY:
        print("Lỗi: MODEL_PROVIDER=gemini nhưng không tìm thấy GEMINI_API_KEY. Hãy thêm vào .env!")
        sys.exit(1)

    _client = genai.Client(api_key=API_KEY)

    def generate_stream(prompt: str):
        try:
            stream = _client.models.generate_content_stream(model=MODEL, contents=prompt)
            for chunk in stream:
                if chunk.text:
                    yield chunk.text
        except genai_errors.APIError as e:
            raise LLMError(e.message, code=getattr(e, "code", None)) from e


# ═══════════════════════════ #ifdef OLLAMA ════════════════════════════════
elif PROVIDER == "ollama":
    import json
    import requests

    OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434").rstrip("/")

    def generate_stream(prompt: str):
        try:
            resp = requests.post(
                f"{OLLAMA_HOST}/api/generate",
                json={"model": MODEL, "prompt": prompt, "stream": True},
                stream=True,
                timeout=600,
            )
            resp.raise_for_status()
            for line in resp.iter_lines():
                if not line:
                    continue
                data = json.loads(line.decode("utf-8"))
                text = data.get("response", "")
                if text:
                    yield text
                if data.get("done"):
                    break
        except requests.RequestException as e:
            raise LLMError(f"Không gọi được Ollama tại {OLLAMA_HOST}: {e}") from e


else:
    print(f"Lỗi: MODEL_PROVIDER='{PROVIDER}' không hợp lệ. Chỉ chấp nhận 'gemini' hoặc 'ollama'.")
    sys.exit(1)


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
    # Loại bỏ dấu câu khỏi câu hỏi để tránh nhiễu
    clean_query = re.sub(r'[?.,!@#$]', '', query)
    
    # Giữ lại các từ có độ dài từ 2 ký tự trở lên
    words = [w.lower() for w in clean_query.split() if len(w) >= 2]
    scores = {}

    print("\n🔍 [LUỒNG TÌM KIẾM] Đang phân tích từ khóa câu hỏi:", words)
    print("─" * 60)

    for filename, content in knowledge.items():
        score = 0
        content_lower = content.lower()
        filename_lower = filename.lower()
        
        # Trích xuất tất cả các từ nằm trong liên kết [[ ]] để chấm điểm riêng
        wikilinks = re.findall(r'\[\[([^\]|#]+?)(?:\|[^\]]*)?\]\]', content_lower)
        wikilink_text = " ".join(wikilinks)

        # Tính toán chi tiết điểm số cho từng mục để hiển thị luồng
        details = []
        for word in words:
            # 1. Điểm Wikilinks [[ ]] (Trọng số x5)
            link_count = wikilink_text.count(word)
            if link_count > 0:
                score += link_count * 5
                details.append(f"Chứa liên kết [[{word}]]: +{link_count * 5}đ")
            
            # 2. Điểm Tên File (Trọng số x3)
            if word in filename_lower:
                score += 3
                details.append(f"Từ khóa xuất hiện trong Tên File: +3đ")
                
            # 3. Điểm Xuất hiện thô (Trọng số x1)
            raw_count = content_lower.count(word)
            if raw_count > 0:
                score += raw_count
                details.append(f"Từ khóa xuất hiện {raw_count} lần trong bài: +{raw_count}đ")

        if score > 0:
            scores[filename] = (score, details)

    # Sắp xếp các file theo điểm số từ cao xuống thấp
    sorted_files = sorted(scores.items(), key=lambda x: x[1][0], reverse=True)

    # Hiển thị luồng chấm điểm chi tiết ra màn hình
    print(f"📊 BẢNG ĐIỂM CHI TIẾT CÁC FILE TRONG BỘ NHỚ (Top {top_k}):")
    if not sorted_files:
        print("   ❌ Không tìm thấy file nào khớp từ khóa!")
    else:
        for idx, (filename, (total_score, detail_list)) in enumerate(sorted_files[:5]):  # Show top 5 file điểm cao nhất để tham khảo
            rank_label = "🏆 [CHỌN]" if idx < top_k else "⏳ [BỎ QUA]"
            print(f"   {rank_label} {filename} (Tổng điểm: {total_score}đ)")
            for d in detail_list:
                print(f"      └─ {d}")
    print("─" * 60)

    # Trả về kết quả cho AI
    results = []
    for filename, _ in sorted_files[:top_k]:
        results.append(f"--- BÀI VIẾT: {filename} ---\n{knowledge[filename]}\n")

    return results

def main():
    print("KHỞI ĐỘNG NÃO BỘ SỐ 2")
    print(f"Provider: {PROVIDER} | Model: {MODEL}")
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

            # 3. Gọi LLM (Gemini hoặc Ollama tùy .env) và hiển thị dạng Streaming
            print("AI: ", end="", flush=True)

            try:
                for text in generate_stream(prompt):
                    print(text, end='', flush=True)
                print("\n")
            except LLMError as e:
                print(f"\nLỗi API ({PROVIDER}): {e.message}")

        except KeyboardInterrupt:
            print("\nTạm biệt!")
            break
        except Exception as e:
            print(f"\nLỗi hệ thống: {e}")


if __name__ == "__main__":
    main()