# Results Reporting

How to state a finding, how to aggregate a group of them, and how to build the
comparison that answers sub-question 3.

Field rules for the ledger are in `../../../shared/templates/findings-ledger.md`.
Conversion mechanics are in `../../01-method/references/energy-units.md`. Figure and
table format is in `../../../house-style/figures-and-tables.md`. This file covers what
the numbers are allowed to say.

## Reporting a single finding

Every reported figure carries four things: the value, its unit, its baseline, and its
measurement boundary. A figure missing any of them is reported as incomplete rather
than cleaned up.

**Do not invent precision.** A source saying "roughly 30%" is reported as roughly 30%,
not as 30.0%. Carrying a normalised value to two decimals when the input was a rounded
percentage manufactures confidence the evidence does not support. Match the precision
of the weakest input in the calculation.

**Name the count.** A statement resting on one study and a statement resting on nine
are different statements, and the reader cannot tell them apart unless told. Write
"one study reports" or "seven of eleven studies report".

## Reporting a group of findings

Findings group by intervention, using the taxonomy stage 02 settled. Do not re-invent
group names here.

**Report ranges, not averages.** A mean across heterogeneous studies implies a common
population that does not exist. "Reductions range from 8% to 41% across six studies"
is honest. "An average reduction of 24%" is not, because the studies measured
different models on different hardware against different baselines.

**Report the spread and say what drives it.** Where a range is wide, the interesting
content is usually why. Different boundaries, different baselines and different
hardware generations are the three usual causes in this literature, and naming the
cause is stronger than reporting the range alone.

**Never sum interventions.** Two choices each reducing energy by 30% do not combine to
60%. Savings interact, and almost no source measures them in combination. If the paper
discusses combined effects at all, it says explicitly that the combination is not
measured.

## Null and contrary findings

These get the same prominence as supporting findings. Same section, same table, no
relegation to a footnote.

This matters more here than in most topics. Optimisation papers are published when the
optimisation worked, so the literature is already biased toward positive results. Every
null finding the corpus contains is therefore worth more than its count suggests, and
reporting them is part of what the validity discussion rests on.

## The unconvertible set

Findings that resisted normalisation are reported as a group, not dropped and not
silently folded into the converted ones.

Say how many there are, what they have in common, and what their absence costs. A
corpus where nine of thirty findings could not be placed on a common basis has said
something substantial about the state of measurement in the field, and that belongs in
the results rather than only in the discussion.

## The comparison matrix

This artifact answers sub-question 3. Structure it in two blocks so the arms stay
visibly separate.

| Arm | Intervention | Effect range, normalised | n | Boundary | Evidence tier |
|-----|-------------|--------------------------|---|----------|---------------|
| demand | Request batching | 12% to 31% | 4 | server | 1, 2 |
| demand | Shorter prompts | 6% to 64% | 7 | chip, server | 2 |
| supply | Cooling efficiency | not convertible | 3 | facility | 3, 4 |
| supply | Hardware generation | 1.6x to 2.9x | 5 | chip | 1 |

**Compare only within a boundary.** This is the rule the whole matrix depends on.
Demand-side studies tend to measure at chip or server level. Supply-side studies tend
to report facility ratios. Placing those side by side and declaring a winner is not a
comparison, it is a category error.

Where the boundaries do not meet, the honest output is two within-boundary comparisons
plus a statement that a direct cross-boundary comparison is not supported by the
available evidence. That is a legitimate answer to sub-question 3. It is not a failure
to answer it, and saying so plainly is better work than forcing a single number.

**What the matrix must not claim:** that effects add, that a range is a prediction,
that a larger range means a larger effect, or that an unconvertible row is a smaller
effect than a convertible one.

## The results summary

The results summary, written to `output/[slug]-results-summary.md`, is read later by the drafting stage, including the abstract pass,
which sees no ledger at all. Write it for that reader.

It carries, in order: how many studies contributed findings, the group names and their
ranges, the unconvertible count, the two within-boundary comparisons, and the single
most defensible statement the evidence supports. Keep it short enough to be loaded
whole, roughly 600 words.

It is a condensation, not a draft of the Results section. No interpretation, no
recommendations.

Verification of these rules happens in stage 03's Audit table.
