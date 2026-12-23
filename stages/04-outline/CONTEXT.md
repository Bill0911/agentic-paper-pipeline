# Stage 04: Outline

Bind evidence to sections, then compile a drafting brief for each section.

## Inputs

| Source | File/Location | Section/Scope | Why |
|--------|--------------|---------------|-----|
| Script | `../../shared/scripts/index-ledger.py` | (run it on both ledgers) | ID and one-line summary only, not whole rows |
| Previous stage | `../02-literature/output/[slug]-claims-ledger.md` | Index form, pass 1 | All C-NN available to assign |
| Previous stage | `../03-evidence/output/[slug]-findings-ledger.md` | Index form, pass 1 | All F-NN available to assign |
| Previous stage | `../03-evidence/output/[slug]-comparison-matrix.md` | Full file, pass 1 | The sub-question 3 material |
| Previous stage | `../02-literature/output/[slug]-gap-statement.md` | Full file, pass 2 | Condensed into the introduction brief |
| Previous stage | `../02-literature/output/[slug]-synthesis.md` | "Framing", pass 2 | Condensed into the introduction brief |
| Previous stage | `../01-method/output/[slug]-meta.md` | Full file, pass 2 | Questions and scope for the briefs |
| Reference | `references/page-budget.md` | Full file | Word allocation per section |
| Assessment | `../../assessment/rubric-content.md` | Full file, pass 1 | Criteria to distribute across sections |
| House style | `../../house-style/paper-structure.md` | "Section boundaries" and "Subdividing sections" | Where content may go |

## Process

Runs in two passes. Pass 1 binds, pass 2 compiles. Load only the rows marked for the
pass being run.

1. Run the index script on both ledgers. Work from the indexes, not the full ledgers.
2. Draft the section arc and allocate words per section against the page budget.
3. Map each sub-question to the section or sections that answer it.
4. Map each rubric criterion to the section that carries it. Every criterion must land somewhere.
5. Assign every C-NN and F-NN to exactly one section. Flag any ID assigned nowhere.
6. [Checkpoint] Present the four maps together. This ends pass 1.
7. For each section, compile a brief from the maps plus the gap statement, the synthesis Framing section and the meta file. Condense rather than copy: a brief is a working instruction, not an anthology.
8. [Checkpoint] Present the five briefs.
9. Run the Audit checks. If any fail, revise before saving.
10. Save to output/.

## Checkpoints

| After Step | Agent Presents | Human Decides |
|------------|---------------|---------------|
| 6 | Outline, question map, rubric map, evidence map, plus any unassigned IDs | Whether emphasis and evidence distribution are right |
| 8 | The five section briefs | Whether each section has what it needs and nothing it does not |

## Audit

| Check | Pass Condition |
|-------|---------------|
| Every criterion lands | All 35 rubric criteria appear in the rubric map against a section |
| Every sub-question lands | All three sub-questions appear in the question map against a section |
| Evidence is fully assigned | Every C-NN and F-NN is assigned to a section, or listed as deliberately unused |
| No double assignment | No ID is assigned to two sections |
| Results budget | The three Results subsections are allocated to total 8 to 10 pages, and every other section has an indicative target |
| Briefs are complete | Each of the five sections has a brief naming its arc, word budget, assigned IDs and rubric criteria |
| Briefs are condensed | No brief exceeds 700 tokens, roughly 500 words |
| Boundaries respected | No brief assigns an F-NN to the introduction or a new finding to the discussion |

## Outputs

| Artifact | Location | Format |
|----------|----------|--------|
| Outline | `output/[slug]-outline.md` | Section arc with word allocations |
| Question map | `output/[slug]-question-map.md` | Sub-question to section |
| Rubric map | `output/[slug]-rubric-map.md` | Criterion to section |
| Evidence map | `output/[slug]-evidence-map.md` | Section to C-NN and F-NN lists |
| Drafting brief | `output/[slug]-drafting-brief.md` | One block per section, compiled from the maps |

The four maps are canonical. The brief is the compiled form stage 05 reads, and stage
07 audits against the maps rather than the brief.
