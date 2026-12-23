# Stage 06: Polish

Raise register and consistency without changing substance.

## Inputs

| Source | File/Location | Section/Scope | Why |
|--------|--------------|---------------|-----|
| Previous stage | `../05-drafting/output/` | The section being polished | The draft to improve |
| Reference | `references/register-examples.md` | Full file | Target register, shown not described |
| House style | `../../house-style/voice.md` | Full file | Register rules |
| House style | `../../house-style/layout.md` | Full file | Paragraphing and headings |
| Assessment | `../../assessment/rubric-style.md` | Full file | The seven style criteria |
| Shared | `../../shared/scripts/voice-check.py` | (run it on the polished section) | Mechanical check for banned vocabulary and em dashes |

## Process

1. Polish one section per run, mirroring the source filename exactly.
2. Improve register, paragraphing and transitions. Do not add or remove a claim.
3. Record every substantive edit in the edit log with its type and the likely cause.
4. [Checkpoint] Present a diff summary against the stage 05 draft.
5. Run the voice check script, then the Audit checks. If any fail, revise before saving.
6. Save to `output/polished/`.

Stage 05 output freezes once this stage begins, so it stays available as the
provenance baseline. The polished copies are canonical for stages 07 and 08.

## Checkpoints

| After Step | Agent Presents | Human Decides |
|------------|---------------|---------------|
| 4 | Diff summary and the edit log entries for this section | Whether edits improved register without altering substance |

## Audit

| Check | Pass Condition |
|-------|---------------|
| No substance drift | Every ID cited in the stage 05 draft is still cited in the polished version |
| No new claims | The polished version introduces no claim absent from the draft |
| Filenames mirror | Each polished file matches its stage 05 counterpart exactly |
| Edit log complete | Every substantive edit has a log entry with type and cause |
| Style criteria | All seven rubric A criteria are satisfiable against this section |

## Outputs

| Artifact | Location | Format |
|----------|----------|--------|
| Polished section | `output/polished/[slug]-NN-sectionname.md` | Markdown, filenames mirroring stage 05 |
| Edit log | `output/[slug]-edit-log.md` | Stage, section, edit type, cause per row |
