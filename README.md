# chess-coach

A personal chess coach that runs entirely on local models. It answers chess concept
questions from a curated, openly licensed knowledge base with citations
(retrieval-augmented generation), and will review games from PGN files using an
agent that combines a chess engine, the knowledge base and a move validator.

Work in progress: local models and configuration are set up, and the
question-answering pipeline is under development. See [`PLAN.md`](PLAN.md) for the
roadmap.

## Stack

- **Python 3.12**, managed with [uv](https://docs.astral.sh/uv/)
- **LangChain 1.x** and **LangGraph 1.x**
- **[Ollama](https://ollama.com)** for local inference
  - Chat: `qwen3.5:9b`
  - Embeddings: `qwen3-embedding:0.6b` (`nomic-embed-text` for comparison)

## Requirements

- Python 3.12 and uv
- Ollama, running locally
- An NVIDIA GPU with 8 GB of VRAM is recommended (developed on an RTX 4070 Laptop GPU).
  Smaller GPUs work with a smaller chat model, set in `.env`.

## Setup

1. Clone the repository and install the dependencies:

   ```bash
   git clone https://github.com/helene-huang/chess-coach.git
   cd chess-coach
   uv sync
   ```

2. Download the models:

   ```bash
   ollama pull qwen3.5:9b
   ollama pull qwen3-embedding:0.6b
   ollama pull nomic-embed-text    # optional, used only for comparisons
   ```

3. Optional: copy `.env.example` to `.env` and uncomment any setting to change it.
   The defaults work without a `.env` file.

## Usage

All commands run from the project root.

| Command | What it does |
|---|---|
| `uv run python scripts/hello_chat.py` | Sends one question to the chat model and prints the answer and token usage |
| `uv run python scripts/chat.py` | Interactive chat with follow-up questions; the session is appended to `docs/llm-log.md` for review |
| `uv run python scripts/hello_embed.py` | Embeds short phrases and compares them with cosine similarity |
| `uv run python scripts/casing_test.py` | Tests whether each embedding model keeps the case of chess notation |
| `uv run pytest` | Runs the test suite |

## Configuration

Settings are defined with defaults in [`src/chess_coach/config.py`](src/chess_coach/config.py)
and can be overridden in `.env` or as environment variables.

| Variable | Default | Purpose |
|---|---|---|
| `CHAT_MODEL` | `qwen3.5:9b` | Model that writes answers |
| `EMBEDDING_MODEL` | `qwen3-embedding:0.6b` | Model that turns text into vectors |
| `COMPARISON_EMBEDDING_MODEL` | `nomic-embed-text` | Second embedding model, for experiments |
| `OLLAMA_BASE_URL` | `http://localhost:11434` | Address of the Ollama server |
| `NUM_CTX` | `8192` | Context window in tokens (prompt, reasoning and answer) |
| `THINKING` | `false` | Whether the chat model reasons before answering |

## Troubleshooting

- **Slow answers:** run `ollama ps`. If the chat model shows a CPU/GPU split instead of
  `100% GPU`, stop both models (`ollama stop <model>`), wait for GPU memory to be
  released, then run a chat script before any embedding script.
- **Answers cut off or empty with `THINKING=true`:** the reasoning used up the context
  window; increase `NUM_CTX` or turn thinking off.

## License

The code is released under the MIT License (see [`LICENSE`](LICENSE)). The knowledge
base will be built only from openly licensed sources (CC BY-SA, CC0 and public domain).
Source texts are downloaded by the pipeline rather than stored in this repository, and
each source will be credited in `SOURCES.md`.
