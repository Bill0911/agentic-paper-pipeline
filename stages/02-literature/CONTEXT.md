# Stage 02: Literature

Execute the protocol: search, screen, extract, synthesise.

## Inputs

| Source | File/Location | Section/Scope | Why |
|--------|--------------|---------------|-----|
| User | `../../sources/` | Screening pass, titles and abstracts. Extraction pass, one full text | The candidate PDFs |
| Previous stage | `../01-method/output/[slug]-search-protocol.md` | Screening pass | Criteria to apply |
| Previous stage | `../01-method/output/[slug]-extraction-template.md` | Extraction pass | The coding scheme |
| Reference | `references/source-quality.md` | Screening pass | How to appraise a source |
| Reference | `references/synthesis-patterns.md` | Synthesis pass | How to group claims and write Framing |
| Shared | `../../shared/templates/claims-ledger.md` | Extraction pass | Ledger format |
| Shared | `../../shared/claim-conventions.md` | Extraction pass | How to state a claim |
| Shared | `../../shared/glossary.md` | Extraction and synthesis passes | Pinned terms, appended to as groups appear |

## Process

Runs in three passes. Screening covers the whole corpus, extraction runs once per
included source, synthesis runs once at the end. Load only the rows marked for the
pass being run.

1. Determine which pass is being run, and load accordingly.
2. Screening pass. Record the search as executed: what was run, where, when, how many hits.
3. Screen each candidate against the protocol criteria in order. Log every decision, and for exclusions the criterion number that removed it.
4. [Checkpoint] Present the screening outcome before extraction effort is spent.
5. Extraction pass, once per included source. Extract using the template, assigning each qualitative claim an ID of the form C-NN.
6. Name the choice each claim concerns. Reuse an existing name exactly, or create one and add it to the glossary.
7. Synthesis pass. Group claims by choice, which answers sub-question 1, and write the synthesis including a Framing section that stands alone.
8. Write the gap statement, naming the claims that support it.
9. Build the bibliography from the included sources.
10. [Checkpoint] Present the synthesis, the taxonomy and the gap.
11. Run the Audit checks. If any fail, revise before saving.
12. Save to output/.

## Checkpoints

| After Step | Agent Presents | Human Decides |
|------------|---------------|---------------|
| 4 | Included and excluded counts, with exclusion reasons grouped | Whether the corpus is right before extraction begins |
| 10 | Group names with claim counts, the Framing section, and the gap | Whether the taxonomy answers sub-question 1 and the gap is supported |

## Audit

| Check | Pass Condition |
|-------|---------------|
| Screening is complete | Every file in `sources/` appears in the screening log as included or excluded with a reason |
| IDs are unique | No C-NN is used twice |
| Every claim is sourced | Every C-NN names a source and a location within it |
| Taxonomy is stable | Every group name appears in the glossary, spelled identically in every row |
| Both arms covered | Demand-side and supply-side groups both exist |
| Framing stands alone | Reading the Framing section without the rest of the file still makes sense |
| Gap is traceable | Every part of the gap statement points to claims in the ledger |
| Bib matches corpus | Every included source has a bib entry, and no bib entry lacks an included source |

## Outputs

| Artifact | Location | Format |
|----------|----------|--------|
| Search log | `output/[slug]-search-log.md` | Query, source, date, hit count per row |
| Screening log | `output/[slug]-screening-log.md` | One row per candidate, decision and criterion |
| Claims ledger | `output/[slug]-claims-ledger.md` | C-NN rows per the shared template |
| Synthesis | `output/[slug]-synthesis.md` | Grouped narrative, with Framing section |
| Gap statement | `output/[slug]-gap-statement.md` | The gap this paper addresses |
| Bibliography | `output/references.bib` | BibTeX |
