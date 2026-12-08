"""Step 1.4: chunk every processed article and print the chunks to read them.

Reads data/processed/wikipedia/, writes nothing. Step 1.5 chunks again in memory
when it builds the index.

Run with:  uv run python scripts/chunk_corpus.py
       or: uv run python scripts/chunk_corpus.py "Pin (chess)" "Zugzwang"
           to print the chunks of other articles.
"""

import sys
from collections import Counter

from chess_coach import config
from chess_coach.chunking import chunk_article

# Articles printed in full by default: short, game analysis, deep headings.
DEFAULT_ARTICLES = ["Fork (chess)", "Back-rank checkmate", "Grünfeld Defence"]
TINY = 200  # characters of text below which a chunk says little on its own


def text_length(chunk) -> int:
    """Characters of the chunk without its heading line, comparable to CHUNK_SIZE."""
    return len(chunk.page_content) - len(chunk.metadata["section"]) - 2


chunks = []
for path in sorted(config.PROCESSED_WIKIPEDIA_DIR.glob("*.md")):
    with open(path, encoding="utf-8") as f:
        chunks += chunk_article(f.read(), config.CHUNK_SIZE, config.CHUNK_OVERLAP)

print(f"{len(chunks)} chunks (size {config.CHUNK_SIZE}, overlap {config.CHUNK_OVERLAP})\n")

print("Chunks per article:")
for title, count in Counter(c.metadata["title"] for c in chunks).most_common():
    print(f"  {count:>3}  {title}")

print("\nText length (characters, heading line not counted):")
edges = [0, TINY, 500, 1000, 1400, config.CHUNK_SIZE + 1]
for low, high in zip(edges, edges[1:]):
    count = sum(1 for c in chunks if low <= text_length(c) < high)
    print(f"  {low:>5}-{high - 1:<5} {count:>4}  {'#' * count}")

tiny = [c for c in chunks if text_length(c) < TINY]
print(f"\n{len(tiny)} chunks under {TINY} characters:")
for c in tiny:
    print(f"  {text_length(c):>4}  {c.metadata['section']}")

for title in sys.argv[1:] or DEFAULT_ARTICLES:
    selected = [c for c in chunks if c.metadata["title"] == title]
    print(f"\n{'=' * 80}\n{title}: {len(selected)} chunks")
    for i, c in enumerate(selected, start=1):
        print(f"\n--- chunk {i} ({text_length(c)} chars) ---\n{c.page_content}")
