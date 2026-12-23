#!/usr/bin/env python3
"""Cross-check in-text citations against references.bib.

Reports three things, and exits non-zero on the first two:
  CITED BUT NOT IN LIST   an (author, year) pair in the drafts with no bib entry
  LISTED BUT NEVER CITED  a bib entry no draft cites
  AMBIGUOUS               a citation without an initial that matches two entries
                          sharing surname and year (the paper writes "W. Hu" and
                          "C. Hu" for that case; a bare "Hu et al., 2026" is a defect)

Matches on first-author surname and year, with the a/b suffix, because that is
what APA in-text citations carry. Both parenthetical and narrative forms are read.

Usage:
    python3 check-citations.py --drafts DIR [--bib FILE] [--skip-fields]
"""
import argparse, glob, os, re, sys, unicodedata

def norm(s):
    s = unicodedata.normalize("NFKD", s)
    return "".join(ch for ch in s if not unicodedata.combining(ch)).lower().replace("’", "'")

def bib_entries(path):
    txt = "\n".join(l for l in open(path, encoding="utf-8").read().splitlines()
                    if not l.strip().startswith("%"))
    out = []
    for m in re.finditer(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", txt):
        st = m.end(); d = 1; j = st
        while j < len(txt) and d > 0:
            d += (txt[j] == "{") - (txt[j] == "}"); j += 1
        body = txt[st:j - 1]
        def fld(name):
            fm = re.search(name + r"\s*=\s*\{", body)
            if not fm: return ""
            s2 = fm.end(); dd = 1; k = s2
            while k < len(body) and dd > 0:
                dd += (body[k] == "{") - (body[k] == "}"); k += 1
            return " ".join(body[s2:k - 1].split())
        first = fld("author").split(" and ")[0].strip()
        if "," in first:
            sur, given = [x.strip() for x in first.split(",", 1)]
        else:
            q = first.split(); sur, given = q[-1], " ".join(q[:-1])
        initial = given[:1].upper()
        out.append({"key": m.group(2), "sur": norm(re.sub(r"[{}]", "", sur)),
                    "year": fld("year"), "initial": initial})
    return out

SUR = r"[A-Z][^\s,()&;.]+"
PAREN = re.compile(r"(?:([A-Z])\.\s+)?(" + SUR + r")(?:\s+et al\.|\s+&\s+" + SUR + r")?,\s*((?:\d{4}[ab]?)(?:,\s*\d{4}[ab]?)*)")
NARR = re.compile(r"(?:([A-Z])\.\s+)?(" + SUR + r")(?:\s+et al\.|\s+(?:and|&)\s+" + SUR + r")?\s+\((\d{4}[ab]?)\)")
NOISE = {"table", "chapter", "figure", "section", "version", "stage", "appendix"}

def citations(path):
    text = open(path, encoding="utf-8").read()
    found = []
    for pm in re.finditer(r"\(([^()]*\d{4}[^()]*)\)", text):
        for part in pm.group(1).split(";"):
            for cm in PAREN.finditer(part):
                for y in re.findall(r"\d{4}[ab]?", cm.group(3)):
                    found.append((cm.group(1) or "", norm(cm.group(2)), y, path))
    for nm in NARR.finditer(text):
        found.append((nm.group(1) or "", norm(nm.group(2)), nm.group(3), path))
    return [f for f in found if f[1] not in NOISE]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--drafts", required=True)
    ap.add_argument("--bib", default="stages/02-literature/output/references.bib")
    a = ap.parse_args()
    bib = bib_entries(a.bib)
    index = {}
    for e in bib: index.setdefault((e["sur"], e["year"]), []).append(e)
    cited_keys = set(); missing = {}; ambiguous = {}
    files = sorted(glob.glob(os.path.join(a.drafts, "*.md")))
    for f in files:
        for ini, sur, year, path in citations(f):
            cands = index.get((sur, year), [])
            if ini: cands = [c for c in cands if c["initial"] == ini]
            if not cands:
                missing.setdefault(f"{(ini + '. ') if ini else ''}{sur} {year}", set()).add(os.path.basename(path))
            elif len(cands) > 1:
                ambiguous.setdefault(f"{sur} {year}", set()).add(os.path.basename(path))
            else:
                cited_keys.add(cands[0]["key"])
    unused = [e["key"] for e in bib if e["key"] not in cited_keys]
    print(f"bib entries       : {len(bib)}")
    print(f"drafts scanned    : {len(files)}")
    print(f"entries cited     : {len(cited_keys)}")
    print("\nCITED BUT NOT IN LIST:", "none" if not missing else "")
    for k, v in sorted(missing.items()): print(f"  {k}  in {', '.join(sorted(v))}")
    print("\nLISTED BUT NEVER CITED:", "none" if not unused else "")
    for k in unused: print(f"  {k}")
    print("\nAMBIGUOUS:", "none" if not ambiguous else "")
    for k, v in sorted(ambiguous.items()): print(f"  {k}  in {', '.join(sorted(v))}")
    sys.exit(1 if (missing or unused) else 0)

if __name__ == "__main__":
    main()
