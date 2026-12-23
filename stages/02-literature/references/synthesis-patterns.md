# Synthesis Patterns

How to turn a pile of extracted claims into a synthesis, a taxonomy and a gap
statement. What counts as a claim is in `../../../shared/claim-conventions.md`.

## Group by intervention, never by source

The single most common failure in a student review is a synthesis organised
source by source. It produces an annotated bibliography: Smith found X, then Lee found
Y, then Patel found Z. Nothing is compared, so nothing is synthesised.

Organise by the thing being claimed about. For this paper that means grouping by the
usage or implementation choice, which is the `Choice or topic` column of the claims
ledger.

| Organised by | Reads as | Use |
|-------------|----------|-----|
| Source | Annotated bibliography | Never |
| Chronology | A history of the field | Only where the field genuinely shifted |
| Intervention or choice | A synthesis | Default for this paper |
| Measurement approach | A methods critique | Useful inside the validity discussion |

## The grouping is the taxonomy

Sub-question 1 asks which usage and implementation choices have a measurable effect.
The answer is the set of groups the claims fall into, so the grouping is not
housekeeping ahead of the real work. It is the answer to the first sub-question.

Build it as extraction proceeds:

1. Extract a claim, and name the choice it concerns.
2. If that name exists, reuse it exactly. If it does not, create it and add it to
   `../../../shared/glossary.md` with a one-line definition.
3. When two names turn out to mean the same thing, merge them and update every row.
4. When one name covers two distinct mechanisms, split it.

Keep the vocabulary small and stable. Fifteen groups with three claims each is a
taxonomy. Forty groups with one claim each is a list.

Distinguish demand-side choices from supply-side factors as you group. Sub-question 3
compares the two arms, and a grouping that mixes them makes that comparison harder
later.

## Glossary discipline

This stage is where the paper's vocabulary gets fixed, so the glossary fills here
rather than at the end. Every term that names a choice, a boundary or a unit gets an
entry the first time it is used. A term used three ways across a synthesis reads as
imprecision, and rubric A7 scores consistency between components.

## Report disagreement, do not resolve it

Where sources conflict, both claims get rows and the synthesis says they conflict.
Deciding which is right is not this stage's job and usually not this paper's job.

Disagreement is a finding. It is often the most interesting thing a review has to
report, and in this topic it is common, because studies measure at different
boundaries and call the result the same thing. Naming a disagreement and identifying
its likely cause is stronger work than picking a winner.

## The Framing section

The synthesis carries a section called Framing, and stage 04 loads that section alone
when compiling the introduction brief. Write it so it stands without the rest of the
file:

- What the problem is and why it matters, in a few sentences
- How the literature currently divides the question
- Which groups matter most, and why
- No findings, no magnitudes, no citations of specific numbers

Anything the introduction needs must be in Framing. Anything in Framing that the
introduction would not use belongs in the body of the synthesis instead.

## From synthesis to gap

The gap is not a statement that more research is needed. It is a specific thing the
literature does not currently establish, and it has to be visible in the claims
ledger.

Three shapes that qualify, in rough order of strength:

| Shape | Looks like |
|-------|-----------|
| Unanswered comparison | Both arms are studied, but never placed on a common basis |
| Inconsistent measurement | The quantity is reported, but not comparably across studies |
| Uneven coverage | One arm is heavily studied and the other is not |

Name which claims support the gap. A gap nothing in the ledger points to is an
assertion, and stage 07 will not be able to trace it.

## Checks before handing off

| Check | Pass condition |
|-------|---------------|
| Grouped by claim, not by source | No paragraph in the synthesis is about one study |
| Taxonomy is stable | Every group name appears in the glossary, spelled identically everywhere |
| Both arms covered | Demand-side and supply-side groups both exist |
| Conflicts surfaced | Every contradiction between sources is stated, not smoothed over |
| Framing stands alone | Reading Framing without the rest of the file still makes sense |
| Gap is traceable | Every part of the gap statement points to claims in the ledger |
