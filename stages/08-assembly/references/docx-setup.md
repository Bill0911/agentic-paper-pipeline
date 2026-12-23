# Docx Setup

Route 1 is the chosen build route: the bundled docx skill at `../../skills/docx/`,
which drives `docx-js` under Node. Route 2, Pandoc with a reference document, is not
used and its tooling is not required.

Everything below was verified on this machine.

## Prerequisites

This workspace runs from WSL on a Windows machine. That matters: `apt` packages install
into Ubuntu, not into Windows, and they are not npm packages. `npm install poppler-utils`
will fail with a 404 because no such package exists.

| Needed for | Tool | Status here | How to get it |
|------------|------|-------------|---------------|
| Building the .docx | Node.js 18 or newer | present | Already installed |
| Building the .docx | `docx` npm package | installed | `npm install docx` in the workspace root |
| Estimating page counts | Python 3 | present | Already installed |
| Automated rendering | LibreOffice, `pdftoppm` | not installed | Optional. See below |
| Authoritative page count | Word, or Word for the web | via OneDrive | No install needed |

`docx` was installed from PowerShell. That is fine: it is pure JavaScript, so the same
`node_modules/` works from WSL and from Windows.

## Counting the Results pages

The Results chapter must be 8 to 10 pages and the gate is pass or fail, so this needs a
real answer rather than an approximation at the end.

A `.docx` carries no page count. docx-js writes no `<Pages>` element, and a word
processor computes pagination when it renders. Different renderers disagree.

**The renderer that matters is Word**, because that is what the examiner opens. A
chapter measuring 9 pages elsewhere can measure more in Word, and the difference is
enough to fail a pass-or-fail range.

Three methods, to be used at different moments.

**During the run: estimate it.** Instant, free, runs anywhere.

    python3 ../../shared/scripts/page-estimate.py --file output/paper.md --section Results

It counts prose words, table lines and figure allowances separately, prints the
breakdown, and exits non-zero when out of range so it can gate a build. Geometry comes
from `../../../house-style/layout.md`. Accurate to roughly half a page, which is enough
to catch being at 6 pages or at 12.

**Before submission: open it in Word.** This machine has WPS Office but not Word. WPS
opens `.docx` and is fine for reading a draft, but do not take the final page count from
it, because WPS and Word do not always break pages in the same place.

Word for the web is the way to get Word's own pagination at no cost: put `paper.docx`
in OneDrive, open it in Word for the web, and read the page numbers where the Results
chapter starts and ends. Installing desktop Word or LibreOffice is unnecessary for this.

**Optional, for automation: LibreOffice inside WSL.** Only worth it if page images are
wanted for layout inspection. Run this in an Ubuntu terminal, not PowerShell, and it
will ask for the WSL account password:

    sudo apt install libreoffice-writer poppler-utils

Then:

    python3 ../../skills/docx/scripts/office/soffice.py --headless --convert-to pdf output/paper.docx
    pdftoppm -jpeg -r 100 output/paper.pdf page

LibreOffice pagination is also an approximation of Word's. Its value is the page images,
not a more authoritative count.

**Summary.** Estimate while writing. Confirm in Word before submitting. Everything else
is convenience.

## What the skill provides

| Path | Use here |
|------|----------|
| `SKILL.md` | The docx-js API footguns. Read before writing the build script |
| `scripts/office/soffice.py` | Render to PDF, once LibreOffice is installed |
| `scripts/office/validate.py` | XSD validation of the built file |
| `scripts/merge_runs.py` | Only needed when editing an existing document |
| `scripts/comment.py` | Only needed for review comments |
| `scripts/accept_changes.py` | Only needed for tracked changes |

This workspace creates documents rather than editing them, so only the first three
matter. The skill is bundled whole to keep it intact and upgradeable.

The skill is licensed by Anthropic. See `../../../skills/docx/LICENSE.txt`.
