# Stage 07: Audit

Verify traceability and self-assess against the graded rubric.

## Inputs

| Source | File/Location | Section/Scope | Why |
|--------|--------------|---------------|-----|
| Shared | `../../shared/scripts/verify-ledgers.py` | (run once, before the first section pass, with `--ledger` given **twice**, claims and findings) | Mechanical ID check across all sections. One ledger reports the other's IDs as unresolved |
| Shared | `../../shared/scripts/check-counts.py` | (run once, before the first section pass) | Recomputes every derived count from the ledgers and fails on prose that contradicts them |
| Reference | `references/audit-criteria.md` | Full file, both passes | How to score, what the script misses, triage order |
| Previous stage | `../06-polish/output/polished/` | Section pass: the section being audited | The final prose |
| Previous stage | `../06-polish/output/[slug]-edit-log.md` | Section pass | What polish changed, and why |
| Previous stage | `../04-outline/output/[slug]-evidence-map.md` | Section pass | What should have been cited |
| Previous stage | `../04-outline/output/[slug]-rubric-map.md` | Section pass | Which criteria this section carries |
| Previous stage | `../02-literature/output/[slug]-claims-ledger.md` | Section pass: rows cited in this section | Resolve every C-NN and check magnitudes |
| Previous stage | `../03-evidence/output/[slug]-findings-ledger.md` | Section pass: rows cited in this section | Resolve every F-NN and check magnitudes |
| Assessment | `../../assessment/rubric-content.md` | Section pass: the criteria this section carries | The content criteria |
| Assessment | `../../assessment/rubric-style.md` | Aggregate pass | The seven style criteria, judged paper-wide |
| Assessment | `../../assessment/grading-bands.md` | Aggregate pass | Band definitions |
| Shared | `../../shared/templates/audit-report.md` | Aggregate pass | Report format and the insufficiency rule |

## Process

Runs in two passes. The section pass runs once per section. The aggregate pass runs once
at the end. Load only the rows marked for the pass being run.

1. Before the first section pass, run the ledger script across all polished sections. Record unresolved and never-cited IDs.
2. Section pass. For each criterion the rubric map assigns this section, look for the absence rather than the presence, then record score, band, evidence and location.
3. Check every number in the prose against its ledger row. Magnitude drift resolves cleanly and is still wrong.
4. Read the edit log for this section. Stage 06 gates substance preservation, so check only that the log accounts for what changed.
5. Walk the alignment links that touch this section.
6. Aggregate pass. Judge the style criteria paper-wide, then assemble both reports with the unsatisfactory count at the top.
7. [Checkpoint] Present every criterion scored below satisfactory, in triage order.
8. Run the Audit checks. If any fail, revise before saving.
9. Save to output/.

## Checkpoints

| After Step | Agent Presents | Human Decides |
|------------|---------------|---------------|
| 7 | Every criterion scored unsatisfactory, with its evidence and the stage that owns the cause | Whether to revise, send work back upstream, or accept the score |

## Audit

| Check | Pass Condition |
|-------|---------------|
| Script ran clean | No unresolved ID remains in any polished section |
| Counts agree with the ledgers | `check-counts.py` exits zero. Every total quoted in prose is recomputed, never retyped, because these go stale on every integration |
| Every criterion scored | All 35 criteria carry a score, a band, and a location |
| No location, no pass | No criterion is scored satisfactory without a section and paragraph |
| Magnitudes verified | Every number in the prose matches its ledger row |
| Edits accounted for | Every substantive change in this section has an edit log entry |
| Insufficiency rule | The count of unsatisfactory criteria appears at the top of the report. Two or more is flagged prominently, because the rubric then grades the paper insufficient |
| Sub-questions answered | Each sub-question posed in the introduction is answered in the conclusion |
| Cause named | Every unsatisfactory criterion names the stage that owns the fix |

## Outputs

| Artifact | Location | Format |
|----------|----------|--------|
| Traceability report | `output/[slug]-traceability-report.md` | ID by ID, where cited, whether resolved, whether the magnitude matches |
| Rubric self-assessment | `output/[slug]-rubric-selfassessment.md` | Criterion, score, band, evidence, location |
