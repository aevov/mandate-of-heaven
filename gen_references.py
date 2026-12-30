#!/usr/bin/env python3
"""Write the REFERENCES.md route table from pins.json. Run from the repository root.

usage: python3 -I /path/to/gen_references.py <pins.json> <out.md>
"""
import json
import sys

pins = json.load(open(sys.argv[1], encoding="utf-8"))
out = sys.argv[2]

rows = []
for r in pins["repos"]:
    repo = r["repo"]
    for path, f in (r.get("files") or {}).items():
        if f.get("absent"):
            rows.append((repo, path, "absent at the pinned ref", "", "", "", "", ""))
            continue
        branch = (r.get("ref") or "").replace("origin/", "")
        route = "https://github.com/%s/blob/%s/%s" % (repo, branch, path)
        raw = "https://raw.githubusercontent.com/%s/%s/%s" % (repo, branch, path)
        rows.append((repo, path, "`%s`" % (f["writer"] or "")[:7], f["written_at"], "{:,}".format(f["bytes"]),
                     "`%s`" % f["sha256"][:12], route, raw))

head = """# REFERENCES — the route table

One row per file this repository cites, written from `pins.json` by `gen_references.py`; the columns are the values
`pins.py` read at `origin/<default ref>` after a fetch, not values typed from memory. The blob at the writer commit is the record; the GitHub route is where
those bytes are published. Every `sha256` column is the first 12 hex characters of the SHA-256 of the file as
`git show <ref>:<path>` returned it after a fetch.
"""
body = ["", "Pinned through `%s`, %d repositories, %d paths." % (pins["read_via"], len(pins["repos"]), len(rows)), ""]
lines = ["| Repository | Path | Writer commit | Written at | Bytes | SHA-256 (first 12) | Route |", "|---|---|---|---|---|---|---|"]
for repo, path, w, when, by, sha, route, raw in rows:
    lines.append("| `%s` | `%s` | %s | %s | %s | %s | [%s](%s) |" % (repo, path, w, when, by, sha, "blob", route))
tail = """
Two routes are used beyond the blob table. The rendered monograph page served by the auf-library Space,
`https://wpwakanda-auf-library.static.hf.space/doc/mandate-of-heaven-governance-and-scale-ladder-paper.html`, is read
by `check_mandate.py --served` only to confirm the document is published and carries no CJK; the record's figures come
from the pinned blob, not from the page. The Space listing at
`https://huggingface.co/api/spaces?author=wpwakanda&limit=1000` is read the same way for the carriage census in
`CONNECTIONS.md` §4.

`check_mandate.py` grades the byte length, the digest and the writer commit in every row above against `pins.json`,
and `--pins DIR` re-runs `pins.py` against a directory of clones and reports any row whose pin has moved.
"""
text = head + "\n".join(body) + "\n".join(lines) + "\n" + tail
open(out, "w", encoding="utf-8").write(text)
print("wrote", out, len(rows), "rows")
