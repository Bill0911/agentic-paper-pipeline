# Layout

Page setup, fonts, spacing and headings. APA 7 student paper conventions, which
differ from the professional variant in two ways worth knowing: student papers carry
no running head, and the title page lists course details instead of an author note.

Section order lives in `paper-structure.md`. Reference list indentation lives in
`apa7.md`. Figure and table formatting lives in `figures-and-tables.md`. Page and
word allocation lives in `../stages/04-outline/references/page-budget.md`.

Institution: {{INSTITUTION}}
Programme: {{PROGRAMME}}

Where the institutional template and APA disagree, the template wins. Confirm which
applies before the first build, because changing it late reflows the whole document
and the volume requirement is measured in pages.

**The template is a stage 01 input, not a stage 08 reference.** Its path goes in the
`Institutional template` field of the per-run meta, and stage 08 will not build without
it. Read the geometry out of that file rather than from the tables below: the tables are
the APA default, and the template overrides them. Every value in this file is a fallback
for when no template exists.

## Page setup

| Setting | Value |
|---------|-------|
| Margins | 1 inch, or 2.54 cm, on all four sides |
| Page numbers | Top right, every page, starting at 1 on the title page |
| Running head | None. Student papers do not use one |
| Alignment | Left aligned. Do not justify, and do not hyphenate |

## Font

APA 7 permits several fonts rather than mandating one. Pick one and use it
throughout, including headings, tables and figure labels.

| Font | Size |
|------|------|
| Times New Roman | 12 pt |
| Calibri | 11 pt |
| Arial | 11 pt |
| Georgia | 11 pt |

Figures may use a smaller size for labels, down to 8 pt, as long as it stays legible.

## Spacing

- Double-space everything: body text, block quotations, table notes, reference list.
- No extra blank line between paragraphs. The first-line indent marks the break.
- First-line indent of 0.5 inch on every body paragraph.
- Three exceptions take no indent: the abstract, table and figure titles, and
  reference entries, which follow the rule in `apa7.md` instead.

Rubric A4 scores the use of white space. Consistency is what reads as deliberate.
Inconsistent gaps between sections look like an accident even when the content is
good, so let the template control spacing rather than adding blank lines by hand.

## Headings

Five levels. Use them in order and never skip one. Most papers of this length need
only levels 1 and 2.

| Level | Format |
|-------|--------|
| 1 | Centred, **bold**, Title Case. Text begins a new paragraph below |
| 2 | Flush left, **bold**, Title Case. Text begins a new paragraph below |
| 3 | Flush left, ***bold italic***, Title Case. Text begins a new paragraph below |
| 4 | Indented, **bold**, Title Case, ending in a period. Text runs on the same line |
| 5 | Indented, ***bold italic***, Title Case, ending in a period. Text runs on same line |

Do not number headings unless the institutional template requires it. Do not write
the word "Introduction" as a level 1 heading: the paper title at the top of the first
body page serves that role in APA.

**Confirmed for this run, 13 September 2026: the institutional template requires
numbered headings.** Sections are numbered 1 to 4 in the body, with the abstract
unnumbered, and a numbered level 1 "Introduction" heading is therefore correct here. The
template wins over the APA default, per the rule at the top of this file. Every
cross-reference in the drafts depends on these numbers, so this decision is load-bearing
and should not be revisited after stage 08 begins.

A heading with no text under it is a defect. A heading followed by a single sentence
usually means the section should be merged upward.

## Title page

Student format. Centred, with the title starting three or four lines down.

    Title of the paper in bold Title Case
    (blank line)
    Author One and Author Two
    {{INSTITUTION}}
    {{PROGRAMME}}
    Course name and code
    Examiner names
    Submission date

Values come from `../shared/paper-meta.md`, which stage 01 fills. Do not retype them
here: one home per fact.

A good title names the subject and the angle, because rubric A1 scores it. Aim for 12
words or fewer. Avoid "An investigation into" and similar padding.

## Abstract page

Its own page. The word **Abstract** in bold, centred. One paragraph, no indent, no
citations. The word limit is in
`../stages/05-drafting/references/section-conventions.md` under "Abstract".

## Body

Starts on a new page, with the full title in bold Title Case, centred, followed by
the opening text. No "Introduction" heading.

## Reference list

Its own page. Formatting is in `apa7.md` under "Reference list".

## Before the build

| Check | Pass condition |
|-------|---------------|
| One font throughout | No second typeface appears outside figure labels |
| Heading levels in order | No level is skipped, and no heading is empty |
| Consistent spacing | No hand-added blank lines between paragraphs or sections |
| Page numbers | Present on every page, top right |
| No running head | Absent, as required for a student paper |
