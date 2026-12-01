"""Step 1.2: download every article in corpus/wikipedia.csv into data/raw/.

Each article is saved once, as received. An article that is already saved is
skipped, never overwritten: to re-download one, delete its file first.

Run with:  uv run python scripts/fetch_corpus.py
"""

import csv
import json
import time
from datetime import datetime, timezone

from chess_coach import config
from chess_coach.wikipedia import fetch_article

LICENSE = "CC BY-SA 4.0"

config.RAW_WIKIPEDIA_DIR.mkdir(parents=True, exist_ok=True)

with open(config.WIKIPEDIA_LIST_PATH, encoding="utf-8", newline="") as f:
    articles = list(csv.DictReader(f))

for article in articles:
    title = article["title"]
    # "Fork (chess)" -> "Fork_(chess)", the same form as in Wikipedia URLs.
    slug = title.replace(" ", "_")
    path = config.RAW_WIKIPEDIA_DIR / f"{slug}.json"

    if path.exists():
        print(f"skip   {title} (already saved)")
        continue

    record = {
        "title": title,
        "url": f"https://en.wikipedia.org/wiki/{slug}",
        "fetched_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "license": LICENSE,
        "response": fetch_article(title),  # untouched API answer
    }
    with open(path, "w", encoding="utf-8") as f:
        json.dump(record, f, ensure_ascii=False, indent=2)
    print(f"saved  {title}")

    time.sleep(1)  # be polite to Wikipedia: one request per second

print(f"\n{len(articles)} articles in the list, files in {config.RAW_WIKIPEDIA_DIR}")
