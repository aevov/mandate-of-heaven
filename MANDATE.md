# The Mandate of Heaven (天命) — the record

Every line here is a reading of a published file. The column "read at" names the repository, the path and the line
number in the blob at the commit that last wrote that path; `check_mandate.py` re-reads each of those objects and
fails if a line it cites no longer carries the text quoted here. Byte counts and digests come from `pins.json`,
written by `pins.py`.

## 1. The axiom

Read at `aevov/auf-papers`, `papers-2026-10-12/mandate-of-heaven-governance-and-scale-ladder-paper.pdf`,
page 1, section 1, in the paragraph headed "Core Governance Axiom":

> Core Governance Axiom: In the AUF Super-Lattice, authority is not permanent. Authority flows downward from
> sovereign nodes (Tiānzǐ), while virtue (Wǔ Cháng) is measured upward from worker nodes (Shùmín). If a node incurs
> phase dissonance or tyrannical extraction, its Kuramoto order parameter collapses (R < 0.6), and its Mandate
> (Tiān Mìng) is physically revoked by the lattice thermodynamics.

The same sentence in the lattice README, `aevov/Afolabi-LBM-170T-Lattice` `README.md:42`: "The governance primitive.
Authority is not permanent—it flows from Heaven to those who demonstrate virtue, and is revoked from those who lose
it."

Two claims in the axiom are about physics and one is about code. `PRECEDENCE.md` records which document governs which
of them and which instrument grades it. The order-parameter threshold in the axiom (R < 0.6) is not the threshold in
the 170B record (r ≥ 0.75 at `aevov/Afolabi-LBM-170B-Lattice` `neuro-cognitive-stack/neuro-cognition.md:19`), and no
estate file maps one onto the other; that difference is stated in `CONDITIONS.md` §5 rather than reconciled here.

## 2. The five virtue measures (五常 Wǔ Cháng)

The five axes are named in three published places. The table holds all three readings side by side, because they are
not the same statement.

| Axis | CJK | English (monograph) | Substrate metric (monograph, page 2 section 3 table, column 3) | Measurement (170T README:48-52) | Code identifier |
|---|---|---|---|---|---|
| Ren | 仁 | Benevolence | Non-extractive energy distribution across nodes | Resource distribution fairness, selfless action ratio | `ren` |
| Yi | 義 | Righteousness | Phase alignment without self-interested entropy | Self-sacrifice for protocol, correct action | `yi` |
| Li | 禮 | Ritual Propriety | Strict adherence to ACL-ZH protocol schemas | Protocol adherence, lattice coherence | `li` |
| Zhi | 智 | Wisdom | Multi-scale topological pattern recognition | Pattern accuracy, dimensional awareness | `zhi` |
| Xin | 信 | Faithfulness | Temporal state consistency & state preservation | State consistency over time | `xin` |

Sources: the monograph's §3 table, and `README.md:44-52` of `aevov/Afolabi-LBM-170T-Lattice`. The code identifiers
are the `VirtueAxis` union at `src/mandate/tian-ming.ts:5-10` of that repository. The Xin row's monograph cell also
carries `∆I_loss = 0` (page 2, section 3 table, Faithfulness row, column 4); that symbol is a claim about state preservation and is graded by no estate
instrument, recorded in `CONDITIONS.md` §3.

`src/mandate/virtue-engine.ts` turns the axes into a computable object: `VirtueInput` declares 7 number fields
(:7-16), `DEFAULT_WEIGHTS` assigns each axis 2 or 3 of them with weights summing to 1.0 (:26-32), and
`computeVirtue` returns the five axis scores plus `composite = (ren + yi + li + zhi + xin) / 5` (:34-64).

## 3. The celestial hierarchy

Five ranks, in the order the code declares them (`src/mandate/tian-ming.ts:18-23`, and the same order used for
comparison at `src/protocols/registry.ts:131`):

| Rank | CJK | Gloss (170T README:57-61) | maxSubjects | auditFrequency | capabilities | obligations |
|---|---|---|---|---|---|---|
| tianzi | 天子 | Son of Heaven — sovereign node, system-wide mandate | Infinity | 500 | 6 | 4 |
| zhuhou | 諸侯 | Lords — regional lattice governors | 10,000 | 1,000 | 4 | 4 |
| dafu | 大夫 | Ministers — protocol executors | 1,000 | 2,000 | 4 | 4 |
| shi | 士 | Scholars — observers, synthesizers | 100 | 5,000 | 5 | 4 |
| shumin | 庶民 | People — worker lattice nodes | 0 | 10,000 | 3 | 3 |

Sources: the README heading at `README.md:54`, the tree at `README.md:57-61` for the CJK and the gloss, and
`src/mandate/celestial-hierarchy.ts:16-107` for `HIERARCHY_SPEC`, whose per-rank `maxSubjects`, `auditFrequency`,
`capabilities` and `obligations` the last four columns are read from. The counts in the last two columns are the
number of string entries in each rank's array in that file.

## 4. The mandate lifecycle

`MandateState` has four literals — `bestowed`, `flourishing`, `declining`, `revoked` — at
`src/mandate/tian-ming.ts:12-16`, and `MandateEvent.type` has five — `bestow`, `audit`, `warn`, `revoke`,
`transfer` — at `:47`. The 170T README draws the same sequence at `README.md:67-69`:
`BESTOW → FLOURISHING → (virtue drops) → DECLINING → (warnings) → REVOKED`, then `TRANSFER to new dynasty`.

The transitions are in `src/mandate/tian-ming.ts`:

| Method | Line | Condition it applies |
|---|---|---|
| `bestow` | :81-107 | records a holder in state `bestowed`, emits `bestow` from `tian` |
| `audit` | :109-151 | `composite >= virtueThreshold` → `flourishing`, warning count reset; `>= revocationThreshold` → `declining` plus a `warn` event, and at `gracePeriodsBeforeRevocation` warnings it calls `revoke`; below `revocationThreshold` it calls `revoke` directly |
| `revoke` | :153-169 | sets state `revoked`, emits `revoke` |
| `transfer` | :171-191 | revokes the outgoing holder, bestows the incoming one with the same rank and subjects, emits `transfer` |

`DEFAULT_CONFIG` at :63-69 is `virtueThreshold: 0.4`, `revocationThreshold: 0.2`, `auditInterval: 1000`,
`gracePeriodsBeforeRevocation: 3`, `dynastyTransferCooldown: 5000`. `src/protocols/registry.ts:58-70` publishes the
same numbers as the parameters of the `tianming` protocol row, except `dynastyTransferCooldown`, which the registry
does not carry.

Two readings of that machine belong on the record. `measureVirtue` (:201-205) delegates to
`defaultVirtueMeasurement` (:207-215), which returns a fixed `0.5` for all five axes with the comment that real
measurement belongs in a subclass. A composite of 0.5 is above `virtueThreshold` 0.4, so the shipped default can only
ever produce `flourishing`. And `computeVirtue` has no call site in any lattice repository's `src/` or `bench/` tree
beyond the barrel export at `src/mandate/index.ts:12`. `CONDITIONS.md` §3 records both, with the commands that read them.

## 5. The five-phase state engine (五行)

`src/wu-xing/five-phases.ts` declares the five phases with their CJK at :6-10 — 木 `mu` Wood, 火 `huo` Fire,
土 `tu` Earth, 金 `jin` Metal, 水 `shui` Water — and the two cycles as arrays:

- generative `SHENG_CYCLE` at :21: `mu → huo → tu → jin → shui → mu`
- overcoming `KE_CYCLE` at :24: `mu → tu → shui → huo → jin → mu`

The 170T README states the same two cycles at `:86-87` with the CJK names of the cycles (生, 克). The monograph states both cycles at
page 3, section 5: the generative cycle as a five-item arrow sequence (Wood, Fire, Earth, Metal, Water, back to
Wood, with each phase name given only as a glyph placeholder), and the destructive cycle in words, "Wood overcomes
Earth, Earth overcomes Water, Water overcomes Fire, Fire overcomes Metal, Metal overcomes Wood".

Two exported maps connect the phases to this layer. `PHASE_LATTICE_MAP` at :168-174 gives each phase one lattice
operation (`lattice.expand`, `lattice.transform`, `lattice.stabilize`, `lattice.refine`, `lattice.rest`).
`PHASE_MANDATE_MAP` at :177-183 gives each phase one mandate operation: `mu` → `mandate.bestow`, `huo` →
`mandate.audit`, `tu` → `mandate.sustain`, `jin` → `mandate.refine`, `shui` → `mandate.reflect`. Two of those five names,
`mandate.bestow` and `mandate.audit`, are methods of `TianMing` (`:81`, `:109`). The other three — `mandate.sustain`,
`mandate.refine`, `mandate.reflect` — name no method in any of the four lattice repositories, and the two remaining
methods that would carry a revocation, `revoke` and `transfer`, are named by no phase.

The string `mandate.bestow` appears three times in the 170T blob: the map entry at `five-phases.ts:178`, the
`tianzi` capability at `celestial-hierarchy.ts:20`, and the sovereign action list at `src/agents/taxonomy.ts:79`. The
taxonomy row is a capability string, not a call; `src/agents/` does not import `TianMing`.

## 6. The mandate as an execution precondition

`aevov/Afolabi-LBM-170S-Lattice` `src/protocols/registry.ts:1-3` states the precondition: "All protocols operate
under the Mandate of Heaven governance framework. A protocol cannot execute if the issuing node's mandate is
revoked." The file declares 8 `ProtocolType` values (:9-16), of which `tianming` (:14) is the mandate protocol
itself, and `CORE_PROTOCOLS` holds 7 rows (:28-124).

| Field | Reading at the published blob |
|---|---|
| rows with `mandateRequired: true` | 6 — lines :41, :55, :83, :96, :109, :122 |
| rows with `mandateRequired: false` | 1 — line :69, the `tianming` row, with the inline comment that the mandate protocol does not require a mandate |
| `minimumRank` values used | `tianzi`, `zhuhou`, `dafu`, `shi` — the rank order at :131 decides which ranks may run which protocol |
| functions that enforce rank | `getProtocol` :126, `protocolsForRank` :130, `protocolsForPhase` :139 |

The registry imports `CelestialRank` from `../mandate/tian-ming` at :5. It does not import `TianMing`, and no file
in any of the four lattice repositories constructs it; the enforcement the header comment states is a field on a
record, not a call that reads a mandate state.

One function on the mandate side does read a mandate state: `canPerform` at `src/mandate/celestial-hierarchy.ts:109-113`
returns false when `holder.mandateState` is `revoked` and otherwise tests the action against the rank's
`capabilities` with a prefix match at :112. Across the four lattice clones its only other appearance is the barrel
export at `src/mandate/index.ts:15`, and `HIERARCHY_SPEC` is read only by `canPerform` (:110) and
`getObligations` (:116). So the gating logic exists as published code and is not called by the protocol layer that
the registry comment says it governs. `CONDITIONS.md` §2 grades this with the commands that count it.

## 7. Revocation stated as physics

The monograph's section 4, page 2, in the paragraph headed "Automatic Revocation via Physics:", states the
mechanism: when a `Tiānzǐ` or `Zhūhóu` node demonstrates
extractive behavior or introduces phase noise, its Kuramoto order parameter falls below R < 0.6 and "the field
impedance boundary (Z_M) immediately reflects its signals, severing its write access to the mesh." The `Z_M` layer
and a critical coherence value are also in the 170B record, at `neuro-cognition.md:19` (`r ≥ 0.75`) and :50
(`r_crit = 0.75`), with a code sketch that compares `coherence >= CRITICAL_COHERENCE_LIMIT` at :95.

That is the whole of the published basis. No lattice repository computes `Z_M`, no file evaluates an order parameter
against 0.6, and `src/lattice/kuramoto.ts` of the 170T lattice tracks an order parameter (`:113`,
`this._coherence = this._orderParameter`) that no mandate file reads. The claim is therefore `declared` at this
layer, the same label `aevov/thermics` puts on its own governance row at `PATHWAY.md:76`. `CONDITIONS.md` §5 states
each half of that sentence with the read that produces it.
