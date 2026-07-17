#!/usr/bin/env python3
"""
wiki_stats.py — Health statistics for a wiki directory.

Usage:
    python3 wiki_stats.py <wiki-dir>

Output:
    - Total pages and links
    - Orphan pages (0 inbound wikilinks)
    - Broken links ([[target]] with no matching file)
    - Top 10 most-linked pages (hubs)

Wikilink formats supported:
    [[page-name]]
    [[page-name|Display Text]]

Stdlib only — no external dependencies.
"""

import argparse
import re
import sys
from collections import defaultdict
from pathlib import Path


# Regex to extract wikilink targets: [[target]] or [[target|display]]
WIKILINK_RE = re.compile(r'\[\[([^\]|#]+?)(?:\|[^\]]*)?\]\]')

# Files to skip (not content pages)
SKIP_FILES = {"index.md", "log.md", "SCHEMA.md"}


def collect_pages(wiki_dir: Path) -> dict[str, Path]:
    """
    Return mapping: slug -> absolute path for all .md content pages.
    Slug = stem (filename without .md), lowercased for case-insensitive match.
    """
    pages = {}
    for md_file in wiki_dir.rglob("*.md"):
        if md_file.name in SKIP_FILES:
            continue
        slug = md_file.stem.lower()
        pages[slug] = md_file
    return pages


def extract_links(content: str) -> list[str]:
    """Extract all wikilink targets from content, lowercased."""
    return [m.group(1).strip().lower() for m in WIKILINK_RE.finditer(content)]


def analyze(wiki_dir: Path) -> dict:
    """Run full analysis, return stats dict."""
    pages = collect_pages(wiki_dir)

    # inbound_count[slug] = number of pages that link TO this slug
    inbound_count = defaultdict(int)
    # broken_links: list of (source_file, target_slug)
    broken_links = []
    # total links
    total_links = 0

    for slug, filepath in pages.items():
        try:
            content = filepath.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue

        links = extract_links(content)
        total_links += len(links)

        for target in links:
            if target in pages:
                inbound_count[target] += 1
            else:
                broken_links.append((filepath, target))

    # Orphans: pages with 0 inbound links
    orphans = [slug for slug in pages if inbound_count[slug] == 0]
    orphans.sort()

    # Top hubs
    hubs = sorted(inbound_count.items(), key=lambda x: x[1], reverse=True)[:10]

    return {
        "total_pages": len(pages),
        "total_links": total_links,
        "orphans": orphans,
        "broken_links": broken_links,
        "hubs": hubs,
        "pages": pages,
    }


def print_report(stats: dict, wiki_dir: Path):
    pages = stats["pages"]

    print(f"Wiki stats: {wiki_dir}")
    print("=" * 60)
    print(f"  Total pages : {stats['total_pages']}")
    print(f"  Total links : {stats['total_links']}")
    avg = stats['total_links'] / stats['total_pages'] if stats['total_pages'] else 0
    print(f"  Avg links/page: {avg:.1f}")
    print()

    # Orphans
    orphans = stats["orphans"]
    print(f"Orphan pages ({len(orphans)}) — 0 inbound links:")
    if orphans:
        for slug in orphans:
            rel = stats["pages"][slug].relative_to(wiki_dir)
            print(f"  [[{slug}]]  ({rel})")
    else:
        print("  (none)")
    print()

    # Broken links
    broken = stats["broken_links"]
    print(f"Broken links ({len(broken)}) — target file does not exist:")
    if broken:
        seen = set()
        for src_file, target in broken:
            key = (src_file.name, target)
            if key in seen:
                continue
            seen.add(key)
            src_rel = src_file.relative_to(wiki_dir)
            print(f"  [[{target}]]  ← linked from {src_rel}")
    else:
        print("  (none)")
    print()

    # Hubs
    hubs = stats["hubs"]
    print(f"Top {len(hubs)} most-linked pages (hubs):")
    if hubs:
        for slug, count in hubs:
            rel = pages[slug].relative_to(wiki_dir)
            print(f"  {count:>4}x  [[{slug}]]  ({rel})")
    else:
        print("  (none)")
    print()

    # Summary line for log.md
    print("─" * 60)
    print("Summary (for log.md):")
    print(f"  Pages: {stats['total_pages']} | Links: {stats['total_links']} | "
          f"Orphans: {len(orphans)} | Broken: {len(broken)}")


def main():
    parser = argparse.ArgumentParser(
        description="Health statistics for a wiki directory."
    )
    parser.add_argument("wiki_dir", help="Path to wiki/ directory (not wiki root)")
    args = parser.parse_args()

    wiki_dir = Path(args.wiki_dir).expanduser().resolve()
    if not wiki_dir.exists():
        print(f"Error: directory not found: {wiki_dir}", file=sys.stderr)
        sys.exit(1)

    stats = analyze(wiki_dir)
    print_report(stats, wiki_dir)


if __name__ == "__main__":
    main()
