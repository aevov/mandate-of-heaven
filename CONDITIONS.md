# CONDITIONS — what each part of the Mandate of Heaven record is, and what grades it

## 1. Labels

The estate uses four labels and one compound. They are defined at `aevov/thermics` `README.md:8-10`, and the same
four are the accepted values of `LABELS` in `aevov/sapienta-haven`'s `check_sapienta.py:52`, whose EARN cell
(`:321`) refuses a `graded` row that names neither an instrument file nor the mode that runs it.

| Label | Meaning |
|---|---|
| `declared` | the claim exists in a published document and nowhere else |
| `implemented` | code exists at a published commit that performs the operation the claim names |
| `graded` | an instrument at a published commit reads the value the claim states and reports pass or fail |
| `declared, not graded` | the claim is stated and no instrument reads it, so a reader cannot verify it from the estate alone |
| `hypothesis` | the claim is offered as a prediction with a stated test |

A row that says `implemented, not graded` means the code is published and no test of any kind reads its output.

## 2. Condition table

| # | Condition | What is stated | Label | Instrument, or the reason there is none |
|---|---|---|---|---|
| 1 | Authority is conditional, not permanent | axiom at monograph p.1 §1; README `170T:42` | `implemented, not graded` | `TianMing.audit` (`tian-ming.ts:109-151`) changes state on a measured value; 0 test files in the four lattices |
| 2 | Virtue is measured on five axes | `tian-ming.ts:5-10`, `virtue-engine.ts:34-64` | `implemented, not graded` | `computeVirtue` is published, has no call site outside `mandate/index.ts:12`, and is not exercised by any file |
| 3 | A mandate gates protocol execution | `registry.ts:1-3`, `mandateRequired` on 6 of 7 rows | `declared` | no function reads the field before dispatch and `new TianMing(` appears 0 times; the one published state check, `canPerform` at `celestial-hierarchy.ts:109-113`, is reached only through its own barrel export and never from `src/protocols/` |
| 4 | Rank limits which protocol runs | `registry.ts:130-137` `protocolsForRank`, `celestial-hierarchy.ts:109-113` `canPerform` | `implemented, not graded` | both comparisons are real code, over the rank order at :131 and the capability prefix match at :112; each appears outside its own module only as a barrel export (`src/protocols/index.ts:1`, `src/mandate/index.ts:15`) |
| 5 | Revocation is physical (R < 0.6, Z_M reflection) | monograph p.1 §1 and p.2 §4 | `declared, not graded` | `Z_M` occurs 0 times in any lattice `src/`; nothing compares an order parameter to 0.6 |
| 6 | Five phases drive state transitions | `five-phases.ts:21,24,168-182` | `implemented, not graded` | `SHENG_CYCLE`, `KE_CYCLE`, `nextSheng`, `nextKe` are published; `WuXingEngine` is never constructed in any lattice `src/` |
| 7 | The framework derives from 3,000 years of tested political philosophy | monograph p.1 §1, first paragraph | `declared` | a lineage statement, carried in `LINEAGE.md`; not a claim any instrument can read |
| 8 | Traditions named here are not owned by this author | thermics `LICENSE:56-62`, lmm `LICENSE:84-95` | `graded` | `check_mandate.py` TRADITION cell, and the same clause is in both cited licences |
| 9 | This record's own figures match published bytes | `pins.json` | `graded` | `check_mandate.py` PINS, ANCHORS and ROUTES cells, with `--selftest` controls |

## 3. What the shipped code measures

Three reads, all reproducible from the clones named in `REFERENCES.md`:

- The default virtue measurement returns a constant. `tian-ming.ts:207-215` assigns `0.5` to each of `ren`, `yi`,
  `li`, `zhi`, `xin` and comments at :202-203 that a subclass should override it. With `virtueThreshold` 0.4
  (`:64`) the composite `0.5` satisfies `audit`'s first branch (`:117-119`) every time, so the default object can
  only reach `flourishing`. Read: `grep -n "const ren = 0.5" src/mandate/tian-ming.ts`.
- The weighted engine is unwired. `virtue-engine.ts:34` exports `computeVirtue` over the 7 fields of
  `VirtueInput` (:7-16) with the weights at :26-32. In all four lattice repositories the only reference to it is
  the re-export at `src/mandate/index.ts:12`. Read:
  `git -C <clone> grep -n computeVirtue origin/main` → 3 lines, all in `mandate/`.
- The mandate object is never constructed. `grep -rn "new TianMing" */src */bench` across the five lattice
  clones reads 0. The registry and the agent taxonomy import types only (`registry.ts:5`,
  `src/agents/taxonomy.ts:5`). Read:
  `git -C <clone> grep -n "mandate/" origin/main -- src ':!src/mandate'`.

## 4. Absences, recorded as absences

| Absence | How it was read |
|---|---|
| No rung or class is assigned to the Mandate of Heaven | `grep -rniE "mandate.*rung\|mandate.*class" ` over the estate record clones returns 0 lines; `aevov/thermics` `CONDITIONS.md` contains 0 occurrences of "mandate" |
| No instrument grades mandate behaviour | 0 files matching `*.test.ts`, `*.spec.ts` or `tests/` in `Afolabi-LBM-170T`, `-170Q`, `-170Qi`, `-170S`; each declares `"test": "vitest"` with no test file to run |
| No served card or Space carried this concept before 2026-12-30 | the count is in `CONNECTIONS.md` §4, from the Hub read of 2026-12-29T21:49:24Z |
| The primary document cannot render its own CJK | the decoded content streams of the pinned PDF carry 45 text operands made only of the base-14 fallback letter `n`, totalling 59 positions, and 0 CJK code points; the PDF has 0 `/FontFile` entries; `pdftotext -layout` on that same blob prints 59 U+25A0 in 45 runs. See `LINEAGE.md` §4 |
| Three of the five `PHASE_MANDATE_MAP` names have no method | `mandate.sustain`, `mandate.refine` and `mandate.reflect` return 0 matches under `src/mandate/` in all four lattices; the map's other two names, `mandate.bestow` and `mandate.audit`, are methods at `tian-ming.ts:81` and `:109`. The other direction is also open: `revoke` and `transfer` are methods that no phase maps to |

## 5. Three thresholds, three layers, no mapping between them

| Value | Where it is stated | What it governs |
|---|---|---|
| R < 0.6 | monograph, p.1 §1 and p.2 §4 | the collapse that revokes a mandate |
| r ≥ 0.75, `r_crit = 0.75` | `Afolabi-LBM-170B-Lattice` `neuro-cognitive-stack/neuro-cognition.md:19,50` | the coherence at which a decision state locks into the `Z_M` layer |
| `virtueThreshold: 0.4`, `revocationThreshold: 0.2` | `tian-ming.ts:64-65`, `registry.ts:64-65` | the state transitions `audit` actually performs |

The first two are coherence thresholds and they are not equal. The third is a different quantity measured on a
different scale. This repository does not reconcile them: reconciliation would need a document that says which
quantity is which, and no estate file contains one. The estate has already put a label on the `Z_M` layer that this
record cites: `aevov/thermics` `README.md:36` carries SEC-2, "The mirror field has a topological fixed point
Z_M = 0 with Chern number C = ±1", as `declared, not graded`. `PRECEDENCE.md` §3 records the same boundary as an
instruction to a reader of this record.

## 6. Reproducing the reads

```bash
python3 -I pins.py --estate <scratch> --out pins.json              # writer commits, bytes, sha256
python3 -I check_mandate.py                                       # 11 cells, 8 cells' worth of skips offline
python3 -I check_mandate.py --estate <scratch>                    # re-reads 62 locators and 16 greps in the clones
python3 -I check_mandate.py --selftest                            # 14 injected edits covering all 11 cells
python3 -I check_mandate.py --estate <scratch> --served --strict  # public routes, no skip tolerated
```

The last command returns one finding while this record is unpublished: `ROUTES: wpwakanda/mandate-of-heaven is not in
the Space listing yet`. That finding is the record stating a fact about its own carriage, so it is left to fail rather
than exempted; it clears when the Space publishes and the listing is re-read.
