import os
import sys
import time
from pathlib import Path
import pymupdf4llm
from datetime import datetime
import shutil

from dotenv import load_dotenv

# Module chunking nội bộ
from chunker import chunk_markdown, ChunkResult

# ─── KHỞI TẠO ────────────────────────────────────────────────────────────────

load_dotenv()

PROVIDER = os.getenv("MODEL_PROVIDER", "gemini").strip().lower()
MODEL_NAME = os.getenv("MODEL_NAME", "gemini-2.5-flash-lite")

RAW_DIR      = Path("raw")
WIKI_DIR     = Path("wiki") / "concepts"
RAW_DONE_DIR = Path("raw_done")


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

    def generate(prompt: str) -> str:
        try:
            response = _client.models.generate_content(model=MODEL_NAME, contents=prompt)
            return response.text or ""
        except genai_errors.APIError as e:
            raise LLMError(e.message, code=getattr(e, "code", None)) from e


# ═══════════════════════════ #ifdef OLLAMA ════════════════════════════════
elif PROVIDER == "ollama":
    import requests

    OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434").rstrip("/")

    def generate(prompt: str) -> str:
        try:
            resp = requests.post(
                f"{OLLAMA_HOST}/api/generate",
                json={"model": MODEL_NAME, "prompt": prompt, "stream": False},
                timeout=600,
            )
            resp.raise_for_status()
            return resp.json().get("response", "")
        except requests.RequestException as e:
            raise LLMError(f"Không gọi được Ollama tại {OLLAMA_HOST}: {e}") from e


else:
    print(f"Lỗi: MODEL_PROVIDER='{PROVIDER}' không hợp lệ. Chỉ chấp nhận 'gemini' hoặc 'ollama'.")
    sys.exit(1)


# ─── ĐỌC FILE PDF ────────────────────────────────────────────────────────────

def read_pdf_as_markdown(path: Path) -> str:
    """
    Dùng pymupdf4llm để chuyển đổi PDF thành Markdown.
    Thư viện tự nhận diện font size/weight để suy ra cấp heading (#, ##, ...).
    """
    return pymupdf4llm.to_markdown(str(path))


# ─── LOAD SKILL ──────────────────────────────────────────────────────────────

def load_skill() -> str:
    skill_path = Path(".claude/skills/llm-wiki/SKILL.md")
    if skill_path.exists():
        return skill_path.read_text(encoding="utf-8")
    return ""


# ─── PROMPT ──────────────────────────────────────────────────────────────────

def build_prompt(skill: str, file_name: str, chapter: str, section: str, content: str) -> str:
    """
    Xây dựng prompt cho LLM.

    - Không còn yêu cầu LLM sinh tên file (đã được chunker.py xử lý tự động).
    - Truyền ngữ cảnh Chương/Mục vào để LLM biết mình đang tổng hợp phần nào.
    - Chỉ yêu cầu LLM trả về nội dung Markdown thuần túy.
    """
    context = f"Chương: {chapter}"
    if section:
        context += f"\nMục: {section}"

    return f"""Bạn là AI viết trang wiki kiến thức. Làm theo ĐÚNG skill dưới đây, KHÔNG được bỏ qua.

=== SKILL ===
{skill}

=== THÔNG TIN ĐOẠN VĂN BẢN ===
File đích sẽ được lưu tại: wiki/concepts/{file_name}
{context}

=== NỘI DUNG GỐC ===
{content}

=== YÊU CẦU ===
Viết MỘT trang wiki từ nội dung trên.
- Dùng đúng template trong skill (concepts / subjects / problems / insights)
- Thêm liên kết [[...]] tới ít nhất 2 khái niệm liên quan
- CHỈ trả về nội dung file .md, KHÔNG giải thích, KHÔNG thêm lời mở đầu, KHÔNG thêm tiêu đề FILE:"""


# ─── LƯU WIKI ────────────────────────────────────────────────────────────────

def save_wiki_page(file_name: str, content: str) -> str:
    """Lưu nội dung wiki vào thư mục wiki/concepts/."""
    full_path = WIKI_DIR / file_name
    full_path.parent.mkdir(parents=True, exist_ok=True)
    full_path.write_text(content, encoding="utf-8")
    print(f"✅ Đã lưu: wiki/concepts/{file_name}")
    return file_name


# ─── INDEX & LOG ─────────────────────────────────────────────────────────────

def update_index():
    p = Path("wiki") / "index.md"
    all_md_files = []

    for f in Path("wiki").rglob("*.md"):
        if f.name not in ["index.md", "log.md"]:
            rel_path = f.relative_to(Path("wiki"))
            link_name = str(rel_path).replace("\\", "/").replace(".md", "")
            all_md_files.append(link_name)

    all_md_files.sort()
    content = "# Wiki Index\n\n"
    content += f"*Cập nhật lần cuối: {datetime.now().strftime('%Y-%m-%d %H:%M')}*\n\n"
    for link in all_md_files:
        content += f"- [[{link}]]\n"

    p.write_text(content, encoding="utf-8")


def update_log(processed: list[dict]):
    p = Path("wiki") / "log.md"
    existing = p.read_text(encoding="utf-8") if p.exists() else "# Nhật ký Ingest\n\n"
    entries = "\n".join(
        f"- {'✅' if x['ok'] else '❌'} {x['source']} → {x.get('dest', 'lỗi')}"
        for x in processed
    )
    p.write_text(
        existing + f"\n## {datetime.now().strftime('%Y-%m-%d %H:%M')}\n{entries}\n",
        encoding="utf-8"
    )


# ─── MAIN ────────────────────────────────────────────────────────────────────

def main():
    print(f"  Provider: {PROVIDER} | Model: {MODEL_NAME}\n")

    WIKI_DIR.mkdir(parents=True, exist_ok=True)
    RAW_DONE_DIR.mkdir(parents=True, exist_ok=True)

    skill = load_skill()
    print("✅ Đã load SKILL.md\n" if skill else "⚠️  Không tìm thấy SKILL.md\n")

    # Đọc file PDF, Markdown (.md) và Text thuần (.txt) đã có sẵn
    SUPPORTED_EXTS = {".pdf", ".md", ".txt"}
    files = [f for f in RAW_DIR.rglob("*") if f.is_file() and f.suffix.lower() in SUPPORTED_EXTS]

    if not files:
        print("❌ Không tìm thấy file PDF, Markdown hoặc Text nào trong raw/")
        return

    print(f"📂 Tìm thấy {len(files)} file (PDF/Markdown/Text):\n")
    for f in files:
        print(f"   - {f.relative_to(RAW_DIR)}")
    print()

    created_pages = []
    processed_log = []

    for file in files:
        print(f"{'─'*50}")
        print(f"📄 Xử lý: {file.name}")

        # Bước 1: Lấy nội dung Markdown — parse từ PDF, hoặc đọc thẳng nếu đã là .md
        if file.suffix.lower() == ".pdf":
            print("   [1/3] Đang parse PDF sang Markdown...")
            markdown_text = read_pdf_as_markdown(file)
        else:
            print("   [1/3] File đã là Markdown, đọc trực tiếp...")
            markdown_text = file.read_text(encoding="utf-8")

        if not markdown_text.strip():
            print("File rỗng hoặc không có nội dung, bỏ qua.\n")
            processed_log.append({"source": file.name, "ok": False})
            continue

        # Bước 2: Chunking theo cấu trúc Markdown
        print("   [2/3] Đang chia chunk theo cấu trúc tài liệu...")
        chunks: list[ChunkResult] = chunk_markdown(markdown_text, source_name=file.stem)
        print(f"   → Chia được {len(chunks)} chunk\n")

        if not chunks:
            print("⚠️Không tìm thấy heading # hoặc ## trong tài liệu, bỏ qua.\n")
            processed_log.append({"source": file.name, "ok": False})
            continue

        # In preview các chunk tìm được
        for i, chunk in enumerate(chunks):
            chapter_preview = chunk.chapter[:40] + "..." if len(chunk.chapter) > 40 else chunk.chapter
            section_preview = chunk.section[:40] + "..." if len(chunk.section) > 40 else chunk.section
            label = f"# {chapter_preview}" if not chunk.section else f"## {section_preview}"
            print(f"   Chunk {i+1:02d}: {label}")
            print(f"            → {chunk.file_name}")
        print()

        # Bước 3: Gửi từng chunk cho LLM, lưu kết quả
        print("   [3/3] Đang gọi LLM và lưu wiki...")
        saved_path = None
        max_retries = 6

        for i, chunk in enumerate(chunks):
            prompt = build_prompt(skill, chunk.file_name, chunk.chapter, chunk.section, chunk.content)
            raw_output = None

            for attempt in range(max_retries):
                try:
                    raw_output = generate(prompt)
                    break
                except LLMError as e:
                    if e.code == 429:
                        wait_time = 5 * (2 ** attempt)
                        print(f"   ⚠️  Rate limit (429). Đợi {wait_time}s... (Lần {attempt+1}/{max_retries})")
                        time.sleep(wait_time)
                    else:
                        print(f"❌ Lỗi API chunk {i+1}: {e.message}")
                        break
                except Exception as e:
                    print(f"❌ Lỗi hệ thống chunk {i+1}: {str(e)}")
                    break

            if not raw_output:
                print(f"⏭️  Bỏ qua chunk {i+1} ({chunk.file_name}) do lỗi liên tục.")
                continue

            saved_path = save_wiki_page(chunk.file_name, raw_output)
            if chunk.file_name not in created_pages:
                created_pages.append(chunk.file_name)

            # Ollama chạy local không cần giới hạn tốc độ; Gemini vẫn giữ độ trễ nhỏ để tránh 429
            if PROVIDER == "gemini":
                time.sleep(3)

        processed_log.append({
            "source": file.name,
            "ok": saved_path is not None,
            "dest": f"wiki/concepts/{saved_path}" if saved_path else "lỗi"
        })

        # Dọn dẹp: Chuyển file đã xử lý sang raw_done/
        try:
            dest_path = RAW_DONE_DIR / file.relative_to(RAW_DIR)
            dest_path.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(file), str(dest_path))
            print(f"\n   🗂️  Đã chuyển file gốc sang raw_done/")
        except Exception as e:
            print(f"\n   ⚠️  Lỗi khi di chuyển file: {e}")
        print()

    # Tổng kết
    if created_pages:
        update_index()
        print("📑 Đã cập nhật wiki/index.md")
    update_log(processed_log)
    print("📝 Đã ghi wiki/log.md")

    ok = sum(1 for p in processed_log if p["ok"])
    print(f"\n{'═'*50}")
    print(f"✅ Hoàn thành: {ok}/{len(files)} file PDF")
    print(f"📄 Trang wiki đã tạo: {len(created_pages)}")
    print(f"{'═'*50}")


if __name__ == "__main__":
    main()