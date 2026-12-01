"""Step 0.8: does each embedding model treat upper and lower case differently?

In chess notation case carries meaning: "Bb5" is a bishop move, "b5" a pawn
move. If a model ignored case, "Bb5" and "bb5" would get identical vectors
(score 1.000). The control pairs give a scale to read that score against.

Run with:  uv run python scripts/casing_test.py
"""

from chess_coach import config
from chess_coach.models import get_embeddings
from chess_coach.similarity import cosine_similarity

pairs = [
    # (first, second, what the pair checks)
    ("Bb5", "Bb5", "sanity: identical text"),
    ("Bb5", "bb5", "casing: piece letter lowercased"),
    ("Nf3", "nf3", "casing: another piece letter"),
    ("Bb5", "b5", "bishop move vs pawn move, same square"),
    ("Bb5", "Bc4", "two bishop moves"),
    ("Bb5", "Nf3", "two unrelated moves"),
    ("White plays Bb5, pinning the knight.", "White plays bb5, pinning the knight.",
     "casing inside a sentence"),
]

models = [config.EMBEDDING_MODEL, config.COMPARISON_EMBEDDING_MODEL]

# Header row: one score column per model.
print(f"{'pair':<52}" + "".join(f"{name:>24}" for name in models))

scores = {}
for name in models:
    embeddings = get_embeddings(name)
    for first, second, _ in pairs:
        first_vector, second_vector = embeddings.embed_documents([first, second])
        scores[(name, first, second)] = cosine_similarity(first_vector, second_vector)

for first, second, label in pairs:
    row = f"{label:<52}"
    for name in models:
        row += f"{scores[(name, first, second)]:>24.3f}"
    print(row)
