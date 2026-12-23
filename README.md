# Agentic Paper Pipeline

A Claude Code workflow that takes a research paper from search plan to finished document in
eight stages. The agent does the work, scripts check it, and a person decides at every
checkpoint. If a claim has no evidence behind it, the check fails.

I built it in September 2026 for a university research paper on AI energy use.

## How it works

Each stage is a folder with a contract (`CONTEXT.md`) that says what the agent may read,
what it must deliver, and which checks have to pass. The next stage only sees the output of
the earlier ones. That keeps the context small, and I can open every step as a plain file.

| Stage | What comes out |
|-------|----------------|
| 01 Method | Search plan, criteria, and rules for comparing numbers |
| 02 Literature | A ledger of claims, each with an ID and a source (`C-01`) |
| 03 Evidence | A ledger of measured results (`F-01`), with unit, baseline and boundary |
| 04 Outline | A map of which evidence belongs in which section |
| 05 Drafting | One section at a time, citing IDs from the ledgers |
| 06 Polish | Better wording, no new claims |
| 07 Audit | Every claim and number checked against the ledgers |
| 08 Assembly | The finished document |

## The checks

The scripts in `shared/scripts/` need no AI. They fail the run instead of warning, because a
checker that warns is a checker that gets ignored.

| Script | Fails when |
|--------|-----------|
| `verify-ledgers.py` | A draft cites evidence that does not exist |
| `check-counts.py` | A total in the text does not match the ledgers |
| `check-citations.py` | A citation is missing from the reference list, or the other way round |
| `slice-ledger.py` | The evidence map uses ID ranges, which used to drop rows silently |

On the finished paper, `verify-ledgers.py` found all 172 evidence IDs. Then I added one
made-up claim to a copy:

```
ledger IDs defined : 172
IDs cited in drafts: 173

UNRESOLVED (cited but not in any ledger):
  C-999  cited in demand-side-efficiency-00-abstract.md

exit 1
```

## Try it

1. Open the folder in Claude Code and type `setup`.
2. Add your own rubric (see `assessment/README.md`) and put your source PDFs in `sources/`.
3. Start with stage 01. Each stage stops and waits for your decision.

The checks need Python 3. Only `measure-docx-pages.py` needs an extra package, `fonttools`.
Stage 08 also needs Node.js and the docx skill (see `skills/README.md`).

## About the examples

The style guide, references and templates contain example sentences, numbers and quotes with
author names. They are made up to show the format. Do not cite them.

## What is not here

The papers, the source PDFs and the university's rubric are left out, because they are not
mine to share or contain personal details.

## Also mine

My part of a team project: an engine that spots when a chatbot's safety rules start to slip
during a conversation.
[guard-session on GitHub](https://github.com/Klairmonng/gemini-redteam/tree/feature/pid-85/guard-session/guard-session)
