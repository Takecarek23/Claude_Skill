"""
chunker.py
----------
Chịu trách nhiệm toàn bộ logic chia đoạn (chunking) văn bản Markdown.

Luồng hoạt động:
  1. Nhận chuỗi Markdown đã được parse từ PDF (bởi pymupdf4llm).
  2. Dùng MarkdownHeaderTextSplitter để cắt tại thẻ # (Chương) và ## (Mục).
     - Các mục nhỏ ### sẽ KHÔNG bị cắt, nằm trọn vẹn trong chunk của ##.
  3. Với mỗi chunk, trích xuất metadata (Chapter, Section) và tự động sinh tên file.
  4. Trả về danh sách ChunkResult để ingest.py tiêu thụ.
"""

import re
from dataclasses import dataclass
from unidecode import unidecode
from langchain_text_splitters import MarkdownHeaderTextSplitter


# ─── DATA CLASS ──────────────────────────────────────────────────────────────

@dataclass
class ChunkResult:
    """Kết quả của một chunk sau khi chia tách."""
    content: str        # Nội dung văn bản của chunk
    chapter: str        # Tên chương (từ thẻ #)
    section: str        # Tên mục (từ thẻ ##), rỗng nếu là phần giới thiệu chương
    file_name: str      # Tên file đã được chuẩn hóa, VD: "chuong-1--1-1-ai-agent-la-gi.md"


# ─── HELPERS ─────────────────────────────────────────────────────────────────

def _slugify(text: str) -> str:
    """
    Chuyển đổi chuỗi tiếng Việt thành dạng URL-friendly (slug).
    
    VD: "CHƯƠNG 1: Tổng quan về AI Agent" -> "chuong-1-tong-quan-ve-ai-agent"
    """
    if not text:
        return "unknown"
    # Bỏ dấu tiếng Việt qua unidecode: "Đ" -> "D", "ơ" -> "o"
    text = unidecode(text)
    # Chuyển về chữ thường
    text = text.lower()
    # Loại bỏ các ký tự đặc biệt, chỉ giữ chữ cái, số và dấu cách
    text = re.sub(r"[^a-z0-9\s-]", "", text)
    # Thay nhiều khoảng trắng liên tiếp bằng một dấu gạch ngang
    text = re.sub(r"\s+", "-", text.strip())
    # Xóa dấu gạch ngang thừa ở đầu/cuối
    text = text.strip("-")
    return text


def _build_file_name(chapter: str, section: str, source_slug: str = "") -> str:
    """
    Ghép tên file từ tên nguồn (tùy chọn) + tên chương + tên mục.

    Convention:
      - Có source_slug: "<nguon-slug>--<chuong-slug>--<muc-slug>.md"
      - Không có source_slug (tương thích ngược): "<chuong-slug>--<muc-slug>.md"
      - Không có mục (phần intro): "...--intro.md"

    Gắn source_slug để 2 tài liệu khác nhau nhưng có tên Chương/Mục trùng
    (VD đều là "CHƯƠNG 1") sẽ KHÔNG sinh ra cùng 1 tên file rồi ghi đè lên nhau.

    VD:
      source_slug="giao-trinh-ai", chapter="CHƯƠNG 1: TỔNG QUAN VỀ AI AGENT", section="1.1 AI Agent là gì?"
      -> "giao-trinh-ai--chuong-1-tong-quan-ve-ai-agent--1-1-ai-agent-la-gi.md"
    """
    chapter_slug = _slugify(chapter)
    section_slug = _slugify(section) if section else "intro"

    parts = [p for p in (source_slug, chapter_slug, section_slug) if p]
    return "--".join(parts) + ".md"


# ─── CHUẨN HÓA VỀ MARKDOWN THẬT ──────────────────────────────────────────────
# Nhiều tài liệu nguồn (.txt) không dùng cú pháp Markdown "#"/"##" mà dùng
# banner "====" cho chương và gạch chân "----" cho mục, VD:
#
#   ================================================================
#   CHƯƠNG 4: KỸ THUẬT NÂNG CAO
#   Lộ trình học AI Agent – Tài liệu nghiên cứu
#   ================================================================
#
#   4.1 Advanced Reasoning Patterns
#   ---------------------------------
#
# MarkdownHeaderTextSplitter không nhận diện được các định dạng này, nên cần
# chuyển chúng thành "# ..." / "## ..." thật trước khi đưa vào splitter.
# Việc này an toàn với Markdown đã hợp lệ sẵn (từ PDF) vì pattern match rất
# đặc thù (banner "====" hoặc heading đánh số "x.y" có gạch chân "----").

# Khối banner nằm giữa 2 dòng "====...": dùng cho tiêu đề CHƯƠNG
_CHAPTER_BANNER_RE = re.compile(r"^=+[ \t]*\n(.*?)\n=+[ \t]*\n", re.MULTILINE | re.DOTALL)

# Dòng "x.y ... " hoặc "x.y.z ..." theo sau bởi gạch chân "----": dùng cho tiêu đề MỤC
_SECTION_UNDERLINE_RE = re.compile(
    r"^(?P<title>\d+(?:\.\d+)+[ \t]+[^\n]+)\n-{3,}[ \t]*\n",
    re.MULTILINE,
)


def _normalize_chapter_banners(text: str) -> str:
    def repl(match: re.Match) -> str:
        block_lines = [ln.strip() for ln in match.group(1).splitlines() if ln.strip()]
        if not block_lines:
            return ""
        # Banner kiểu "Chuyển sang Chương N: ..." chỉ là dòng chuyển tiếp cuối
        # chương (không phải tiêu đề chương thật) -> bỏ, không tạo chunk rỗng.
        if any(ln.lower().startswith("chuyển sang") for ln in block_lines):
            return ""
        title = next((ln for ln in block_lines if "chương" in ln.lower()), block_lines[0])
        return f"# {title}\n\n"

    return _CHAPTER_BANNER_RE.sub(repl, text)


def _normalize_section_underlines(text: str) -> str:
    def repl(match: re.Match) -> str:
        return f"## {match.group('title').strip()}\n\n"

    return _SECTION_UNDERLINE_RE.sub(repl, text)


# Dòng '#' có thụt lề (comment Python trong ví dụ code không bọc ```fence)
# rất dễ bị MarkdownHeaderTextSplitter hiểu nhầm là heading, vì thư viện
# này strip khoảng trắng đầu dòng trước khi kiểm tra ký tự '#'. Cần "che"
# các dòng này trước khi chia, và khôi phục lại '#' sau khi đã có chunk.
_INDENTED_HASH_RE = re.compile(r"^([ \t]+)#", re.MULTILINE)
# Lưu ý: MarkdownHeaderTextSplitter lọc bỏ ký tự non-printable trước khi so khớp
# header (str.isprintable()), nên sentinel PHẢI là ký tự printable — không dùng
# vùng Private Use Area (\uE000...) vì nó bị coi là non-printable và bị lọc mất.
_HASH_SENTINEL = "◈"  # ký tự hiếm gặp trong văn bản kỹ thuật tiếng Việt, printable


def _protect_code_comments(text: str) -> str:
    return _INDENTED_HASH_RE.sub(lambda m: m.group(1) + _HASH_SENTINEL + "#", text)


def _restore_code_comments(text: str) -> str:
    return text.replace(_HASH_SENTINEL + "#", "#")


def _normalize_to_markdown(text: str) -> str:
    """Chuyển banner '====' và gạch chân '----' thành heading '#'/'##' thật,
    đồng thời che các dòng '#' thụt lề (comment code) khỏi bị hiểu nhầm là heading."""
    text = _normalize_chapter_banners(text)
    text = _normalize_section_underlines(text)
    text = _protect_code_comments(text)
    return text


# ─── MAIN CHUNKING FUNCTION ──────────────────────────────────────────────────

# Cấu hình: Cắt tại # (Chương) và ## (Mục). KHÔNG cắt tại ###.
_HEADERS_TO_SPLIT = [
    ("#",  "Chapter"),
    ("##", "Section"),
]

_SPLITTER = MarkdownHeaderTextSplitter(
    headers_to_split_on=_HEADERS_TO_SPLIT,
    strip_headers=False,  # Giữ lại dòng header trong content để LLM có ngữ cảnh
)


def chunk_markdown(markdown_text: str, source_name: str = "") -> list[ChunkResult]:
    """
    Nhận chuỗi Markdown và trả về danh sách các ChunkResult.

    Args:
        markdown_text: Nội dung Markdown đã parse từ PDF (hoặc đọc thẳng từ .md).
        source_name: Tên file nguồn (VD: file.stem). Được gắn vào đầu tên file
            wiki để 2 tài liệu khác nhau không bị đụng tên rồi ghi đè lên nhau.

    Returns:
        Danh sách ChunkResult, mỗi phần tử là một đơn vị kiến thức riêng biệt.
    """
    normalized_text = _normalize_to_markdown(markdown_text)
    raw_chunks = _SPLITTER.split_text(normalized_text)
    source_slug = _slugify(source_name) if source_name else ""

    results = []
    seen_names: dict[str, int] = {}  # chống trùng tên trong cùng 1 lần chạy

    for doc in raw_chunks:
        # Bỏ qua các chunk hoàn toàn trống sau khi cắt
        if not doc.page_content.strip():
            continue

        chapter = doc.metadata.get("Chapter", "")
        section = doc.metadata.get("Section", "")

        file_name = _build_file_name(chapter, section, source_slug)

        # Nếu heading bị lặp lại (VD 2 mục cùng tên "Bài tập") trong cùng tài liệu,
        # thêm hậu tố số để không ghi đè lẫn nhau.
        if file_name in seen_names:
            seen_names[file_name] += 1
            stem = file_name[:-3]  # bỏ ".md"
            file_name = f"{stem}-{seen_names[file_name]}.md"
        else:
            seen_names[file_name] = 0

        results.append(ChunkResult(
            content=_restore_code_comments(doc.page_content.strip()),
            chapter=chapter,
            section=section,
            file_name=file_name,
        ))

    return results