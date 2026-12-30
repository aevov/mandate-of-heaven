#!/usr/bin/env python3
"""Grade the Mandate of Heaven record against published bytes.

Every figure, quotation, locator and character printed in this repository has a cell here that re-reads the source.
Offline it grades the tree against `pins.json`; with `--estate DIR` (a directory holding one clone per row of
`pins.py` TARGETS) it re-reads each pinned blob and grades the line locators, the counts taken from source, the CJK
carriers and the monograph's PDF content streams; with `--served` it reads the public routes and reports what the
record asserts about them. `--selftest` applies one injected edit per cell and requires each to name itself.

Cells: FILES PINS ANCHORS ROUTES FIGURES CJK LABELS RUNG TRADITION DATES PATHS.

usage:
  python3 -I check_mandate.py [--root DIR] [--estate DIR] [--pins DIR] [--served] [--strict]
  python3 -I check_mandate.py --selftest | --manifest
"""
import base64
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zlib
from datetime import datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
CHECKER = "check_mandate.py"

CELLS = ("FILES", "PINS", "ANCHORS", "ROUTES", "FIGURES", "CJK", "LABELS", "RUNG", "TRADITION", "DATES", "PATHS")

# the record set; FILES grades this against README.md section 3 and against the directory
REQUIRED = ("README.md", "MANDATE.md", "CONDITIONS.md", "LINEAGE.md", "CONNECTIONS.md", "PRECEDENCE.md",
            "STATUS.md", "REFERENCES.md", "CITATION.bib", "LICENSE", "pins.py", "pins.json",
            "gen_references.py", "gen_bib.py", CHECKER)

PROSE = ("README.md", "MANDATE.md", "CONDITIONS.md", "LINEAGE.md", "CONNECTIONS.md", "PRECEDENCE.md", "STATUS.md",
         "REFERENCES.md", "LICENSE")

LABEL_VOCAB = ("declared", "implemented", "graded", "hypothesis")
FORBIDDEN_LABELS = ("validated", "proven", "verified", "certified", "solved")

# the CJK this repository prints, and the files that must carry every one of them
CJK_TERMS = ("天命", "五常", "仁", "義", "禮", "智", "信", "天子", "諸侯", "大夫", "士", "庶民", "五行", "生", "克",
             "木", "火", "土", "金", "水")
CJK_CARRIERS = (("aevov/Afolabi-LBM-170T-Lattice", "README.md"),
                ("aevov/Afolabi-LBM-170T-Lattice", "src/mandate/tian-ming.ts"),
                ("aevov/Afolabi-LBM-170T-Lattice", "src/mandate/virtue-engine.ts"),
                ("aevov/Afolabi-LBM-170T-Lattice", "src/wu-xing/five-phases.ts"))

MONO = ("aevov/auf-papers", "papers-2026-10-12/mandate-of-heaven-governance-and-scale-ladder-paper.pdf")
DOC_PAGE = ("https://wpwakanda-auf-library.static.hf.space/doc/"
            "mandate-of-heaven-governance-and-scale-ladder-paper.html")
SPACES_API = "https://huggingface.co/api/spaces?author=wpwakanda&limit=1000"

# ---------------------------------------------------------------- anchors
# (repo, path, mode, spec, needles, claim) — mode line grades one 1-based line, range grades the joined block,
# count grades how many lines match, absent grades that the whole repository has 0 matches.
ANCHORS = [
    (MONO[0], MONO[1], "pdf", "axiom", ["Core Governance Axiom", "authority is not permanent",
     "kuramoto order parameter collapses (r < 0.6)", "is physically revoked by the lattice thermodynamics"],
     "MANDATE.md §1 quotes the axiom"),
    (MONO[0], MONO[1], "pdf", "revocation", ["automatic revocation via physics", "the field impedance boundary (z_m) immediately reflects",
     "severing its write access to the mesh"], "MANDATE.md §7 quotes the mechanism sentence"),
    (MONO[0], MONO[1], "pdf", "lineage", ["dual-layer architectural lineage", "oracle bone script (1200 bce)",
     "extends this cultural and architectural lineage"], "LINEAGE.md §2 quotes the lineage claim"),
    (MONO[0], MONO[1], "pdf", "virtue", ["non-extractive energy distribution", "strict adherence to acl-zh protocol",
     "temporal state consistency", "faithfulness", "benevolence"], "MANDATE.md §2 substrate-metric column"),
    (MONO[0], MONO[1], "pdf", "cycles", ["wood overcomes earth", "generative cycle", "destructive/overcoming cycle"],
     "MANDATE.md §5 states both cycles"),
    (MONO[0], MONO[1], "pdf", "philosophy", ["derived from 3,000 years of tested political philosophy"],
     "CONDITIONS.md §2 row 7"),
    ("aevov/Afolabi-LBM-170T-Lattice", "README.md", "line", 40, ["## Mandate of Heaven (天命"], "MANDATE.md §1/§2 heading locator"),
    ("aevov/Afolabi-LBM-170T-Lattice", "README.md", "line", 42, ["authority is not permanent"], "MANDATE.md §1 lattice sentence"),
    ("aevov/Afolabi-LBM-170T-Lattice", "README.md", "line", 44, ["### Five Constant Virtues (五常"], "MANDATE.md §2 table locator"),
    ("aevov/Afolabi-LBM-170T-Lattice", "README.md", "range", (48, 52), ["resource distribution fairness",
     "self-sacrifice for protocol", "protocol adherence, lattice coherence", "pattern accuracy",
     "state consistency over time"], "MANDATE.md §2 measurement column"),
    ("aevov/Afolabi-LBM-170T-Lattice", "README.md", "line", 54, ["### Celestial Hierarchy"], "MANDATE.md §3 heading locator"),
    ("aevov/Afolabi-LBM-170T-Lattice", "README.md", "range", (57, 61), ["天子", "諸侯", "大夫", "士", "庶民"],
     "MANDATE.md §3 CJK and gloss column"),
    ("aevov/Afolabi-LBM-170T-Lattice", "README.md", "range", (67, 69), ["bestow", "flourishing", "declining",
     "revoked", "transfer to new dynasty"], "MANDATE.md §4 lifecycle sentence"),
    ("aevov/Afolabi-LBM-170T-Lattice", "README.md", "line", 72, ["## Wu Xing (五行)"], "MANDATE.md §5 locator"),
    ("aevov/Afolabi-LBM-170T-Lattice", "README.md", "range", (86, 87), ["generative (生)", "destructive (克)"],
     "MANDATE.md §5 cycle names"),
    ("aevov/Afolabi-LBM-170T-Lattice", "src/mandate/tian-ming.ts", "range", (5, 10),
     ['"ren"', '"yi"', '"li"', '"zhi"', '"xin"', "仁", "義", "禮", "智", "信"], "MANDATE.md §2 code identifiers"),
    ("aevov/Afolabi-LBM-170T-Lattice", "src/mandate/tian-ming.ts", "range", (12, 16),
     ['"bestowed"', '"flourishing"', '"declining"', '"revoked"'], "MANDATE.md §4 four states"),
    ("aevov/Afolabi-LBM-170T-Lattice", "src/mandate/tian-ming.ts", "range", (18, 23),
     ['"tianzi"', '"zhuhou"', '"dafu"', '"shi"', '"shumin"', "天子", "諸侯", "大夫", "士", "庶民"],
     "MANDATE.md §3 rank order"),
    ("aevov/Afolabi-LBM-170T-Lattice", "src/mandate/tian-ming.ts", "line", 47,
     ['"bestow" | "audit" | "warn" | "revoke" | "transfer"'], "MANDATE.md §4 five event types"),
    ("aevov/Afolabi-LBM-170T-Lattice", "src/mandate/tian-ming.ts", "range", (63, 69),
     ["virtueThreshold: 0.4", "revocationThreshold: 0.2", "auditInterval: 1000",
      "gracePeriodsBeforeRevocation: 3", "dynastyTransferCooldown: 5000"], "MANDATE.md §4 DEFAULT_CONFIG"),
    ("aevov/Afolabi-LBM-170T-Lattice", "src/mandate/tian-ming.ts", "line", 81, ["bestow(id: string"], "MANDATE.md §4 bestow"),
    ("aevov/Afolabi-LBM-170T-Lattice", "src/mandate/tian-ming.ts", "line", 109, ["audit(id: string"], "MANDATE.md §4 audit"),
    ("aevov/Afolabi-LBM-170T-Lattice", "src/mandate/tian-ming.ts", "line", 153, ["revoke(id: string"], "MANDATE.md §4 revoke"),
    ("aevov/Afolabi-LBM-170T-Lattice", "src/mandate/tian-ming.ts", "line", 171, ["transfer(fromId: string"], "MANDATE.md §4 transfer"),
    ("aevov/Afolabi-LBM-170T-Lattice", "src/mandate/tian-ming.ts", "range", (201, 215),
     ["measureVirtue", "override this in subclasses", "const ren = 0.5", "const composite = (ren + yi + li + zhi + xin) / 5"],
     "MANDATE.md §4 and CONDITIONS.md §3 constant-default reading"),
    ("aevov/Afolabi-LBM-170T-Lattice", "src/mandate/virtue-engine.ts", "range", (7, 16),
     ["nodeid", "latticecoherence", "protocoladherence", "resourcedistribution", "patternaccuracy",
      "stateconsistency", "selflessactionratio", "conflictresolution"], "MANDATE.md §2 VirtueInput fields"),
    ("aevov/Afolabi-LBM-170T-Lattice", "src/mandate/virtue-engine.ts", "range", (26, 32),
     ["ren:", "yi:", "li:", "zhi:", "xin:"], "MANDATE.md §2 DEFAULT_WEIGHTS"),
    ("aevov/Afolabi-LBM-170T-Lattice", "src/mandate/virtue-engine.ts", "line", 34, ["export function computeVirtue"],
     "MANDATE.md §2 computeVirtue"),
    ("aevov/Afolabi-LBM-170T-Lattice", "src/mandate/virtue-engine.ts", "line", 1, ["五常"], "LINEAGE.md §4 carrier"),
    ("aevov/Afolabi-LBM-170T-Lattice", "src/mandate/celestial-hierarchy.ts", "range", (16, 107),
     ["maxSubjects: Infinity", "auditFrequency: 500", "maxSubjects: 10000", "maxSubjects: 1000",
      "maxSubjects: 100", "maxSubjects: 0", "auditFrequency: 10000"], "MANDATE.md §3 per-rank limits"),
    ("aevov/Afolabi-LBM-170T-Lattice", "src/mandate/celestial-hierarchy.ts", "line", 109,
     ["export function canPerform"], "CONDITIONS.md §2 row 3 the published state check"),
    ("aevov/Afolabi-LBM-170T-Lattice", "src/mandate/celestial-hierarchy.ts", "line", 111,
     ['mandateState === "revoked"'], "MANDATE.md §3 canPerform reads a mandate state"),
    ("aevov/Afolabi-LBM-170T-Lattice", "src/mandate/index.ts", "line", 12, ["export { computeVirtue"],
     "CONDITIONS.md §3 the only reference outside virtue-engine.ts"),
    ("aevov/Afolabi-LBM-170T-Lattice", "src/wu-xing/five-phases.ts", "range", (6, 10),
     ['"mu"', '"huo"', '"tu"', '"jin"', '"shui"', "木", "火", "土", "金", "水"], "MANDATE.md §5 phase names"),
    ("aevov/Afolabi-LBM-170T-Lattice", "src/wu-xing/five-phases.ts", "line", 21,
     ['SHENG_CYCLE: Phase[] = ["mu", "huo", "tu", "jin", "shui"]'], "MANDATE.md §5 generative cycle"),
    ("aevov/Afolabi-LBM-170T-Lattice", "src/wu-xing/five-phases.ts", "line", 24,
     ['KE_CYCLE: Phase[] = ["mu", "tu", "shui", "huo", "jin"]'], "MANDATE.md §5 overcoming cycle"),
    ("aevov/Afolabi-LBM-170T-Lattice", "src/wu-xing/five-phases.ts", "range", (168, 174),
     ["lattice.expand", "lattice.transform", "lattice.stabilize", "lattice.refine", "lattice.rest"],
     "MANDATE.md §5 PHASE_LATTICE_MAP"),
    ("aevov/Afolabi-LBM-170T-Lattice", "src/wu-xing/five-phases.ts", "range", (177, 183),
     ["mandate.bestow", "mandate.audit", "mandate.sustain", "mandate.refine", "mandate.reflect"],
     "MANDATE.md §5 PHASE_MANDATE_MAP"),
    ("aevov/Afolabi-LBM-170T-Lattice", "src/wu-xing/five-phases.ts", "line", 3, ["生", "克"], "LINEAGE.md §4 carrier of 生 and 克"),
    ("aevov/Afolabi-LBM-170T-Lattice", "src/lattice/kuramoto.ts", "line", 113,
     ["this._coherence = this._orderParameter"], "MANDATE.md §7 the order parameter nothing in the mandate layer reads"),
    ("aevov/Afolabi-LBM-170S-Lattice", "src/protocols/registry.ts", "range", (1, 3),
     ["all protocols operate under the mandate of heaven governance framework",
      "a protocol cannot execute if the issuing node's mandate is revoked"], "MANDATE.md §6 precondition"),
    ("aevov/Afolabi-LBM-170S-Lattice", "src/protocols/registry.ts", "range", (9, 16),
     ['"yasuke"', '"grm"', '"bidc"', '"anyon"', '"acl"', '"tianming"', '"wuxing"', '"custom"'],
     "MANDATE.md §6 eight ProtocolType values"),
    ("aevov/Afolabi-LBM-170S-Lattice", "src/protocols/registry.ts", "line", 5,
     ['import type { CelestialRank } from "../mandate/tian-ming"'], "MANDATE.md §6 the import"),
    ("aevov/Afolabi-LBM-170S-Lattice", "src/protocols/registry.ts", "range", (63, 69),
     ["virtueThreshold: 0.4", "revocationThreshold: 0.2", "auditCycles: 1000", "gracePeriods: 3",
      "mandateRequired: false"], "MANDATE.md §4 and §6 the tianming row"),
    ("aevov/Afolabi-LBM-170S-Lattice", "src/protocols/registry.ts", "line", 126, ["export function getProtocol"],
     "MANDATE.md §6 functions"),
    ("aevov/Afolabi-LBM-170S-Lattice", "src/protocols/registry.ts", "line", 130, ["export function protocolsForRank"],
     "CONDITIONS.md §2 row 4"),
    ("aevov/Afolabi-LBM-170S-Lattice", "src/protocols/registry.ts", "line", 131,
     ['["tianzi", "zhuhou", "dafu", "shi", "shumin"]'], "MANDATE.md §3 the rank order used for comparison"),
    ("aevov/Afolabi-LBM-170S-Lattice", "src/protocols/registry.ts", "line", 139, ["export function protocolsForPhase"],
     "MANDATE.md §6 functions"),
    ("aevov/Afolabi-LBM-170B-Lattice", "neuro-cognitive-stack/neuro-cognition.md", "line", 19, ["0.75"],
     "CONDITIONS.md §5 the coherence threshold"),
    ("aevov/Afolabi-LBM-170B-Lattice", "neuro-cognitive-stack/neuro-cognition.md", "line", 50, ["0.75"],
     "CONDITIONS.md §5 r_crit"),
    ("aevov/thermics", "README.md", "range", (8, 10), ["declared", "implemented", "graded"],
     "CONDITIONS.md §1 label vocabulary"),
    ("aevov/thermics", "README.md", "line", 36, ["z_m"], "CONDITIONS.md §5 SEC-2 row"),
    ("aevov/thermics", "README.md", "line", 92, ["the concept and the priority are public; the mechanism is licensed"],
     "LICENSE §3 the quoted split"),
    ("aevov/thermics", "PATHWAY.md", "line", 76, ["mandate-of-heaven governance with computable virtue conditions", "declared"],
     "CONDITIONS.md §2 and PRECEDENCE.md §1 the governance row"),
    ("aevov/thermics", "LICENSE", "range", (56, 62), ["material about traditions", "not this author's invention",
     "the term is the author's formalisation"], "LINEAGE.md §3 the traditions clause"),
    ("aevov/Afolabi-LMM-Base", "LICENSE", "line", 89, ["Mandate of Heaven"], "LINEAGE.md §3 the named terms"),
    ("aevov/Afolabi-LMM-Base", "README.md", "line", 284, ["mandate"], "PRECEDENCE.md §1 the layer mapping"),
    ("aevov/Afolabi-LMM-Base", "README.md", "line", 344, ["mandate"], "PRECEDENCE.md §1 the layer mapping"),
    ("aevov/ten-commandments-of-intelligence", "docs/laws-of-sentience-and-sapience.txt", "line", 51, ["mandate"],
     "PRECEDENCE.md §1 the sapience statement"),
    ("aevov/ten-commandments-of-intelligence", "docs/laws-of-sentience-and-sapience.txt", "line", 108, ["mandate"],
     "PRECEDENCE.md §1 the governance-model column"),
    ("aevov/physics-of-intelligence", "delineations/05-october-2024-public-intent-record.md", "line", 52,
     ["mandate of heaven", "listed"], "LINEAGE.md §1 the 2026-05-31 20:23:53 row"),
    ("aevov/auf-papers", "papers-2026-10-12/PAPER-MANIFEST.md", "line", 89, ["mandate-of-heaven"],
     "README.md §1 the manifest row"),
]

# repo -> (clone dir, [paths]) for the whole-repo greps; mode absent means 0 matches expected
GREPS = [
    ("aevov/Afolabi-LBM-170T-Lattice", "count", "new TianMing", 0, "CONDITIONS.md §3 the mandate object is never constructed"),
    ("aevov/Afolabi-LBM-170Q-Lattice", "count", "new TianMing", 0, "same read in the second lattice"),
    ("aevov/Afolabi-LBM-170Qi-Lattice", "count", "new TianMing", 0, "same read in the third lattice"),
    ("aevov/Afolabi-LBM-170S-Lattice", "count", "new TianMing", 0, "same read in the fourth lattice"),
    ("aevov/Afolabi-LBM-170T-Lattice", "files", "computeVirtue", 2, "MANDATE.md §2 definition plus barrel export only"),
    ("aevov/Afolabi-LBM-170T-Lattice", "files", "canPerform", 2, "CONDITIONS.md §2 row 3 barrel export only"),
    ("aevov/Afolabi-LBM-170T-Lattice", "files", "protocolsForRank", 2, "CONDITIONS.md §2 row 4 barrel export only"),
    ("aevov/Afolabi-LBM-170T-Lattice", "files", "WuXingEngine", 2, "CONDITIONS.md §2 row 6 never constructed"),
    ("aevov/Afolabi-LBM-170T-Lattice", "count_src", "Z_M", 0, "CONDITIONS.md §2 row 5 Z_M absent from any lattice src/"),
    ("aevov/Afolabi-LBM-170Q-Lattice", "count_src", "Z_M", 0, "same read in the second lattice"),
    ("aevov/Afolabi-LBM-170Qi-Lattice", "count_src", "Z_M", 0, "same read in the third lattice"),
    ("aevov/Afolabi-LBM-170S-Lattice", "count_src", "Z_M", 0, "same read in the fourth lattice; the string does appear in that repository's carried HTML"),
    ("aevov/Afolabi-LBM-170T-Lattice", "count", "mandate.sustain", 1, "CONDITIONS.md §4 the name exists only in the map"),
    ("aevov/Afolabi-LBM-170T-Lattice", "count", "mandate.refine", 1, "CONDITIONS.md §4 the name exists only in the map"),
    ("aevov/Afolabi-LBM-170T-Lattice", "count", "mandate.reflect", 1, "CONDITIONS.md §4 the name exists only in the map"),
    ("aevov/Afolabi-LBM-170T-Lattice", "count", "mandate.bestow", 3, "MANDATE.md §5 map entry, rank capability and agent taxonomy"),
]

TEST_PATTERNS = ("*.test.ts", "*.spec.ts")


def git(clone, *args, binary=False):
    rc = subprocess.run(["git", "--no-optional-locks", "-C", clone] + list(args), capture_output=True)
    if rc.returncode != 0 and rc.returncode != 1:
        return None
    return rc.stdout if binary else rc.stdout.decode("utf-8", "replace").rstrip("\n")


def read(root, name):
    path = os.path.join(root, name)
    if not os.path.isfile(path):
        return None
    return io.open(path, encoding="utf-8").read()


def sha256_file(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def fmt(value):
    return "{:,}".format(value)


def norm(text):
    return re.sub(r"\s+", " ", text).strip().lower()


def rows_of(text, start="|"):
    out = []
    for line in text.split("\n"):
        line = line.strip()
        if line.startswith(start) and not set(line) <= set("|-: "):
            out.append([c.strip() for c in line.strip("|").split("|")])
    return out


def section(text, heading):
    lines = text.split("\n")
    try:
        start = next(i for i, l in enumerate(lines) if l.startswith(heading))
    except StopIteration:
        return ""
    end = len(lines)
    for i in range(start + 1, len(lines)):
        if lines[i].startswith("## "):
            end = i
            break
    return "\n".join(lines[start:end])


def index_of(text, needle, what):
    pos = text.find(needle)
    if pos < 0:
        raise KeyError("%s: %r not found" % (what, needle[:60]))
    return pos


# ---------------------------------------------------------------- clone access

class Estate(object):
    def __init__(self, root, pins):
        self.root = root
        self.missing = []
        self.refs = {}
        self.blobs = {}
        for repo in {r["repo"] for r in pins["repos"]}:
            row = [r for r in pins["repos"] if r["repo"] == repo][0]
            clone = os.path.join(root, row["clone"])
            if not os.path.isdir(os.path.join(clone, ".git")):
                self.missing.append(repo)
                continue
            self.refs[repo] = (clone, row.get("ref") or "origin/main")

    def blob(self, repo, path):
        key = (repo, path)
        if key in self.blobs:
            return self.blobs[key]
        if repo not in self.refs:
            self.blobs[key] = None
            return None
        clone, ref = self.refs[repo]
        data = git(clone, "show", "%s:%s" % (ref, path), binary=True)
        self.blobs[key] = data
        return data

    def text(self, repo, path):
        data = self.blob(repo, path)
        return None if data is None else data.decode("utf-8", "replace")

    def grep_count(self, repo, pattern, path=None):
        if repo not in self.refs:
            return None
        clone, ref = self.refs[repo]
        argv = ["grep", "-c", "-e", pattern, ref] + (["--", path] if path else [])
        out = git(clone, *argv) or ""
        return sum(int(l.rsplit(":", 1)[-1]) for l in out.split("\n") if l) if out else 0

    def grep_files(self, repo, pattern):
        if repo not in self.refs:
            return None
        clone, ref = self.refs[repo]
        out = git(clone, "grep", "-l", "-e", pattern, ref) or ""
        return len([l for l in out.split("\n") if l])

    def test_files(self, repo):
        if repo not in self.refs:
            return None
        clone, ref = self.refs[repo]
        names = (git(clone, "ls-tree", "-r", "--name-only", ref) or "").split("\n")
        return len([n for n in names if n and (n.endswith(".test.ts") or n.endswith(".spec.ts")
                                              or "/tests/" in n or n.startswith("tests/") or "/test/" in n)])


def pdf_pages(data):
    """Decoded content-stream text operands, one list per page stream."""
    pages = []
    if data is None:
        return pages
    for m in re.finditer(rb"(?<!end)stream\r?\n", data):
        start = m.end()
        end = data.find(b"endstream", start)
        raw = data[start:end if end > 0 else len(data)].rstrip()
        if raw.endswith(b"~>"):
            raw = raw[:-2]
        try:
            body = zlib.decompress(base64.a85decode(raw, adobe=False)).decode("latin-1")
        except Exception:
            continue
        ops = []
        for mm in re.finditer(r"\(((?:\\.|[^\\()])*)\)\s*Tj", body):
            op = mm.group(1)
            op = re.sub(r"\\([0-7]{1,3})", lambda x: chr(int(x.group(1), 8)), op)
            op = re.sub(r"\\([()\\])", r"\1", op)
            ops.append(op)
        pages.append(ops)
    return pages


def pdf_read(data):
    pages = pdf_pages(data)
    joined = [norm(" ".join(p)) for p in pages]
    text = " ".join(joined)
    fallback = sum(1 for p in pages for op in p if re.fullmatch(r"n+", op))
    positions = sum(len(op) for p in pages for op in p if re.fullmatch(r"n+", op))
    cjk = len(re.findall("[一-鿿]", text))
    return {"pages": len(pages), "fallback_runs": fallback, "fallback_positions": positions,
            "cjk": cjk, "fontfile": data.count(b"/FontFile"), "confidential": text.count("confidential"),
            "text": text}


# ---------------------------------------------------------------- FILES

def cell_files(root, ctx):
    out = []
    present = sorted(n for n in os.listdir(root)
                     if not n.startswith(".") and os.path.isfile(os.path.join(root, n)))
    for name in REQUIRED:
        if name not in present:
            out.append("FILES: %s is required and absent (on disk: %s)" % (name, ", ".join(present)))
    for name in present:
        if name not in REQUIRED and not name.endswith((".pyc", "~")):
            out.append("FILES: %s is on disk and not in the required record set" % name)
    inv = rows_of(section(read(root, "README.md") or "", "## 3."), "| `")
    listed = [r[0].strip("`") for r in inv if r]
    for name in REQUIRED:
        if name not in listed and name != "README.md":
            out.append("FILES: %s is on disk and not in the README.md §3 record set table" % name)
    for name in listed:
        if name not in REQUIRED and name != "README.md":
            out.append("FILES: README.md §3 lists %s, which is not in the record set" % name)
    ctx["files"] = {"disk": len(present), "inventory": len(listed), "required": len(REQUIRED)}
    return out, []


# ---------------------------------------------------------------- PINS

def pin_map(pins):
    m = {}
    for r in pins["repos"]:
        for path, f in (r.get("files") or {}).items():
            m[(r["repo"], path)] = dict(f, branch=(r.get("ref") or "").replace("origin/", ""), tip=r.get("tip"))
    return m


def utc_of(stamp):
    dt = datetime.fromisoformat(stamp)
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%d %H:%M:%SZ")


def cell_pins(root, ctx):
    out = []
    pins = ctx["pins"]
    pm = pin_map(pins)
    refs = rows_of(section(read(root, "REFERENCES.md") or "", "| Repository"), "| `")
    if len(refs) != len(pm):
        out.append("PINS: REFERENCES.md has %d rows, pins.json has %d paths" % (len(refs), len(pm)))
    seen = set()
    for row in refs:
        if len(row) < 7:
            out.append("PINS: REFERENCES.md row is short: %s" % " | ".join(row)[:70])
            continue
        repo = row[0].strip("`")
        path = row[1].strip("`")
        key = (repo, path)
        seen.add(key)
        f = pm.get(key)
        if not f:
            out.append("PINS: REFERENCES.md cites %s %s, which pins.json does not carry" % (repo, path))
            continue
        writer = row[2].strip("`")
        if writer != (f["writer"] or "")[:7]:
            out.append("PINS: %s %s writer prints %s, pins.json read %s" % (repo, path, writer, (f["writer"] or "")[:7]))
        if row[4].replace(",", "") != str(f["bytes"]):
            out.append("PINS: %s %s prints %s bytes, pins.json read %s" % (repo, path, row[4], f["bytes"]))
        if row[5].strip("`") != f["sha256"][:12]:
            out.append("PINS: %s %s prints digest %s, pins.json read %s" % (repo, path, row[5], f["sha256"][:12]))
        if row[3] != f["written_at"]:
            out.append("PINS: %s %s prints written-at %s, pins.json read %s" % (repo, path, row[3], f["written_at"]))
    for key in pm:
        if key not in seen:
            out.append("PINS: pins.json carries %s %s, which REFERENCES.md does not list" % key)

    st = rows_of(section(read(root, "STATUS.md") or "", "## 2."), "|")
    for row in st:
        if len(row) < 5 or row[0].startswith("Object"):
            continue
        hexes = re.findall(r"`([0-9a-f]{12})`", row[2])
        hit = [f for f in pm.values() if hexes and f["sha256"][:12] == hexes[0]]
        if not hit:
            out.append("PINS: STATUS.md §2 row %s prints a digest pins.json does not carry" % row[0][:40])
            continue
        f = hit[0]
        if row[1].replace(",", "") != str(f["bytes"]):
            out.append("PINS: STATUS.md §2 %s prints %s bytes, pins.json read %s" % (row[0][:30], row[1], f["bytes"]))
        wc = re.search(r"`([0-9a-f]{7})`", row[3])
        if wc and wc.group(1) != (f["writer"] or "")[:7]:
            out.append("PINS: STATUS.md §2 %s prints writer %s, pins.json read %s"
                       % (row[0][:30], wc.group(1), (f["writer"] or "")[:7]))
        stamp = row[4].strip()
        if re.match(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}Z$", stamp) and stamp != utc_of(f["written_at"]):
            out.append("PINS: STATUS.md §2 %s prints %s, the pin reads %s"
                       % (row[0][:30], stamp, utc_of(f["written_at"])))

    rm = read(root, "README.md") or ""
    one = section(rm, "## 1.")
    pdf = pm.get(MONO)
    if not pdf:
        out.append("PINS: pins.json does not carry the designated monograph")
    else:
        if fmt(pdf["bytes"]) not in one:
            out.append("PINS: README.md §1 does not print the monograph byte length %s" % fmt(pdf["bytes"]))
        if pdf["sha256"] not in one:
            out.append("PINS: README.md §1 does not print the monograph SHA-256 in full")
        if (pdf["writer"] or "")[:7] not in (read(root, "LINEAGE.md") or "") + (read(root, "STATUS.md") or ""):
            out.append("PINS: the monograph writer commit %s is not named in LINEAGE.md or STATUS.md"
                       % (pdf["writer"] or "")[:7])
    bib = read(root, "CITATION.bib") or ""
    for digest in re.findall(r"SHA-256 ([0-9a-f]{64})", bib):
        if digest not in {f["sha256"] for f in pm.values()}:
            out.append("PINS: CITATION.bib prints SHA-256 %s…, which pins.json does not carry" % digest[:12])
    for size in re.findall(r"([\d,]+) bytes", bib):
        if size not in {fmt(f["bytes"]) for f in pm.values()}:
            out.append("PINS: CITATION.bib prints %s bytes, which no pin reads" % size)
    for short in re.findall(r"commit `([0-9a-f]{7})`", bib):
        if short not in {(f["writer"] or "")[:7] for f in pm.values()}:
            out.append("PINS: CITATION.bib names commit %s, which pins.json does not carry" % short)
    ctx["pins_rows"] = len(pm)
    return out, []


def cell_pins_refresh(root, ctx, estate_dir):
    out, skips = [], []
    cmd = [sys.executable, "-I", os.path.join(root, "pins.py"), "--estate", estate_dir]
    rc = subprocess.run(cmd, capture_output=True)
    if rc.returncode != 0:
        return ["PINS: pins.py exited %d — %s" % (rc.returncode, rc.stderr.decode()[:120])], skips
    fresh = json.loads(rc.stdout.decode("utf-8"))
    a, b = pin_map(ctx["pins"]), pin_map(fresh)
    if set(a) != set(b):
        out.append("PINS: pins.py now reads %d paths, the committed pins.json carries %d" % (len(b), len(a)))
    for key in sorted(set(a) & set(b)):
        if a[key].get("sha256") != b[key].get("sha256"):
            out.append("PINS: %s %s digest moved from %s to %s"
                       % (key[0], key[1], a[key]["sha256"][:12], b[key]["sha256"][:12]))
        elif a[key].get("writer") != b[key].get("writer"):
            out.append("PINS: %s %s writer moved from %s to %s"
                       % (key[0], key[1], (a[key]["writer"] or "")[:7], (b[key]["writer"] or "")[:7]))
    return out, skips


# ---------------------------------------------------------------- ANCHORS

def cell_anchors(root, ctx):
    out, skips = [], []
    est = ctx["est"]
    if est is None:
        return out, ["ANCHORS: needs --estate DIR; %d locators and %d greps ungraded offline"
                     % (len(ANCHORS), len(GREPS))]
    if est.missing:
        out.append("ANCHORS: no clone for %s" % ", ".join(est.missing))
    graded = 0
    for repo, path, mode, spec, needles, claim in ANCHORS:
        if mode == "pdf":
            data = est.blob(repo, path)
            if data is None:
                out.append("ANCHORS: %s unreadable in the clone" % path)
                continue
            pdf = pdf_read(data)
            miss = [n for n in needles if norm(n) not in pdf["text"]]
            if miss:
                out.append("ANCHORS: monograph %s does not carry %r (the stream text has %d characters)"
                           % (claim, miss[0], len(pdf["text"])))
            graded += 1
            continue
        text = est.text(repo, path)
        if text is None:
            out.append("ANCHORS: %s %s is absent at the pinned ref" % (repo, path))
            continue
        lines = text.split("\n")
        if mode == "line":
            if spec > len(lines):
                out.append("ANCHORS: %s has %d lines, %s cites line %d" % (path, len(lines), claim, spec))
                continue
            cell = norm(lines[spec - 1])
            miss = [n for n in needles if norm(n) not in cell]
            if miss:
                out.append("ANCHORS: %s:%d does not carry %r for %s" % (path, spec, miss[0], claim))
        elif mode == "range":
            lo, hi = spec
            block = norm(" ".join(lines[lo - 1:hi]))
            miss = [n for n in needles if norm(n) not in block]
            if miss:
                out.append("ANCHORS: %s:%d-%d does not carry %r for %s" % (path, lo, hi, miss[0], claim))
        graded += 1
    for repo, mode, pattern, want, claim in GREPS:
        if mode == "files":
            got = est.grep_files(repo, pattern)
        elif mode == "count_src":
            got = est.grep_count(repo, pattern, "src")
        else:
            got = est.grep_count(repo, pattern)
        if got is None:
            skips.append("ANCHORS: %s not cloned here, %s ungraded" % (repo, claim))
            continue
        if got != want:
            out.append("ANCHORS: %s %r reads %s, the record states %s (%s)" % (repo, pattern, got, want, claim))
        graded += 1
    ctx["anchors"] = {"graded": graded, "total": len(ANCHORS) + len(GREPS)}
    return out, skips


# ---------------------------------------------------------------- ROUTES

def cell_routes(root, ctx):
    out, skips = [], []
    refs = read(root, "REFERENCES.md") or ""
    pins = pin_map(ctx["pins"])
    table = rows_of(section(refs, "| Repository"), "| `")
    urls = re.findall(r"\]\(([^)\s]+)\)", refs)
    bad = [u for u in urls if not u.startswith("https://")]
    if bad:
        out.append("ROUTES: %d non-HTTPS route(s) in REFERENCES.md" % len(bad))
    for row in table:
        if len(row) < 7:
            continue
        repo = row[0].strip("`")
        path = row[1].strip("`")
        f = pins.get((repo, path))
        if not f:
            continue
        want = "https://github.com/%s/blob/%s/%s" % (repo, f["branch"], path)
        if want not in refs:
            out.append("ROUTES: REFERENCES.md has no blob route for %s %s" % (repo, path))
    for needle, claim in (("wpwakanda-auf-library.static.hf.space/doc/mandate-of-heaven", "the doc page route"),
                          ("github.com/aevov/mandate-of-heaven", "this repository's route")):
        if needle not in refs + (read(root, "README.md") or "") + (read(root, "CONNECTIONS.md") or ""):
            out.append("ROUTES: %s (%s) is not stated on any route surface" % (needle, claim))
    if ctx.get("served"):
        raw = "https://raw.githubusercontent.com/%s/%s/%s" % (MONO[0], pins[MONO]["branch"], MONO[1])
        status, body = fetch(raw)
        if status != 200:
            out.append("ROUTES: the monograph raw route returned %s" % status)
        else:
            digest = hashlib.sha256(body).hexdigest()
            if len(body) != pins[MONO]["bytes"]:
                out.append("ROUTES: served monograph is %d bytes, the pin reads %d" % (len(body), pins[MONO]["bytes"]))
            if digest != pins[MONO]["sha256"]:
                out.append("ROUTES: served monograph digest %s…, the pin reads %s…" % (digest[:12], pins[MONO]["sha256"][:12]))
        status, body = fetch(DOC_PAGE)
        if status != 200:
            out.append("ROUTES: the auf-library doc page returned %s" % status)
        else:
            txt = re.sub(rb"<[^>]+>", b" ", body).decode("utf-8", "replace")
            cjk = len(re.findall("[一-鿿]", txt))
            if cjk:
                out.append("ROUTES: the served doc page carries %d CJK code points; the record states it renders none" % cjk)
            ctx["served_doc"] = {"bytes": len(body), "cjk": cjk,
                                 "placeholders": txt.count("■"), "runs": len(re.findall("■+", txt))}
        status, body = fetch(SPACES_API)
        if status != 200:
            out.append("ROUTES: the Space listing returned %s" % status)
        else:
            try:
                ids = [x["id"].split("/")[-1] for x in json.loads(body.decode("utf-8"))]
            except Exception as err:
                out.append("ROUTES: the Space listing is not JSON (%s)" % err)
            else:
                ctx["served_spaces"] = len(ids)
                if "mandate-of-heaven" not in ids:
                    out.append("ROUTES: wpwakanda/mandate-of-heaven is not in the Space listing yet")
    else:
        skips.append("ROUTES: %d URLs ungraded offline; --served reads them" % len(urls))
    ctx["routes"] = {"urls": len(urls), "rows": len(table)}
    return out, skips


def fetch(url, tries=3):
    import urllib.error
    import urllib.request
    for attempt in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "mandate-record/1.0"})
            with urllib.request.urlopen(req, timeout=45) as resp:
                return resp.status, resp.read()
        except urllib.error.HTTPError as err:
            if err.code in (401, 429) and attempt + 1 < tries:
                continue
            return err.code, b""
        except Exception:
            if attempt + 1 < tries:
                continue
            return 0, b""
    return 0, b""


# ---------------------------------------------------------------- carriage

CARRIAGE_PATTERNS = ("mandate", "heaven", "天命")


def remote_map(root):
    """estate dir -> {owner/name: (clone dir, )} read from each clone's origin URL, depth 2."""
    out = {}
    for first in sorted(os.listdir(root)):
        cands = [os.path.join(root, first)]
        if os.path.isdir(os.path.join(root, first)):
            cands += [os.path.join(root, first, second) for second in sorted(os.listdir(os.path.join(root, first)))]
        for clone in cands:
            if not os.path.isdir(os.path.join(clone, ".git")):
                continue
            url = git(clone, "config", "--get", "remote.origin.url") or ""
            m = re.search(r"[:/]([^/]+/[^/]+?)(?:\.git)?$", url)
            if m and m.group(1) not in out:
                out[m.group(1)] = clone
    return out


class Carriage(object):
    def __init__(self, estate_dir):
        self.dirs = remote_map(estate_dir)
        self.missing = []
        self._refs = {}

    def ref(self, clone):
        if clone not in self._refs:
            self._refs[clone] = (git(clone, "for-each-ref", "--format=%(refname)",
                                     "refs/remotes/origin/HEAD", "refs/remotes/origin/main",
                                     "refs/remotes/origin/master") or "").split("\n")[0]
        return self._refs[clone]

    def counts(self, repo):
        clone = self.dirs.get(repo)
        if clone is None:
            self.missing.append(repo)
            return None, None
        ref = self.ref(clone)
        if not ref:
            return None, None
        args = ["grep", "-i", "-c"]
        for p in CARRIAGE_PATTERNS:
            args += ["-e", p]
        out = git(clone, *(args + [ref])) or ""
        files, hits = 0, 0
        for line in out.split("\n"):
            if not line:
                continue
            files += 1
            hits += int(line.rsplit(":", 1)[-1])
        return files, hits


# ---------------------------------------------------------------- FIGURES

def cell_figures(root, ctx):
    out, skips = [], []
    pins = ctx["pins"]
    pm = pin_map(pins)
    nrepos, npaths = len(pins["repos"]), len(pm)
    claims = [("STATUS.md", "%d repositories, %d paths" % (nrepos, npaths)),
              ("REFERENCES.md", "%d repositories, %d paths" % (nrepos, npaths)),
              ("CITATION.bib", "Pins %d repositories and %d paths" % (nrepos, npaths))]
    for name, needle in claims:
        if needle not in (read(root, name) or ""):
            out.append("FIGURES: %s does not print the pin totals it should (\"%s\")" % (name, needle))
    if "11 offline cells" not in norm(read(root, "CITATION.bib") or "") or len(CELLS) != 11:
        out.append("FIGURES: the cell count reads %d, CITATION.bib states 11" % len(CELLS))
    conn = read(root, "CONNECTIONS.md") or ""
    if "%d files" % len(REQUIRED) not in conn:
        out.append("FIGURES: CONNECTIONS.md §1 does not print %d files for this record" % len(REQUIRED))
    conds = [r for r in rows_of(section(read(root, "CONDITIONS.md") or "", "| #"), "|") if r[0] != "#"]
    if len(conds) != 9 or "9 condition rows" not in (read(root, "CITATION.bib") or ""):
        out.append("FIGURES: CONDITIONS.md §2 has %d rows, the record states 9" % len(conds))
    bib = read(root, "CITATION.bib") or ""
    if bib.count("@misc{") != 8:
        out.append("FIGURES: CITATION.bib has %d entries, the record set carries 8" % bib.count("@misc{"))

    lattice = ("aevov/Afolabi-LBM-170T-Lattice", "aevov/Afolabi-LBM-170Q-Lattice",
               "aevov/Afolabi-LBM-170Qi-Lattice", "aevov/Afolabi-LBM-170S-Lattice")
    path = "src/mandate/tian-ming.ts"
    digests = {pm.get((r, path), {}).get("sha256") for r in lattice}
    if len(digests) != 1 or None in digests:
        out.append("FIGURES: %s does not carry one digest across the four lattices (read: %s)"
                   % (path, ", ".join(sorted(str(d)[:12] for d in digests))))
    else:
        d = list(digests)[0]
        if "`%s`" % d[:12] not in conn:
            out.append("FIGURES: CONNECTIONS.md §3 does not print the shared lattice digest %s" % d[:12])
        if fmt(pm[(lattice[0], path)]["bytes"]) not in conn:
            out.append("FIGURES: CONNECTIONS.md §3 omits the module byte length %s"
                       % fmt(pm[(lattice[0], path)]["bytes"]))
    cr = rows_of(section(conn, "## 2."), "| `")
    if ctx.get("carriage") is None:
        skips.append("FIGURES: %d carriage rows ungraded offline; --estate re-reads each with git grep" % len(cr))
    else:
        car = ctx["carriage"]
        for row in cr:
            if len(row) < 4:
                continue
            repo = row[0].strip("`")
            if repo.endswith("monograph PDF"):
                continue
            files, hits = car.counts(repo)
            if files is None:
                skips.append("FIGURES: %s is not cloned under the estate dir, its carriage row is ungraded" % repo)
                continue
            if str(files) != row[2] or str(hits) != row[3]:
                out.append("FIGURES: CONNECTIONS.md §2 prints %s files / %s hits for %s, the clone reads %d / %d"
                           % (row[2], row[3], repo, files, hits))
        zero = ("aevov/sapienta-haven", "aevov/opensi", "aevov/brain-to-brain-interface")
        for repo in zero:
            files, hits = car.counts(repo)
            if files is None:
                continue
            if files != 0:
                out.append("FIGURES: CONNECTIONS.md §2 states %s names the concept in 0 files, the clone reads %d"
                           % (repo, files))
        flagship = car.dirs.get("aevov/afolabi-unified-framework")
        if flagship:
            hits = git(flagship, "grep", "-i", "-c", "-e", "mandate", "-e", "heaven", "-e", "天命",
                       car.ref(flagship), "--", "README.md") or ""
            if hits.strip():
                out.append("FIGURES: the flagship README now names the concept, which CONNECTIONS.md §2 states it does not")
        if car.missing:
            skips.append("FIGURES: no clone for %s" % ", ".join(sorted(set(car.missing))))
    ctx["figures"] = {"pins": npaths, "carriage_rows": len(cr)}
    return out, skips


# ---------------------------------------------------------------- CJK

def cell_cjk(root, ctx):
    out, skips = [], []
    est = ctx["est"]
    body = "".join(read(root, n) or "" for n in PROSE + ("LICENSE", "CITATION.bib"))
    printed = set(re.findall("[一-鿿]", body))
    wanted = set("".join(CJK_TERMS))
    for ch in sorted(wanted - printed):
        out.append("CJK: the record no longer prints %s, a form the carrier blobs and this record carry" % ch)
    for ch in sorted(printed - wanted):
        out.append("CJK: the record prints %s, which is outside the documented term list CJK_TERMS" % ch)
    if not printed:
        return ["CJK: the record prints no CJK character, so the carrier claim cannot be graded"], skips
    if est is None:
        skips.append("CJK: %d distinct characters ungraded offline; --estate reads the carrier blobs" % len(printed))
    else:
        carried = set()
        for repo, path in CJK_CARRIERS:
            text = est.text(repo, path)
            if text is None:
                out.append("CJK: carrier %s %s is unreadable at the pinned ref" % (repo, path))
                continue
            carried |= set(re.findall("[一-鿿]", text))
        orphans = sorted(printed - carried)
        if orphans:
            out.append("CJK: the record prints %s, which none of the four carrier blobs contains"
                       % " ".join(orphans))
        ctx["cjk"] = {"printed": len(printed), "carried": len(carried)}
        claims = {"pages": 3, "fallback_runs": 45, "fallback_positions": 59, "cjk": 0, "fontfile": 0,
                  "confidential": 3}
        data = est.blob(*MONO)
        if data is None:
            out.append("CJK: the pinned monograph blob is unreadable, its placeholder read cannot be graded")
        else:
            pdf = pdf_read(data)
            for key, want in claims.items():
                if pdf[key] != want:
                    out.append("CJK: the monograph stream read gives %s=%s, the record states %s"
                               % (key, pdf[key], want))
            ctx["pdf"] = pdf
            if "%s content streams" % claims["pages"] not in body and "3-page PDF" not in body:
                out.append("CJK: LINEAGE.md §4 does not state the 3 content streams the read returns")
            if fmt(claims["fallback_runs"]) not in body or fmt(claims["fallback_positions"]) not in body:
                out.append("CJK: the record does not print the 45 operands / 59 positions the stream read returns")
    return out, skips


# ---------------------------------------------------------------- LABELS

ALLOWED_LABELS = ("`declared`", "`implemented`", "`graded`", "`hypothesis`",
                  "`declared, not graded`", "`implemented, not graded`")


def cell_labels(root, ctx):
    out, skips = [], []
    est = ctx["est"]
    cond = read(root, "CONDITIONS.md") or ""
    rows = [r for r in rows_of(section(cond, "| #"), "|") if r and r[0] != "#"]
    if len(rows_of(section(cond, "## 1."), "| `")) != 5:
        out.append("LABELS: CONDITIONS.md §1 does not carry the five-row vocabulary table the record states")
    for row in rows:
        if len(row) < 5:
            out.append("LABELS: condition row %s is short, its label cannot be graded" % row[0])
            continue
        label = row[3]
        if label not in ALLOWED_LABELS:
            out.append("LABELS: condition %s carries %r, outside the estate vocabulary in `aevov/thermics` README.md:8-10"
                       % (row[0], label))
            continue
        earned = "check_mandate.py" in row[4] and any(c in row[4] for c in CELLS)
        if label == "`graded`" and not earned:
            out.append("LABELS: condition %s is labelled `graded` and names no cell of this checker" % row[0])
        if label != "`graded`" and earned:
            out.append("LABELS: condition %s is labelled %s but its instrument column names a cell of this checker"
                       % (row[0], label))
    doctrine = [r[0] for r in rows if len(r) > 3 and r[3] == "`graded`" and r[0] in ("1", "2", "3", "4", "5", "6", "7")]
    if doctrine:
        out.append("LABELS: rows %s grade mandate behaviour as `graded`; the record states none does"
                   % ", ".join(doctrine))
    body = "".join(read(root, n) or "" for n in PROSE) + (read(root, "LICENSE") or "") + (read(root, "CITATION.bib") or "")
    for word in FORBIDDEN_LABELS:
        hits = len(re.findall(r"\b%s\b" % word, body, re.I))
        if hits:
            out.append("LABELS: the record uses the stronger status word %r %d times" % (word, hits))
    if est is None:
        skips.append("LABELS: the vocabulary's published source is ungraded offline; --estate reads thermics and sapienta")
    else:
        th = est.text("aevov/thermics", "README.md") or ""
        thlines = th.split("\n")
        vocab = norm(" ".join(thlines[7:10]))
        missing = [w for w in LABEL_VOCAB if "`%s`" % w not in vocab]
        if missing:
            out.append("LABELS: thermics README.md:8-10 no longer defines %s" % ", ".join(missing))
        sap = est.text("aevov/sapienta-haven", "check_sapienta.py") or ""
        line52 = sap.split("\n")[51] if len(sap.split("\n")) > 51 else ""
        if not line52.startswith("LABELS = ") or not all(w in line52 for w in LABEL_VOCAB):
            out.append("LABELS: check_sapienta.py:52 is not the accepted-value row this record cites (reads %r)"
                       % line52[:60])
    ctx["labels"] = {"rows": len(rows)}
    return out, skips


# ---------------------------------------------------------------- RUNG

RUNG_CLONES = ("aevov/thermics", "aevov/Afolabi-LMM-Base", "aevov/ten-commandments-of-intelligence",
               "aevov/cultural-structural-resonance", "aevov/physics-of-intelligence",
               "aevov/Afolabi-LBM-170T-Lattice", "aevov/Afolabi-LBM-170S-Lattice")


def cell_rung(root, ctx):
    out, skips = [], []
    for name in PROSE:
        text = read(root, name) or ""
        for line in text.split("\n"):
            if "rung" in line.lower():
                low = line.lower()
                if not any(k in low for k in ("no ", "not ", "none", "absence", "does not")):
                    out.append("RUNG: %s assigns or discusses a rung in a line that states no absence: %s"
                               % (name, line[:80]))
    if "a rung or a class" not in (read(root, "README.md") or ""):
        out.append("RUNG: README.md §2 no longer states that no rung or class is assigned")
    car = ctx.get("carriage")
    if car is None:
        skips.append("RUNG: the estate-wide rung pattern is ungraded offline; --estate greps %d clones"
                     % len(RUNG_CLONES))
    else:
        for repo in RUNG_CLONES:
            lines = rung_lines(car, repo)
            if lines is None:
                continue
            if lines:
                out.append("RUNG: %s carries %d line(s) matching mandate.*rung|mandate.*class, the record states 0 estate-wide"
                           % (repo, lines))
        est = ctx["est"]
        if est is not None:
            th = est.text("aevov/thermics", "CONDITIONS.md")
            if th is None:
                out.append("RUNG: thermics CONDITIONS.md is unreadable, its mandate absence cannot be graded")
            elif re.findall("mandate", th, re.I):
                out.append("RUNG: thermics CONDITIONS.md now names the mandate %d times; CONDITIONS.md §4 states 0"
                           % len(re.findall("mandate", th, re.I)))
    return out, skips


def rung_lines(car, repo):
    clone = car.dirs.get(repo)
    if clone is None:
        car.missing.append(repo)
        return None
    ref = car.ref(clone)
    if not ref:
        return None
    out = git(clone, "grep", "-iEn", "mandate.*rung|mandate.*class", ref) or ""
    return len([l for l in out.split("\n") if l])


# ---------------------------------------------------------------- TRADITION

TRAD_TERMS = ("mandate-of-heaven formulation", "five constant virtues", "celestial rank names", "five-phase cycle")
TRAD_SHARED = ("Where a tradition's concept is used as a technical term, the term is the author's formalisation "
               "and the concept belongs to the tradition")
LMM_TERMS = ("Igi Àgbàyé", "Gaia-Agbaye", "Mandate of Heaven", "Khristori")


def cell_tradition(root, ctx):
    out, skips = [], []
    est = ctx["est"]
    lic = read(root, "LICENSE") or ""
    five = licence_section(lic, "5. MATERIAL ABOUT TRADITIONS")
    flat = norm_keep(five)
    for term in TRAD_TERMS:
        if term not in flat:
            out.append("TRADITION: LICENSE §5 does not name %r among the terms it declines to own" % term)
    if TRAD_SHARED not in norm_keep(five):
        out.append("TRADITION: LICENSE §5 does not repeat the clause sentence published at thermics LICENSE:56-62")
    if "5. MATERIAL ABOUT TRADITIONS" not in five:
        out.append("TRADITION: LICENSE §5 is not headed as the thermics clause it restates")
    three = licence_section(lic, "3. MECHANISMS")
    if "NOT LICENSED BY THIS REPOSITORY" not in three:
        out.append("TRADITION: LICENSE §3 no longer states that the mechanisms are unlicensed here")
    quoted = "The concept and the priority are public; the mechanism is licensed."
    if quoted not in norm_keep(three):
        out.append("TRADITION: LICENSE §3 does not carry the thermics README.md:92 sentence it quotes")
    if "The designation is licensable; no instrument read is claimed by it." not in lic:
        out.append("TRADITION: LICENSE does not state the sentence that bounds the licensed subject")
    if est is None:
        skips.append("TRADITION: the two source licences and the quoted sentence are ungraded offline; --estate reads them")
    else:
        th = est.text("aevov/thermics", "README.md")
        if th is None:
            out.append("TRADITION: thermics README.md unreadable, the quoted sentence cannot be graded")
        elif quoted not in th.split("\n")[91]:
            out.append("TRADITION: thermics README.md:92 does not carry the sentence LICENSE §3 quotes")
        thl = est.text("aevov/thermics", "LICENSE") or ""
        if TRAD_SHARED not in norm_keep(thl):
            out.append("TRADITION: the shared clause sentence is no longer in the thermics LICENSE blob")
        lm = est.text("aevov/Afolabi-LMM-Base", "LICENSE") or ""
        block = "\n".join(lm.split("\n")[83:95])
        absent = [t for t in LMM_TERMS if t not in block]
        if absent:
            out.append("TRADITION: lmm LICENSE §5 no longer names %s, which LINEAGE.md §3 states it does"
                       % ", ".join(absent))
        lmc = est.text("aevov/Afolabi-LMM-Base", "README.md") or ""
        if "Mandate of Heaven" not in "\n".join(lmc.split("\n")[283:284] + lmc.split("\n")[343:344]):
            out.append("TRADITION: lmm README.md:284 or :344 no longer names the layer this record cites")
    return out, skips


def norm_keep(text):
    return re.sub(r"\s+", " ", text)


def licence_section(text, prefix):
    lines = text.split("\n")
    try:
        start = next(i for i, l in enumerate(lines) if l.startswith(prefix))
    except StopIteration:
        return ""
    end = len(lines)
    for i in range(start + 1, len(lines)):
        if re.match(r"\d+\. [A-Z]", lines[i]):
            end = i
            break
    return "\n".join(lines[start:end])


# ------------------------------------------------- printed-locator coverage
# The record's own locators are graded too: a line number in the prose that the anchor table does not read, or a
# citation the table has stopped covering, is a finding. This runs without any clone.

FILE_RX = r"(?:[A-Za-z0-9_.@/-]*[A-Za-z0-9_-]+\.(?:ts|md|py|txt|pdf|json|bib|html)|LICENSE|CITATION\.bib)"
LOC_RX = r"(?<![\d:])\:(\d+)(?:-(\d+))?((?:\s*,\s*\d+(?:-\d+)?)*)"
SCAN_RX = re.compile(FILE_RX + r"|" + LOC_RX)


def printed_intervals(body):
    """basename -> the (lo, hi) spans the prose cites for it. A bare ':NN' belongs to the last file named."""
    out = {}
    cur = None
    for line in body.split("\n"):
        for m in re.finditer(SCAN_RX, line):
            tok = m.group(0)
            if not tok.startswith(":"):
                cur = tok.split("/")[-1]
                continue
            if cur is None:
                continue
            spans = [(int(m.group(1)), int(m.group(2) or m.group(1)))]
            for part in re.findall(r"(\d+)(?:\s*-\s*(\d+))?", m.group(3) or ""):
                spans.append((int(part[0]), int(part[1] or part[0])))
            out.setdefault(cur, []).extend(spans)
    return out


def covered(spans, lo, hi):
    if not any(a <= hi and lo <= b for a, b in spans):
        return False
    return any(a <= lo <= b for a, b in spans) or any(a <= hi <= b for a, b in spans)


def cell_locator_coverage(root, ctx):
    out = []
    body = "\n".join(read(root, n) or "" for n in PROSE + ("LICENSE",))
    printed = printed_intervals(body)
    for repo, path, mode, spec, needles, claim in ANCHORS:
        if mode == "pdf":
            continue
        base = path.split("/")[-1]
        spans = printed.get(base) or printed.get(path)
        lo, hi = (spec, spec) if mode == "line" else spec
        if not spans:
            out.append("ANCHORS: no record file cites a line of %s, which the table grades for %s" % (base, claim))
        elif not covered(spans, lo, hi):
            out.append("ANCHORS: the table grades %s:%d-%d for %s, the record cites it at %s"
                       % (base, lo, hi, claim, ", ".join("%d-%d" % s for s in sorted(set(spans)))))
    return out


# ---------------------------------------------------------------- DATES

def cell_dates(root, ctx):
    out, skips = [], []
    est = ctx["est"]
    pm = pin_map(ctx["pins"])
    stamps = {utc_of(f["written_at"]): f for f in pm.values()}
    shas = {(f["writer"] or "")[:7] for f in pm.values()}
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    date_rx = re.compile(r"\d{4}-\d{2}-\d{2}(?:[ T]\d{2}:\d{2}:\d{2}Z)?")
    seen = set()
    for name in PROSE + ("LICENSE", "CITATION.bib"):
        text = read(root, name) or ""
        for m in date_rx.finditer(text):
            tok = m.group(0)
            seen.add((name, tok))
            day = tok[:10]
            try:
                datetime.strptime(day, "%Y-%m-%d")
            except ValueError:
                out.append("DATES: %s prints the malformed date %r" % (name, tok))
                continue
            if day > today:
                out.append("DATES: %s prints %s, later than the read of this record (%s)" % (name, tok, today))
            if tok.endswith("Z") and " " in tok and tok not in stamps:
                out.append("DATES: %s prints the commit stamp %r, which no pin in pins.json converts to" % (name, tok))
    if not {"2026-12-30"} <= {d for _, d in seen}:
        out.append("DATES: the designation date 2026-12-30 is not printed in the record set")
    for name in ("README.md", "LICENSE", "CITATION.bib", "STATUS.md"):
        if "2026-12-30" not in (read(root, name) or ""):
            out.append("DATES: %s does not carry the designation date" % name)

    lin = read(root, "LINEAGE.md") or ""
    rows = rows_of(section(lin, "## 1."), "| 2026")
    prev = None
    for row in rows:
        lead = row[0].strip()
        m = re.match(r"(\d{4}-\d{2}-\d{2})(?: (\d{2}:\d{2}:\d{2}))?(Z)?", lead)
        if not m:
            out.append("DATES: LINEAGE.md row %r does not lead with a date" % lead[:40])
            continue
        key = m.group(1) + " " + (m.group(2) or "00:00:00")
        stamped = m.group(2) is not None
        if prev and key < prev:
            out.append("DATES: LINEAGE.md chain is not monotonic, %s follows %s" % (key, prev))
        prev = key
        named = re.findall(r"`([0-9a-f]{7})`", " ".join(row))
        if not named:
            continue
        hits = [f for w in named for f in pm.values() if (f["writer"] or "")[:7] == w]
        if not hits:
            out.append("DATES: LINEAGE.md names commit %s, which pins.json does not carry" % named[0])
            continue
        if stamped and m.group(3):
            if key + "Z" not in stamps:
                out.append("DATES: LINEAGE.md row %s is not the UTC form of any pin (commit %s)" % (lead, named[0]))
        elif not any(k[:10] == m.group(1) for k in stamps):
            out.append("DATES: LINEAGE.md row %s carries commit %s, whose pins date is %s"
                       % (lead, named[0], ", ".join(sorted({utc_of(f["written_at"])[:10] for f in hits}))))
        for sha in named:
            if sha not in shas:
                out.append("DATES: LINEAGE.md prints commit %s, absent from pins.json" % sha)
    if est is None:
        skips.append("DATES: the thermics anchor-register date is ungraded offline; --estate reads the file")
    else:
        th = est.text("aevov/thermics", "CONDITIONS.md") or ""
        if "14 December 2026" not in th:
            out.append("DATES: thermics CONDITIONS.md no longer states the 14 December 2026 anchor reads LICENSE §4 cites")
    ctx["dates"] = {"tokens": len(seen), "lineage_rows": len(rows)}
    return out, skips


# ---------------------------------------------------------------- PATHS

LOCAL_RX = re.compile(r"(/home/|/Users/|[A-Za-z]:\\\\|/mnt/|/private/var/|expanduser|~/)")


def cell_paths(root, ctx):
    out, hits = [], 0
    for name in REQUIRED:
        if name == CHECKER:
            continue
        text = read(root, name)
        if text is None:
            continue
        for m in LOCAL_RX.finditer(text):
            hits += 1
            out.append("PATHS: %s prints the machine-local token %r at offset %d" % (name, m.group(0), m.start()))
    ctx["paths"] = {"scanned": len(REQUIRED) - 1, "tokens": hits}
    return out, []


# ---------------------------------------------------------------- runner

CELL_FUNCS = (("FILES", cell_files), ("PINS", cell_pins), ("ANCHORS", cell_anchors), ("ROUTES", cell_routes),
              ("FIGURES", cell_figures), ("CJK", cell_cjk), ("LABELS", cell_labels), ("RUNG", cell_rung),
              ("TRADITION", cell_tradition), ("DATES", cell_dates), ("PATHS", cell_paths))


def make_ctx(root, pins, estate_dir=None, served=False):
    ctx = {"pins": pins, "est": None, "carriage": None, "served": served}
    if estate_dir:
        ctx["est"] = Estate(estate_dir, pins)
        ctx["carriage"] = Carriage(estate_dir)
    return ctx


def run(root, ctx):
    findings, skips = [], []
    findings += cell_locator_coverage(root, ctx)
    for name, fn_ in CELL_FUNCS:
        f, s = fn_(root, ctx)
        for item in f:
            if not item.startswith(name + ":"):
                raise SystemExit("cell %s emitted a finding that does not name itself: %s" % (name, item))
        findings += f
        skips += s
    counts = {}
    for cell, key in COUNTER_KEYS.items():
        if key and key in ctx:
            counts[cell] = ctx[key]
    return findings, skips, counts


COUNTER_KEYS = {"FILES": "files", "PINS": "pins_rows", "ANCHORS": "anchors", "ROUTES": "routes",
                "FIGURES": "figures", "CJK": "cjk", "LABELS": "labels", "RUNG": None, "TRADITION": None,
                "DATES": "dates", "PATHS": "paths"}


def manifest(root):
    rows = []
    for name in sorted(os.listdir(root)):
        path = os.path.join(root, name)
        if not os.path.isfile(path) or name.startswith("."):
            continue
        data = io.open(path, encoding="utf-8").read() if not name.endswith((".pdf", ".png")) else ""
        rows.append((name, os.path.getsize(path), sha256_file(path)[:12], data.count("\n") + 1))
    return rows


# ---------------------------------------------------------------- selftest

def replace_once(text, old, new):
    if old not in text:
        raise KeyError("mutant target absent: %r" % old[:60])
    return text.replace(old, new, 1)


def in_row(text, needle, new):
    lines = text.split("\n")
    for i, line in enumerate(lines):
        if needle in line:
            lines[i] = new
            return "\n".join(lines)
    raise KeyError("no row carrying %r" % needle[:50])


def delete_row(text, needle):
    lines = text.split("\n")
    for i, line in enumerate(lines):
        if needle in line:
            return "\n".join(lines[:i] + lines[i + 1:])
    raise KeyError("no row carrying %r" % needle[:50])


REMOVE = object()

MUTANTS = (
    ("FILES", "gen_references.py", REMOVE, "is required and absent", ()),
    ("FILES", "__extra__.md", None, "is on disk and not in the required record set", ()),
    ("FILES", "README.md", lambda t: delete_row(t, "| `MANDATE.md` | the governance record"),
     "is on disk and not in the README.md §3 record set table", ()),
    ("PINS", "REFERENCES.md",
        lambda t: t.replace("| 9,391 | `0f16fd1b9757` |", "| 9,400 | `0f16fd1b9757` |", 1),
     "prints 9,400 bytes", ()),
    ("ANCHORS", "MANDATE.md", lambda t: replace_once(t, "(`:113`,", "(`:114`,"),
     "the table grades", ()),
    ("ROUTES", "REFERENCES.md", lambda t: replace_once(t, "](https://github.com/aevov/thermics/blob/main/README.md)",
        "](http://github.com/aevov/thermics/blob/main/README.md)"),
     "non-HTTPS route", ()),
    ("FIGURES", "CONDITIONS.md", lambda t: delete_row(t, "| 7 | The framework derives"),
     "has 8 rows", ()),
    ("CJK", "MANDATE.md", lambda t: replace_once(t, "| zhuhou | 諸侯 |", "| zhuhou | 者后 |"),
     "outside the documented term list", ()),
    ("LABELS", "CONDITIONS.md", lambda t: in_row(t, "| 5 | Revocation is physical",
        "| 5 | Revocation is physical (R < 0.6, Z_M reflection) | monograph p.1 §1 and p.2 §4 | `validated` | "
        "`Z_M` occurs 0 times in any lattice `src/` |"),
     "outside the estate vocabulary", ()),
    ("RUNG", "README.md", lambda t: replace_once(t, "It does not assign the concept to a rung or a class; no estate register assigns one, and the",
        "It assigns the concept to a rung and a class; the estate register carries one, and the"),
     "no longer states that no rung or class is assigned", ()),
    ("TRADITION", "LICENSE", lambda t: replace_once(t, 'estate\'s published\nposition on the split is stated at `aevov/thermics` `README.md:92`: "The concept and the priority are public; the\nmechanism is licensed."',
        'estate\'s published\nposition on the split is stated at `aevov/thermics` `README.md:92`.'),
     "does not carry the thermics README.md:92 sentence", ()),
    ("DATES", "STATUS.md",
        lambda t: replace_once(t, "| 2026-12-30 | any rewrite of the PDF in `auf-papers` |",
                               "| 2027-01-15 | any rewrite of the PDF in `auf-papers` |"),
     "later than the read of this record", ()),
    ("DATES", "LINEAGE.md", lambda t: replace_once(t, "| 2026-05-31 15:40:49Z | the same module reaches", "| 2026-05-30 15:40:49Z | the same module reaches"),
     "chain is not monotonic", ()),
    ("PATHS", "README.md", lambda t: replace_once(t, "## 5. Reading order", "## 5. Reading order\n\nBuilt in /home/developer/scratch and mirrored from ~/tmp."),
     "machine-local token", ()),
)



def selftest(root, pins):
    failures = []
    for cell, name, mutate, phrase, collateral in MUTANTS:
        tmp = tempfile.mkdtemp(prefix="mandate-mut-")
        try:
            for src in sorted(os.listdir(root)):
                if os.path.isfile(os.path.join(root, src)) and not src.startswith("."):
                    shutil.copy2(os.path.join(root, src), os.path.join(tmp, src))
            if mutate is None:
                io.open(os.path.join(tmp, name), "w", encoding="utf-8").write("scratch\n")
            elif mutate is REMOVE:
                if not os.path.isfile(os.path.join(tmp, name)):
                    failures.append("%s: %s is absent, the mutant cannot be applied" % (cell, name))
                    continue
                os.remove(os.path.join(tmp, name))
            else:
                path = os.path.join(tmp, name)
                if not os.path.isfile(path):
                    failures.append("%s: %s is absent, the mutant cannot be applied" % (cell, name))
                    continue
                text = io.open(path, encoding="utf-8").read()
                io.open(path, "w", encoding="utf-8").write(mutate(text))
            findings, _skips, _counts = run(tmp, make_ctx(tmp, pins))
            own = [f for f in findings if f.startswith(cell + ":")]
            other = [f for f in findings if not f.startswith(cell + ":")]
            if not any(phrase in f for f in own):
                failures.append("%s: the injected edit in %s produced no finding naming it — %s"
                                % (cell, name, "; ".join(own[:2]) or "no findings at all"))
            leaked = sorted({f.split(":")[0] for f in other} - set(collateral))
            if leaked:
                failures.append("%s: the injected edit in %s also fired %s (%s)"
                                % (cell, name, ", ".join(leaked), other[0][:110]))
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
    silent = [c for c in CELLS if not any(m[0] == c for m in MUTANTS)]
    if silent:
        failures.append("selftest: no injected edit covers %s" % ", ".join(silent))
    return failures


# ---------------------------------------------------------------- main

def main(argv):
    import argparse
    ap = argparse.ArgumentParser(prog=CHECKER)
    ap.add_argument("--root", default=HERE)
    ap.add_argument("--estate", default=None)
    ap.add_argument("--pins", default=None)
    ap.add_argument("--served", action="store_true")
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--manifest", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(argv)
    root = a.root
    pins_path = os.path.join(root, "pins.json")
    if not os.path.isfile(pins_path):
        print("FAIL pins.json is absent; run python3 -I pins.py --estate DIR --out pins.json")
        return 1
    pins = json.load(io.open(pins_path, encoding="utf-8"))
    if a.manifest:
        for name, size, digest, lines in manifest(root):
            print("MANIFEST %s %s B %s %d lines" % (name, fmt(size), digest, lines))
        return 0
    if a.selftest:
        bad = selftest(root, pins)
        for b in bad:
            print("SELFTEST FAIL %s" % b)
        print("SELFTEST cells=%d mutants=%d failures=%d" % (len(CELLS), len(MUTANTS), len(bad)))
        return 1 if bad else 0
    ctx = make_ctx(root, pins, a.estate, a.served)
    findings, skips, counts = run(root, ctx)
    if a.pins:
        f, s = cell_pins_refresh(root, ctx, a.pins)
        findings += f
        skips += s
    for name in CELLS:
        own = [f for f in findings if f.startswith(name + ":")]
        skip = [s for s in skips if s.startswith(name + ":")]
        verdict = "PASS" if not own else "FAIL"
        counters = counts.get(name)
        if isinstance(counters, dict):
            extra = " ".join("%s=%s" % (k, v) for k, v in sorted(counters.items()))
        else:
            extra = "n=%s" % counters if counters is not None else ""
        print("%-9s %s findings=%d skips=%d %s" % (name, verdict, len(own), len(skip), extra))
        for f in own:
            print("    " + f)
        for s in skip:
            print("    skip: " + s)
    if a.strict and skips:
        for s in skips:
            print("STRICT %s" % s)
        findings += skips
    print("CELLS %d of %d, findings=%d, skips=%d, estate=%s, served=%s"
          % (len(CELLS) - len({f.split(":")[0] for f in findings}), len(CELLS), len(findings), len(skips),
             "yes" if a.estate else "no", "yes" if a.served else "no"))
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
