#!/usr/bin/env python3
"""Emit CITATION.bib for the mandate record from pins.json, so no digest or byte count is typed."""
import json
import re
import sys
from datetime import datetime, timezone


def utc_date(stamp):
    return datetime.fromisoformat(stamp).astimezone(timezone.utc).strftime("%Y-%m-%d")


def utc_time(stamp):
    return datetime.fromisoformat(stamp).astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

p = json.load(open(sys.argv[1], encoding="utf-8"))
F = {}
for r in p["repos"]:
    for path, f in (r.get("files") or {}).items():
        F[(r["repo"], path)] = f

PDF = F[("aevov/auf-papers", "papers-2026-10-12/mandate-of-heaven-governance-and-scale-ladder-paper.pdf")]
TM = F[("aevov/Afolabi-LBM-170T-Lattice", "src/mandate/tian-ming.ts")]
RD = F[("aevov/Afolabi-LBM-170S-Lattice", "src/protocols/registry.ts")]
RW = F[("aevov/Afolabi-LBM-170T-Lattice", "README.md")]
TH = F[("aevov/thermics", "PATHWAY.md")]
LC = F[("aevov/ten-commandments-of-intelligence", "docs/laws-of-sentience-and-sapience.txt")]
LM = F[("aevov/Afolabi-LMM-Base", "README.md")]
NC = F[("aevov/Afolabi-LBM-170B-Lattice", "neuro-cognitive-stack/neuro-cognition.md")]

T = r"""%% Citable entries for this record. check_mandate.py cell CITATION re-reads every digest, byte count and
%% commit below against pins.json, and the titles against README.md and REFERENCES.md, so a value that stops
%% matching the pins fails the gate.
%%
%% Author name form: Babatope Afolabi. Designation date: 2026-12-30.

@misc{afolabi2026mandaterecord,
  title         = {The Mandate of Heaven (天命): the designation record for the AUF governance layer},
  author        = {Afolabi, Babatope},
  howpublished  = {\url{https://github.com/aevov/mandate-of-heaven}},
  month         = dec,
  year          = {2026},
  version       = {1.0},
  date          = {2026-12-30},
  publisher     = {WPWakanda LLC d/b/a Aevov Corporation},
  orcid         = {0009-0002-9146-2587},
  license       = {CC BY 4.0},
  note          = {Designation record for one layer of the Afolabi Unified Framework: the governance layer the
                   framework names the Mandate of Heaven. Carries the axiom at its monograph locator, the five
                   constant virtues against the code identifiers, the five ranks with their per-rank limits, the
                   four-state lifecycle with the transitions the shipped class performs, the five-phase engine and
                   its two cycle arrays, the protocol registry precondition, and the three thresholds the estate
                   publishes without mapping. Pins @@nrepos@@ repositories and @@npaths@@ paths in pins.json, written
                   by pins.py from git show at origin after a fetch. Includes check_mandate.py, its @@ncells@@
                   offline cells and its injected-edit selftest. No mandate behaviour in this record carries the
                   label graded: @@nconds@@ condition rows state which label applies and the reason.}
}

@misc{afolabi2026mandatepaper,
  title         = {The Mandate of Heaven (天命) --- Civilisation-Scale ASI Governance \\& Multi-Scale Lattice
                   Continuum (170B to 170S)},
  author        = {Afolabi, Babatope},
  year          = {2026},
  date          = {2026-10-12},
  howpublished  = {\url{https://github.com/aevov/auf-papers/tree/master/papers-2026-10-12}},
  publisher     = {WPWakanda LLC d/b/a Aevov Corporation},
  orcid         = {0009-0002-9146-2587},
  note          = {The designated primary document. Afolabi Unified Framework technical monograph, 3 pages,
                   @@bytes@@ bytes, SHA-256 @@sha@@, written into aevov/auf-papers at commit @@w@@ on @@at@@. Five
                   sections: executive summary with the core governance axiom, the five-scale lattice continuum
                   170B to 170S, the computable virtue metrics over the five constants, the celestial hierarchy with
                   automatic revocation, and the Wu Xing state engine with the ACL-ZH lineage claim. Its footers
                   read Confidential \\\& Proprietary (3 occurrences). The rendered text carries no CJK code point:
                   the three content streams are base-14 text operands with no embedded font file, so 45 operand
                   runs totalling 59 positions stand in place of the characters. Quoted and routed by this record,
                   not redistributed by it.}
}

@misc{afolabi2026lattice170t,
  title         = {Afolabi-LBM-170T-Lattice: the mandate module (TianMing, Wǔ Cháng, celestial hierarchy,
                   five phases)},
  author        = {Afolabi, Babatope},
  year          = {2026},
  date          = {@@lat@@},
  howpublished  = {\url{https://github.com/aevov/Afolabi-LBM-170T-Lattice}},
  publisher     = {WPWakanda LLC d/b/a Aevov Corporation},
  orcid         = {0009-0002-9146-2587},
  note          = {The implementation layer this record cites. src/mandate/tian-ming.ts @@tmbytes@@ bytes, SHA-256
                   @@tmsha@@, commit @@tmw@@ @@tmstamp@@, byte-identical in the 170Q, 170Qi and 170S
                   lattices; celestial-hierarchy.ts and virtue-engine.ts at the same commit; README.md at commit
                   @@rww@@ @@rwat@@, @@rwbytes@@ bytes, the carrier of the CJK forms this record prints. Declares
                   \texttt{"test": "vitest"} with 0 test files in the repository.}
}

@misc{afolabi2026lattice170sregistry,
  title         = {Protocol registry of the 170S lattice: the mandate as an execution precondition},
  author        = {Afolabi, Babatope},
  year          = {2026},
  date          = {@@lat@@},
  howpublished  = {\url{https://github.com/aevov/Afolabi-LBM-170S-Lattice/blob/main/src/protocols/registry.ts}},
  publisher     = {WPWakanda LLC d/b/a Aevov Corporation},
  orcid         = {0009-0002-9146-2587},
  note          = {src/protocols/registry.ts @@rdbytes@@ bytes, SHA-256 @@rdsha@@, commit @@rdw@@ @@rdat@@. Header states
                   that no protocol executes with a revoked mandate. Declares 8 ProtocolType values, 7
                   CORE_PROTOCOLS rows, mandateRequired true on 6 rows and false on the tianming row, and the
                   functions getProtocol, protocolsForRank and protocolsForPhase.}
}

@misc{afolabi2026thermicsgovernance,
  title         = {Thermics: the governance row that labels the mandate comparison declared},
  author        = {Afolabi, Babatope},
  year          = {2026},
  date          = {@@thdate@@},
  howpublished  = {\url{https://github.com/aevov/thermics/blob/main/PATHWAY.md}},
  publisher     = {WPWakanda LLC d/b/a Aevov Corporation},
  orcid         = {0009-0002-9146-2587},
  license       = {CC BY 4.0},
  note          = {PATHWAY.md @@thbytes@@ bytes, SHA-256 @@thsha@@, commit @@thw@@ @@that@@. Line 76 carries
                   "Mandate-of-Heaven governance with computable virtue conditions" with the estate label declared.
                   README.md:8-10 defines the four-label vocabulary this record's CONDITIONS.md uses, and LICENSE
                   section 5 carries the traditions clause this record repeats.}
}

@misc{afolabi2026lawsofsentience,
  title         = {Laws of Sentience and Sapience: Specification},
  author        = {Afolabi, Babatope},
  year          = {2026},
  date          = {@@lcdate@@},
  howpublished  = {\url{https://github.com/aevov/ten-commandments-of-intelligence/blob/main/docs/laws-of-sentience-and-sapience.txt}},
  publisher     = {WPWakanda LLC d/b/a Aevov Corporation},
  orcid         = {0009-0002-9146-2587},
  license       = {CC BY 4.0},
  note          = {docs/laws-of-sentience-and-sapience.txt @@lcbytes@@ bytes, SHA-256 @@lcsha@@, commit @@lcw@@ @@lcat@@.
                   The sapience statement this record cites at lines 51 and 108: sapience exercises stewardship
                   under the mandate, and the governance-model column of the four-column comparison.}
}

@misc{afolabi2026lmmlayermap,
  title         = {Afolabi-LMM-Base: the layer table that assigns the Mandate of Heaven to the LBM layer},
  author        = {Afolabi, Babatope},
  year          = {2026},
  date          = {@@lmdate@@},
  howpublished  = {\url{https://github.com/aevov/Afolabi-LMM-Base}},
  publisher     = {WPWakanda LLC d/b/a Aevov Corporation},
  orcid         = {0009-0002-9146-2587},
  license       = {CC BY 4.0},
  note          = {README.md @@lmbytes@@ bytes, SHA-256 @@lmsha@@, commit @@lmw@@ @@lmat@@. Lines 284 and 344 name the
                   Mandate of Heaven as the governance model of the LBM layer and MOPS as its metric. LICENSE
                   section 5 names Mandate of Heaven among the terms whose normative content belongs to the
                   traditions.}
}

@misc{afolabi2026170bzmr,
  title         = {170B neuro-cognitive stack: the coherence threshold this record declines to reconcile},
  author        = {Afolabi, Babatope},
  year          = {2026},
  date          = {@@ncdate@@},
  howpublished  = {\url{https://github.com/aevov/Afolabi-LBM-170B-Lattice/blob/main/neuro-cognitive-stack/neuro-cognition.md}},
  publisher     = {WPWakanda LLC d/b/a Aevov Corporation},
  orcid         = {0009-0002-9146-2587},
  note          = {neuro-cognition.md @@ncbytes@@ bytes, SHA-256 @@ncsha@@, commit @@ncw@@ @@ncat@@. Lines 19 and 50
                   publish r \ge 0.75 and r\_crit = 0.75 for the Z\_M decision lock. CONDITIONS.md section 5
                   states the 0.6 and 0.75 thresholds side by side with the file each comes from and does not map
                   one onto the other.}
}
"""

nrepos = len(p["repos"])
npaths = sum(len(r.get("files") or {}) for r in p["repos"])
vals = dict(
    nrepos=str(len(p["repos"])), npaths=str(sum(len(r.get("files") or {}) for r in p["repos"])),
    ncells="11", nconds="9",
    bytes="{:,}".format(PDF["bytes"]), sha=PDF["sha256"], w=PDF["writer"][:7], at=PDF["written_at"],
    tmbytes="{:,}".format(TM["bytes"]), tmsha=TM["sha256"], tmw=TM["writer"][:7],
    rww=RW["writer"][:7], rwat=RW["written_at"], rwbytes="{:,}".format(RW["bytes"]),
    rdbytes="{:,}".format(RD["bytes"]), rdsha=RD["sha256"], rdw=RD["writer"][:7], rdat=RD["written_at"],
    thbytes="{:,}".format(TH["bytes"]), thsha=TH["sha256"], thw=TH["writer"][:7], that=TH["written_at"],
    lcbytes="{:,}".format(LC["bytes"]), lcsha=LC["sha256"], lcw=LC["writer"][:7], lcat=LC["written_at"],
    lmbytes="{:,}".format(LM["bytes"]), lmsha=LM["sha256"], lmw=LM["writer"][:7], lmat=LM["written_at"],
    thdate=utc_date(TH["written_at"]), lcdate=utc_date(LC["written_at"]), lmdate=utc_date(LM["written_at"]),
    lat=utc_date(TM["written_at"]), ncdate=utc_date(NC["written_at"]), tmstamp=utc_time(TM["written_at"]),
    ncbytes="{:,}".format(NC["bytes"]), ncsha=NC["sha256"], ncw=NC["writer"][:7], ncat=NC["written_at"],
)
out = T
for k, v in vals.items():
    out = out.replace("@@" + k + "@@", v)
left = re.findall(r"@@[a-z0-9]+@@", out)
if left:
    raise SystemExit("unfilled markers: %s" % sorted(set(left)))
open(sys.argv[2], "w", encoding="utf-8").write(out)
print("wrote", sys.argv[2], len(out), "bytes,", out.count("@misc{"), "entries")
