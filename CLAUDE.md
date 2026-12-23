# Paper Workspace

Produces an Applied AI research paper from a corpus of sources, assessed against a
fixed institutional rubric.

## Folder Map

```
agentic-paper-pipeline/
├── CLAUDE.md       (you are here)
├── CONTEXT.md      (task routing: read this next)
├── sources/        per-run input, the PDFs
├── setup/          onboarding questionnaire
├── skills/         where the docx skill goes (not included, see skills/README.md)
├── assessment/     your rubric, form check, grading bands (not included, see its README.md)
├── house-style/    APA, voice, structure, figures, layout
├── shared/         templates, scripts, cross-stage files
└── stages/         01-method 02-literature 03-evidence 04-outline
                    05-drafting 06-polish 07-audit 08-assembly
```

Every stage folder holds `CONTEXT.md`, `references/` and `output/`. Folder and file
names are lowercase-with-hyphens. Per-run artifacts are named `[slug]-artifact.md`,
where the slug is set by stage 01.

Task routing lives in `CONTEXT.md`. Read it to find the right stage.

## Triggers

| Keyword | Action |
|---------|--------|
| `setup` | Run `setup/questionnaire.md`, collect answers, replace every placeholder, then confirm none remain |
| `status` | Scan `stages/*/output/`. A folder holding files other than `.gitkeep` is COMPLETE, otherwise PENDING. Render the eight stages in order with each status below it |

## What to Load

Loading more files does not improve output, it dilutes attention. Each stage's
`CONTEXT.md` Inputs table is authoritative. This is the summary.

| Task | Load | Skip |
|------|------|------|
| Write the protocol | `stages/01-method/`, `shared/paper-meta.md` | Ledgers, drafts, house style |
| Extract sources | `stages/02-literature/`, stage 01 output, claims template | House style, later stages |
| Quantify and compare | `stages/03-evidence/`, stage 01 protocol, findings template | House style, drafts |
| Outline and bind | `stages/04-outline/`, ledger indexes, `assessment/` | `voice.md`, drafts |
| Draft a section | `stages/05-drafting/`, the brief, ledger slices, `house-style/` | Whole ledgers, other sections |
| Polish a section | `stages/06-polish/`, one draft, `rubric-style.md` | Ledgers, other sections |
| Audit | `stages/07-audit/`, polished sections, the maps, ledgers | `house-style/` |
| Build | `stages/08-assembly/`, polished sections, the docx setup guide | Ledgers, drafts |

Stages 04 and 05 run in passes. Load only the rows for the pass being run.

## Stage Handoffs

Each stage writes to its own `output/`. The next stage reads from there, including
any edits left behind.
