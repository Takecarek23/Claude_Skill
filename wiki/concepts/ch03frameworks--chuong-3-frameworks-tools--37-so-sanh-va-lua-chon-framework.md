# wiki

## References/bootstrap.md
Initialize a new wiki from scratch.

### References/ingest.md
Process a new source into the wiki.

```markdown
# Ingest
## Step 1: Save input to raw directory
Save file / URL / pasted text to `raw/` before processing

## Step 2: Create new page in wiki directory
Create new page in `wiki/` layer with Obsidian wikilink format: `[[page-name]]`

## Step 3: Update index and log directories
Update `index.md` and `log.md` directories on every ingest/update
```

## References/query.md
Answer questions from wiki, optionally file answers.

```markdown
# Query
## Full-text search over wiki pages
Use `scripts/wiki_search.py` for full-text search when index is large

## Partial answers using RAG (LlamaIndex)
Query specific section or sentence in `index.md`
```

## References/lint.md
Health-check: orphans, contradictions, broken links.

```markdown
# Lint
## Orphan detection
Use `scripts/wiki_stats.py` to detect orphan pages during lint

## Broken link check
Check for broken links and update `index.md` accordingly

## Health check (contradictions)
Identify contradictions in wiki content using LLM
```

## References/update.md
Reconcile pages when a source changes.

```markdown
# Update
## Reconcile page with new source data
Update existing page with new source data and refresh index

## Check for broken links and orphans
Perform health check on updated pages to prevent broken links and orphans
```

## References/page-templates.md
Frontmatter + markdown templates for all page types.

```markdown
# Page Templates
### Template for single-page article
```yaml
---
title: "Title of Article"
author: "Author Name"
date: "2023-02-20T00:00:00Z"
---

**Content goes here**
```

### Template for multi-page document
```markdown
## Table of Contents

* [Chapter 1](#chapter-1)
* [Chapter 2](#chapter-2)

...

## Chapter 1

This is the content of chapter 1.

...

## Chapter 2

This is the content of chapter 2.
```

### Template for list of links
```markdown
## Links to Other Pages

* [[Page 1]] (Content of Page 1)
* [[Page 2]] (Content of Page 2)

...
```
```

## Scripts/wiki_stats.py
Orphan detection, broken links, link stats.

```python
import os

# Define directories and files
raw_dir = "raw/"
wiki_dir = "wiki/"
index_file = "index.md"

# Check for orphans
orphans = []
for file in os.listdir(wiki_dir):
    if not os.path.exists(os.path.join(wiki_dir, file)):
        orphans.append(file)

# Print list of orphans
print("Orphans:", orphans)
```

## Scripts/wiki_search.py
Full-text search over wiki pages.

```python
import re

def full_text_search(query, wiki_pages):
    results = []
    for page in wiki_pages:
        with open(os.path.join(wiki_dir, page), "r") as f:
            content = f.read()
            if query in content:
                results.append((page, content))
    return results
```
```