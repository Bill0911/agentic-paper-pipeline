# Audit Report Template

Format for `07-audit/output/[slug]-rubric-selfassessment.md`. One row per rubric
criterion. All 35 criteria appear, whether or not they scored well: 7 style and 28 content,
verified against the source assessment form on 12 September 2026.

Criteria are defined in `../../assessment/rubric-style.md` and
`../../assessment/rubric-content.md`. Bands are in `../../assessment/grading-bands.md`.

## Format

| Criterion | Score | Band | Evidence | Section |
|-----------|-------|------|----------|---------|
| A1 | satisfactory | 4 | Title names both the subject and the demand-side angle | Title page |
| B2.5 | satisfactory | 3 | Scope paragraph states the energy boundary and excludes training | Introduction |
| B3.2 | unsatisfactory | 2 | Search log records databases but not date ranges | Method |
| B5.6 | satisfactory | 4 | Validity subsection addresses boundary mixing across 11 findings | Discussion |

## Fields

| Field | Rule |
|-------|------|
| Criterion | The rubric identifier: `A1` to `A7`, or `B1.1` to `B5.7`. Use the identifier, not a paraphrase of the criterion |
| Score | `satisfactory` or `unsatisfactory`. The assessment form offers no middle option, so do not invent one |
| Band | 1 to 5, per the grading bands. Band 3 is the level of a starting bachelor in ICT |
| Evidence | What in the paper satisfies the criterion, or what is missing. Point to a location or quote a fragment. An assertion with no location is not evidence |
| Section | Where the criterion is carried, which must match the assignment in the rubric map |

## Rules

- **All 35 criteria get a row.** A criterion with no row reads as an oversight, and
  rubric coverage is itself gradeable.
- **Count the unsatisfactory rows.** At most one sub-section may be insufficient. Two
  or more and the paper grades insufficient overall, so the count belongs at the top
  of the report where it cannot be missed.
- **Evidence for an unsatisfactory score says what would fix it.** The report is an
  instruction to revise, not a verdict.
- **Do not score generously.** A self-assessment that finds nothing wrong has not
  been run. The U-shaped pattern in practice is that alignment defects cluster at the
  end of a pipeline, which is exactly where this stage sits.
- Section assignments come from the rubric map. A mismatch between this report and
  the rubric map means one of them is wrong, and the map is canonical.
