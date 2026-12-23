# Validity and Reliability for Reviews

Rubric B5 requires the discussion to evaluate reliability, validity and usability as
three separate criteria, B5.5 to B5.7. This file says what each means for a literature
review rather than an experiment, and names the threats this topic carries.

Write the threats into the method plan's Limitations section while the protocol is
being designed. A limitation identified before the work starts is a design decision.
One identified afterwards is an excuse.

## Reliability

Whether repeating the process produces the same result.

| Threat | Control |
|--------|---------|
| Extraction drift across sources | A fixed template with a value for every field, including not reported |
| Inconsistent judgement on borderline sources | Criteria that apply without judgement, applied in a fixed order |
| Single-coder error | Double-code a subset and report the agreement |
| Search not repeatable | Record exact strings, databases and the date of search |

This paper is written by two authors, which makes double-coding available at no extra
recruitment cost. Code an overlapping subset independently, compare, report the
agreement and say how disagreements were settled. That converts the pair into a
reliability control, and it is concrete evidence for B5.5 that most student reviews
cannot offer.

## Validity

Whether the review measures what it claims to measure.

| Threat | Why it applies here | Control |
|--------|--------------------|---------|
| Boundary heterogeneity | The central threat. Chip-level and facility-level figures are different quantities | Record the boundary for every finding, compare only within a boundary, report cross-boundary comparisons as indicative |
| Baseline inconsistency | A percent reduction depends entirely on what it is measured against | Record every baseline, treat a missing baseline as unconvertible |
| Publication bias | Optimisation papers report improvements. Methods that failed are rarely published | Say so. Search preprints and grey literature, which carry more null results |
| Vendor reporting | Operators and model providers publish figures that reflect on them | Record publication status, and weigh industry figures separately from peer-reviewed ones |
| Hardware recency | Accelerator efficiency changes faster than the literature | Record hardware per finding. Report the date window and what falls outside it |
| Database coverage | No single index covers this literature | Use several, and declare which |
| Language restriction | Limiting to one language excludes work | Declare the restriction as a limitation |
| Construct slippage | "Energy consumption of AI systems" covers training, inference, and whole-facility load | Pin the construct in the scope, and exclude what is outside it explicitly |

Boundary heterogeneity deserves its own paragraph in the discussion. Sub-question 3
compares demand-side against infrastructure savings, and those two bodies of
literature habitually measure at different boundaries. Demand-side studies tend to
measure at chip or server level. Infrastructure studies tend to report facility
ratios. A comparison that ignores this overstates whichever side was measured more
generously, so the discussion must state which direction the bias runs.

## Usability

Rubric B5.7 asks whether the findings can be used. This is the criterion most often
left unaddressed, because it is not a property of the method.

Answer it concretely: who could act on these findings, what decision would change, and
what the findings do not support. For this paper the honest answers are likely to be
asymmetric. A practitioner can act on a per-query figure. A practitioner cannot act on
a facility PUE. Saying so is a usability finding, not a weakness.

## Scope as a validity control

Most of the threats above are managed by a tight scope rather than by analysis. Pin
these in the scope statement before searching:

- Inference, training, or both
- The measurement boundary the paper reports at
- Which model families and which hardware generations
- Whether embodied energy is in or out
- Whether emissions are in or out, given that they are not energy

A scope that leaves any of these open makes sub-question 3 unanswerable, because the
comparison has no fixed axis.

## What to write where

| Content | Destination |
|---------|-------------|
| Threats identified during protocol design | The method plan Limitations section |
| Reliability controls actually applied | Method section, analysis subsection |
| Evaluation of how well the controls worked | Discussion, B5.5 to B5.7 |
| Unconvertible findings and what they cost | Results to report, discussion to weigh |
