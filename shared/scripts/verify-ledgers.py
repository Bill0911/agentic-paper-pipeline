#!/usr/bin/env python3
"""Check that every evidence ID cited in the drafts resolves to a ledger row,
and report ledger rows that were assigned to a section but never cited.

Usage:
    python3 verify-ledgers.py --drafts DIR --ledger FILE [--ledger FILE] \
                              [--evidence-map FILE]

Exit code is 1 if any cited ID is unresolved, so it can gate a build.
"""
import argparse, glob, os, re, sys

ID = re.compile(r'\b([CF]-\d{2,})\b')

def ids_in(path):
    with open(path, encoding='utf-8') as fh:
        return set(ID.findall(fh.read()))

def ledger_ids(path):
    """IDs defined by a ledger: first column of a markdown table row."""
    found = set()
    with open(path, encoding='utf-8') as fh:
        for line in fh:
            if not line.lstrip().startswith('|'):
                continue
            first = line.strip().strip('|').split('|')[0].strip()
            m = ID.fullmatch(first)
            if m:
                found.add(m.group(1))
    return found

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--drafts', required=True)
    ap.add_argument('--ledger', action='append', required=True)
    ap.add_argument('--evidence-map')
    a = ap.parse_args()

    defined = set()
    for L in a.ledger:
        if not os.path.exists(L):
            print('missing ledger: %s' % L); return 1
        defined |= ledger_ids(L)

    drafts = sorted(glob.glob(os.path.join(a.drafts, '*.md')))
    if not drafts:
        print('no drafts found in %s' % a.drafts); return 1

    cited = {}
    for d in drafts:
        for i in ids_in(d):
            cited.setdefault(i, []).append(os.path.basename(d))

    unresolved = {i: v for i, v in cited.items() if i not in defined}
    assigned = ids_in(a.evidence_map) if a.evidence_map else set()
    unused = sorted((assigned or defined) - set(cited))

    print('ledger IDs defined : %d' % len(defined))
    print('IDs cited in drafts: %d' % len(cited))
    print('drafts scanned     : %d' % len(drafts))

    if unresolved:
        print('\nUNRESOLVED (cited but not in any ledger):')
        for i in sorted(unresolved):
            print('  %s  cited in %s' % (i, ', '.join(sorted(unresolved[i]))))
    else:
        print('\nUNRESOLVED: none')

    print('\nASSIGNED BUT NEVER CITED: %s' % (', '.join(unused) if unused else 'none'))
    return 1 if unresolved else 0

if __name__ == '__main__':
    sys.exit(main())
