#!/usr/bin/env python3
"""Emit an index of a ledger: ID plus a one-line summary, dropping every other column.

Stage 04 has to see every ID in order to assign it to a section, but it does not need
the units, baselines, boundaries and sources that make a full ledger row long. The
index keeps that stage inside its token budget.

Usage:
    python3 index-ledger.py --ledger FILE [--summary-column 2]
"""
import argparse, re, sys

ID = re.compile(r'^[CF]-\d{2,}$')

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--ledger', required=True)
    ap.add_argument('--summary-column', type=int, default=2,
                    help='1-based column holding the short description')
    a = ap.parse_args()

    rows = []
    with open(a.ledger, encoding='utf-8') as fh:
        for line in fh:
            if not line.lstrip().startswith('|'):
                continue
            cells = [c.strip() for c in line.strip().strip('|').split('|')]
            if not cells or not ID.match(cells[0]):
                continue
            idx = a.summary_column - 1
            summary = cells[idx] if idx < len(cells) else ''
            rows.append((cells[0], summary))

    if not rows:
        print('no ledger rows found in %s' % a.ledger, file=sys.stderr)
        return 1

    print('| ID | Summary |')
    print('|----|---------|')
    for i, s in rows:
        print('| %s | %s |' % (i, s))
    print('\n<!-- %d rows indexed from %s -->' % (len(rows), a.ledger))
    return 0

if __name__ == '__main__':
    sys.exit(main())
