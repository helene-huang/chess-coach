# Findings

What we have learned by running things, with the decision each finding led to.
Details live in [experiments.md](experiments.md) (measurements) and
[llm-log.md](llm-log.md) (judged conversations). Hardware: RTX 4070 laptop, 8 GB VRAM.

## Chat model and GPU

| Finding | Evidence | Decision |
|---|---|---|
| `qwen3.5:9b` fits fully on the GPU | `ollama ps`: 5.5 GB, 100% GPU at 8192 context | Chat model is `qwen3.5:9b` |
| Ollama's default context (4096) is too small for RAG | Budget: instructions + 5 chunks + question + answer ≈ 3,500 tokens | `NUM_CTX=8192` in `config.py` |
| With thinking on, answers can be cut off before they start | Long reasoning filled the 4096-token window in the terminal | Thinking off in Phases 0-1; compare in Phase 2 |
| The first call is much slower than later ones | 28-44 s with model loading vs about 13 s warm (Python startup included) | Expect a warm-up; keep models loaded |
| Every follow-up resends the whole conversation | Input tokens: 40 for one question, 133 for the follow-up | Conversations consume context; matters for Phase 3 chat |

## Two models on one GPU

| Finding | Evidence | Decision |
|---|---|---|
| Both models fit at 100% GPU only if the chat model loads first | Chat first: 5.5 + 1.2 GB, both 100% GPU. Embedding first: chat loads at 6.4 GB, 12%/88% CPU/GPU | Open issue for Phase 1: load the chat model first, raise `keep_alive` |
| Embeddings on CPU are fine per question but slow for indexing | One question: 95 ms CPU vs 69 ms GPU. 50 chunks: 70 s CPU vs 1.2 s GPU | Keep embeddings on the GPU |
| `localhost` is slow from PowerShell, not from Python | PowerShell: about 2,000 ms via `localhost`, 82 ms via `127.0.0.1`. Python: about 250 ms both ways | Use `127.0.0.1` in manual PowerShell commands; config unchanged |
| Ollama unloads models in the background | Loading right after `ollama stop` gave split placements | Wait until memory is freed before measuring |

## Embeddings

| Finding | Evidence | Decision |
|---|---|---|
| Short phrases are ranked by topic, not concept | "knight fork" closer to "castling" (0.702) than to "double attack" (0.678) | Retrieval quality must be measured (Phase 2), not assumed |
| Scores are compressed and model-specific | qwen3: unrelated text still 0.53, unrelated moves 0.72; nomic spreads 0.39-0.78 | Read scores against control pairs, within one model |
| `nomic-embed-text` ignores case | Every casing pair scores exactly 1.000, so `Bxc4` = `bxc4` | Not suited to notation; qwen3 stays default |
| `qwen3-embedding` keeps case, weakly | `Bb5`/`bb5` 0.863 vs `Bb5`/`b5` 0.856; 0.974 inside a sentence | Notation needs BM25 (2.6c) and python-chess, not embeddings alone |
| A move has no meaning without the position | `Bb5` can pin, check or blunder depending on the board | Embeddings for concepts in prose; positions go to python-chess/Stockfish |

## Answer quality (from llm-log.md)

| Finding | Evidence | Decision |
|---|---|---|
| Answers from memory overstate rules | "A fork forces the opponent to lose material" | Ground answers in sources (Phase 1); measure faithfulness (Phase 2) |
| Short "beginner" answers drop exceptions | System prompt asked for 2-3 sentences | Prompt wording is a Phase 2 experiment, not a quick fix |
| Challenging the model can add new errors | Follow-up claimed a royal fork "often results in checkmate" | Judge each answer separately; verdicts per answer |
| Some phrasings recur across runs | "valuable pieces" in all three fork answers | Look for patterns across the log, not only single errors |
| The same question gives different answers | Wording and quality changed between runs | Evaluate on many questions, never on one |

## Corpus and files

| Finding | Evidence | Decision |
|---|---|---|
| Python's default file encoding here is `cp1252`, not UTF-8 | `open()` without `encoding=` reads `Grünfeld` as `GrÃ¼nfeld` | Always pass `encoding="utf-8"` when reading or writing text |
| Plain-text extracts end in back matter with no teaching value | Survey of 28 articles: References 26, See also 21, Further reading 19, External links 15, Notes 9; contents are title lists and book citations | Drop these sections in cleaning (1.3) |
| Board diagrams are lost in plain text | Game examples read "After" + blank lines + a lone move such as `33... Nf2+` | Accepted for Phase 1; positions go to python-chess from Phase 3 |
| Game analysis refers to a position the text no longer contains | *Back-rank checkmate*: "In this position, Black's rook on c8..." then `18. Qg4! Qb5` with commentary per move; 19 of 28 cleaned articles mention a diagram | Risk: chunks the model cannot check, inviting invented positions; chunking may also separate the moves from the game they belong to. Measure with notation questions in 2.1; options later: drop game-example sections, or rebuild the position (FEN) from the diagram data in the wikitext |
| Opening articles nest headings up to five levels | `##### Other lines` in 3 articles, `#### Other lines` in 2; some of these sections are only a few lines | Check chunk sizes in 1.4: splitting by heading alone may give tiny chunks |
| Wikipedia's API refuses a User-Agent with no contact | `chess-coach-learning-script/0.1`: 403 "respect our robot policy"; same name plus a contact URL in brackets: 200 | Contact comes from `WIKIPEDIA_CONTACT` in `.env`, never hard-coded in the public repo |

## To test later

- **Concepts in sentences vs moves.** Hypothesis: a general embedding model groups
  everything chess-related together, but separates chess *concepts* written as prose
  better than notation. Test: "A knight attacks the king and queen at the same time" vs
  "One piece threatens two enemy pieces at once" (same concept) against "The king castles
  to safety behind its pawns" (same topic). Expect the same-concept pair to score higher.
- **More notation pairs.** `Bxc4`/`bxc4`, `O-O`/`O-O-O`, `e4`/`e5`, `Nbd7`/`Nfd7`.
  Write the prediction before running.
- **Recommended prefixes.** qwen3 query instruction; nomic `search_query:` /
  `search_document:`. Part of the Phase 2 embedding comparison.
