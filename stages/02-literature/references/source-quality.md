# Source Quality

How to appraise a source during screening and what to record about it. Rubric B4.5
scores five dimensions by name, so this file is organised around them.

What counts as a claim is in `../../../shared/claim-conventions.md`. The field rules
for recording one are in `../../../shared/templates/claims-ledger.md`. This file
covers judging the source itself.

## The five dimensions

| Dimension | Question | Where it is evidenced |
|-----------|----------|----------------------|
| Amount | Are there enough sources to support the claims made? | The screening log count |
| Completeness | Does the corpus cover both arms, demand side and supply side? | The claims ledger grouping |
| Timeliness | Is the evidence current enough for a field that moves this fast? | The date window and hardware recorded per finding |
| Quality | Is each source credible, and by what standard? | The quality note column |
| Relevance | Does each source bear on a sub-question? | Every claim maps to a grouping |

Completeness is the dimension most easily failed here. A corpus of thirty papers on
prompt efficiency and two on datacentre infrastructure cannot answer sub-question 3,
however good the thirty are.

## Publication status tiers

Record the tier in the quality note. Tier is not a reason to exclude, it is a reason
to weigh.

| Tier | What it is | How to treat it |
|------|-----------|-----------------|
| 1 | Peer-reviewed journal or conference paper | Strongest. Prefer where a choice exists |
| 2 | Preprint, typically arXiv | Usable. Check whether a peer-reviewed version now exists and cite that instead |
| 3 | Agency or institutional report | Authoritative for aggregate and facility data, usually not per-task |
| 4 | Operator or vendor report | Often the only source of facility figures, and written by an interested party |
| 5 | Engineering blog post | Usable for method detail and direction. Weak for magnitude |
| 6 | Press coverage | Not a source. Find what it is reporting on |

Much of this literature sits in tier 2, and a good part of the infrastructure evidence
sits in tiers 3 and 4. Excluding tiers 3 and 4 would leave sub-question 3 with no
supply-side evidence, so include them and let the quality note carry the caveat.

## Timeliness

Calendar year is the weaker signal. Hardware generation is the stronger one, because
accelerator efficiency changes faster than the publication cycle. A 2020 result
measured on a V100 describes hardware two generations old.

Record both the year and the hardware. Set the date window in the protocol with a
stated reason, and report what falls outside it rather than silently dropping it.

## Usability for this paper

A source can be excellent and still carry nothing this review can use. During
full-text screening, check whether it reports:

1. A quantitative energy figure, not only a direction
2. A baseline the figure is measured against
3. The measurement boundary
4. The hardware or model measured

A source meeting none of these may still earn a place in the claims ledger as a
qualitative claim. It cannot enter the findings ledger.

## Red flags

None of these is automatically disqualifying. Each one goes in the quality note.

- No method section, so the figure cannot be interpreted
- A percentage with no baseline stated anywhere
- A benchmark with no hardware, batch size or precision given
- A vendor figure with no independent verification and no methodology
- A figure the source itself took from elsewhere, which means the original is the
  source and should be chased
- An aggregate facility figure presented as though it were per-task
- A result reported only in a press release or a slide

## Conflict of interest

Record who funded the work and who published it when either party has a stake in the
result. This matters more than usual here, because the organisations that operate the
infrastructure are also the main publishers of data about its efficiency. Noting it is
not an accusation, and omitting it weakens the validity discussion.

## How many sources

The honest answer is that it depends on how much of the corpus survives the usability
check above. Report the funnel rather than a target: records found, records screened,
full texts assessed, studies included, and how many of those carry a usable
quantitative figure. A review that includes forty sources of which six report a
baseline should say so, because that ratio is itself a finding about the field.
