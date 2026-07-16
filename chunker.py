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


def _build_file_name(chapter: str, section: str) -> str:
    """
    Ghép tên file từ tên chương và tên mục.
    
    Convention:
      - Có cả chương và mục: "<chuong-slug>--<muc-slug>.md"
      - Chỉ có chương (phần intro): "<chuong-slug>--intro.md"
    
    VD:
      chapter="CHƯƠNG 1: TỔNG QUAN VỀ AI AGENT", section="1.1 AI Agent là gì?"
      -> "chuong-1-tong-quan-ve-ai-agent--1-1-ai-agent-la-gi.md"
    """
    chapter_slug = _slugify(chapter)
    if section:
        section_slug = _slugify(section)
        return f"{chapter_slug}--{section_slug}.md"
    else:
        return f"{chapter_slug}--intro.md"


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


def chunk_markdown(markdown_text: str) -> list[ChunkResult]:
    """
    Nhận chuỗi Markdown và trả về danh sách các ChunkResult.

    Args:
        markdown_text: Nội dung Markdown đã parse từ PDF.

    Returns:
        Danh sách ChunkResult, mỗi phần tử là một đơn vị kiến thức riêng biệt.
    """
    raw_chunks = _SPLITTER.split_text(markdown_text)

    results = []
    for doc in raw_chunks:
        # Bỏ qua các chunk hoàn toàn trống sau khi cắt
        if not doc.page_content.strip():
            continue

        chapter = doc.metadata.get("Chapter", "")
        section = doc.metadata.get("Section", "")

        file_name = _build_file_name(chapter, section)

        results.append(ChunkResult(
            content=doc.page_content.strip(),
            chapter=chapter,
            section=section,
            file_name=file_name,
        ))

    return results
