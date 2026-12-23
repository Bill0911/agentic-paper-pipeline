# Figures and Tables

How to number, caption, format and reference them. APA 7 gives tables and figures the
same four-part structure, which is a change from the 6th edition.

Citation format lives in `apa7.md`. Section order lives in `paper-structure.md`.
Page and font settings live in `layout.md`. This file covers the objects themselves.

The form aspects check scores this as a binary: text must be supported by figures and
tables, both deployed and referenced. An unreferenced figure fails it.

## The four parts

Every table and every figure has the same four components, in this order.

| Part | Table | Figure |
|------|-------|--------|
| 1. Number | `Table 1` bold, flush left | `Figure 1` bold, flush left |
| 2. Title | Next line, italic, Title Case, flush left | Next line, italic, Title Case, flush left |
| 3. Body | The table grid | The image, chart or diagram |
| 4. Note | Below the body, only if needed | Below the body, only if needed |

Number them in the order they are first mentioned in the text. Tables and figures
carry separate sequences: Table 1, Table 2 and Figure 1, Figure 2 can coexist.

Never write "the table below" or "the figure above". Position shifts when the
document is rebuilt. Always reference by number.

## Referencing in text

Every table and figure is mentioned at least once before it appears.

    Demand-side reductions cluster between 10% and 40% (Table 2).
    Figure 1 shows the screening outcome.

Capitalise the word when it carries a number: `Table 2`, not `table 2`. A figure that
no sentence points to does not belong in the paper. Either reference it or cut it.

## Table formatting

- No vertical lines anywhere.
- Horizontal lines only above and below the column headings, and below the last row.
- Column headings are brief, and every one carries its unit.
- Align numbers on the decimal point. Keep decimal places consistent within a column.
- Use an en dash or the word "to" for ranges, never a hyphen between numbers.
- Leave a cell empty only when the value does not apply. If data is missing, write
  "not reported" rather than leaving a gap that looks like an oversight.

"Not reported" is a finding in its own right in this paper. Several studies omit
baselines or boundaries, and showing that in a table supports the discussion of
validity.

## Figure formatting

- Axis labels on both axes, each with its unit.
- Legend inside the figure area, not in the caption.
- Readable in greyscale. Do not rely on colour alone to distinguish series.
- No chart junk: no 3D effects, no gradients, no shadows.
- Start a bar chart's value axis at zero. A truncated axis exaggerates differences,
  which matters here because the paper's whole argument is about magnitude.

## Notes

A note explains what the title cannot. Keep it short. Order is general, then
specific, then probability.

    Note. Values normalised to watt-hours per task. Boundary is server-level,
    excluding cooling. Adapted from Patterson et al. (2021).

A note is where you credit a borrowed or adapted table or figure. Reproducing one
from another paper needs both a citation and, strictly, permission. Building your own
from their numbers needs only the citation, and is the safer route.

## Rules specific to this paper

**Every table and figure states its measurement boundary.** Chip, server,
datacentre-with-cooling, or embodied. A comparison that silently mixes boundaries is
the central validity threat in this topic, and the discussion has to address it. Put
the boundary in the title, a column heading, or the note. Never leave it implied.

**Every number carries its unit at the point of display.** Watt-hours per task,
joules per token, percent reduction. The reader should never have to hunt back to the
method section to learn what a column means.

**Normalised and original figures both appear where space allows.** The findings
ledger holds both. A table that shows only the normalised value hides the conversion,
and the conversion is a methodological choice a reader may want to check.

**The screening outcome should be a figure in the method section.** A flow diagram
running from records found, through records screened, to studies included, with
exclusion counts and reasons at each step, is the clearest available evidence for
rubric B3.1 and B3.2. Build it from the screening log produced in stage 02.

**The comparison matrix should be a table in the results section.** It answers
sub-question 3 directly. Demand-side interventions as rows, supply-side factors as
the contrast, with the normalised basis stated in the title.

## Placement

Embed each table and figure in the text, shortly after the paragraph that first
references it. Do not group them at the end.

Do not split a table across pages if it fits on one. If it must break, repeat the
column headings on the continuation.

Figures and tables count toward the page budget. See
`../stages/04-outline/references/page-budget.md` for the allocation.
