#!/usr/bin/env python3
"""Read the pin table this record cites: for each estate repository the Mandate of Heaven record names, the commit
that last wrote each path, plus that path's byte length and SHA-256 at that commit.

This is the instrument that generated the committed `pins.json`, carried here so a reader can re-derive
`CONNECTIONS.md` §2 and `REFERENCES.md` instead of trusting them. Pins are read from `origin/<default ref>` after a
fetch, not from a working tree: several of these clones are shared between lanes and carry uncommitted paths, and a
citation has to name published bytes. The ref comes from `refs/remotes/origin/HEAD`, because these repositories carry
both `main` and `master` and the cited records are not on the same branch in both.

usage: python3 -I pins.py --estate DIR [--out pins.json]   # DIR holds one clone per row of TARGETS
"""
import hashlib
import json
import os
import subprocess
import sys

# repo full name -> (local clone directory under the estate root, [paths to pin])
TARGETS = [
    ("aevov/auf-papers", "auf-papers", [
        "papers-2026-10-12/mandate-of-heaven-governance-and-scale-ladder-paper.pdf",
        "papers-2026-10-12/PAPER-MANIFEST.md",
    ]),
    ("aevov/Afolabi-LBM-170T-Lattice", "lbm-substrate/Afolabi-LBM-170T-Lattice", [
        "README.md",
        "src/mandate/tian-ming.ts",
        "src/mandate/celestial-hierarchy.ts",
        "src/mandate/virtue-engine.ts",
        "src/mandate/index.ts",
        "src/wu-xing/five-phases.ts",
        "src/lattice/kuramoto.ts",
    ]),
    ("aevov/Afolabi-LBM-170Q-Lattice", "lbm-substrate/Afolabi-LBM-170Q-Lattice", ["src/mandate/tian-ming.ts"]),
    ("aevov/Afolabi-LBM-170Qi-Lattice", "lbm-substrate/Afolabi-LBM-170Qi-Lattice", ["src/mandate/tian-ming.ts"]),
    ("aevov/Afolabi-LBM-170S-Lattice", "lbm-substrate/Afolabi-LBM-170S-Lattice", [
        "src/mandate/tian-ming.ts",
        "src/protocols/registry.ts",
    ]),
    ("aevov/Afolabi-LBM-170B-Lattice", "lbm-substrate/Afolabi-LBM-170B-Lattice", [
        "neuro-cognitive-stack/neuro-cognition.md",
    ]),
    ("aevov/thermics", "thermics-repo", ["README.md", "CONDITIONS.md", "PATHWAY.md", "LICENSE"]),
    ("aevov/ten-commandments-of-intelligence", "commandments-repo", ["docs/laws-of-sentience-and-sapience.txt"]),
    ("aevov/Afolabi-LMM-Base", "lmm-repo", ["README.md", "LICENSE"]),
    ("aevov/physics-of-intelligence", "physics-of-intelligence", [
        "delineations/04-quantum-resonance-sentience-continuum.md",
        "delineations/05-october-2024-public-intent-record.md",
    ]),
    ("aevov/sapienta-haven", "sapienta-repo", ["check_sapienta.py"]),
]


def git(clone, *args, binary=False):
    rc = subprocess.run(["git", "--no-optional-locks", "-C", clone] + list(args), capture_output=True)
    if rc.returncode != 0:
        return None
    return rc.stdout if binary else rc.stdout.decode("utf-8", "replace").strip()


def default_ref(clone):
    """The repository's own default branch, read from origin/HEAD. Several estate repos carry both main and master
    and the records live on one of them, so a hardcoded list would silently pin the wrong tree.
    """
    head = git(clone, "symbolic-ref", "--quiet", "refs/remotes/origin/HEAD")
    if head:
        return head.replace("refs/remotes/", "")
    for cand in ("origin/main", "origin/master"):
        if git(clone, "rev-parse", "--verify", "-q", cand) is not None:
            return cand
    return None


def main():
    estate = None
    out = None
    args = sys.argv[1:]
    i = 0
    while i < len(args):
        if args[i] in ("--estate", "--out"):
            i += 1
            if i >= len(args):
                sys.stderr.write("%s takes a value\n" % args[i - 1])
                return 2
            if args[i - 1] == "--estate":
                estate = args[i]
            else:
                out = args[i]
        elif args[i] in ("-h", "--help"):
            sys.stdout.write(__doc__)
            return 0
        else:
            sys.stderr.write("unknown argument %s\n" % args[i])
            return 2
        i += 1
    estate = estate or os.environ.get("ESTATE_DIR")
    if not estate:
        sys.stderr.write("name the directory that holds the clones with --estate DIR or ESTATE_DIR\n")
        return 2
    rows = []
    for repo, clone_dir, paths in TARGETS:
        clone = os.path.join(estate, clone_dir)
        entry = {"repo": repo, "clone": clone_dir, "exists": os.path.isdir(os.path.join(clone, ".git"))}
        if not entry["exists"]:
            rows.append(entry)
            continue
        git(clone, "fetch", "--quiet", "origin")
        ref = default_ref(clone)
        entry["ref"] = ref
        entry["tip"] = git(clone, "rev-parse", ref) if ref else None
        entry["files"] = {}
        for p in paths:
            blob = git(clone, "show", "%s:%s" % (ref, p), binary=True)
            if blob is None:
                entry["files"][p] = {"absent": True}
                continue
            writer = git(clone, "log", "-1", "--format=%H", ref, "--", p)
            stamp = git(clone, "log", "-1", "--format=%cI", ref, "--", p)
            entry["files"][p] = {
                "writer": writer,
                "written_at": stamp,
                "bytes": len(blob),
                "sha256": hashlib.sha256(blob).hexdigest(),
            }
        rows.append(entry)
    text = json.dumps({"read_via": "git show <origin ref> after fetch", "repos": rows}, indent=1, sort_keys=False)
    if out:
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    sys.stdout.write(text + "\n")


if __name__ == "__main__":
    main()
