"""Apply an update file to a copy of sds.json, changing only rows that are safe to change.

Usage:
    python combine.py CURRENT.json UPDATE.json OUT.json [--sets-only]

CURRENT.json is the table as it stands (for example your latest sds.json).
UPDATE.json is the file from this folder's pull request (or any file in the same format).
OUT.json is written new; neither input is changed.

A row is changed only when
  - it is Open in CURRENT and Yes, All or No in UPDATE (with --sets-only, No is skipped), or
  - it is Yes in CURRENT and All in UPDATE, and every set already in CURRENT is kept.
Anything else that differs is listed for you to decide and left as it is.
Every other byte of CURRENT is copied unchanged.
"""

import json
import re
import sys
from collections import Counter

ROW = re.compile(r'^("SDS\([^"]*\)"): \{.*?^\}', re.MULTILINE | re.DOTALL)


def block(key, row):
    """One row in the layout sds.json already uses."""
    out = [f"{json.dumps(key)}: {{", f'    "status": {json.dumps(row["status"])},']
    more = "sets" in row or "G_rep" in row
    out.append(f'    "comment": {json.dumps(row["comment"])}' + ("," if more else ""))
    if "G_rep" in row:
        out.append(
            f'    "G_rep": {json.dumps(row["G_rep"])}' + ("," if "sets" in row else "")
        )
    if "sets" in row:
        sets = ",\n".join("        " + json.dumps(s) for s in row["sets"])
        out += ['    "sets": [', sets, "    ]"]
    return "\n".join(out + ["}"])


def decide(old, new, sets_only):
    """Return 'take', 'keep' or a reason the row is left for you to look at."""
    a, b = old["status"], new["status"]
    if a == b:
        return "keep"
    if a == "Open" and b in ("Yes", "All"):
        return "take"
    if a == "Open" and b == "No":
        return "keep" if sets_only else "take"
    if a == "Yes" and b == "All":
        newsets = [json.dumps(s) for s in new.get("sets", [])]
        if all(json.dumps(s) in newsets for s in old.get("sets", [])):
            return "take"
        return "Yes to All, but a set already in the table is missing from the update"
    if b == "Open" or (a == "All" and b == "Yes"):
        return "keep"
    return f"{a} in the table, {b} in the update"


def main(argv):
    args = [x for x in argv if not x.startswith("--")]
    sets_only = "--sets-only" in argv
    if len(args) != 3:
        print(__doc__)
        return 2
    cur_path, upd_path, out_path = args
    with open(cur_path, encoding="utf-8") as f:
        text = f.read()
    with open(upd_path, encoding="utf-8") as f:
        upd = json.load(f)
    cur = json.loads(text)
    taken, notes, counts = {}, [], Counter()
    for key, new in upd.items():
        if key not in cur:
            notes.append(f"{key}: not in the table")
            continue
        verdict = decide(cur[key], new, sets_only)
        if verdict == "take":
            taken[key] = new
            counts[f"{cur[key]['status']} to {new['status']}"] += 1
        elif verdict != "keep":
            notes.append(f"{key}: {verdict}")

    def swap(m):
        key = json.loads(m[1])
        return block(key, taken[key]) if key in taken else m[0]

    out = ROW.sub(swap, text)
    assert {k: v for k, v in json.loads(out).items() if k not in taken} == {
        k: v for k, v in cur.items() if k not in taken
    }
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(out)
    print(f"wrote {out_path}")
    for change, n in sorted(counts.items()):
        print(f"  {change}: {n} rows")
    print(f"  left for you to look at: {len(notes)} rows")
    for line in notes:
        print("    " + line)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
