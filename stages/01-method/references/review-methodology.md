# Review Methodology

How to document a literature review so that its method section is reproducible and
its search is defensible. Rubric B3 scores five criteria from this, so each is named
where it applies.

The protocol is written before searching begins. A search strategy reconstructed
afterwards describes what was found rather than what was sought, and that is the
validity problem rubric B5 asks the paper to evaluate.

## Population and sample

Rubric B3.1 asks for population and sample. For a review these are:

- **Population**: the body of published work on the topic, bounded by the scope. Say
  what the boundary is, including what is deliberately outside it.
- **Sample**: the studies that survived screening. Report the count, and report the
  funnel that produced it.

## Search strategy

Rubric B3.2 asks for data collection. Record enough that another person could repeat
the search and land on a comparable set.

| Element | What to record |
|---------|----------------|
| Databases | Each one by name. Cover at least one indexing service and one preprint server |
| Query strings | The exact string per database, including boolean structure and truncation |
| Date range | Start and end, with the reason for the start date |
| Language | Which languages were accepted |
| Date of search | Databases change. A search is a snapshot |
| Grey literature | Whether agency and operator reports were included, and how they were found |

For this topic the relevant services are the indexing databases, the preprint
servers where much of this literature first appears, and the grey literature from
energy agencies and datacentre operators. Omitting grey literature would exclude much
of the infrastructure evidence that sub-question 3 needs.

Supplementary methods are legitimate and must be declared: backward citation chasing
from included studies, forward citation tracking, and hand-searching specific venues.

## Inclusion and exclusion criteria

Every criterion must be applicable without a judgement call. "High quality" is not a
criterion. "Reports a quantitative energy figure with a stated baseline" is.

Write them as a list that can be applied in order, so screening is mechanical:

1. Topic relevance, stated concretely
2. Outcome reported, stated as the minimum data a study must carry
3. Publication type accepted
4. Date window
5. Language
6. Accessibility of the full text

Each exclusion is logged against the first criterion it fails, which keeps the counts
unambiguous.

## Screening

Two stages, logged separately.

- **Title and abstract.** Fast, liberal. When in doubt, keep it for full-text review.
- **Full text.** Strict, against the criteria in order.

Log every candidate with its decision and, for exclusions, the criterion number that
removed it. The log is what makes the flow figure possible and what evidences B3.1
and B3.2. A screening log written after the fact is not a log.

## Extraction template

Rubric B3.3 asks for instruments. In a review the extraction template is the
instrument, so it is described in the method section, not hidden in an appendix.

A good template names every field, says what belongs in it, and says what to write
when a source is silent. "Not reported" must be an available value in every field,
because the alternative is a blank cell that reads as an oversight.

The ledger formats in `../../../shared/templates/` are the extraction template for
this workspace. The method section describes them in prose.

## Analysis

Rubric B3.4 asks for analysis. State the approach before seeing the data:

- How findings are grouped
- How incommensurable figures are handled
- Whether any synthesis is quantitative, and if so on what basis
- How disagreement between sources is reported rather than resolved

Unit normalisation is the analytic core of this paper. See `energy-units.md`.

## Argumentation

Rubric B3.5 scores the argumentation of methodological choices. Every non-obvious
decision carries its reason in the method section: why a review rather than new
measurement, why these databases, why this date window, why this normalisation basis,
why these exclusions. A method section that states choices without reasons satisfies
B3.1 through B3.4 and fails B3.5.
