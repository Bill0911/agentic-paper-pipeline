#!/usr/bin/env python3
"""Enforce house-style/voice.md across the workspace's own reference files.
Verb forms only for utilise, so the technical noun utilisation is allowed."""
import re, glob, sys
PATTERNS = [
 r'\bdelv(e|es|ed|ing)\b', r'\bunderscor(e|es|ed|ing)\b',
 r'\bleverag(e|es|ed|ing)\b', r'\butilis(e|es|ed|ing)\b', r'\butiliz(e|es|ed|ing)\b',
 r'\bfoster(s|ed|ing)?\b', r'\bbolster(s|ed|ing)?\b', r'\belucidat(e|es|ed|ing)\b',
 r'\bfacilitat(e|es|ed|ing)\b', r'\bharness(es|ed|ing)?\b',
 r'\bcrucial\b', r'\bpivotal\b', r'\bparamount\b', r'\bvital\b',
 r'\bgroundbreaking\b', r'\btransformative\b', r'\bparadigm-shifting\b',
 r'\bmultifaceted\b', r'\binvaluable\b', r'\bprofound\b',
 r'\blandscape\b', r'\brealm\b', r'\btapestry\b', r'\bcatalyst\b', r'\btestament\b',
 r'\bsynergy\b', r'\bbeacon\b', r'\bcornerstone\b', r'\bdeep dive\b',
 r'It is important to note that', r'It is worth mentioning that', '—',
]
SKIP = {'house-style/voice.md',          # the file that defines the rules
        'stages/06-polish/references/register-examples.md'}   # shows violations on purpose
SKIP_DIRS = ('skills/', 'node_modules/')  # vendored content, not ours to restyle
bad = 0
for p in sorted(glob.glob('**/*.md', recursive=True)):
    if p in SKIP or p.startswith(SKIP_DIRS): continue
    for i, line in enumerate(open(p, encoding='utf-8'), 1):
        for pat in PATTERNS:
            m = re.search(pat, line, re.I)
            if m:
                bad += 1
                print('  %s:%d  %r' % (p, i, m.group(0)))
print('voice check: %d violation(s)' % bad)
sys.exit(1 if bad else 0)
