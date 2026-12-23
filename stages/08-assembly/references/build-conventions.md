# Build Conventions

How to assemble the paper and produce the deliverable. Route 1, docx-js through the
bundled skill. Prerequisites and verification are in `docx-setup.md`.

Section order is in `../../../house-style/paper-structure.md` under Document order.
Page and font settings are in `../../../house-style/layout.md`. Figure placement is in
`../../../house-style/figures-and-tables.md` under Placement.

## Assembly order

Concatenate the polished sections into `output/paper.md` in document order, which is
not the order they were drafted in.

| Position | Source |
|----------|--------|
| 1 | Title page, built from `../../../shared/paper-meta.md` |
| 2 | `../06-polish/output/polished/[slug]-00-abstract.md` |
| 3 | `[slug]-01-introduction.md` |
| 4 | `[slug]-02-method.md` |
| 5 | `[slug]-03-results.md` |
| 6 | `[slug]-04-conclusion-discussion.md` |
| 7 | Reference list, rendered from `../02-literature/output/references.bib` |

## Strip the evidence IDs

Every `[C-NN]` and `[F-NN]` marker is internal scaffolding and must not reach the
deliverable. Strip them from `output/paper.md` during assembly, after the content is in place
and before the build.

Strip the marker only, never the sentence or the citation beside it. A sentence reading
`Batching reduces energy by 31% [F-03] (Patterson et al., 2021).` becomes
`Batching reduces energy by 31% (Patterson et al., 2021).`

Keep the pre-strip version for one run so a discrepancy can be traced. The build report
records how many markers were removed, and that count should match the traceability
report.

## Building the .docx

Write a Node script that reads `output/paper.md` and emits `output/paper.docx`. Read the
gotchas in `../../../skills/docx/SKILL.md` first. The ones that matter here:

- **Page size defaults to A4.** Set it explicitly to whatever the institutional
  template uses. Changing it later reflows the document and moves the Results page
  count.
- **Headings must use built-in `HeadingLevel.*`**, or they will not appear in the
  navigation pane or a generated table of contents.
- **Never use `\n`.** Each paragraph is its own `Paragraph` element.
- **Tables need `columnWidths` on the table and `width` on every cell**, both in DXA.
  Column widths must sum to the table width.
- **Table shading uses `ShadingType.CLEAR`.** `SOLID` renders black.
- **Lists use a `numbering` config**, never a literal bullet character.
- **`ImageRun` requires `type:`**, so figures need their format declared.

Map the markdown heading levels to `HeadingLevel` so that the five paper sections land
at the same level. Mismatched levels break the navigation pane and look like a
structural defect to a reader.

## Page count

The Results chapter must be 8 to 10 pages. Check it twice.

**At assembly, estimate it** from `output/paper.md`, before building anything:

    python3 ../../shared/scripts/page-estimate.py --file output/paper.md --section Results

The script exits non-zero when out of range. Out of range here means stop: building a
document that cannot be submitted wastes the build and hides the problem behind a
deliverable that looks finished.

**Before submission, measure it in Word**, or Word for the web via OneDrive. Word is
what the examiner opens, so Word's pagination is the only authoritative count. WPS
Office and LibreOffice both approximate it and can differ by enough to fail a
pass-or-fail range.

The measured count goes in the build report. Where measurement and estimate disagree,
the measurement wins, and the estimator's geometry should be rechecked against
`../../../house-style/layout.md`.

See `docx-setup.md` for all three counting methods.

Outside the range, stop. Do not adjust margins, font size or line spacing to bring it
inside: those are fixed by `../../../house-style/layout.md` and rubric A4 scores them. Send the work back to
stage 05 or 06 to change the prose instead.

## Build report

Record, every run: the date, the marker count stripped, the total page count, the
Results page count, the figure and table counts, the reference count, any validation
warnings, and whether each form-check item passed.

The report is what makes a build reproducible. A build with no report cannot be
compared to the previous one.

## Order of operations

1. Assemble `output/paper.md` in document order.
2. Place figures and tables, with captions and in-text references.
3. Render the reference list.
4. Strip the evidence IDs.
5. Estimate the Results page count. Stop if out of range.
6. Run the form aspects check. Stop on any missing item.
7. Build `paper.docx`.
8. Measure the Results page count in the rendered document.
9. Validate the file opens, and write the build report.

Steps 5, 6 and 8 are gates, not checks. A failure at either means the paper is not
submittable, and neither can be waived at this stage.
