#!/usr/bin/env python3
"""Emit only the ledger rows that the evidence map assigns to one section.

Keeps stage 05 inside its token budget: a drafting pass loads a slice, never a
whole ledger.

Usage:
    python3 slice-ledger.py --evidence-map FILE --section NAME --ledger FILE
"""
import argparse, re, sys

ID = re.compile(r'\b([CF]-\d{2,})\b')

# The evidence map must list IDs individually. A range reads naturally but matches
# literally: "C-49 to C-53" yielded C-49 and C-53 and silently dropped three rows, and
# the emitted count said "2 of 2" because both ends resolved.
RANGE = re.compile(r'\b[CF]-\d{2,}\s*(?:to|through|-|\u2013|\u2014)\s*[CF]-\d{2,}\b', re.I)


def reject_ranges(path):
    bad = []
    with open(path, encoding='utf-8') as fh:
        for n, line in enumerate(fh, 1):
            # Inline code carries the file's own warning about ranges as an example.
            # Strip those spans so documenting the rule does not trip it.
            for m in RANGE.finditer(re.sub(r'`[^`]*`', '', line)):
                bad.append((n, m.group(0)))
    if bad:
        print('%s lists ID ranges. Ranges are matched literally, so the rows between the '
              'endpoints are dropped without warning. List every ID individually.'
              % path, file=sys.stderr)
        for n, txt in bad:
            print('  line %d: %s' % (n, txt), file=sys.stderr)
        sys.exit(2)

def section_ids(path, section):
    """IDs listed under the heading or table row naming this section."""
    want = section.strip().lower()
    out, in_block = set(), False
    with open(path, encoding='utf-8') as fh:
        for line in fh:
            head = re.match(r'^#{2,}\s*(.+)$', line.strip())
            if head:
                in_block = want in head.group(1).strip().lower()
                continue
            if line.lstrip().startswith('|'):
                cells = [c.strip() for c in line.strip().strip('|').split('|')]
                if cells and want in cells[0].lower():
                    out |= set(ID.findall(line))
                    continue
            if in_block:
                out |= set(ID.findall(line))
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--evidence-map', required=True)
    ap.add_argument('--section', required=True)
    ap.add_argument('--ledger', required=True)
    a = ap.parse_args()

    reject_ranges(a.evidence_map)
    keep = section_ids(a.evidence_map, a.section)
    if not keep:
        print('no IDs assigned to section "%s"' % a.section, file=sys.stderr)
        return 1

    kept = 0
    with open(a.ledger, encoding='utf-8') as fh:
        for line in fh:
            stripped = line.lstrip()
            if stripped.startswith('|'):
                first = line.strip().strip('|').split('|')[0].strip()
                if ID.fullmatch(first):
                    if first in keep:
                        print(line.rstrip()); kept += 1
                    continue
                print(line.rstrip())          # header or separator row
            elif stripped.startswith('#'):
                print(line.rstrip())
    print('\n<!-- %d of %d assigned rows emitted for section: %s -->'
          % (kept, len(keep), a.section))
    return 0

if __name__ == '__main__':
    sys.exit(main())
