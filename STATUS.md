# STATUS — every figure, its read, and what moves it

Reads in this file are stamped. A figure with a date is a value a command returned on that date; a figure without a
date is derived from `pins.json`, which `pins.py` writes from `git show` at `origin/<default ref>` after a fetch.
`check_mandate.py` grades the derived figures and re-reads the stamped ones under `--served`.

## 1. This record

| Item | Value | What moves it |
|---|---|---|
| Designation | 2026-12-30, version 1.0 | a later designation row in `README.md` §1 |
| Author of record | Babatope Afolabi, ORCID 0009-0002-9146-2587 | the `user.name` value in the author's global git configuration, set to this form 2026-12-29 |
| Repository | `github.com/aevov/mandate-of-heaven` | first push |
| Space | `huggingface.co/wpwakanda/mandate-of-heaven`, static and public: 11 pages over 14 site files, 16 served routes read back at 0 drift and 0 unread by `check_space.py --served` at 2026-12-30T15:16Z | a later publish from `scratch/hf-mandate/push_space.py`, which prints the tree commit, the card commit and the byte counts it wrote. The row carries no commit and no byte total on purpose: the card prints this record's commit and its rendered line count, so any record edit needs a rebuild, and a row naming a commit would be stale the moment it is published |
| Pinned surface | 11 repositories, 24 paths | adding a cited file to `pins.py` `TARGETS` |

## 2. Pinned figures

| Object | Bytes | SHA-256 first 12 | Writer commit | Written at |
|---|---|---|---|---|
| monograph PDF (`aevov/auf-papers`) | 9,391 | `0f16fd1b9757` | `38f6b02` | 2026-12-09 18:53:19Z |
| `PAPER-MANIFEST.md` | 14,451 | `770e3abfb18b` | `4ff130a` | 2026-12-09 20:36:20Z |
| `src/mandate/tian-ming.ts` (170T) | 6,326 | `887cb68f7fa9` | `56c6d74` | 2026-05-31 08:20:40Z |
| `src/mandate/celestial-hierarchy.ts` | 2,752 | `e4e45547dd9e` | `56c6d74` | 2026-05-31 08:20:40Z |
| `src/mandate/virtue-engine.ts` | 3,117 | `be4d96eb7516` | `56c6d74` | 2026-05-31 08:20:40Z |
| `src/wu-xing/five-phases.ts` | 5,932 | `338198059fa7` | `56c6d74` | 2026-05-31 08:20:40Z |
| `src/protocols/registry.ts` (170S) | 3,865 | `1e1113b4ebd3` | `2388041` | 2026-05-31 15:40:50Z |
| `src/lattice/kuramoto.ts` (170T) | 4,046 | `52c68819675a` | `56c6d74` | 2026-05-31 08:20:40Z |
| 170T `README.md` | 12,103 | `ea40f03369f0` | `b5aecf9` | 2026-12-29 20:29:20Z |
| 170B `neuro-cognition.md` | 6,542 | `c9b61df39099` | `880a36a` | 2026-05-19 09:17:13Z |
| `aevov/thermics` `PATHWAY.md` | 9,448 | `9ea9135ac757` | `4b1de42` | 2026-12-14 03:00:40Z |
| `aevov/thermics` `README.md` | 12,822 | `c1f6214863f8` | `b46b95c` | 2026-12-15 06:37:04Z |
| `aevov/thermics` `LICENSE` | 4,319 | `f3d727bced94` | `4b1de42` | 2026-12-14 03:00:40Z |
| `aevov/thermics` `CONDITIONS.md` | 33,232 | `ba9b2f199aa7` | `4b1de42` | 2026-12-14 03:00:40Z |
| `docs/laws-of-sentience-and-sapience.txt` | 9,307 | `e5a077975495` | `27f4dc2` | 2026-12-29 04:52:23Z |
| `aevov/Afolabi-LMM-Base` `README.md` | 40,584 | `65dd8bc93fac` | `e5f86c1` | 2026-12-21 16:12:59Z |
| `aevov/sapienta-haven` `check_sapienta.py` | 44,625 | `f55998d79dec` | `c7f0bc4` | 2026-12-29 14:52:09Z |

The `written at` column is the author-date commit timestamp, normalised to UTC here; `pins.json` carries the offset
form. Every row moves only if that file is rewritten in its repository and `pins.py` is re-run.

## 3. Served figures, with the date each was read

| Figure | Value | Read | What moves it |
|---|---|---|---|
| Monograph raw route | 200, 9,391 B, digest matches `0f16fd1b9757` | 2026-12-30 | any rewrite of the PDF in `auf-papers` |
| auf-library doc page for the monograph | 200, 37,001 B, SHA-256 first 12 `adcc11cf3c99` | 2026-12-30 | every rebuild of the `wpwakanda/auf-library` Space changes this value; the record asserts the CJK absence, not the length |
| Same page, placeholder runs | 73 U+25A0 in 53 runs, 0 CJK code points | 2026-12-30T15:09:06Z | same; this row corrects the 67-in-50 figures printed at 14:09:48Z, which do not reproduce against the unchanged digest `adcc11cf3c99` |
| Monograph content streams | 3 page streams, 45 fallback operands, 59 positions, 0 CJK, 0 `/FontFile`, "Confidential" 3 | 2026-12-30 | the pinned blob; gradeable offline from `pins.json` |
| Hub Spaces on the author account | 28 rows; the row count moved 27 (2026-12-29T21:49:24Z) to 26 (2026-12-30T13:39:38Z) to 27 (14:09:48Z, this Space entering) to 28 (15:09:06Z, `coolbro-testing` returning) | 2026-12-30T15:09:06Z | a new Space, or one leaving the listing: `coolbro-testing` left it between the 2026-12-29 and 2026-12-30 reads while still serving 200 at its API path and its static index, so the listing is not a census |
| Hub datasets on the author account | 11 | 2026-12-29 | a new dataset |
| Collection `afolabi-unified-framework-…` | 38 items, the last added 2026-12-30 with this Space's note | 2026-12-30T14:12Z | a card added or removed |
| Local carriage | 14 unique repositories return a match, 3 return none; the flagship's 3 matches are not the governance layer; full table in `CONNECTIONS.md` §2 | 2026-12-30 | any cited repository gaining or losing a mention |
| Served carriage | 5 of 28 listed Spaces and 2 of 11 datasets name the concept; 1 Space carries a CJK code point, this one; all 28 indexes and all 28 cards read 200 | 2026-12-30T15:09:06Z | a Space gaining or losing the phrase, or the listing changing size; table in `CONNECTIONS.md` §4, which states the counting rule used and the 2026-12-30T14:09:48Z and 13:39:38Z reads it supersedes |

## 4. Surfaces that state a Spaces total, and the figure each prints today

This lane publishes a new Space. These rows are the estate text that will become stale, listed with the read that
found them. They are in other lanes' files and are not edited here.

| File and line | Figure printed | Read |
|---|---|---|
| `aevov/afolabi-unified-framework` `README.md:343` | "11 datasets and 20 Spaces"; `:345` "19 of its 20 Spaces" | 2026-12-30, working clone |
| `aevov/opensi` `ESTATE-MAP.md:121-122` | "23 of the 23 Spaces", "Spaces: 23 read, 23 carrying" | 2026-12-30, working clone |
| `wpwakanda/opensi` `hub-card.md:63` | "23 of the 23 Spaces" | 2026-12-30, working clone |
| `aevov/Worlds-Only-Lattice-and-Geometric-Reasoning-Protocol` `README.md:46` | "11 datasets and 27 Spaces" (same text in the second clone of that repository) | 2026-12-30, working clones |

None of these agree with each other or with the listing read in §3, which is why the carriage table in
`CONNECTIONS.md` §2 is built from repository contents rather than from any published total, and why `check_mandate.py`
grades the counts it prints against its own read.

## 5. Decisions this lane leaves to the owner

| Item | State |
|---|---|
| Visibility of `aevov/Aevov-Web3` | 404 anonymous and 404 unauthenticated through the API on the 2026-12-30 probe; it blocks 7 `wpwakanda/thermics` drift paths, and this record does not change it |
| Whether the flagship `aevov/afolabi-unified-framework` README gains a governance-layer row | not edited here; §2 of `CONNECTIONS.md` records that it currently names the layer in 0 files |
| Whether a rung or class is assigned to this layer | none is assigned; `CONDITIONS.md` §4 records the absence, and no estate register carries one |
| The mapping between the 0.6 and 0.75 thresholds | not supplied; `PRECEDENCE.md` §3 states that a reader needs a new dated document |
| The two monograph threshold sentences' relation to `Z_M` | `aevov/thermics` `README.md:36` carries SEC-2 as `declared, not graded`; this record repeats that label |

## 6. What is not claimed

No mandate behaviour in this record is labelled `graded`, because no instrument in any lattice repository reads a
mandate value: 0 test files across the four lattices that carry `src/mandate/`, 0 occurrences of `new TianMing`, 0
call sites for `computeVirtue`, `canPerform`, `protocolsForRank` or `WuXingEngine` outside their own module and its
barrel export. The two `graded` rows in `CONDITIONS.md` §2 grade this record's own citations and the traditions
clause, not the governance behaviour they describe.
