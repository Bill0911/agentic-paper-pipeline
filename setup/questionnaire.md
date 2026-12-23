# Setup: Paper Workspace

Answer everything in one message. Skip anything where the default works for you.

These questions configure the workspace itself. They are asked once and never again.
Your topic, research questions and scope are **not** here: stage 01 collects those
conversationally at the start of each paper, because they change every run.

---

**1. Which institution and programme is this for?**

Populates `{{INSTITUTION}}` and `{{PROGRAMME}}`.
Appears in: `house-style/layout.md`, `shared/paper-meta.md`.
No default.

Derived without asking:
- `{{CITATION_STYLE}}` becomes APA 7.
- `{{ASSESSMENT_VERSION}}` becomes 2026-2027-1.0, read from the assessment form.

**2. Which deliverable is this?**

Populates `{{DELIVERABLE_TYPE}}`.
Appears in: `shared/paper-meta.md`, `assessment/grading-bands.md`.
Choose one:
- `research paper` (written in pairs, Appendix 9)
- `working paper` (written in project groups, Appendix 10)

Default: research paper. The two rubrics are identical, so this only changes
authorship wording.

**3. First author: name and student number?**

Populates `{{AUTHOR_1_NAME}}` and `{{AUTHOR_1_STUDENT_NUMBER}}`.
Appears in: `shared/paper-meta.md`.

**4. Second author: name and student number?**

Populates `{{AUTHOR_2_NAME}}` and `{{AUTHOR_2_STUDENT_NUMBER}}`.
Appears in: `shared/paper-meta.md`.
Default: leave blank if you are writing alone.

**5. Who are the two examiners?**

Populates `{{EXAMINER_1}}` and `{{EXAMINER_2}}`.
Appears in: `shared/paper-meta.md`.
Default: leave blank and fill in before submission.

**6. What is the submission date?**

Populates `{{SUBMISSION_DATE}}`.
Appears in: `shared/paper-meta.md`.
Example: Friday, September 25, 2026.

**7. How is the 8 to 10 page count measured?**

Populates `{{PAGE_BUDGET_BASIS}}`.
Appears in: `assessment/form-aspects-check.md`,
`stages/04-outline/references/page-budget.md`.

Confirmed for this programme: the 8 to 10 pages apply to the Results chapter only,
and strictly. No other section is counted. The paper as a whole typically runs 20 to
40 pages. This drives word allocation in stages 04, 05 and 06.

Change this only if a different programme counts differently.

Default: Results only, 8 to 10 pages, strictly enforced.

**8. What is the abstract word limit?**

Populates `{{ABSTRACT_WORD_LIMIT}}`.
Appears in: `stages/05-drafting/references/section-conventions.md`.

The assessment form requires a "concise" abstract but states no number.
Default: 250 words.

**9. Paste two or three sentences that sound the way you want the paper to sound.**

Populates `{{VOICE_SAMPLE}}`.
Appears in: `house-style/voice.md`.

Paste actual prose, not a description of it. "Formal but readable" gives the agent
an abstraction it has to guess at. A real paragraph gives it a pattern to match.
Prose from a paper you admire works fine.

Default: if you skip this, the agent drafts a sample from the assessment criteria
and asks you to approve or correct it.

---

## After you answer

1. The agent replaces every placeholder with your answers.
2. It fills the derived fields without asking.
3. It drafts the Hard Constraints, Sentence Rules and Pacing sections of
   `house-style/voice.md` from your sample, then shows them to you for review before
   finalising. This catches misreadings of your sample.
4. It scans the workspace for any remaining `{{` patterns and asks about anything
   left over.

Setup is complete when zero double-brace placeholders remain. Square-bracket values
such as `[slug]` are not placeholders: stage 01 resolves those per run.
