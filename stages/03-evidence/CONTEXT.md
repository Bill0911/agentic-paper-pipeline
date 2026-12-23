# Stage 03: Evidence

Extract quantitative findings, normalise them, then build the comparison.

## Inputs

| Source | File/Location | Section/Scope | Why |
|--------|--------------|---------------|-----|
| Previous stage | `../02-literature/output/[slug]-screening-log.md` | Included rows, extraction pass | The corpus to extract numbers from |
| Previous stage | `../02-literature/output/[slug]-claims-ledger.md` | Extraction pass | Which sources carry quantitative results, and the group names to reuse |
| Previous stage | `../01-method/output/[slug]-normalization-protocol.md` | Extraction pass | The basis, boundary and conversion rules chosen in stage 01 |
| Shared | `../../shared/templates/findings-ledger.md` | Extraction pass | Ledger format |
| Shared | `../../shared/glossary.md` | Extraction pass | Group names already pinned |
| Reference | `references/results-reporting.md` | Synthesis pass | What the numbers may say, and the matrix structure |
| House style | `../../house-style/figures-and-tables.md` | Synthesis pass: "The four parts", "Table formatting", "Figure formatting", "Notes", "Rules specific to this paper" | Figure and table format |

## Process

Runs in two passes. Extraction runs once per source reporting a measurable effect.
Synthesis runs once at the end. Load only the rows marked for the pass being run.

1. Determine which pass is being run, and load accordingly.
2. Extraction pass. For each source reporting a measurable effect, extract the reported value with its unit, baseline, measurement boundary, and the model or hardware. Assign an ID of the form F-NN.
3. Set the Arm column to demand or supply for every row.
4. Apply the normalization protocol. Record both the original figure and the normalised one.
5. Flag any finding that cannot be normalised, with the reason. Do not drop it.
6. [Checkpoint] Present the normalised findings and the unconvertible set.
7. Synthesis pass. Group findings by the taxonomy stage 02 settled, and report ranges with counts rather than averages.
8. Build the comparison matrix in two blocks, comparing only within a boundary. Where boundaries do not meet, report two within-boundary comparisons and say a direct comparison is unsupported.
9. Write the results summary for the drafting stage, roughly 600 words.
10. Produce figures supporting the magnitude comparison.
11. [Checkpoint] Present the matrix and the summary.
12. Run the Audit checks. If any fail, revise before saving.
13. Save to output/.

## Checkpoints

| After Step | Agent Presents | Human Decides |
|------------|---------------|---------------|
| 6 | Normalised findings table plus the findings that resisted conversion | Whether conversions are sound and whether the unconvertible set is reportable |
| 11 | The comparison matrix and the results summary | Whether sub-question 3 is answered as far as the evidence allows |

## Audit

| Check | Pass Condition |
|-------|---------------|
| Every finding traces to a source | Each F-NN names its source and the page or table it came from |
| Four-part figures | Every reported value carries its unit, baseline and boundary |
| Counts stated | Every grouped statement names how many studies support it |
| Nulls present | Null and contrary findings appear in the same tables as the rest |
| No summing | No combined effect is asserted from separate measurements |
| Units are recorded | No F-NN holds a bare number without its original unit and baseline |
| Boundary is recorded | Each F-NN states its measurement boundary |
| Arm is set | Every F-NN is marked demand or supply |
| Unconvertible set is explicit | Findings that could not be normalised are counted and characterised, not omitted |
| No invented precision | No normalised value is more precise than the source it came from |
| Ranges not means | No average across heterogeneous studies appears |
| Comparison is two-sided | The matrix carries both demand-side and supply-side rows |
| Within-boundary only | No cross-boundary comparison is asserted without flagging it as unsupported |

## Outputs

| Artifact | Location | Format |
|----------|----------|--------|
| Findings ledger | `output/[slug]-findings-ledger.md` | F-NN rows, original and normalised figures |
| Comparison matrix | `output/[slug]-comparison-matrix.md` | Two blocks, demand and supply, normalised |
| Results summary | `output/[slug]-results-summary.md` | Roughly 600 words, for the drafting stage |
| Figures | `output/figures/` | Charts and tables with captions |
