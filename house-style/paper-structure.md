# Paper Structure

The order of the parts, and the boundaries between them. A whole-paper view.

What this file does not own:

| Concern | Owner |
|---------|-------|
| What goes inside one section | `../stages/05-drafting/references/section-conventions.md` |
| Whether each required part is present | `../assessment/form-aspects-check.md` |
| Words and pages per section | `../stages/04-outline/references/page-budget.md` |
| Fonts, margins, heading format | `layout.md` |
| Citations and reference entries | `apa7.md` |
| Table and figure format | `figures-and-tables.md` |

## Document order

| Position | Part | Page-constrained |
|----------|------|------------------|
| 1 | Title page | No |
| 2 | Abstract | No, but it has a word limit |
| 3 | Table of contents, if the template requires one | No |
| 4 | Introduction | No |
| 5 | Method | No |
| 6 | Results | **Yes, strictly 8 to 10 pages** |
| 7 | Conclusions and discussion | No |
| 8 | Literature list | No |
| 9 | Appendices, if any | No |

The required parts are fixed by the assessment form. Do not add, merge or rename a
section. "Conclusions and discussion" is one part, not two, and it is graded as one.

Results alone carries the 8 to 10 page requirement, and it is a hard form-check item.
Every other section is uncounted, and the paper as a whole is expected to run roughly
20 to 40 pages. Allocation is in
`../stages/04-outline/references/page-budget.md`.

## Section boundaries

Most structural defects in a review are misplaced content rather than missing
content. Each section carries one kind of statement.

| Section | Carries | Must not carry |
|---------|---------|----------------|
| Abstract | A summary of the four sections below it | Anything absent from those sections. No citations. No evidence IDs |
| Introduction | The problem, the literature framing, the gap, the questions, the scope, the reading guide | Findings. Method detail. Any F-NN |
| Method | How sources were found, screened, extracted, normalised, and why | Findings. Interpretation. Any figure of outcome |
| Results | What the included studies report, organised by sub-question | Interpretation. Recommendations. Method detail |
| Conclusions and discussion | Answers, interpretation, reliability, validity, usability, recommendations | Any finding not already reported in Results |
| Literature list | Every cited source, and nothing else | Uncited works. Background reading |

Two boundaries need care in this paper.

**Results may link findings to literature.** Rubric B4.2 scores whether the author's
own input is evident and whether existing literature is connected to it. So a results
paragraph may cite a C-NN to place a finding against what the literature expected.
What it may not do is evaluate, recommend, or weigh reliability. The test: reporting
that a finding contradicts an earlier claim belongs in Results; arguing about why it
contradicts belongs in the discussion.

**Method carries the search narrative, not its outcome counts as a result.** The flow
from records found to studies included is method, even though it contains numbers.
Those numbers describe the corpus, not the phenomenon.

## Evidence distribution

A structural consequence of the ledgers. Stage 04 assigns IDs to sections, and the
shape should come out roughly like this.

| Section | Expected IDs |
|---------|-------------|
| Abstract | None |
| Introduction | Mostly C-NN |
| Method | Few or none. Method cites protocol sources, not claims |
| Results | Mostly F-NN, with C-NN where B4.2 applies |
| Conclusions and discussion | F-NN already reported in Results |

An evidence map that puts F-NN in the introduction, or introduces new F-NN in the
discussion, signals a boundary problem rather than an emphasis choice.

## Subdividing sections

Use level 2 headings inside a section, and stop there unless the content genuinely
nests. Heading format is in `layout.md`.

- **Results is subdivided by sub-question**, in the order the introduction poses
  them. Three sub-questions means three subsections. This is the single most useful
  structural decision in the paper, because it makes sub-question coverage visible
  to an examiner at a glance.
- **Method is subdivided by review step**: search, screening, extraction, analysis.
  That order mirrors rubric B3 and makes each of its five criteria easy to locate.
- **Conclusions and discussion** answers each sub-question, then the main question,
  then turns to reliability, validity and usability, then recommendations.
- Introduction and abstract run as continuous prose with no subheadings.

## Sub-question coverage

Each sub-question appears three times, doing a different job each time.

| Where | Job |
|-------|-----|
| Introduction | Stated, with its objective |
| Results | Answered from the evidence |
| Conclusions and discussion | Answered in plain terms, then interpreted |

A sub-question stated in the introduction and never answered is the most expensive
structural failure available, because it costs criteria in B2, B4 and B5 at once.

## Where review-specific material goes

| Material | Section |
|----------|---------|
| Search strategy and databases | Method |
| Inclusion and exclusion criteria | Method |
| Screening flow figure | Method |
| Extraction template description | Method |
| Normalisation basis and baseline | Method |
| Taxonomy of usage choices, sub-question 1 | Results |
| Reported magnitudes, sub-question 2 | Results |
| Comparison matrix, sub-question 3 | Results |
| Findings that resisted normalisation | Results to report, discussion to weigh |
| Publication bias and heterogeneity | Conclusions and discussion |
| Full search strings, if long | Appendix |

## Boundary checks

| Check | Pass condition |
|-------|---------------|
| Parts present and ordered | All nine positions appear in the order above |
| No section renamed | Headings match the assessment form's wording |
| No findings before Results | No F-NN appears in the introduction or method |
| No new findings after Results | Every F-NN in the discussion was reported in Results |
| Results subdivided by sub-question | One subsection per sub-question, in introduction order |
| Every sub-question answered | Each appears in all three places in the table above |
