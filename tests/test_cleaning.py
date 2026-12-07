"""Tests for the cleaning functions.

Run with:  uv run pytest
"""

import yaml

from chess_coach.cleaning import (
    add_front_matter,
    clean_article,
    convert_headings,
    drop_sections,
    tidy_whitespace,
)

ARTICLE = """Intro text.

== Strategy ==
Knights fork well.

== See also ==
Chess tactics

== References ==
=== Bibliography ===
Some book.

== Game examples ==
A game."""


def test_dropped_section_is_removed():
    assert "See also" not in drop_sections(ARTICLE)
    assert "Chess tactics" not in drop_sections(ARTICLE)


def test_other_sections_are_kept():
    result = drop_sections(ARTICLE)
    assert "== Strategy ==" in result
    assert "Knights fork well." in result


def test_sub_sections_of_a_dropped_section_are_removed():
    assert "Some book." not in drop_sections(ARTICLE)


def test_section_after_a_dropped_one_is_kept():
    # Same level as "References", so it ends the dropped section.
    assert "A game." in drop_sections(ARTICLE)


def test_heading_level_is_kept():
    assert convert_headings("== A ==\n=== B ===") == "## A\n### B"


def test_blank_lines_collapse_to_one():
    assert tidy_whitespace("a\n\n\n\nb") == "a\n\nb\n"


def test_spaces_around_lines_are_removed():
    assert tidy_whitespace("After \n 33... Nf2+") == "After\n33... Nf2+\n"


def test_title_becomes_top_heading():
    assert clean_article("Fork (chess)", "Intro.").startswith("# Fork (chess)\n\nIntro.")


def test_front_matter_reads_back_as_the_same_metadata():
    metadata = {"title": "Scholar's mate: a test", "revision": 123, "phase": "opening"}
    text = add_front_matter(metadata, "# Body\n")
    header = text.split("---\n")[1]
    assert yaml.safe_load(header) == metadata
