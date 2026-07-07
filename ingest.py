import os
import sys
import time
from pathlib import Path
import pymupdf
from docx import Document
from datetime import datetime
import re
import shutil

# Thư viện môi trường và Gemini mới
from dotenv import load_dotenv
from google import genai
from google.genai import errors

# 1. Tải biến môi trường từ file .env
load_dotenv()

# Lấy API Key từ biến môi trường
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    print("❌ Lỗi: Không tìm thấy GEMINI_API_KEY. Hãy kiểm tra lại file .env!")
    sys.exit(1)

# Khởi tạo client với API Key
client = genai.Client(api_key=API_KEY)

MODEL_NAME = "gemini-2.5-flash-lite"

RAW_DIR  = Path("raw")
WIKI_DIR = Path("wiki")
RAW_DONE_DIR = Path("raw_done")
CHUNK_SIZE = 4000 

# ─── ĐỌC FILE ────────────────────────────────────────────────────────────────

def read_pdf(path: Path) -> str:
    doc = pymupdf.open(str(path))
    return "\n".join(page.get_text() for page in doc)

def read_docx(path: Path) -> str:
    doc = Document(str(path))
    return "\n".join(p.text for p in doc.paragraphs if p.text.strip())

def read_txt(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")

def read_file(path: Path) -> str:
    suffix = path.suffix.lower()
    if suffix == ".pdf":   return read_pdf(path)
    elif suffix == ".docx": return read_docx(path)
    elif suffix in (".txt", ".md"): return read_txt(path)
    else:
        print(f" Bỏ qua: {path.name}")
        return ""

def load_skill() -> str:
    skill_path = Path(".claude/skills/llm-wiki/SKILL.md")
    if skill_path.exists():
        return skill_path.read_text(encoding="utf-8")
    return ""

# ─── XỬ LÝ FILE DÀI: CHIA CHUNK ─────────────────────────────────────────────

def split_chunks(text: str, size: int = CHUNK_SIZE) -> list[str]:
    """Chia text thành các đoạn không vượt quá `size` ký tự, cắt tại dòng mới."""
    chunks, current = [], []
    count = 0
    for line in text.splitlines(keepends=True):
        if count + len(line) > size and current:
            chunks.append("".join(current))
            current, count = [], 0
        current.append(line)
        count += len(line)
    if current:
        chunks.append("".join(current))
    return chunks

# ─── PROMPT ──────────────────────────────────────────────────────────────────

def build_prompt(skill: str, filename: str, content: str, chunk_info: str = "") -> str:
    return f"""Bạn là AI viết trang wiki kiến thức. Làm theo ĐÚNG skill dưới đây, KHÔNG được bỏ qua.

=== SKILL ===
{skill}

=== TÀI LIỆU GỐC: {filename} {chunk_info} ===
{content}

=== YÊU CẦU ===
Viết MỘT trang wiki từ nội dung trên.
- Dòng đầu tiên BẮT BUỘC: FILE: <loại>/<tên-kebab-case>.md
- Dùng đúng template trong skill (concepts / subjects / problems / insights)
- Thêm liên kết [[...]] tới ít nhất 2 khái niệm liên quan
- CHỈ trả về nội dung file .md, KHÔNG giải thích, KHÔNG thêm lời mở đầu

Bắt đầu bằng dòng FILE:"""


# ─── PARSE VÀ LƯU ────────────────────────────────────────────────────────────

def sanitize_path(file_path: str, fallback: str) -> str:
    if "<" in file_path or ">" in file_path:
        print(f" Model trả về placeholder, dùng fallback: {fallback}")
        parts = file_path.split("/")
        folder = parts[0] if parts[0] in ("concepts","subjects","problems","insights") else "concepts"
        return f"{folder}/{fallback}.md"
    
    name = file_path.replace("\\", "/")
    parts = name.split("/")
    clean_parts = []
    for part in parts:
        part = re.sub(r'[\\:*?"<>|]', "", part)
        part = part.strip(". ")
        if part:
            clean_parts.append(part)
    return "/".join(clean_parts) if clean_parts else f"concepts/{fallback}.md"

def parse_output(raw: str, fallback: str) -> tuple[str, str]:
    lines = raw.strip().splitlines()
    file_path = f"concepts/{fallback}.md"
    content_start = 0
    for i, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith("FILE:"):
            raw_path = stripped.replace("FILE:", "").strip()
            file_path = sanitize_path(raw_path, fallback)
            content_start = i + 1
            break
    content = "\n".join(lines[content_start:]).strip()
    return file_path, content

def save_wiki_page(file_path: str, content: str, session_files: set) -> str:
    full_path = WIKI_DIR / file_path
    full_path.parent.mkdir(parents=True, exist_ok=True)
    
    if file_path in session_files:
        existing = full_path.read_text(encoding="utf-8")
        content = existing + "\n\n---\n\n" + content
        print(f" Đã nối thêm vào: wiki/{file_path}")
    else:
        session_files.add(file_path)
        print(f" Đã lưu mới: wiki/{file_path}")

    full_path.write_text(content, encoding="utf-8")
    return file_path

# ─── INDEX & LOG ─────────────────────────────────────────────────────────────

def update_index(pages: list[str]):
    p = WIKI_DIR / "index.md"
    all_md_files = []
    
    for f in WIKI_DIR.rglob("*.md"):
        if f.name not in ["index.md", "log.md"]:
            rel_path = f.relative_to(WIKI_DIR)
            link_name = str(rel_path).replace("\\", "/").replace(".md", "")
            all_md_files.append(link_name)
    
    all_md_files.sort()
    content = "# Wiki Index\n\n"
    content += f"*Cập nhật lần cuối: {datetime.now().strftime('%Y-%m-%d %H:%M')}*\n\n"
    
    for link in all_md_files:
        content += f"- [[{link}]]\n"
        
    p.write_text(content, encoding="utf-8")

def update_log(processed: list[dict]):
    p = WIKI_DIR / "log.md"
    existing = p.read_text(encoding="utf-8") if p.exists() else "# Nhật ký Ingest\n\n"
    entries = "\n".join(f"- {'✅' if x['ok'] else '❌'} {x['source']} → {x.get('dest','lỗi')}" for x in processed)
    p.write_text(existing + f"\n## {datetime.now().strftime('%Y-%m-%d %H:%M')}\n{entries}\n", encoding="utf-8")

# ─── MAIN ────────────────────────────────────────────────────────────────────

def main():
    print(f"   Model: {MODEL_NAME} | Chunk: {CHUNK_SIZE} ký tự\n")

    WIKI_DIR.mkdir(parents=True, exist_ok=True)
    RAW_DONE_DIR.mkdir(parents=True, exist_ok=True)
    skill = load_skill()
    print(" Đã load SKILL.md\n" if skill else " Không tìm thấy SKILL.md\n")

    supported = {".pdf", ".docx", ".txt", ".md"}
    files = [f for f in RAW_DIR.rglob("*") if f.is_file() and f.suffix.lower() in supported]

    if not files:
        print("❌ Không tìm thấy file nào trong raw/")
        return

    print(f" Tìm thấy {len(files)} file:\n")
    for f in files:
        print(f"   - {f.relative_to(RAW_DIR)}")
    print()

    created_pages = []
    processed_log = []
    session_files = set()

    for file in files:
        print(f" Xử lý: {file.name}")
        content = read_file(file)
        if not content.strip():
            print(" File rỗng, bỏ qua.\n")
            processed_log.append({"source": file.name, "ok": False})
            continue

        chunks = split_chunks(content)
        print(f" Chia thành {len(chunks)} chunk")
        fallback = file.stem.lower().replace(" ", "-")
        saved_path = None

        for i, chunk in enumerate(chunks):
            chunk_info = f"(phần {i+1}/{len(chunks)})" if len(chunks) > 1 else ""
            prompt = build_prompt(skill, file.name, chunk, chunk_info)
            
            raw_output = None
            max_retries = 6 
            
            for attempt in range(max_retries):
                try:
                    response = client.models.generate_content(
                        model=MODEL_NAME,
                        contents=prompt,
                    )
                    raw_output = response.text
                    print(f"  ✅ Đã xử lý xong chunk {i+1}")
                    break
                except errors.APIError as e:
                    if e.code == 429:
                        wait_time = 5 * (2 ** attempt)
                        print(f"  ⚠️ Quá tải API (Lỗi 429). Đợi {wait_time}s rồi thử lại (Lần {attempt+1}/{max_retries})...")
                        time.sleep(wait_time)
                    else:
                        print(f"  ❌ Lỗi Gemini chunk {i+1}: {e.message}")
                        break
                except Exception as e:
                    print(f"  ❌ Lỗi hệ thống ở chunk {i+1}: {str(e)}")
                    break

            if not raw_output:
                print(f"  ⏭️ Bỏ qua chunk {i+1} do bị lỗi nhiều lần.")
                continue

            wiki_path, wiki_content = parse_output(raw_output, fallback)
            saved_path = save_wiki_page(wiki_path, wiki_content, session_files)
            
            if wiki_path not in created_pages:
                created_pages.append(wiki_path)

            time.sleep(3)

        processed_log.append({
            "source": file.name,
            "ok": saved_path is not None,
            "dest": f"wiki/{saved_path}" if saved_path else "lỗi"
        })

        try:
            dest_path = RAW_DONE_DIR / file.relative_to(RAW_DIR)
            dest_path.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(file), str(dest_path))
            print(f" Đã dọn dẹp: Chuyển file gốc sang {dest_path.parent.name}/")
        except Exception as e:
            print(f" Lỗi khi di chuyển file {file.name}: {e}")
        print()

    if created_pages:
        update_index(created_pages)
        print("Đã cập nhật wiki/index.md")
    update_log(processed_log)
    print(" Đã ghi wiki/log.md")

    ok = sum(1 for p in processed_log if p["ok"])
    print(f"\n{'─'*40}")
    print(f" Hoàn thành: {ok}/{len(files)} file")
    print(f" Trang wiki đã tạo/cập nhật: {len(created_pages)}")

if __name__ == "__main__":
    main()