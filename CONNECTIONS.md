# CONNECTIONS — every estate surface that carries the Mandate of Heaven

Two counts appear here. The local count is `git grep` over the clones named in `REFERENCES.md` at their pinned
default refs, taken 2026-12-30; it is reproducible by anyone who clones the same repositories. The served count is a
read of the public routes, taken the same day, with the method in §5. Both are dated reads, not constants, and
`STATUS.md` says what moves each figure.

## 1. This record's own surfaces

| Surface | Address | State on the read of 2026-12-30 |
|---|---|---|
| GitHub repository | `github.com/aevov/mandate-of-heaven` | created by this designation; 15 files, listed in `README.md` §3 |
| Hugging Face Space | `huggingface.co/wpwakanda/mandate-of-heaven` | static Space built by `make_space.py` in the Space lane; the card is read back through `resolve/main` after each push |
| Estate index entry | the row added to `aevov/opensi` `ESTATE-MAP.md` and the collection `aevov/afolabi-unified-framework` | pending, tracked in `STATUS.md` §4 |

## 2. Local carriage — which repositories name the concept

`git grep -i -c -e mandate -e heaven -e 天命` at the pinned default ref of each clone, 2026-12-30. Files and hits
count the matching files and the sum of matching lines; the named files exclude `src/` and `site/`.

| Repository | Ref | Files | Hits | Named files outside `src/` |
|---|---|---|---|---|
| `aevov/Afolabi-LBM-170S-Lattice` | `main` | 13 | 93 | `README.md` (3), `package.json` (2), `LBM_Definition_Declaration latest.html` (15) |
| `aevov/Afolabi-LBM-170T-Lattice` | `main` | 13 | 85 | `README.md` (9), `LICENSE` (1), `package.json` (2) |
| `aevov/Afolabi-LBM-170Q-Lattice` | `main` | 12 | 78 | `README.md` (3), `package.json` (2) |
| `aevov/Afolabi-LBM-170Qi-Lattice` | `main` | 12 | 78 | `README.md` (3), `package.json` (2) |
| `aevov/ten-commandments-of-intelligence` | `main` | 4 | 15 | `COMMANDMENTS.md` (4), `docs/laws-of-sentience-and-sapience.txt` (5), `docs/ten-commandments-of-intelligence.txt` (4), `README.md` (2) |
| `aevov/Afolabi-LMM-Base` | `main` | 4 | 9 | `README.md` (4), `REFERENCES.md` (3), `CONDITIONS.md` (1), `LICENSE` (1) |
| `aevov/thermics` | `main` | 3 | 4 | `PATHWAY.md` (1), `TAXONOMY.md` (2), `LICENSE` (1) |
| `aevov/cultural-structural-resonance` | `main` | 3 | 3 | three files under `docs/` |
| `aevov/afolabi-unified-framework` | `master` | 3 | 3 | `Foundations of Non-Linear Lattice and Neural Computing` ("Partnership Mandate"), `True Lattice Computing Platforms vs. Generative Interface Emulation` and `papers/plasma-drives-unified-field` (both "Heaven ASI") |
| `aevov/auf-papers` | `master` | 2 | 2 | `papers-2026-10-12/PAPER-MANIFEST.md` (1), `50_lattice_cascade_dimensional_mapping.html` (1) |
| `aevov/physics-of-intelligence` | `main` | 2 | 2 | `delineations/05-october-2024-public-intent-record.md` (1), `delineations/08-the-three-senses-of-phase-lock.md` (1) |
| `aevov/Worlds-Only-Lattice-and-Geometric-Reasoning-Protocol` | `main` | 1 | 2 | `README.md` (2) |
| `aevov/Afolabi-LBM-170B-Lattice` | `main` | 2 | 2 | `README.md` (1), `neuro-cognitive-stack/neuro-integration.md` (1) |
| `aevov/cr8os-brax3-showcase` | `main` | 1 | 1 | `index.html:1874` — "170 Trillion parameter synaptic-connection fabric introducing Mandate of Heaven (TianMing) & Wu Xing governance." |
| `aevov/auf-papers` monograph PDF | `master` | binary | — | `git grep` does not search it; the extracted text carries the title as `THE MANDATE OF HEAVEN (■■)` (`LINEAGE.md` §4) |

Three repositories return 0 files: `aevov/sapienta-haven`, `aevov/opensi` and `aevov/brain-to-brain-interface`, so
the concept is not carried in the sapience, open-source-designation or BBI records — `MANDATE.md` states only what the
lattice and monograph files state. The flagship `aevov/afolabi-unified-framework` returns 3 files and none of them is
its `README.md`: one line is the phrase "Partnership Mandate" in an invitation to collaborate, two are "Heaven ASI",
the framework's engine name. Neither is the governance layer, so the flagship README naming the layer is still the gap
this repository fills; that README's own carriage is graded by the `git grep` scope over `README.md` in
`check_mandate.py`'s FIGURES cell.

## 3. The code layer, and where it is identical

| Repository | `src/mandate/tian-ming.ts` | sha256 first 12 | Writer commit | Other mandate files |
|---|---|---|---|---|
| `Afolabi-LBM-170T-Lattice` | present, 6,326 B | `887cb68f7fa9` | `56c6d74` 2026-05-31 08:20:40Z | `celestial-hierarchy.ts`, `virtue-engine.ts`, `index.ts`, `src/wu-xing/five-phases.ts` |
| `Afolabi-LBM-170Q-Lattice` | present, 6,326 B | `887cb68f7fa9` | `f6d38b6` 2026-05-31 15:40:48Z | same five files |
| `Afolabi-LBM-170Qi-Lattice` | present, 6,326 B | `887cb68f7fa9` | `da59ff8` 2026-05-31 15:40:49Z | same five files |
| `Afolabi-LBM-170S-Lattice` | present, 6,326 B | `887cb68f7fa9` | `2388041` 2026-05-31 15:40:50Z | same five files, plus `src/protocols/registry.ts` |
| `Afolabi-LBM-170B-Lattice` | absent | — | — | the `Z_M` and `r >= 0.75` text in `neuro-cognitive-stack/` |

The four identical digests are read from `pins.json`. `check_mandate.py`'s FIGURES cell fails if the digests stop
agreeing, because the record's claim is that one module was written once and carried to four repositories.

## 4. Served carriage

The hit column counts case-insensitive matches of `mandate`, `heaven` and 天命 summed over the two surfaces read for
that name: the static index and the `resolve/main` card. A 0 therefore means the concept is named on neither.

| Surface | Count | Hit detail | Read |
|---|---|---|---|
| Spaces in the author listing | 26 | 26 of 26 static indexes and 26 of 26 cards returned 200 | 2026-12-30T13:39:38Z, the §5 read |
| Spaces whose index or card names the concept | 4 of 26 | `aevov-site` 3, `auf-library` 2, `large-manipura-model` 2, `brax3-showcase` 1 | same read |
| Spaces carrying a CJK code point | 0 of 26 | the phrase carriage above is Latin-only on every served surface | same read |
| Datasets in the author listing | 11 | 11 of 11 cards returned 200 | same read |
| Datasets whose card names the concept | 2 of 11 | `aevov-papers` 2, `aevov` 1 | same read |
| auf-library doc page for the monograph | 200, 37,001 B | 25 phrase hits, 0 CJK code points, 67 U+25A0 in 50 runs | same read |

Adding this Space moves the Spaces rows from 26 to 27 and the carriage rows from 4 to 5, and adds a card that states
the counts on a dated read. The estate
surfaces that carry a Spaces total are listed in `STATUS.md` §3 with the figure each prints today; those figures go
stale the moment this lane publishes, and this record states that rather than updating files in other lanes.

## 5. How the served read is taken

One HTTPS request per route, no `Authorization` header (an auth header on a static Space host returns a 401 artifact
that looks like a missing page), a 1.5 s pause between hosts, and one retry on 401 or 429. `resolve/main` is used for
cards, `static.hf.space` for served pages, and the author listing at
`https://huggingface.co/api/spaces?author=<ns>&limit=1000` for the census, whose rows key on `id`, not `name`.
