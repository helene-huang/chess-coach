"""Project settings, all in one place.

Each setting has a default below. To change one on your machine, put it in a
.env file at the project root (see .env.example). No other file should
hard-code a model name or URL: import it from here instead.
"""

import os
from pathlib import Path

from dotenv import load_dotenv

# Copy the lines of .env (if the file exists) into the environment variables.
# A variable already set in the terminal wins over the file.
load_dotenv()

# Chat model that writes the answers.
CHAT_MODEL = os.getenv("CHAT_MODEL", "qwen3.5:9b")

# Embedding model that turns text into vectors.
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "qwen3-embedding:0.6b")

# Second embedding model, used only in experiments that compare the two.
COMPARISON_EMBEDDING_MODEL = os.getenv("COMPARISON_EMBEDDING_MODEL", "nomic-embed-text")

# Address of the local Ollama server.
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")

# Context window in tokens: prompt + thinking + answer must all fit.
# Ollama's default (4096) is too small for RAG prompts.
NUM_CTX = int(os.getenv("NUM_CTX", "8192"))

# Whether the chat model thinks before answering. Off for Phases 0-1.
THINKING = os.getenv("THINKING", "false").lower() == "true"

# Longest chunk, in characters, before the heading line is added. About 350-450
# tokens: five chunks fit the RAG prompt budget. Tuned in Phase 2 (2.6a).
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "1500"))

# Characters repeated from the end of one chunk at the start of the next, when a
# section is too long and has to be cut. About 10% of CHUNK_SIZE.
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", "150"))

# Project folder, found from this file's location (src/chess_coach/config.py),
# so paths work no matter which folder a script is run from.
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Where scripts/chat.py appends conversations for review.
LLM_LOG_PATH = PROJECT_ROOT / "docs" / "llm-log.md"

# The Wikipedia articles chosen for the corpus, with their labels (committed).
WIKIPEDIA_LIST_PATH = PROJECT_ROOT / "corpus" / "wikipedia.csv"

# Wikipedia refuses scripts whose User-Agent has no contact (a URL or email).
# It is personal, so it has no default: set it in .env.
WIKIPEDIA_CONTACT = os.getenv("WIKIPEDIA_CONTACT", "")

# Downloaded articles, saved exactly as received and never edited (git-ignored).
RAW_WIKIPEDIA_DIR = PROJECT_ROOT / "data" / "raw" / "wikipedia"

# Cleaned articles as markdown with a metadata header. Rebuilt from raw on every run.
PROCESSED_WIKIPEDIA_DIR = PROJECT_ROOT / "data" / "processed" / "wikipedia"
