"""Download one Wikipedia article as plain text, through the MediaWiki API.

This module only talks to Wikipedia. It knows nothing about our CSV or our
folders: scripts/fetch_corpus.py decides what to fetch and where to save it.
"""

import httpx

from chess_coach import config

API_URL = "https://en.wikipedia.org/w/api.php"


def slug(title: str) -> str:
    """Return the title as Wikipedia writes it in URLs: "Fork (chess)" -> "Fork_(chess)".

    Also used as the file name, so fetching and cleaning find the same files.
    """
    return title.replace(" ", "_")


def user_agent() -> str:
    """Return the User-Agent header: who is calling, and how to reach them.

    Wikipedia answers 403 Forbidden to scripts without a contact.
    """
    if not config.WIKIPEDIA_CONTACT:
        raise RuntimeError("Set WIKIPEDIA_CONTACT in .env (see .env.example)")
    return f"chess-coach-learning-script/0.1 ({config.WIKIPEDIA_CONTACT})"


def fetch_article(title: str) -> dict:
    """Return Wikipedia's answer for one article, as a dict (the parsed JSON).

    Raises ValueError if no article has this exact title.
    """
    params = {
        "action": "query",
        "format": "json",
        "formatversion": "2",  # simpler JSON layout: "pages" is a list
        "titles": title,
        "prop": "extracts|info",  # the article text + page info (incl. revision id)
        "explaintext": "1",  # plain text instead of HTML
        "redirects": "1",  # follow a redirect to the real article
    }
    response = httpx.get(
        API_URL, params=params, headers={"User-Agent": user_agent()}, timeout=30
    )
    response.raise_for_status()  # stop on an HTTP error (e.g. 403, 429, 500)
    data = response.json()

    page = data["query"]["pages"][0]
    if page.get("missing"):
        raise ValueError(f"No Wikipedia article titled {title!r}")
    return data
