#!/usr/bin/env python3
"""Measure each chapter's page span in a built .docx.

Lays out every paragraph and table row against the section geometry read from the file
itself, using the real advance widths of the fonts it names. This is what the hard page
gate should be checked against: `page-estimate.py` works on markdown and counts table
rows rather than the lines they wrap to, which undercounted a Results chapter by three
pages in September 2026.

It is still a model, not Word. Word's own pagination remains the authoritative count
before submission.

Needs fontTools:  pip install fonttools

Usage:
    python3 measure-docx-pages.py FILE.docx [--fontdir DIR] [--gate "Results:8:10"]
"""
import argparse, os, re, sys, zipfile
import xml.etree.ElementTree as ET

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
def q(t): return f"{{{W}}}{t}"

try:
    from fontTools.ttLib import TTFont
except ImportError:
    sys.exit("measure-docx-pages: needs fontTools. pip install fonttools")

DEFAULT_FONTDIRS = ["/mnt/c/Windows/Fonts", "C:/Windows/Fonts",
                    "/usr/share/fonts", os.path.expanduser("~/.fonts")]
FILES = {("times new roman", 0, 0): "times.ttf", ("times new roman", 1, 0): "timesbd.ttf",
         ("times new roman", 0, 1): "timesi.ttf", ("times new roman", 1, 1): "timesbi.ttf",
         ("calibri", 0, 0): "calibri.ttf", ("calibri", 1, 0): "calibrib.ttf",
         ("calibri", 0, 1): "calibrii.ttf", ("calibri", 1, 1): "calibriz.ttf",
         ("arial", 0, 0): "arial.ttf", ("arial", 1, 0): "arialbd.ttf"}

class Metrics:
    def __init__(self, fontdirs):
        self.dirs = [d for d in fontdirs if d and os.path.isdir(d)]
        self.cache, self.warned = {}, set()

    def _find(self, name):
        for d in self.dirs:
            p = os.path.join(d, name)
            if os.path.exists(p):
                return p
        return None

    def widths(self, family, bold, ital):
        key = (family.lower(), int(bold), int(ital))
        if key in self.cache:
            return self.cache[key]
        fname = FILES.get(key) or FILES.get((family.lower(), 0, 0))
        path = self._find(fname) if fname else None
        if path is None:
            if family not in self.warned:
                print(f"  note: no font file for {family!r}, using a 0.5 em fallback",
                      file=sys.stderr)
                self.warned.add(family)
            self.cache[key] = None
            return None
        f = TTFont(path, fontNumber=0)
        cmap, hmtx, upem = f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm
        tbl = {}
        for cp, gname in cmap.items():
            try:
                tbl[chr(cp)] = hmtx[gname][0] / upem
            except KeyError:
                pass
        self.cache[key] = tbl
        return tbl

    def width(self, s, pt, family, bold, ital):
        tbl = self.widths(family, bold, ital)
        if tbl is None:
            return 0.5 * pt * len(s)
        d = tbl.get("n", 0.5)
        return sum(tbl.get(ch, d) for ch in s) * pt

def runs_of(p, default_font, default_pt):
    out = []
    for r in p.iter(q("r")):
        rpr = r.find(q("rPr"))
        pt, bold, ital, fam = default_pt, False, False, default_font
        if rpr is not None:
            sz = rpr.find(q("sz"))
            if sz is not None:
                pt = int(sz.get(q("val"))) / 2.0
            b = rpr.find(q("b"))
            bold = b is not None and b.get(q("val")) not in ("false", "0")
            i = rpr.find(q("i"))
            ital = i is not None and i.get(q("val")) not in ("false", "0")
            rf = rpr.find(q("rFonts"))
            if rf is not None and rf.get(q("ascii")):
                fam = rf.get(q("ascii"))
        txt = "".join(t.text or "" for t in r.iter(q("t")))
        if txt:
            out.append((txt, pt, fam, bold, ital))
    return out

def wrap(runs, col_pt, M):
    toks = []
    for txt, pt, fam, b, i in runs:
        for piece in re.split(r'(\s+)', txt):
            if piece:
                toks.append((piece, pt, fam, b, i))
    if not toks:
        return 1
    lines, cur = 1, 0.0
    for tok, pt, fam, b, i in toks:
        w = M.width(tok, pt, fam, b, i)
        if tok.isspace():
            if cur > 0:
                cur += w
            continue
        if cur + w > col_pt and cur > 0:
            lines, cur = lines + 1, w
        else:
            cur += w
    return lines

def spacing_of(p, d_line, d_after):
    ppr = p.find(q("pPr"))
    mult, before, after = d_line / 240.0, 0.0, d_after / 20.0
    pb = False
    if ppr is not None:
        sp = ppr.find(q("spacing"))
        if sp is not None:
            if sp.get(q("line")):   mult   = int(sp.get(q("line"))) / 240.0
            if sp.get(q("before")): before = int(sp.get(q("before"))) / 20.0
            if sp.get(q("after")) is not None: after = int(sp.get(q("after"))) / 20.0
        pb = ppr.find(q("pageBreakBefore")) is not None
    pb = pb or any(b.get(q("type")) == "page" for b in p.iter(q("br")))
    return mult, before, after, pb

def style_of(p):
    ppr = p.find(q("pPr"))
    if ppr is None:
        return ""
    st = ppr.find(q("pStyle"))
    return st.get(q("val")) if st is not None else ""

def measure(path, fontdirs):
    z = zipfile.ZipFile(path)
    body = ET.fromstring(z.read("word/document.xml")).find(q("body"))
    sect = body.find(q("sectPr"))
    pg, mg = sect.find(q("pgSz")), sect.find(q("pgMar"))
    col = (int(pg.get(q("w"))) - int(mg.get(q("left"))) - int(mg.get(q("right")))) / 20.0
    hgt = (int(pg.get(q("h"))) - int(mg.get(q("top")))  - int(mg.get(q("bottom")))) / 20.0

    dflt = ET.fromstring(z.read("word/styles.xml"))
    d_font, d_pt, d_line, d_after = "Times New Roman", 11.0, 276, 130
    rf = dflt.find(f".//{q('docDefaults')}//{q('rFonts')}")
    if rf is not None and rf.get(q("ascii")):
        d_font = rf.get(q("ascii"))
    sz = dflt.find(f".//{q('docDefaults')}//{q('sz')}")
    if sz is not None:
        d_pt = int(sz.get(q("val"))) / 2.0

    M = Metrics(fontdirs + DEFAULT_FONTDIRS)
    # WPS Office renames style IDs to numbers ("3" for heading 1), so match on the style
    # name, which it keeps.
    h1_ids = {"Heading1"} | {s.get(q("styleId")) for s in dflt.findall(q("style"))
                             if (s.find(q("name")) is not None
                                 and s.find(q("name")).get(q("val"), "").lower() == "heading 1")}
    page, y, marks = 1, 0.0, []
    def pos(): return (page - 1) * hgt + y
    def advance(h):
        nonlocal page, y
        if y + h > hgt:
            page, y = page + 1, 0.0
        y += h

    for el in body:
        if el.tag == q("p"):
            mult, before, after, pb = spacing_of(el, d_line, d_after)
            if pb:
                marks.append(("__BREAK__", pos(), page))
                ppr = el.find(q("pPr"))
                before_prop = ppr is not None and ppr.find(q("pageBreakBefore")) is not None
                # pageBreakBefore at the top of a page adds no page, as in Word
                if not (before_prop and y == 0.0):
                    page, y = page + 1, 0.0
                # Word sets page-break-before on headings, and a break can sit inside a
                # paragraph with text. Only a break-only paragraph is skipped.
                if not "".join(t.text or "" for t in el.iter(q("t"))).strip():
                    continue
            if style_of(el) in h1_ids:
                marks.append(("".join(t.text or "" for t in el.iter(q("t"))), pos(), page))
            # Word also writes <a:ext uri="..."> extension tags with no size; take the
            # one that carries the image height.
            ext = next((e for e in el.iter(f"{{{A}}}ext") if e.get("cy")), None)
            if ext is not None:
                advance(int(ext.get("cy")) / 12700.0 + after)
                continue
            rr = runs_of(el, d_font, d_pt)
            if not rr:
                advance(d_pt * 1.15 * mult + after)
                continue
            pt = max(r[1] for r in rr)
            advance(before + wrap(rr, col, M) * pt * 1.15 * mult + after)
        elif el.tag == q("tbl"):
            grid = [int(c.get(q("w"))) / 20.0
                    for c in el.find(q("tblGrid")).findall(q("gridCol"))]
            for tr in el.findall(q("tr")):
                n = 1
                for ci, tc in enumerate(tr.findall(q("tc"))):
                    cw = grid[ci] if ci < len(grid) else grid[-1]
                    for p in tc.findall(q("p")):
                        rr = runs_of(p, d_font, d_pt)
                        if rr:
                            n = max(n, wrap(rr, cw - 10, M))
                advance(n * 10.0 * 1.15 + 2.0)
    marks.append(("__END__", pos(), page))
    return marks, hgt, page, col

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("docx")
    ap.add_argument("--fontdir", action="append", default=[])
    ap.add_argument("--gate", help='chapter substring:min:max, e.g. "Results:8:10"')
    a = ap.parse_args()

    marks, hgt, total, col = measure(a.docx, a.fontdir)
    print(f"text column {col:.1f}pt, text height {hgt:.0f}pt, {total} pages\n")
    chaps = [(i, n, v, pgn) for i, (n, v, pgn) in enumerate(marks) if not n.startswith("__")]
    print(f"{'content':>8}  {'printed':>7}  {'start':>5}  chapter")
    rows = []
    for j, (i, name, start, pgn) in enumerate(chaps):
        stop = chaps[j + 1][0] if j + 1 < len(chaps) else len(marks) - 1
        # Step back over break marks only while nothing was laid out after them, i.e. the
        # break is trailing space before the next chapter. A manual break inside the
        # chapter is followed by content and is part of the chapter's span.
        while (stop > i + 1 and marks[stop - 1][0] == "__BREAK__"
               and abs(marks[stop][1] - marks[stop - 1][2] * hgt) < 0.01):
            stop -= 1
        content = (marks[stop][1] - start) / hgt
        printed = marks[stop][2] - pgn + 1
        rows.append((name, content, printed))
        print(f"{content:8.2f}  {printed:7d}  {pgn:5d}  {name}")

    if a.gate:
        want, lo, hi = a.gate.rsplit(":", 2)
        lo, hi = int(lo), int(hi)
        hit = [r for r in rows if want.lower() in r[0].lower()]
        if not hit:
            print(f"\ngate: no chapter matching {want!r}")
            return 1
        name, content, printed = hit[0]
        ok = lo <= printed <= hi
        print(f"\ngate: {name} is {printed} printed page(s), allowed {lo} to {hi} -> "
              f"{'PASS' if ok else 'FAIL'}")
        print(f"      content height {content:.2f}; the printed count changes if this "
              f"crosses {max(lo-1,0)} or {hi}")
        return 0 if ok else 1
    return 0

if __name__ == "__main__":
    sys.exit(main())
