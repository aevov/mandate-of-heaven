# LINEAGE — dated chain for the Mandate of Heaven record

The estate's dating rule is in `aevov/physics-of-intelligence` `delineations/04-quantum-resonance-sentience-continuum.md`,
summarised at `delineations/05-october-2024-public-intent-record.md:11-21`: a date on the author's own side of that
line is a manuscript date, and a date carried by a host with no stake in the claim is verifiable without access to
the author. Each row below says which side it sits on.

## 1. Chain

| When | Event | Read that puts it on this record |
|---|---|---|
| 2026-05-19 09:17:13Z | `aevov/Afolabi-LBM-170B-Lattice` writes `neuro-cognitive-stack/neuro-cognition.md`, the source of the `r >= 0.75` threshold this record cites but does not reconcile | commit `880a36a`, blob sha256-first-12 `c9b61df39099`, carried in `pins.json` |
| 2026-05-31 08:20:40Z | `src/mandate/tian-ming.ts`, `celestial-hierarchy.ts`, `virtue-engine.ts` and `src/wu-xing/five-phases.ts` are written in `aevov/Afolabi-LBM-170T-Lattice` | commit `56c6d74`, `git log -1 --format=%cI origin/main -- src/mandate/tian-ming.ts`, carried in `pins.json` |
| 2026-05-31 15:40:48Z | the same module reaches `aevov/Afolabi-LBM-170Q-Lattice` | commit `f6d38b6`; blob sha256-first-12 `887cb68f7fa9`, identical to 170T |
| 2026-05-31 15:40:49Z | the same module reaches `aevov/Afolabi-LBM-170Qi-Lattice` | commit `da59ff8`, same digest |
| 2026-05-31 15:40:50Z | the same module reaches `aevov/Afolabi-LBM-170S-Lattice`, which also writes `src/protocols/registry.ts` | commit `2388041`, registry blob sha256-first-12 `1e1113b4ebd3` |
| 2026-05-31 20:23:53 | "The Mandate of Heaven — From Brain to Cosmos" is row 8 of the third-party-timestamped post list | `delineations/05-october-2024-public-intent-record.md:52`, verdict `Listed` |
| 2026-10-12 | the monograph's publication folder in `aevov/auf-papers` | path `papers-2026-10-12/`, row at `PAPER-MANIFEST.md:89`, verdict `published` |
| 2026-12-09 18:53:19Z | the monograph PDF is written into `aevov/auf-papers` | commit `38f6b02` |
| 2026-12-14 03:00:40Z | `aevov/thermics` writes the governance row, the taxonomy sentence and the traditions clause | commit `4b1de42`, carried in `pins.json` for `PATHWAY.md` and `LICENSE` |
| 2026-12-21 16:12:59Z | `aevov/Afolabi-LMM-Base` writes its layer table and traditions clause | commit `e5f86c1`, `pins.json` |
| 2026-12-29 04:52:23Z | `aevov/ten-commandments-of-intelligence` writes `docs/laws-of-sentience-and-sapience.txt` | commit `27f4dc2`, `pins.json` |
| 2026-12-29 20:29:20Z | `aevov/Afolabi-LBM-170T-Lattice` `README.md` in its current form is written | commit `b5aecf9` |
| 2026-12-30 | this repository is designated as the record for the governance layer | `README.md` §1, first commit of `aevov/mandate-of-heaven` |

Rows that name a pinned writer commit print that commit's author-date converted to UTC, the same form `STATUS.md` §2
and the `date` fields of `CITATION.bib` use; `pins.json` carries the offset form as `git log` returned it.

The four lattice commits are 2 seconds apart at the second and carry identical blobs, which is what a single commit
sequence pushing to four repositories looks like. `pins.py` reads them; `check_mandate.py` fails the record if any of
the four digests stops matching the others.

## 2. The lineage the framework itself claims

From the monograph's section 5, page 3, in the paragraph headed "Dual-Layer Architectural Lineage":

> Dual-Layer Architectural Lineage: The Mandate of Heaven connects directly to ACL-ZH. While ACL-ZH uses Chinese
> Oracle Bone script (1200 BCE) as a radical composition layer for building semantic meaning from fundamental roots,
> Tiān Mìng extends this cultural and architectural lineage to the governance layer—defining how authority is
> earned, exercised, and revoked in civilisation-scale ASI.

The dating work this claim is exposed to is the estate's own: `aevov/physics-of-intelligence` paper 04 separates what
a manuscript states from what a third party can verify, and `delineations/05` applies that rule to a hosted post
list. The 1200 BCE attribution in the passage above is the monograph's statement about a script tradition, not a
dated claim about this framework, and this record keeps it labelled that way in `CONDITIONS.md` §2 row 7.

## 3. Traditions are named, not owned

Two published licences state this, and this repository repeats them rather than writing a new clause.

`aevov/thermics` `LICENSE:56-62`, section "MATERIAL ABOUT TRADITIONS":

> This repository uses terms drawn from living traditions: the mandate-of-heaven formulation of governance, the
> virtue conditions attached to it, and the cosmological vocabulary of the framework's root. Those traditions are
> not this author's invention and no claim is made to own them. Where a tradition's concept is used as a technical
> term, the term is the author's formalisation and the concept belongs to the tradition, which is named as such.

`aevov/Afolabi-LMM-Base` `LICENSE:89` names the same set of terms — `Igi Àgbàyé`, `Gaia-Agbaye`,
`Mandate of Heaven` and `Khristori` — as carrying "normative concepts from the traditions and from the estate's own
naming of them".

The consequence for a reader of this record: the CJK characters in `MANDATE.md` are the tradition's characters, used
as the framework's technical identifiers. What this author formalises is the mapping from each identifier to a
field, a rank, a threshold and a state transition, and that mapping is what the rows of `MANDATE.md` cite to
published commits.

## 4. Where the characters come from

The primary document cannot show them. `aevov/auf-papers` publishes the monograph as a 3-page PDF whose three
content streams are ASCII85- and Flate-encoded text operands drawn from base-14 fonts with no embedded glyph file: the
blob contains 0 `/FontFile` entries, the decoded operands contain 0 CJK code points, and every position where a
character belongs arrives as a run of the fallback letter `n` — 45 such operands, 59 positions. Two of them are in the
title itself (`THE MANDATE OF HEAVEN (■■)`), the rest are in the 五常 table and the 天子 list on page 2 and in the
phase-cycle and lineage paragraphs on page 3. `pdftotext -layout` on the same blob prints 59 U+25A0 in 45 runs, which
is the identical read through a second instrument, and the served card at
`wpwakanda-auf-library.static.hf.space/doc/mandate-of-heaven-governance-and-scale-ladder-paper.html` prints 67 in 50
runs on the read of 2026-12-30 because its own markup adds placeholders. The manifest row at
`papers-2026-10-12/PAPER-MANIFEST.md:89` carries the title with the same two placeholders. So the file that states the
doctrine is not the file that preserves its writing system.

The forms in `MANDATE.md` §2 and §3 are read from two published places that do carry them:
`aevov/Afolabi-LBM-170T-Lattice` `README.md:40,44,57-61,72,86-87` (2 occurrences of 天命, 2 of 五常, 2 of 五行 and one
each of 仁 義 禮 智 信 天子 諸侯 大夫 士 庶民 生 克 at the published blob) and the source comments of the module files at
`src/mandate/tian-ming.ts:6-23` and `src/wu-xing/five-phases.ts:6-10`, where `five-phases.ts:3` is the comment that names
the two cycles 生 and 克 and `virtue-engine.ts:1` is the comment carrying 五常. `check_mandate.py`'s CJK cell grades the
record's own characters against those blobs, so a character dropped from 諸侯 or from 五常 is a named finding. The same cell re-reads the
monograph's placeholder count, so the record cannot drift into stating that the primary document shows the
characters.
