"""
chunker.py
----------
Chịu trách nhiệm toàn bộ logic chia đoạn (chunking) văn bản Markdown.

Luồng hoạt động:
  1. Nhận chuỗi Markdown THẬT (đã parse từ PDF bởi pymupdf4llm, hoặc đã được
     chuẩn hóa sẵn từ .txt bằng bước tiền xử lý riêng — xem convert sang .md
     trước khi ingest nếu tài liệu gốc không dùng "#"/"##").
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
    file_name: str      # Tên file đã được chuẩn hóa, VD: "nguon--chuong-1--1-1-ai-agent-la-gi.md"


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
      source_slug="ch01-introduction", chapter="CHƯƠNG 1: TỔNG QUAN VỀ AI AGENT", section="1.1 AI Agent là gì?"
      -> "ch01-introduction--chuong-1-tong-quan-ve-ai-agent--1-1-ai-agent-la-gi.md"
    """
    chapter_slug = _slugify(chapter)
    section_slug = _slugify(section) if section else "intro"

    parts = [p for p in (source_slug, chapter_slug, section_slug) if p]
    return "--".join(parts) + ".md"


# ─── BẢO VỆ COMMENT CODE '#' THỤT LỀ ─────────────────────────────────────────
# Nhiều tài liệu có ví dụ code không bọc dấu ```fence, chỉ thụt lề bằng
# khoảng trắng (VD: "        # implement thực tế ở đây"). Thư viện
# MarkdownHeaderTextSplitter tự strip khoảng trắng đầu dòng trước khi kiểm
# tra ký tự '#', nên các dòng comment này rất dễ bị hiểu nhầm là heading mới
# -> sinh "chương ảo". Cần "che" các dòng này trước khi chia, và khôi phục
# lại '#' sau khi đã có chunk.
_INDENTED_HASH_RE = re.compile(r"^([ \t]+)#", re.MULTILINE)
# Lưu ý: MarkdownHeaderTextSplitter lọc bỏ ký tự non-printable trước khi so khớp
# header (str.isprintable()), nên sentinel PHẢI là ký tự printable — không dùng
# vùng Private Use Area (\uE000...) vì nó bị coi là non-printable và bị lọc mất.
_HASH_SENTINEL = "◈"  # ký tự hiếm gặp trong văn bản kỹ thuật tiếng Việt, printable


def _protect_code_comments(text: str) -> str:
    return _INDENTED_HASH_RE.sub(lambda m: m.group(1) + _HASH_SENTINEL + "#", text)


def _restore_code_comments(text: str) -> str:
    return text.replace(_HASH_SENTINEL + "#", "#")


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
    Nhận chuỗi Markdown THẬT và trả về danh sách các ChunkResult.

    Args:
        markdown_text: Nội dung Markdown hợp lệ (dùng "#"/"##" thật).
        source_name: Tên file nguồn (VD: file.stem). Được gắn vào đầu tên file
            wiki để 2 tài liệu khác nhau không bị đụng tên rồi ghi đè lên nhau.

    Returns:
        Danh sách ChunkResult, mỗi phần tử là một đơn vị kiến thức riêng biệt.
    """
    protected_text = _protect_code_comments(markdown_text)
    raw_chunks = _SPLITTER.split_text(protected_text)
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