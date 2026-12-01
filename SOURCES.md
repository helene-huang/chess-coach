# Sources

The code in this repository is MIT-licensed (see [LICENSE](LICENSE)). The texts the coach
answers from are not part of the repository: `scripts/fetch_corpus.py` downloads them into
`data/` (git-ignored). This file lists every source and its licence.

## Wikipedia

- **Licence:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
- **Authors:** Wikipedia contributors. Each article's history page lists them; the
  revision link below leads to it.
- **Changes:** the plain-text version of each article is converted to markdown, some
  sections (references, "See also") are removed, and the text is split into chunks for
  retrieval. The changed texts stay under CC BY-SA 4.0.
- **Article list and labels:** [corpus/wikipedia.csv](corpus/wikipedia.csv)

| Article | Revision used | Retrieved |
|---|---|---|
| [Chess tactic](https://en.wikipedia.org/wiki/Chess_tactic) | [1362989853](https://en.wikipedia.org/w/index.php?oldid=1362989853) | 2026-12-01 |
| [Fork (chess)](https://en.wikipedia.org/wiki/Fork_(chess)) | [1384665557](https://en.wikipedia.org/w/index.php?oldid=1384665557) | 2026-12-01 |
| [Pin (chess)](https://en.wikipedia.org/wiki/Pin_(chess)) | [1356335559](https://en.wikipedia.org/w/index.php?oldid=1356335559) | 2026-12-01 |
| [Skewer (chess)](https://en.wikipedia.org/wiki/Skewer_(chess)) | [1360693289](https://en.wikipedia.org/w/index.php?oldid=1360693289) | 2026-12-01 |
| [Discovered attack](https://en.wikipedia.org/wiki/Discovered_attack) | [1356336208](https://en.wikipedia.org/w/index.php?oldid=1356336208) | 2026-12-01 |
| [Zwischenzug](https://en.wikipedia.org/wiki/Zwischenzug) | [1356336248](https://en.wikipedia.org/w/index.php?oldid=1356336248) | 2026-12-01 |
| [Sacrifice (chess)](https://en.wikipedia.org/wiki/Sacrifice_(chess)) | [1375997475](https://en.wikipedia.org/w/index.php?oldid=1375997475) | 2026-12-01 |
| [Back-rank checkmate](https://en.wikipedia.org/wiki/Back-rank_checkmate) | [1356335821](https://en.wikipedia.org/w/index.php?oldid=1356335821) | 2026-12-01 |
| [Scholar's mate](https://en.wikipedia.org/wiki/Scholar's_mate) | [1388832392](https://en.wikipedia.org/w/index.php?oldid=1388832392) | 2026-12-01 |
| [Stalemate](https://en.wikipedia.org/wiki/Stalemate) | [1388160080](https://en.wikipedia.org/w/index.php?oldid=1388160080) | 2026-12-01 |
| [Chess strategy](https://en.wikipedia.org/wiki/Chess_strategy) | [1369421492](https://en.wikipedia.org/w/index.php?oldid=1369421492) | 2026-12-01 |
| [Passed pawn](https://en.wikipedia.org/wiki/Passed_pawn) | [1387172122](https://en.wikipedia.org/w/index.php?oldid=1387172122) | 2026-12-01 |
| [Castling](https://en.wikipedia.org/wiki/Castling) | [1362804062](https://en.wikipedia.org/w/index.php?oldid=1362804062) | 2026-12-01 |
| [Chess opening](https://en.wikipedia.org/wiki/Chess_opening) | [1369406669](https://en.wikipedia.org/w/index.php?oldid=1369406669) | 2026-12-01 |
| [Pawn structure](https://en.wikipedia.org/wiki/Pawn_structure) | [1362640165](https://en.wikipedia.org/w/index.php?oldid=1362640165) | 2026-12-01 |
| [Isolated pawn](https://en.wikipedia.org/wiki/Isolated_pawn) | [1357625277](https://en.wikipedia.org/w/index.php?oldid=1357625277) | 2026-12-01 |
| [Outpost (chess)](https://en.wikipedia.org/wiki/Outpost_(chess)) | [1356336217](https://en.wikipedia.org/w/index.php?oldid=1356336217) | 2026-12-01 |
| [Open file](https://en.wikipedia.org/wiki/Open_file) | [1356335577](https://en.wikipedia.org/w/index.php?oldid=1356335577) | 2026-12-01 |
| [Italian Game](https://en.wikipedia.org/wiki/Italian_Game) | [1386466646](https://en.wikipedia.org/w/index.php?oldid=1386466646) | 2026-12-01 |
| [Scotch Game](https://en.wikipedia.org/wiki/Scotch_Game) | [1383332845](https://en.wikipedia.org/w/index.php?oldid=1383332845) | 2026-12-01 |
| [Sicilian Defence](https://en.wikipedia.org/wiki/Sicilian_Defence) | [1388691162](https://en.wikipedia.org/w/index.php?oldid=1388691162) | 2026-12-01 |
| [Queen's Gambit](https://en.wikipedia.org/wiki/Queen's_Gambit) | [1372114076](https://en.wikipedia.org/w/index.php?oldid=1372114076) | 2026-12-01 |
| [King's Indian Defence](https://en.wikipedia.org/wiki/King's_Indian_Defence) | [1386910853](https://en.wikipedia.org/w/index.php?oldid=1386910853) | 2026-12-01 |
| [Grünfeld Defence](https://en.wikipedia.org/wiki/Grünfeld_Defence) | [1388944178](https://en.wikipedia.org/w/index.php?oldid=1388944178) | 2026-12-01 |
| [Opposition (chess)](https://en.wikipedia.org/wiki/Opposition_(chess)) | [1356336308](https://en.wikipedia.org/w/index.php?oldid=1356336308) | 2026-12-01 |
| [Lucena position](https://en.wikipedia.org/wiki/Lucena_position) | [1356336262](https://en.wikipedia.org/w/index.php?oldid=1356336262) | 2026-12-01 |
| [Philidor position](https://en.wikipedia.org/wiki/Philidor_position) | [1356336197](https://en.wikipedia.org/w/index.php?oldid=1356336197) | 2026-12-01 |
| [Zugzwang](https://en.wikipedia.org/wiki/Zugzwang) | [1371848388](https://en.wikipedia.org/w/index.php?oldid=1371848388) | 2026-12-01 |
