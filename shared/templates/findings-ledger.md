# Findings Ledger Template

Format for `03-evidence/output/[slug]-findings-ledger.md`. One row per quantitative
result extracted from an included source. This ledger answers sub-question 2 and
supplies the comparison matrix that answers sub-question 3.

## Format

**The examples below are made up** to show the format. The authors, numbers and quotes are not real citations.

| ID | Intervention | Arm | Reported value | Unit | Baseline | Boundary | Model or hardware | Normalised value | Source | Location |
|----|-------------|-----|----------------|------|----------|----------|-------------------|------------------|--------|----------|
| F-01 | Request batching | demand | 31 | percent reduction | single-query serving | server | A100, 13B model | 31% per task | Patterson et al., 2021 | Tab. 3 |
| F-02 | Shorter prompts | demand | 0.4 | Wh per query | 1.1 Wh per query | chip | H100, 70B model | 64% per task | Luccioni et al., 2023 | p. 7 |
| F-03 | Cooling efficiency | supply | 1.09 | PUE | 1.58 PUE | datacentre with cooling | not stated | not convertible: facility-level ratio, no per-task figure | IEA, 2024 | Fig. 2 |

## Fields

| Field | Rule |
|-------|------|
| ID | `F-` plus a two-digit number, in extraction order. Never reused or renumbered |
| Intervention | The choice or factor measured. Short noun phrase, consistent across rows, listed in `../glossary.md` |
| Arm | `demand` or `supply`. Demand is user and application-level choice, supply is infrastructure and model design. The comparison matrix needs this split, so every row takes one |
| Reported value | The number exactly as the source states it. Do no arithmetic in this column |
| Unit | The source's own unit, verbatim: watt-hours per query, joules per token, kilowatt-hours per run, percent reduction, PUE, grams CO2 equivalent |
| Baseline | What the value is measured against. Write `not reported` when the source omits it |
| Boundary | One of: `chip`, `server`, `datacentre`, `datacentre with cooling`, `embodied`, `not reported` |
| Model or hardware | The system measured. `not stated` if absent |
| Normalised value | The result of applying `../../stages/01-method/output/[slug]-normalization-protocol.md`. If conversion is impossible, write `not convertible:` and the reason |
| Source | Author and year as in `references.bib` |
| Location | Page, table or figure |

## Rules

- **Never leave Baseline or Boundary blank.** `not reported` is a finding in its own
  right, and several rows carrying it become evidence for the validity discussion. An
  empty cell reads as an extraction oversight instead.
- **A percentage without a baseline is not comparable.** Record it, mark the baseline
  `not reported`, and expect it to be unconvertible.
- **Comparing across boundaries is the central validity threat in this paper.** A
  chip-level saving and a facility-level saving are not the same quantity. The
  Boundary column is what lets the discussion address that honestly.
- **Keep both the reported and the normalised value.** The conversion is a
  methodological choice a reader may want to check, so hiding the original removes
  that option.
- **Unconvertible rows stay in the ledger.** Dropping them biases the comparison
  toward whatever happens to be easy to convert. Report them and say why.
- The ID column is always first and Intervention is always second, because
  `index-ledger.py` defaults to the second column for its summary.
