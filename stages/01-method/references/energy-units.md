# Energy Units and Measurement Boundaries

Which units appear in this literature, and what can honestly be converted into what.
Stage 01 uses this to choose a normalisation basis. The chosen basis is then written
into the per-run normalization protocol, and stage 03 follows that protocol rather
than this file.

## The units that appear

| Unit | Measures | Typical source |
|------|----------|----------------|
| Wh per query, Wh per request | Energy for one inference | Inference benchmarking papers |
| J per token | Energy per generated token | Model efficiency studies |
| kWh per training run | Total energy to train | Model cards, training reports |
| Percent reduction | A relative change | Optimisation papers |
| PUE | Facility overhead ratio, not energy | Datacentre and operator reports |
| gCO2e | Emissions, not energy | Sustainability reports |
| FLOPs, MACs | Computation, a proxy for energy | Architecture papers |

Seven units for one quantity is the core problem this paper has to solve before it can
answer sub-question 3.

## Measurement boundaries

A figure means nothing without the boundary it was measured at. These nest, each
including the ones above it.

| Boundary | Includes | Typical multiplier over chip |
|----------|----------|------------------------------|
| chip | Accelerator draw only | 1.0 |
| server | Accelerator, host CPU, memory, local power loss | roughly 1.3 to 2.0 |
| datacentre | Server plus network and storage | adds a further margin |
| datacentre with cooling | The above multiplied by PUE | PUE is typically 1.1 to 1.6 |
| embodied | Manufacturing and end of life, amortised | reported separately, rarely combined |

The multipliers are indicative, not conversion factors. Do not apply them to turn a
chip-level figure into a facility-level one. A study that did not measure cooling did
not measure cooling, and inventing the difference manufactures data.

## What converts, and what does not

**Convertible with stated assumptions**

- J per token to Wh per query, given an average output length. Record the length used.
- Wh per query to percent reduction, given a baseline.
- Percent reductions compare directly, but only when both share a boundary.

**Not convertible**

- **PUE to per-task energy.** PUE is a ratio describing a facility. It has no
  numerator in tasks. A PUE improvement from 1.58 to 1.09 is a real saving and has no
  per-query equivalent without the facility's total load.
- **gCO2e to energy.** The conversion runs through grid carbon intensity, which varies
  by region, by season and by hour. A study reporting only emissions cannot be placed
  on an energy axis without inventing a grid factor.
- **FLOPs to energy.** The relationship depends on hardware, utilisation and precision.
  Treat FLOPs as a proxy that supports a direction, never a magnitude.
- **Training to inference.** Amortising a training run over queries requires a lifetime
  query count that almost no source reports. If a figure needs that assumption, state
  it and mark the result as an estimate.

## Candidate bases

Three options, each with a cost. Stage 01 picks one and records the reasoning, because
rubric B3.5 scores the argumentation of methodological choices.

| Basis | Strength | Cost |
|-------|----------|------|
| Percent reduction against a stated baseline | Most sources report it, or it can be derived | Hides absolute scale. A 50% saving on a small number is small |
| Wh per task at a declared boundary | Comparable in absolute terms, which sub-question 3 wants | Excludes every source that omits a boundary, shrinking the corpus |
| Both, reported side by side | Keeps scale and breadth | More extraction work, and a table with more columns |

The third is recommended for this paper. Sub-question 2 asks how large the reductions
are, which wants percentages. Sub-question 3 compares demand-side against
infrastructure, which wants absolute figures at a common boundary.

## Pitfalls

- **A percentage with no baseline is not a finding.** Record it, mark the baseline as
  not reported, and expect it to stay unconvertible.
- **Vendor figures are measured by the party that benefits.** Keep them, and record the
  publication status so the discussion can weigh them.
- **Hardware generation matters more than calendar year.** A 2021 A100 result and a
  2024 H100 result differ by hardware, not only by date. Record the hardware.
- **Batch size silently changes per-query energy.** A per-query figure without a batch
  size is weakly specified.
- **Idle draw is sometimes included and sometimes not.** Where a source says, record it.
- **Averages hide distributions.** Where a range is reported, keep the range.

## What to write into the protocol

The per-run normalization protocol must state, in this order: the chosen basis, the
boundary everything is normalised to, the assumptions each conversion relies on, the
rule for handling a figure that cannot be converted, and the rule for a figure whose
boundary is not reported. Anything left implicit here becomes an inconsistency across
thirty extractions.
