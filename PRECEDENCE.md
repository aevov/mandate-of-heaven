# PRECEDENCE — which document governs which layer

This record does not supersede anything. Each row names the document that governs a statement, what the statement
is used for here, and the instrument a reviewer runs to check the row. Where two documents state different numbers
for what looks like one quantity, the row says so instead of choosing.

## 1. Governance of each statement

| Layer | Governing document, at the pinned commit | What it governs | Read that grades it here |
|---|---|---|---|
| Doctrine | `aevov/auf-papers` `papers-2026-10-12/mandate-of-heaven-governance-and-scale-ladder-paper.pdf` | the axiom, the five-scale continuum, the five constants as substrate metrics, the five-tier hierarchy, the two Wu Xing cycles, the ACL-ZH lineage claim | PINS, ANCHORS |
| Identifiers and thresholds | `aevov/Afolabi-LBM-170T-Lattice` `src/mandate/tian-ming.ts`, `celestial-hierarchy.ts`, `virtue-engine.ts`, `src/wu-xing/five-phases.ts` | the five axis names, the four mandate states, the five ranks and their per-rank limits, the cycle arrays, the phase maps | ANCHORS, and the three counts in `CONDITIONS.md` §3 |
| Execution precondition | `aevov/Afolabi-LBM-170S-Lattice` `src/protocols/registry.ts` | `mandateRequired` on 6 of 7 rows, the `tianming` protocol's own parameters, the rank order used by `protocolsForRank` | PINS, ANCHORS |
| Status label for the comparison claim | `aevov/thermics` `PATHWAY.md:76` | that "Mandate-of-Heaven governance with computable virtue conditions" is labelled `declared`, and which record it routes to | ANCHORS, LABELS |
| Label vocabulary | `aevov/thermics` `README.md:8-10`, accepted values at `aevov/sapienta-haven` `check_sapienta.py:52` | what `declared`, `implemented`, `graded`, `hypothesis` mean, and that a `graded` row must name an instrument | LABELS |
| Traditions clause | `aevov/thermics` `LICENSE:56-62` and `aevov/Afolabi-LMM-Base` `LICENSE:84-95` | that the tradition's concepts are not owned, and that the formalisation is the author's | TRADITION |
| Sapience statement | `aevov/ten-commandments-of-intelligence` `docs/laws-of-sentience-and-sapience.txt:51,108` | that sapience exercises stewardship under the mandate, and the governance-model column of the four-column comparison | ANCHORS |
| Layer mapping | `aevov/Afolabi-LMM-Base` `README.md:284,344` | that the LBM layer carries the Mandate of Heaven as its governance model and MOPS as its metric | ANCHORS |
| Dating rule | `aevov/physics-of-intelligence` `delineations/04-...md` and `05-...md:52` | which dates are author-side and which are third-party verifiable, and the 2026-05-31 20:23:53 row | ANCHORS, DATES |
| Coherence threshold | `aevov/Afolabi-LBM-170B-Lattice` `neuro-cognitive-stack/neuro-cognition.md:19,50` | `r ≥ 0.75` and `r_crit = 0.75` for the `Z_M` lock | §3 below |
| CJK forms | `aevov/Afolabi-LBM-170T-Lattice` `README.md:40,44,57-61,72,86-87` and `src/mandate/tian-ming.ts:6-23` | every character printed in this repository | CJK |

## 2. What this repository may be read as claiming

It claims designation: that a reviewer looking for the estate's governance layer should start here, and that the
rows above are the published basis. It claims no new physics, no new number, and no status label stronger than the
one already on the record it cites. Where `aevov/thermics` labels a claim `declared`, this record repeats
`declared` even though the code that would make it `implemented` exists in a different repository (`CONDITIONS.md`
§2 rows 1-6 explain, per row, which half is code and which half is text).

## 3. The one place where the estate carries two numbers

The monograph's axiom makes revocation depend on a Kuramoto order parameter crossing 0.6. The 170B record makes the
`Z_M` lock depend on a coherence value crossing 0.75. Both are published, both are dated, and no estate document
states that they are the same quantity or how one maps to the other. `MANDATE.md` §7 therefore cites the 0.6
sentence to the monograph and the 0.75 sentence to the 170B record, and `CONDITIONS.md` §5 lists the three
thresholds with the file each comes from. A reviewer who wants the mapping needs a new dated document; this record
will not supply one by inference.

## 4. Precedence of this record's own text

If `MANDATE.md` and a cited blob ever disagree, the blob governs and `check_mandate.py` fails the record — that is
what the ANCHORS cell is for. If `pins.json` and this repository's prose disagree, `pins.json` governs, because it
is written by `pins.py` from `git show` at `origin/<default ref>` after a fetch, while the prose is typed. If a
served route and a pinned commit disagree, `REFERENCES.md` says which of the two a reader should treat as the
record: the pinned commit, with the route as the address where that commit's bytes are published.
