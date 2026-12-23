# Stage 05: Drafting

Write one paper section per run, from the brief compiled for that section.

## Inputs

| Source | File/Location | Section/Scope | Why |
|--------|--------------|---------------|-----|
| Previous stage | `../04-outline/output/[slug]-drafting-brief.md` | Section being drafted | Arc, word budget, assigned IDs, rubric criteria, framing |
| Previous stage | `../02-literature/output/[slug]-claims-ledger.md` | Only rows named in the brief | Literature support |
| Previous stage | `../03-evidence/output/[slug]-findings-ledger.md` | Only rows named in the brief | Reported magnitudes |
| Previous stage | `../01-method/output/[slug]-method-plan.md` | Per the pass table | Source for the method section |
| Previous stage | `../03-evidence/output/[slug]-results-summary.md` | Abstract pass only | Condensed findings for the abstract |
| Previous pass | `output/` | Per the pass table | The conclusions pass reads the results draft, the abstract pass reads the conclusions draft |
| Shared | `../../shared/scripts/slice-ledger.py` | (run it per ledger) | Emits only the rows the brief assigns, instead of a whole ledger |
| Reference | `references/section-conventions.md` | "Pass loading" and the section being drafted | Which rows to load, and the section's shape |
| House style | `../../house-style/voice.md` | Full file | Register and banned vocabulary |
| House style | `../../house-style/apa7.md` | "In-text citations" | Citation format |
| House style | `../../house-style/figures-and-tables.md` | "Referencing in text" | How to cite a figure or table |
| Shared | `../../shared/claim-conventions.md` | Full file | How to state a claim |

## Process

1. Ask the user which section to draft. Draft one section per run.
2. Read the pass loading table in `references/section-conventions.md` and load only the rows it names for this pass. Use the slice script for any ledger.
3. Draft the section following the arc in the brief.
4. Cite every substantive sentence with the C-NN or F-NN it rests on.
5. [Checkpoint] Present the draft with its ID coverage.
6. Run the Audit checks. If any fail, revise before saving.
7. Save to output/.

Execution order is introduction, method, results, conclusions and discussion, then
abstract. The abstract is numbered 00 because it comes first in the paper, and runs
last because it summarises the other four. It is the only section carrying no IDs.

## Checkpoints

| After Step | Agent Presents | Human Decides |
|------------|---------------|---------------|
| 5 | Draft, IDs cited, and IDs assigned but unused | Whether coverage and emphasis are right |

## Audit

| Check | Pass Condition |
|-------|---------------|
| ID coverage | Every ID the brief assigns to this section is cited, or explicitly deferred with a reason |
| No stray IDs | No ID is cited that the brief did not assign to this section |
| Word budget | Section length is within the brief's allocation |
| Section shape | Every element required by section conventions for this section is present |
| Results links literature | For the results section only, findings are linked back to claims where rubric B4.2 expects it |
| Voice constraints | The checklist in `../../house-style/voice.md` passes |

## Outputs

| Artifact | Location | Format |
|----------|----------|--------|
| Section draft | `output/[slug]-NN-sectionname.md` | Markdown, IDs cited inline |
