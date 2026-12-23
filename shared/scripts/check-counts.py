#!/usr/bin/env python3
"""Recompute every derived count from the ledgers and check the prose against it.

Counts written into prose by hand go stale every time a source is integrated. This
script makes the ledgers the single source: it recomputes each figure, then scans the
drafts for sentences asserting a different one.

Usage:
    python3 check-counts.py --findings FILE --claims FILE --drafts DIR \
            [--screening LOG [LOG ...]]

--screening counts the included sources straight from the screening logs. The corpus
total is the count most likely to go stale, because it changes whenever an arm of the
search is screened, and it is asserted in five places across four chapters.

Exits non-zero on any contradiction.
"""
import argparse, os, re, sys

# ---------------------------------------------------------------- number words
_UNITS = {w: i for i, w in enumerate(
    "zero one two three four five six seven eight nine ten eleven twelve thirteen "
    "fourteen fifteen sixteen seventeen eighteen nineteen".split())}
_TENS = {w: (i + 2) * 10 for i, w in enumerate(
    "twenty thirty forty fifty sixty seventy eighty ninety".split())}

def word_to_int(text):
    """'ninety-seven' -> 97. Returns None if not a number word."""
    parts = re.split(r'[\s-]+', text.strip().lower())
    total = 0
    seen = False
    for p in parts:
        if p in _UNITS:
            total += _UNITS[p]; seen = True
        elif p in _TENS:
            total += _TENS[p]; seen = True
        else:
            return None
    return total if seen else None

NUMWORD = (r'(?:(?:twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety)(?:[ -]'
           r'(?:one|two|three|four|five|six|seven|eight|nine))?|'
           r'zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|'
           r'thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen)')
NUM = r'(\d+|' + NUMWORD + r')'

def as_int(token):
    token = token.strip()
    return int(token) if token.isdigit() else word_to_int(token)

# ---------------------------------------------------------------- ledger facts
def read_rows(path, prefix):
    """Rows of the ledger table, as dicts keyed by the header's column names."""
    header, rows = None, []
    with open(path, encoding='utf-8') as fh:
        for line in fh:
            if not line.lstrip().startswith('|'):
                continue
            cells = [c.strip() for c in line.strip().strip('|').split('|')]
            if header is None and cells and cells[0].upper() == 'ID':
                header = [c.lower() for c in cells]
                continue
            if header and re.fullmatch(prefix + r'-\d+', cells[0]):
                rows.append(dict(zip(header, cells)))
    if header is None:
        sys.exit(f"check-counts: no header row starting with 'ID' in {path}")
    return rows

def count_included(paths):
    """Included sources, counted from the decision tables of the screening logs.

    One row per candidate, so an `**include**` cell in a table row is one included source.
    Deferred and excluded rows are not counted; a deferred record is still a candidate.
    """
    total, per_log = 0, []
    for path in paths:
        n = 0
        with open(path, encoding='utf-8') as fh:
            for line in fh:
                if not line.lstrip().startswith('|'):
                    continue
                cells = [c.strip() for c in line.strip().strip('|').split('|')]
                if any(c.lower() == '**include**' for c in cells):
                    n += 1
        per_log.append((os.path.basename(path), n))
        total += n
    return total, per_log


def facts(findings_path, claims_path):
    f = read_rows(findings_path, 'F')
    c = read_rows(claims_path, 'C')
    conv = [r for r in f if not r.get('normalised value', '').lower().startswith('not convertible')]
    notconv = [r for r in f if r.get('normalised value', '').lower().startswith('not convertible')]

    def boundary(name):
        return sum(1 for r in conv if r.get('boundary', '').strip().lower() == name)

    spans = sum(1 for r in conv
                if r.get('boundary', '').strip().lower()
                not in ('server', 'chip', 'datacentre with cooling', 'not reported'))
    return {
        'sources with findings': len({r.get('source', '') for r in f}),
        'total findings':      len(f),
        'convertible':         len(conv),
        'not convertible':     len(notconv),
        'total claims':        len(c),
        'server boundary':     boundary('server'),
        'chip boundary':       boundary('chip'),
        'facility boundary':   boundary('datacentre with cooling'),
        'spans two boundaries': spans,
        'boundary not reported': boundary('not reported'),
    }

# ---------------------------------------------------------------- prose checks
# Each pattern's first group must equal the named fact.
# A bare "<n> findings" also matches subset sentences such as "Eighteen findings report
# something other than energy", so the totals are anchored on the words that introduce a
# whole-corpus count.
TOTAL = r'(?:produced|of|across|all|and)\s+'
CHECKS = [
    ('total findings',    TOTAL + NUM + r' findings'),
    ('total claims',      TOTAL + NUM + r' claims'),
    ('convertible',       NUM + r' of (?:them |which |these )?(?:could be |)(?:convertible|normalised)'),
    ('convertible',       r'of the ' + NUM + r' that could'),
    ('not convertible',   NUM + r' could not be placed'),
    ('not convertible',   NUM + r' of \w[\w-]* findings could not'),
    ('server boundary',   NUM + r' sit at server level'),
    ('chip boundary',     NUM + r' at chip level'),
    ('facility boundary', NUM + r' at facility level'),
    # Chapter 4 opened with the count of sources carrying a *claim* (18) while saying
    # "reporting a quantitative result", which is the count carrying a *finding* (20).
    ('sources with findings', NUM + r'(?: of them)? reporting at least one quantitative'),
]

# Corpus total. Anchored tightly: a bare "<n> sources" also matches per-arm sentences
# such as "adding eight sources to the twelve retrieved during scoping", which are
# about one arm of the search and not about the corpus.
SOURCE_CHECKS = [
    r'reviews ' + NUM + r' sources',
    NUM + r' sources were included',
    NUM + r' sources are included',
    r'the included set is ' + NUM,
    r'the ' + NUM + r' included sources',
    r'of the ' + NUM + r' sources',
]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--findings', required=True)
    ap.add_argument('--claims', required=True)
    ap.add_argument('--drafts', required=True)
    ap.add_argument('--screening', nargs='+', default=[],
                    help='screening logs; their include rows give the corpus total')
    a = ap.parse_args()

    fact = facts(a.findings, a.claims)
    checks = list(CHECKS)
    if a.screening:
        total, per_log = count_included(a.screening)
        fact['included sources'] = total
        checks += [('included sources', pat) for pat in SOURCE_CHECKS]

    print("Recomputed from the ledgers:")
    for k, v in fact.items():
        print(f"  {v:>4}  {k}")
    if a.screening:
        print("  included sources, by arm:")
        for name, n in per_log:
            print(f"    {n:>4}  {name}")

    files = sorted(f for f in os.listdir(a.drafts) if f.endswith('.md'))
    bad = 0
    print("\nProse:")
    for name in files:
        path = os.path.join(a.drafts, name)
        text = open(path, encoding='utf-8').read()
        # join hard-wrapped lines so a sentence split across lines still matches,
        # and keep a line number for every character offset
        flat = re.sub(r'\s+', ' ', text)
        offsets, ln = [], 1
        for ch in text:
            offsets.append(ln)
            if ch == '\n':
                ln += 1
        for key, pat in checks:
            for m in re.finditer(pat, flat, re.I):
                got = as_int(m.group(1))
                if got is None:
                    continue
                want = fact[key]
                # locate roughly: find the matched phrase in the original text
                probe = m.group(0)[:24]
                idx = text.replace('\n', ' ').find(probe)
                line = offsets[idx] if 0 <= idx < len(offsets) else '?'
                if got == want:
                    print(f"  ok    {name}:{line}  {m.group(0)[:52]}")
                else:
                    bad += 1
                    print(f"  FAIL  {name}:{line}  {m.group(0)[:52]}"
                          f"   -> {key} is {want}, prose says {got}")
    if bad:
        print(f"\n{bad} contradiction(s) between the prose and the ledgers")
        return 1
    print("\nno contradictions")
    return 0

if __name__ == '__main__':
    sys.exit(main())
