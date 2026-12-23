# Stage 01: Method Protocol

Fix the review protocol before any searching begins, and collect the per-run details.

## Inputs

| Source | File/Location | Section/Scope | Why |
|--------|--------------|---------------|-----|
| User | (conversation) | Topic, questions, scope, energy boundary | Per-run detail, not in the questionnaire |
| User | (conversation) | **The institutional template, and the last graded paper if there is one** | The deliverable must match it. Collecting it at stage 08 means rebuilding |
| Shared | `../../shared/paper-meta.md` | Full file | Template for the per-run meta file |
| Reference | `references/review-methodology.md` | Full file | How to document a search strategy |
| Reference | `references/validity-reliability.md` | Full file | Review-specific validity threats |
| Reference | `references/energy-units.md` | Full file | Which conversions are feasible, before choosing a basis |
| Assessment | `../../assessment/rubric-content.md` | "B3 Method" | The five criteria this stage must satisfy |

## Process

1. Collect the per-run details from the user: topic, title, main question, three sub-questions, scope, and the energy measurement boundary. Write them to the meta file using the shared template.
2. Derive the topic slug from the title and record it in the meta file.
3. Write the search protocol: databases, query strings, date range, inclusion and exclusion criteria.
4. Write the extraction template, which is the coding scheme applied to every source.
5. Write the normalization protocol using `references/energy-units.md`: the chosen basis, the boundary, the assumptions per conversion, and the rule for figures that cannot be converted.
6. Write the analysis plan.
7. [Checkpoint] Present the protocol set for review.
8. Write the narrative method plan, including a Limitations section.
9. Run the Audit checks. If any fail, revise before saving.
10. Save to output/.

## Checkpoints

| After Step | Agent Presents | Human Decides |
|------------|---------------|---------------|
| 7 | Search strategy, inclusion and exclusion criteria, normalization basis | Whether the criteria are defensible and the basis makes sub-question 3 answerable |

## Audit

| Check | Pass Condition |
|-------|---------------|
| Institutional template located | The `Institutional template` field of the per-run meta names a file that exists. Ask for it; do not infer the layout from `../../house-style/layout.md`, which is only the fallback |
| Boundary declared | The energy measurement boundary is stated explicitly, not implied |
| Criteria are testable | Every inclusion and exclusion criterion can be applied to a paper without a judgement call |
| Normalization covers the units | The protocol names every unit expected in this literature and says how each converts |
| Rubric B3 coverage | Population, data collection, instruments, analysis, and argumentation each have a home |
| Limitations present | The method plan contains a Limitations section, which stage 05 loads |

## Outputs

| Artifact | Location | Format |
|----------|----------|--------|
| Per-run meta | `output/[slug]-meta.md` | Topic, title, questions, scope, boundary, slug |
| Search protocol | `output/[slug]-search-protocol.md` | Databases, strings, date range, criteria |
| Extraction template | `output/[slug]-extraction-template.md` | The coding scheme, one block per field |
| Normalization protocol | `output/[slug]-normalization-protocol.md` | Basis, baseline, conversion rules |
| Analysis plan | `output/[slug]-analysis-plan.md` | How synthesis and comparison proceed |
| Method plan | `output/[slug]-method-plan.md` | Narrative account, with Limitations section |
