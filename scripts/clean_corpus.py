"""Step 1.3: clean every raw article into markdown with a metadata header.

Reads data/raw/wikipedia/, writes data/processed/wikipedia/. Processed files are
rewritten on every run: improve the cleaning, run this again.

Run with:  uv run python scripts/clean_corpus.py
"""

import csv
import json

from chess_coach import config
from chess_coach.cleaning import add_front_matter, clean_article
from chess_coach.wikipedia import slug

config.PROCESSED_WIKIPEDIA_DIR.mkdir(parents=True, exist_ok=True)

with open(config.WIKIPEDIA_LIST_PATH, encoding="utf-8", newline="") as f:
    articles = list(csv.DictReader(f))

for article in articles:
    title = article["title"]
    raw_path = config.RAW_WIKIPEDIA_DIR / f"{slug(title)}.json"
    with open(raw_path, encoding="utf-8") as f:
        raw = json.load(f)
    page = raw["response"]["query"]["pages"][0]

    metadata = {
        "title": title,
        "source": "wikipedia",
        "url": raw["url"],
        "revision": page["lastrevid"],
        "license": raw["license"],
        "phase": article["phase"],  # labels come from the CSV, not from Wikipedia
        "category": article["category"],
        "notation": "algebraic",
    }
    body = clean_article(title, page["extract"])

    out_path = config.PROCESSED_WIKIPEDIA_DIR / f"{slug(title)}.md"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(add_front_matter(metadata, body))
    print(f"{len(page['extract']):>6} -> {len(body):>6} chars  {title}")

print(f"\n{len(articles)} articles cleaned into {config.PROCESSED_WIKIPEDIA_DIR}")
