"""Turn a Wikipedia plain-text extract into a clean markdown document.

Every function takes text and returns text: no files, no network. That makes
each step easy to test on its own (tests/test_cleaning.py).
"""

import re
import yaml

# Back-matter sections: lists of titles, links and citations, nothing to learn from.
DROPPED_SECTIONS = {
    "References",
    "See also",
    "Further reading",
    "External links",
    "Notes",
    "Citations",
    "Bibliography",
}

# A plain-text heading, e.g. "=== Royal fork ===".
# Group 1 is the "=" signs (their count is the level), group 2 the heading text.
HEADING = re.compile(r"^(=+) (.+?) =+\s*$", re.MULTILINE)


def drop_sections(text: str, names: set[str] = DROPPED_SECTIONS) -> str:
    """Remove each section whose heading is in `names`, with its sub-sections.

    A dropped section ends at the next heading of the same or a higher level
    (same number of "=" or fewer).
    """
    kept = []
    dropping_level = None  # level of the section being dropped, or None
    for line in text.splitlines():
        match = HEADING.match(line)
        if match:
            level = len(match.group(1))
            if dropping_level is not None and level <= dropping_level:
                dropping_level = None  # the dropped section has ended
            if dropping_level is None and match.group(2) in names:
                dropping_level = level  # start dropping here
        if dropping_level is None:
            kept.append(line)
    return "\n".join(kept)


def convert_headings(text: str) -> str:
    """Turn "== X ==" into "## X": the number of "=" becomes the number of "#"."""
    return HEADING.sub(lambda m: "#" * len(m.group(1)) + " " + m.group(2), text)


def tidy_whitespace(text: str) -> str:
    """Strip spaces at both ends of each line and collapse runs of blank lines.

    Existing blank lines are kept (one per run), none are added. Wikipedia's plain
    text mostly separates paragraphs with a single newline; a blank line inside a
    section often sits where a diagram was (e.g. "After" + blank line + a move).
    """
    lines = [line.strip() for line in text.splitlines()]
    text = "\n".join(lines)
    text = re.sub(r"\n{3,}", "\n\n", text)  # 2+ blank lines -> 1 blank line
    return text.strip() + "\n"


def clean_article(title: str, extract: str) -> str:
    """Clean one article: drop back matter, convert headings, tidy whitespace.

    The title becomes the top heading, so the opening paragraphs belong to it.
    """
    text = drop_sections(extract)
    text = convert_headings(text)
    return tidy_whitespace(f"# {title}\n\n{text}")


def add_front_matter(metadata: dict, body: str) -> str:
    """Put the metadata on top of the body as a YAML block between "---" lines."""
    header = yaml.safe_dump(metadata, sort_keys=False, allow_unicode=True)
    return f"---\n{header}---\n\n{body}"
