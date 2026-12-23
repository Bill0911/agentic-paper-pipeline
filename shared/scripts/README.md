# Scripts

Mechanical work that does not need a model.

| Script | Does |
|--------|------|
| `verify-ledgers.py` | Checks every ID cited in a draft resolves to a ledger row, and reports assigned but unused IDs |
| `slice-ledger.py` | Emits only the ledger rows the evidence map assigns to one section |
| `index-ledger.py` | Emits ID and one-line summary only, so stage 04 can see every ID without loading whole rows |
| `voice-check.py` | Scans for banned vocabulary and em dashes from `house-style/voice.md`. Exits non-zero on any hit |
| `check-counts.py` | Recomputes findings, claims and boundary totals from the ledgers and fails on any prose that contradicts them. Handles digits and number words |
| `check-citations.py` | Cross-checks every in-text citation, parenthetical and narrative, against `references.bib` by first author and year. Fails on a citation with no entry or an entry never cited; flags a bare surname that matches two entries |
| `page-estimate.py` | Rough pre-build estimate from markdown. **Undercounts tables**: it counts rows, not the lines they wrap to. Treat as a smoke test, never as the gate |
| `measure-docx-pages.py` | Measures each chapter's page span in the built .docx, using the real font metrics and the file's own geometry. This is what the page gate is checked against. Needs `fonttools` |

All need Python 3. Only `measure-docx-pages.py` has a dependency, `fonttools`.

## Why these exit non-zero

A checker that warns is a checker that gets ignored. Each of these fails the run, because
each was written after a silent failure reached a deliverable: unresolved IDs, banned
vocabulary, stale counts, a Results chapter outside the page gate.

`slice-ledger.py` also refuses an evidence map containing ID ranges. `C-49 to C-53` matches
literally, so it emitted the two endpoints, dropped three rows, and reported "2 of 2".

## Passing both ledgers

`verify-ledgers.py` takes `--ledger` more than once. Give it both, or every `C-NN` is
reported unresolved while the findings ledger is checked, and the run looks broken when it
is not. The opposite reading is the dangerous one: a wall of `C-NN cited in ...` lines under
an `UNRESOLVED` header is easy to skim as a clean pass.

    python3 verify-ledgers.py --drafts ../../stages/06-polish/output/polished \
      --ledger ../../stages/02-literature/output/[slug]-claims-ledger.md \
      --ledger ../../stages/03-evidence/output/[slug]-findings-ledger.md \
      --evidence-map ../../stages/04-outline/output/[slug]-evidence-map.md

## Measuring the page gate

    python3 measure-docx-pages.py ../../stages/08-assembly/output/paper.docx --gate "Results:8:10"

Exits non-zero when the chapter is outside the range, and prints the content height so the
margin to the next page boundary is visible. A chapter at 8.4 content pages prints as 9 and
has room either way; one at 7.05 prints as 8 and fails on any small reflow.

Word's own pagination is still the authoritative count before submission.
