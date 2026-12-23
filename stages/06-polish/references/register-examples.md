# Register Examples

Shown, not described. Each pair is a sentence this pipeline might produce and the
version that should reach the paper.

**Provenance.** These pairs are derived from the rules in
`../../../house-style/voice.md`, written in this paper's subject matter. They are not
samples of the author's own writing. Replacing any pair with a real before-and-after
from the author's drafts makes this file stronger, because a pattern taken from actual
prose teaches register better than a constructed one.

Every rule cited below lives in `../../../house-style/voice.md`. This file illustrates
them; it does not define them.

## 1. Stacked hedging

**Before.** While prompt design offers considerable potential, it could arguably be
suggested that under certain conditions some reduction in energy use may possibly occur.

**After.** Prompt design reduces per-task energy by 10% to 40% in the eight studies
that report a baseline [F-02].

Four qualifiers became one figure and a count. One hedge is acceptable where evidence
is thin. Two is a defect.

## 2. Banned verbs

**Before.** This section delves into how practitioners can leverage batching to foster
lower consumption.

**After.** This section examines how batching lowers consumption.

Three banned verbs, and the sentence got shorter.

## 3. Evaluative adjectives

**Before.** Measurement boundaries are a crucial consideration with profound
implications for this comprehensive analysis.

**After.** Measurement boundaries decide whether two figures can be compared at all.
Of the 31 findings extracted, 9 report no boundary [F-07].

The replacement is not a milder adjective. It is the operational reason, then the count.

## 4. First and second person

**Before.** We searched four databases, and you can see our results in Table 2.

**After.** The search covered four databases. Table 2 reports the included studies.

No first or second person anywhere, including in figure and table references.

## 5. Banned nouns

**Before.** In the current AI landscape, efficiency has become a cornerstone of the
research realm.

**After.** Recent work on AI energy use has concentrated on inference efficiency [C-11].

Three banned nouns removed, and a vague claim became a cited one.

## 6. Empty openers

**Before.** It is important to note that PUE is a ratio rather than a measure of energy.

**After.** PUE is a ratio, not a measure of energy.

The opener carried no information. Deleting it strengthened the sentence.

## 7. Transition overuse

**Before.** Moreover, batching reduces energy. Furthermore, shorter prompts reduce it
further. Additionally, quantisation has a similar effect.

**After.** Batching reduces per-task energy [F-01]. Shorter prompts and quantisation
act on the same quantity by different mechanisms [F-02, F-05].

Three formal transitions became none. The budget is one per page, and logical order
usually removes the need entirely.

## 8. Vague pronouns

**Before.** They report large savings, although they measured at a different boundary.

**After.** Patterson et al. report large savings, measured at server level rather than
chip level [F-03].

A bare `they` needs a named plural antecedent. Here the fix also surfaced the boundary
difference, which was the substantive point.

## 9. Over-generalisation

**Before.** Studies show that prompt length drives energy consumption.

**After.** One study finds that prompt length predicts energy once output length is
controlled [C-02]. No other included source tests the relationship.

One source is not "studies". Naming the count is what makes the claim checkable.

## 10. False precision

**Before.** Batching yields a 31.47% reduction.

**After.** Batching yields roughly a 31% reduction [F-01].

The source reported a rounded figure. Carrying decimals through a conversion invents
confidence the evidence does not support.

## A paragraph, end to end

**Before.**

> In the rapidly evolving landscape of artificial intelligence, it is important to note
> that energy consumption has become a crucial concern. Our research delves into the
> multifaceted ways in which users can leverage prompt engineering to foster significant
> reductions. Moreover, while it could arguably be suggested that infrastructure
> decisions may potentially dominate the outcome, our findings underscore the
> transformative potential of demand-side interventions. Furthermore, these
> groundbreaking insights offer invaluable guidance.

**After.**

> Energy use in AI systems is measured at several boundaries, and reported reductions
> are not comparable across them [C-04]. This paper examines which user and
> application-level choices change per-task energy, how large the reported reductions
> are, and how they compare with infrastructure and model design. Across eleven studies
> reporting a baseline, demand-side choices reduce per-task energy by 8% to 41% [F-02].
> Three studies report no measurable effect [F-11]. Infrastructure figures are reported
> at facility level, so a direct comparison with those ranges is not supported by the
> available evidence.

The first version makes four claims and supports none. The second makes five and
supports each. It is also shorter, reports a contrary finding, and states a limit on
what the evidence can answer.

## What this file is not

It is not a source of sentences to copy into the paper. Reusing a phrase from here puts
the same wording in every run, and rubric A7 scores consistency between components, not
uniformity with a reference file. Match the register, write the sentence.
