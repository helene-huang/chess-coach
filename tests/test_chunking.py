"""Tests for the chunking functions. No model needed.

Run with:  uv run pytest
"""

import pytest

from chess_coach.chunking import chunk_article, heading_path, split_front_matter

LONG_PARAGRAPH = " ".join(f"word{i}" for i in range(60))  # about 400 characters

ARTICLE = f"""---
title: Fork (chess)
phase: any
category: tactics
---

# Fork (chess)

A fork attacks two pieces at once.

## Terminology
A royal fork attacks king and queen.
#### Grand fork
King, queen and rook.

## Game examples
{LONG_PARAGRAPH}
"""


def chunks(size=200, overlap=30):
    return chunk_article(ARTICLE, chunk_size=size, chunk_overlap=overlap)


def test_front_matter_is_separated_from_the_body():
    metadata, body = split_front_matter(ARTICLE)
    assert metadata["title"] == "Fork (chess)"
    assert "phase:" not in body
    assert body.lstrip().startswith("# Fork (chess)")


def test_text_without_front_matter_is_refused():
    with pytest.raises(ValueError):
        split_front_matter("# No header\n")


def test_heading_path_goes_from_top_level_down():
    assert heading_path({"h2": "Terminology", "h1": "Fork (chess)"}) == "Fork (chess) > Terminology"


def test_every_chunk_carries_the_article_metadata():
    for chunk in chunks():
        assert chunk.metadata["title"] == "Fork (chess)"
        assert chunk.metadata["category"] == "tactics"


def test_each_section_starts_a_new_chunk():
    sections = [chunk.metadata["section"] for chunk in chunks(size=1000)]
    assert sections == [
        "Fork (chess)",
        "Fork (chess) > Terminology",
        "Fork (chess) > Game examples",
    ]


def test_a_deeper_heading_stays_inside_its_parent_section():
    terminology = [c for c in chunks() if c.metadata["section"].endswith("Terminology")]
    assert len(terminology) == 1
    assert "#### Grand fork" in terminology[0].page_content


def test_a_long_section_is_cut_and_every_piece_starts_with_its_heading_path():
    examples = [c for c in chunks() if c.metadata["section"].endswith("Game examples")]
    assert len(examples) > 1
    for chunk in examples:
        assert chunk.page_content.startswith("Fork (chess) > Game examples\n\n")


def test_no_chunk_is_longer_than_the_size_plus_its_heading_line():
    for chunk in chunks(size=200):
        heading_line = len(chunk.metadata["section"]) + 2  # path + blank line
        assert len(chunk.page_content) <= 200 + heading_line


def test_cut_pieces_overlap():
    examples = [c for c in chunks() if c.metadata["section"].endswith("Game examples")]
    first_words = examples[0].page_content.split()
    second_words = examples[1].page_content.split()
    assert first_words[-1] in second_words
