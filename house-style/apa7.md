# APA 7

Style: APA 7

Citation and reference rules, 7th edition. Two sections, loaded separately: stage 05
loads "In-text citations" while drafting, stage 08 loads "Reference list" while
building. Keep that split when editing this file.

This file governs citation mechanics only. Page layout, margins, title page and
heading levels live in `layout.md`. Figure and table numbering lives in
`figures-and-tables.md`.

**The examples below are made up** to show the format. The authors, numbers and quotes are not real citations.

## In-text citations

Every citation has two forms. Use whichever reads better in the sentence.

| Form | Pattern | Example |
|------|---------|---------|
| Parenthetical | (Author, year) | Batching cuts per-query energy (Patterson, 2021). |
| Narrative | Author (year) | Patterson (2021) found that batching cuts per-query energy. |

### Number of authors

This is where APA 7 differs most from APA 6. Get it right.

| Authors | Parenthetical | Narrative |
|---------|--------------|-----------|
| One | (Luccioni, 2023) | Luccioni (2023) |
| Two | (Luccioni & Strubell, 2023) | Luccioni and Strubell (2023) |
| Three or more | (Luccioni et al., 2023) | Luccioni et al. (2023) |

Three or more authors take `et al.` from the **first** citation onward. APA 6 listed
up to five on first use. APA 7 does not. Never write `et al.` for two authors.

Use the ampersand inside parentheses and the word "and" in running text.

### Organisations as author

Common in this literature, because agencies and companies publish much of the energy
data. Spell the name out on first use with its abbreviation in square brackets, then
use the abbreviation.

    First:  (International Energy Agency [IEA], 2024)
    After:  (IEA, 2024)

Only abbreviate if the organisation is cited more than once. If it appears once,
spell it out and leave it.

### Missing pieces

| Situation | What to write |
|-----------|---------------|
| No date | (Author, n.d.) |
| No author | Use the title: (*Measuring AI energy use*, 2024) |
| No author, short work | Put the title in quotation marks: ("Inference costs", 2023) |
| Two authors sharing a surname | Add initials: (A. Patterson, 2021; D. Patterson, 2022) |
| Same author, same year | Add letters: (Luccioni, 2023a, 2023b) |
| Same author, different years | (Luccioni, 2021, 2023) |

### Several works at once

Order alphabetically by first author, separated by semicolons. Alphabetical, not
chronological.

    (Henderson et al., 2020; Luccioni et al., 2023; Patterson et al., 2021)

### Quotations

Quote sparingly in a review. Paraphrase with a citation is almost always better.

Under 40 words: run it into the sentence inside quotation marks, with a page number.

    Energy reporting is "inconsistent across every dimension" (Luccioni, 2023, p. 4).

40 words or more: block quote. Indent the whole block half an inch, drop the
quotation marks, and put the citation after the closing punctuation.

Page numbers are required for any direct quote. Use `p. 4` for one page and
`pp. 4-6` for a range. For a source with no page numbers, cite the paragraph
(`para. 7`), the heading, or a timestamp.

### Secondary sources

Cite what you read. If a figure reaches you through another paper and you cannot get
the original, write:

    (Strubell et al., 2019, as cited in Luccioni, 2023)

Only the source you actually read goes in the reference list. For this paper,
treat every secondary citation as a gap to close, because sub-question 2 depends on
reported magnitudes and a number copied twice is a number you cannot verify.

### Internal evidence IDs

Drafts in this workspace carry `[C-NN]` and `[F-NN]` markers alongside real
citations. They are internal scaffolding, not part of APA.

    Batching reduces per-query energy by 30% [F-03] (Patterson et al., 2021).

The ID and the citation do different jobs. The ID points to the ledger row so the
audit stage can verify the claim. The citation points to the source so a reader can
find it. A sentence needs both.

Stage 08 strips every ID marker during assembly. No `[C-NN]` or `[F-NN]` may appear
in the submitted document.

## Reference list

Starts on a new page. The word **References** in bold, centred. Entries
double-spaced with a hanging indent of half an inch, alphabetical by the first
author's surname.

Every in-text citation appears here, and every entry here is cited at least once.
Nothing else goes in.

### Author names

Surname first, then initials: `Luccioni, A. S.`

List up to 20 authors. With 21 or more, list the first 19, then an ellipsis, then
the final author. No ampersand before the ellipsis. APA 6 cut off at seven, so older
examples will mislead you.

### Three rules that changed in APA 7

1. No publisher location. Write `MIT Press`, not `Cambridge, MA: MIT Press`.
2. DOIs are URLs: `https://doi.org/10.1145/3442188`. No `doi:` prefix.
3. No "Retrieved from" before a URL, unless the content is expected to change and
   you need a retrieval date.

### Templates

Sentence case for article, chapter, book and report titles: capitalise the first
word, the first word after a colon, and proper nouns only. Title Case for journal
and website names. Italics as shown.

**Journal article**

    Author, A. A., & Author, B. B. (Year). Title of the article. *Journal Name,
        Volume*(Issue), first-last. https://doi.org/xxxxx

Italicise the journal name and the volume number. The issue number in parentheses is
not italicised.

**Preprint**

    Author, A. A. (Year). Title of the preprint. *arXiv*.
        https://arxiv.org/abs/xxxx.xxxxx

Much of this literature is preprints. Cite the preprint if that is what you read,
and check whether a peer-reviewed version exists. If one does, prefer it, because
rubric B4.5 scores source quality.

**Conference paper**

    Author, A. A. (Year). Title of the paper. In E. Editor (Ed.), *Proceedings
        name* (pp. first-last). Publisher. https://doi.org/xxxxx

**Book**

    Author, A. A. (Year). *Title of the book: Subtitle* (2nd ed.). Publisher.

**Chapter in an edited book**

    Author, A. A. (Year). Title of the chapter. In E. Editor & F. Editor (Eds.),
        *Title of the book* (pp. first-last). Publisher.

**Report by an organisation**

    Organisation Name. (Year). *Title of the report* (Report No. 123).
        https://url

When the organisation is both author and publisher, name it once as author and omit
the publisher.

**Webpage or engineering blog**

    Author, A. A. (Year, Month Day). *Title of the page*. Site Name. https://url

Use the organisation as author when no person is named. Company engineering blogs
are common in this literature and are weaker evidence than peer-reviewed work. Flag
them in the claims ledger quality column.

**Dataset**

    Author, A. A. (Year). *Title of the dataset* (Version 1.2) [Data set].
        Publisher. https://doi.org/xxxxx

Build-time verification of these rules is stage 08's job. See its Audit table.
