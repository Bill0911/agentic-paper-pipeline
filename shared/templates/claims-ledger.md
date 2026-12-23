# Claims Ledger Template

Format for `02-literature/output/[slug]-claims-ledger.md`. One row per qualitative
claim taken from an included source.

A claim is a statement another source could contradict. Background facts, definitions
and method descriptions are not claims and do not belong here.

## Format

**The examples below are made up** to show the format. The authors, numbers and quotes are not real citations.

| ID | Claim | Choice or topic | Source | Location | Quality note |
|----|-------|-----------------|--------|----------|--------------|
| C-01 | Request batching lowers per-query energy by improving accelerator utilisation | Batching | Patterson et al., 2021 | p. 4 | Peer reviewed, 2021 |
| C-02 | Prompt length is a weak predictor of energy once output length is controlled | Prompt design | Luccioni et al., 2023 | Sec. 4.2 | Preprint, 2023 |

## Fields

| Field | Rule |
|-------|------|
| ID | `C-` plus a two-digit number, assigned in extraction order. Never reused, never renumbered. Deleting a claim retires its ID |
| Claim | One sentence, in the workspace's own words. Not a quotation. Must be contradictable |
| Choice or topic | The usage or implementation choice the claim concerns. This column groups the ledger and answers sub-question 1, so keep the vocabulary consistent and add each new term to `../glossary.md` |
| Source | Author and year exactly as it appears in `references.bib`, so the two can be matched mechanically |
| Location | Page, section or table. Precise enough that a reader can find it in under a minute |
| Quality note | Publication status and year: peer reviewed, preprint, industry report, engineering blog. Feeds rubric B4.5, which scores amount, completeness, timeliness, quality and relevance |

## Rules

- The ID column is always first. `verify-ledgers.py` and `index-ledger.py` read it by
  position.
- One claim per row. A row carrying two claims cannot be cited precisely.
- A claim that turns out to be a reported measurement belongs in the findings ledger
  instead. Move it and retire the C-NN.
- Claims that contradict each other both get rows. Disagreement in the literature is
  a result, not a problem to resolve at extraction time.
- Do not record a claim reached through another paper. Chase the original, or record
  it with the intermediary named in the quality note and treat it as a gap to close.
