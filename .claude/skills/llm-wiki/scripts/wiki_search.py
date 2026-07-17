#!/usr/bin/env python3
"""
wiki_search.py — Full-text search over wiki pages.

Usage:
    python3 wiki_search.py <wiki-dir> "<query>" [--top N] [--type sources|entities|concepts]

Examples:
    python3 wiki_search.py ~/my-wiki/wiki "machine learning"
    python3 wiki_search.py ~/my-wiki/wiki "GPT-4" --top 5
    python3 wiki_search.py ~/my-wiki/wiki "contradiction" --type concepts

Output:
    Ranked list: score | relative-path | first matching line

Stdlib only — no external dependencies.
"""

import argparse
import re
import sys
from pathlib import Path


def tokenize(text: str) -> list[str]:
    """Lowercase, split on non-alphanumeric (including Vietnamese)."""
    return re.findall(r'\w+', text.lower())


def score_file(content: str, query_tokens: list[str]) -> tuple[int, str]:
    """
    Score a file against query tokens.
    Returns (score, first_matching_line).
    Score = weighted sum:
      - Title match (# heading): weight 5
      - Frontmatter tag match: weight 3
      - Body match: weight 1 per occurrence
    """
    lines = content.splitlines()
    score = 0
    first_match = ""

    content_lower = content.lower()
    content_tokens = tokenize(content)

    in_frontmatter = False
    frontmatter_done = False
    frontmatter_content = ""

    for i, line in enumerate(lines):
        stripped = line.strip()
        if i == 0 and stripped == "---":
            in_frontmatter = True
            continue
        if in_frontmatter and stripped == "---":
            in_frontmatter = False
            frontmatter_done = True
            continue
        if in_frontmatter:
            frontmatter_content += line.lower() + " "

    for token in query_tokens:
        # Title match (lines starting with #)
        for line in lines:
            if line.startswith("#") and token in line.lower():
                score += 5
                if not first_match:
                    first_match = line.strip()

        # Frontmatter match
        if token in frontmatter_content:
            score += 3

        # Body occurrence count
        count = content_tokens.count(token)
        score += count
        if count > 0 and not first_match:
            for line in lines:
                if token in line.lower() and not line.startswith("---"):
                    first_match = line.strip()[:120]
                    break

    return score, first_match


def search(wiki_dir: Path, query: str, top_n: int = 10, filter_type: str = None) -> list[dict]:
    """Search wiki pages, return ranked results."""
    query_tokens = tokenize(query)
    if not query_tokens:
        return []

    results = []

    # Determine search scope
    if filter_type:
        search_dirs = [wiki_dir / filter_type]
    else:
        search_dirs = [wiki_dir]

    for search_dir in search_dirs:
        if not search_dir.exists():
            continue
        for md_file in search_dir.rglob("*.md"):
            # Skip index and log
            if md_file.name in ("index.md", "log.md"):
                continue
            try:
                content = md_file.read_text(encoding="utf-8")
            except (OSError, UnicodeDecodeError):
                continue

            score, first_match = score_file(content, query_tokens)
            if score > 0:
                results.append({
                    "score": score,
                    "path": md_file.relative_to(wiki_dir),
                    "first_match": first_match,
                })

    results.sort(key=lambda r: r["score"], reverse=True)
    return results[:top_n]


def main():
    parser = argparse.ArgumentParser(
        description="Full-text search over wiki markdown pages."
    )
    parser.add_argument("wiki_dir", help="Path to wiki/ directory")
    parser.add_argument("query", help="Search query")
    parser.add_argument("--top", type=int, default=10, metavar="N",
                        help="Number of results to show (default: 10)")
    parser.add_argument("--type", choices=["sources", "entities", "concepts"],
                        dest="filter_type", default=None,
                        help="Limit search to a specific page type directory")
    args = parser.parse_args()

    wiki_dir = Path(args.wiki_dir).expanduser().resolve()
    if not wiki_dir.exists():
        print(f"Error: wiki directory not found: {wiki_dir}", file=sys.stderr)
        sys.exit(1)

    results = search(wiki_dir, args.query, top_n=args.top, filter_type=args.filter_type)

    if not results:
        print(f"No results for: {args.query!r}")
        sys.exit(0)

    print(f"Search: {args.query!r}  |  wiki: {wiki_dir}  |  top {len(results)}\n")
    print(f"{'Score':>6}  {'File':<50}  First match")
    print("-" * 100)
    for r in results:
        path_str = str(r["path"])
        match_str = r["first_match"][:60].replace("\n", " ") if r["first_match"] else ""
        print(f"{r['score']:>6}  {path_str:<50}  {match_str}")


if __name__ == "__main__":
    main()
