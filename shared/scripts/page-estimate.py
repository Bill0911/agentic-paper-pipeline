#!/usr/bin/env python3
"""Estimate the page count of a markdown section, so the Results chapter can be
checked against its 8 to 10 page requirement before the .docx is built.

This is an estimate, not ground truth. A .docx carries no page count: docx-js writes
no <Pages> element, and Word computes pagination at render time. The authoritative
check is the built document. Use this for early warning, while there is still time to
change the prose.

Geometry defaults match house-style/layout.md: 12 pt serif, double spaced, one inch
margins, which runs at roughly 250 words or 23 lines per page.

Usage:
    python3 page-estimate.py --file output/paper.md --section Results
    python3 page-estimate.py --file draft.md --figures 3 --words-per-page 250
"""
import argparse, re, sys

def extract_section(text, heading):
    """Return a heading and its subsections, stopping at the same or a higher level."""
    m = re.search(r'^(#+)\s+.*' + re.escape(heading) + r'.*$', text, re.M | re.I)
    if not m:
        return None
    level = len(m.group(1))
    start = m.end()
    nxt = re.search(r'^#{1,%d}\s+' % level, text[start:], re.M)
    return text[start:start + nxt.start()] if nxt else text[start:]

def measure(text):
    """Split the text into prose words, table lines and figure references."""
    text = re.sub(r'```.*?```', '', text, flags=re.S)          # code fences
    figures = len(re.findall(r'!\[[^\]]*\]\([^)]*\)', text))
    figures += len(re.findall(r'^\s*(?:Figure|Table)\s+\d+[.:]', text, re.M))
    caption = re.compile(r'^\s*(?:Figure|Table)\s+\d+[.:]')
    prose, table_lines = [], 0
    for line in text.split('\n'):
        s = line.strip()
        if caption.match(s):
            continue            # counted in the figure allowance, not twice as prose
        if s.startswith('|'):
            if not re.fullmatch(r'\|[\s\-:|]+\|', s):           # skip separator rows
                table_lines += 1
            continue
        s = re.sub(r'!\[[^\]]*\]\([^)]*\)', '', s)
        s = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s)          # links keep their text
        s = re.sub(r'\[[CF]-\d+\]', '', s)                      # evidence IDs are stripped at build
        s = re.sub(r'[*_`>#]', '', s)
        if s:
            prose.append(s)
    words = len(' '.join(prose).split())
    return words, table_lines, figures

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--file', required=True)
    p.add_argument('--section', help='Heading to measure. Omit to measure the whole file')
    p.add_argument('--words-per-page', type=float, default=250)
    p.add_argument('--lines-per-page', type=float, default=23)
    p.add_argument('--figure-pages', type=float, default=0.33,
                   help='Page allowance per figure (default a third of a page)')
    p.add_argument('--figures', type=int, default=None,
                   help='Override the detected figure count')
    p.add_argument('--min-pages', type=float, default=8)
    p.add_argument('--max-pages', type=float, default=10)
    a = p.parse_args()

    text = open(a.file, encoding='utf-8').read()
    if a.section:
        text = extract_section(text, a.section)
        if text is None:
            print('section not found: %s' % a.section, file=sys.stderr)
            return 2

    words, table_lines, figures = measure(text)
    if a.figures is not None:
        figures = a.figures

    prose_pages = words / a.words_per_page
    table_pages = table_lines / a.lines_per_page
    figure_pages = figures * a.figure_pages
    total = prose_pages + table_pages + figure_pages

    label = a.section or a.file
    print('Page estimate for: %s' % label)
    print('  prose   %6d words      %5.2f pages' % (words, prose_pages))
    print('  tables  %6d lines      %5.2f pages' % (table_lines, table_pages))
    print('  figures %6d            %5.2f pages' % (figures, figure_pages))
    print('  ------------------------------------')
    print('  total                     %5.2f pages' % total)
    print('  target                    %.0f to %.0f' % (a.min_pages, a.max_pages))

    if total < a.min_pages:
        short = (a.min_pages - total) * a.words_per_page
        print('\nUNDER by %.2f pages, roughly %d words short.' % (a.min_pages - total, short))
        print('Too few findings is the usual cause. See stages 02 and 03.')
        rc = 1
    elif total > a.max_pages:
        over = (total - a.max_pages) * a.words_per_page
        print('\nOVER by %.2f pages, roughly %d words long.' % (total - a.max_pages, over))
        print('Cut prose. Never change margins or font size to fit.')
        rc = 1
    else:
        print('\nWithin range.')
        rc = 0

    print('\nEstimate only. Verify in the built document before submission.')
    return rc

if __name__ == '__main__':
    sys.exit(main())
