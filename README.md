# The Mandate of Heaven (天命) — designation record

Author: Babatope Afolabi · WPWakanda LLC d/b/a Aevov Corporation. ORCID 0009-0002-9146-2587.
Designation 2026-12-30, version 1.0.

## 1. What this repository designates

This repository is the designated record for one layer of the Afolabi Unified Framework: the governance layer the
framework names the Mandate of Heaven (天命, Tiān Mìng). Before this designation the concept was carried as a
column value, a tag, or a sentence inside other records, and it had no repository, no status table, and no
instrument of its own. The estate's surfaces that carry it are enumerated in `CONNECTIONS.md` with the date and
the read that counted them.

The designated primary document is the AUF technical monograph:

| Field | Value | Route |
|---|---|---|
| Title | THE MANDATE OF HEAVEN (天命) — Civilisation-Scale ASI Governance & Multi-Scale Lattice Continuum (170B to 170S) | `aevov/auf-papers` at `papers-2026-10-12/` |
| Published | 2026-10-12 | `https://raw.githubusercontent.com/aevov/auf-papers/master/papers-2026-10-12/mandate-of-heaven-governance-and-scale-ladder-paper.pdf` |
| Bytes | 9,391 | read by `pins.py`, recorded in `pins.json` |
| SHA-256 | `0f16fd1b9757b30bf1a7e52402898e1ca8903a5ae22d713ba35ba4eefcc5e82e` | the manifest row `PAPER-MANIFEST.md:89` in `aevov/auf-papers` |
| Rendered page | HTML; 37,001 B on the read of 2026-12-30, a value that changes with each rebuild of that Space | `https://wpwakanda-auf-library.static.hf.space/doc/mandate-of-heaven-governance-and-scale-ladder-paper.html` |

## 2. What this repository states, and what it does not

It states, as a record with routes: the governance axiom, the five virtue measures, the celestial hierarchy, the
mandate lifecycle, the five-phase state engine, and the protocol registration that makes a mandate a precondition
for execution. Each of those is in `MANDATE.md`, and each row names the file and the line it was read from.

It does not introduce a physical claim, a numerical threshold, or a lattice parameter that the records cited here
do not already carry. It does not assign the concept to a rung or a class; no estate register assigns one, and the
absence is recorded in `CONDITIONS.md` §4 rather than filled in. It makes no claim of owning any tradition; the
non-ownership clause is quoted in `LINEAGE.md` §3.

It carries no copy of the monograph and has no `docs/` directory for that reason. That file's own footers read
"Confidential & Proprietary — Aevov Technologies", three occurrences across its three pages, so this repository quotes
it and routes to it at the digest in §1 rather than mirroring it.

## 3. The record set

| File | Subject |
|---|---|
| `MANDATE.md` | the governance record: axiom, five virtues, hierarchy, lifecycle, phase cycles, protocol gate |
| `CONDITIONS.md` | each condition with the estate label and the instrument that grades it |
| `LINEAGE.md` | dated priority chain, the ACL-ZH lineage statement, and the tradition clause |
| `CONNECTIONS.md` | every estate surface that carries the concept, counted on a dated read |
| `PRECEDENCE.md` | which document governs which layer, and which check grades that row |
| `STATUS.md` | every figure in this repository with the date it was read and what moves it |
| `REFERENCES.md` | the route table, one row per cited file, with its pinned commit; written by `gen_references.py` |
| `CITATION.bib` | the citation forms |
| `LICENSE` | documents, checker, traditions |
| `pins.py` | writes `pins.json` from the cited clones after a fetch |
| `pins.json` | the pin read that every figure in this repository is checked against |
| `gen_references.py` | writes the `REFERENCES.md` table from `pins.json` |
| `gen_bib.py` | writes `CITATION.bib` from `pins.json`, including every `date` field |
| `check_mandate.py` | grades this repository against those pins and the served routes, and against injected edits |

## 4. How the figures here are produced

No figure in this repository is typed from memory. `pins.py` reads each cited file from its clone at the commit
that last wrote that path, and records the commit, its date, the byte count and the SHA-256 into `pins.json`.
`check_mandate.py` then re-reads the same objects and grades every number in the prose against that read, so an
edited figure, a deleted row, and a route that no longer resolves are each a named finding.
`check_mandate.py --selftest` applies injected edits to this repository's own text in memory and requires each of
them to name itself; a cell that no edit can break is reported as a finding rather than skipped. Run it with:

```bash
python3 pins.py && python3 check_mandate.py && python3 check_mandate.py --selftest
```

## 5. Reading order

`MANDATE.md` is the record. `CONDITIONS.md` is the table a reviewer grades it against. `LINEAGE.md` is the dated
chain. `PRECEDENCE.md` bounds what this repository may be read as claiming.
