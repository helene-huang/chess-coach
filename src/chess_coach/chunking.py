"""Split a processed article into chunks: the pieces that get embedded and retrieved.

Text in, LangChain Documents out: no files, no model. Tested in tests/test_chunking.py.
"""

import yaml
from langchain_core.documents import Document
from langchain_text_splitters import MarkdownHeaderTextSplitter, RecursiveCharacterTextSplitter

# Heading levels that start a new section. Deeper headings (####, #####) stay in
# their parent's text: in the opening articles those sections are often a few lines.
HEADINGS = [("#", "h1"), ("##", "h2"), ("###", "h3")]


def split_front_matter(text: str) -> tuple[dict, str]:
    """Separate the YAML header (between the first two "---" lines) from the body."""
    if not text.startswith("---\n"):
        raise ValueError("text does not start with a '---' metadata header")
    _, header, body = text.split("---\n", 2)
    return yaml.safe_load(header), body


def heading_path(metadata: dict) -> str:
    """Join a section's headings, top level first: "Sicilian Defence > History"."""
    return " > ".join(metadata[key] for _, key in HEADINGS if key in metadata)


def chunk_article(text: str, chunk_size: int, chunk_overlap: int) -> list[Document]:
    """Split one processed article into chunks.

    1. By heading: one Document per section, with its headings as metadata.
    2. By size: sections longer than chunk_size are cut, preferably between lines.
    3. Each chunk starts with its heading path, so it still says what it is about
       when read alone, and carries the article's metadata for citations and filters.
    """
    article_metadata, body = split_front_matter(text)

    sections = MarkdownHeaderTextSplitter(HEADINGS).split_text(body)
    size_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size, chunk_overlap=chunk_overlap
    )
    pieces = size_splitter.split_documents(sections)  # each piece keeps its section's metadata

    chunks = []
    for piece in pieces:
        section = heading_path(piece.metadata)
        chunks.append(
            Document(
                page_content=f"{section}\n\n{piece.page_content}",
                metadata={**article_metadata, "section": section},
            )
        )
    return chunks
