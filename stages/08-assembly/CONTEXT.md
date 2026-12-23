# Stage 08: Assembly

Assemble the markdown, run the binary form check, then build the deliverable.

## Inputs

| Source | File/Location | Section/Scope | Why |
|--------|--------------|---------------|-----|
| Previous stage | `../06-polish/output/polished/` | Assembly pass, all sections | The prose to assemble |
| Previous stage | `../02-literature/output/references.bib` | Assembly pass | Bibliography |
| Previous stage | `../03-evidence/output/figures/` | Assembly pass | Figures and tables |
| Previous stage | `../01-method/output/[slug]-meta.md` | Assembly pass | Title page values. The per-run meta, not the blank `shared/` template |
| Reference | `references/build-conventions.md` | Full file, both passes | Assembly order, ID stripping, build gotchas, the report |
| House style | `../../house-style/paper-structure.md` | Assembly pass: "Document order" | The order to assemble in |
| House style | `../../house-style/apa7.md` | Assembly pass: "Reference list" | Bibliography format |
| House style | `../../house-style/figures-and-tables.md` | Assembly pass: "Placement" | Where each figure goes |
| Assessment | `../../assessment/form-aspects-check.md` | Assembly pass | The binary gate |
| Shared | `../../shared/scripts/page-estimate.py` | (run it on the Results section) | Rough pre-build smoke test. Undercounts tables, so it never clears the gate on its own |
| Shared | `../../shared/scripts/measure-docx-pages.py` | (run it on the built file) | Measures the Results span in the built document. This is what clears the 8 to 10 gate |
| Reference | `references/docx-setup.md` | Build pass | Prerequisites and verification |
| Skill | `../../skills/docx/SKILL.md` | Build pass: index, then sections as needed | docx-js API and its footguns |
| Template | the file named by `Institutional template` in the per-run meta | Build pass | **Authoritative** for margins, fonts, spacing and headings. Read the geometry out of the file |
| House style | `../../house-style/layout.md` | Build pass | Fallback only, for when no template exists |

## Process

Runs in two passes. Assembly produces `paper.md` and clears the form gate. Build
produces the .docx. The build pass writes a script that reads `paper.md` from disk, so
the assembled prose does not need to be loaded into context.

1. Determine which pass is being run, and load accordingly.
2. Assembly pass. Concatenate the polished sections into `output/paper.md` in document order, abstract first. Build the title page from the meta file.
3. Place figures and tables, with captions and in-text references.
4. Render the reference list from the bibliography.
5. Strip every `[C-NN]` and `[F-NN]` marker. Keep the pre-strip copy for this run, and record the count removed.
6. Estimate the Results page count with the page script. Out of range here means stop now, before building.
7. Run the form aspects check. Every item is binary. If any is missing, stop and report: the paper is not assessable until all are present.
8. Build pass. Write a docx-js script that reads `output/paper.md` and emits `output/paper.docx`.
9. Measure the Results chapter page count in the built document.
10. [Checkpoint] Present the form check result, the Results page count, and any validation warnings.
11. Run the Audit checks. If any fail, revise before saving.
12. Write the build report and save to output/.

## Checkpoints

| After Step | Agent Presents | Human Decides |
|------------|---------------|---------------|
| 10 | Form check item by item, the Results page count against 8 to 10, and validation warnings | Whether to submit, or send work back to stage 05 or 06 to change the prose |

## Audit

| Check | Pass Condition |
|-------|---------------|
| All form items present | Every structure and implementation item in the form check is marked present |
| Results estimate run | The page script was run on the Results section before building |
| Built against the template | The geometry was read from the institutional template, not from `layout.md`. Building to the wrong geometry invalidates every page-count decision made before it |
| Rendered output inspected | The built document's own structure was read back: paragraph count, fonts, sizes, heading levels, table shape. A clean exit code proves nothing |
| Results page count | The Results chapter is 8 to 10 pages measured in Word, or Word for the web. WPS and LibreOffice counts are estimates, not the gate |
| No stray IDs | No `[C-NN]` or `[F-NN]` marker survives anywhere in the deliverable |
| Strip count matches | The markers removed equal the IDs the traceability report lists as cited |
| Every figure referenced | No figure appears without an in-text reference, and none is referenced without appearing |
| Bibliography complete | Every in-text citation resolves to a reference list entry, and the reverse |
| Author cutoff | No reference entry lists 21 or more names without the ellipsis form |
| DOI format | Every DOI is a full https link with no `doi:` prefix |
| No publisher locations | No reference entry carries a publisher location |
| Sentence case | Article and book titles are sentence case, journal names are Title Case |
| Headings are built-in | Section headings use `HeadingLevel.*` so they appear in the navigation pane |
| Deliverable opens | `paper.docx` opens without a repair warning |

Margins, font size and line spacing are fixed by `layout.md` and scored by rubric A4.
Never adjust them to bring the Results page count into range.

## Outputs

| Artifact | Location | Format |
|----------|----------|--------|
| Assembled markdown | `output/paper.md` | Full paper, single file, IDs stripped |
| Deliverable | `output/paper.docx` | The submitted artifact |
| Form check report | `output/[slug]-form-check-report.md` | Item by item, present or missing |
| Build report | `output/[slug]-build-report.md` | Date, markers stripped, page counts, warnings |
