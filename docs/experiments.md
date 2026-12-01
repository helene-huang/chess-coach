# Experiments

Small measurements that inform design decisions. Each entry: question, setup,
results, what it means for the project.

## 0.8 Does the embedding model ignore upper/lower case? (2026-11-26)

**Question.** In chess notation, case carries meaning: `Bb5` is a bishop move, `b5` a
pawn move, and `Bxc4` (bishop takes) is a different move from `bxc4` (b-pawn takes).
Does each embedding model keep that difference?

**Setup.** `scripts/casing_test.py` embeds each pair with `embed_documents` and scores it
with cosine similarity. No query/document prefixes. Scores repeat exactly within a
session; across sessions they can differ in the third decimal (e.g. 0.863 vs 0.864).
Control pairs give a scale: scores are only comparable within one model's column.

| Pair | qwen3-embedding:0.6b | nomic-embed-text |
|---|---|---|
| `Bb5` vs `Bb5` (sanity) | 1.000 | 1.000 |
| `Bb5` vs `bb5` (casing) | 0.863 | **1.000** |
| `Nf3` vs `nf3` (casing) | 0.781 | **1.000** |
| `Bb5` vs `b5` (bishop vs pawn move) | 0.856 | 0.778 |
| `Bb5` vs `Bc4` (two bishop moves) | 0.816 | 0.498 |
| `Bb5` vs `Nf3` (unrelated moves) | 0.719 | 0.394 |
| "White plays Bb5, pinning the knight." vs same with `bb5` | 0.974 | **1.000** |

**Results.**

- **nomic-embed-text ignores case completely.** Every casing pair scores exactly 1.000,
  in isolation and in a sentence. This matches a tokenizer that lowercases all input
  before embedding. For this model, `Bxc4` and `bxc4` are the same text.
- **qwen3-embedding keeps case, but weakly.** `Bb5` vs `bb5` (0.863) scores about the
  same as `Bb5` vs `b5` (0.856) and above two different bishop moves (0.816). Inside a
  sentence the one-letter difference almost disappears (0.974).
- **The two models use different scales.** qwen3 puts even unrelated moves at 0.72;
  nomic spreads the same pairs from 0.39 to 0.78. A raw score means nothing without
  controls from the same model.

**What it means for the project.**

- Neither model can be trusted to tell moves apart by notation alone. Retrieval
  should get notation right through other means: exact keyword search (BM25 in
  Phase 2.6c, with a case-sensitive tokenizer) and, for game positions, python-chess.
- If nomic-embed-text is used, notation in the corpus and the questions loses case
  information before search. Worth remembering in the 2.6b embedding comparison.
- qwen3-embedding stays the default.

**Not tested yet.** The recommended prefixes (qwen3 query instruction, nomic
`search_query:` / `search_document:`), and longer notation such as full move sequences.
