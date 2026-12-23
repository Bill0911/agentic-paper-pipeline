# Voice

Register and tone for every word of the paper. Loaded in full by stage 05 while
drafting and by stage 06 while polishing, because preventing a habit costs less than
correcting it later.

Citation mechanics live in `apa7.md`. Section shape lives in
`../stages/05-drafting/references/section-conventions.md`.

Target voice sample, for calibration:

> Reported energy savings are rarely comparable. Studies measure at different
> points in the system, against different baselines, and on hardware a
> generation apart. This paper treats that inconsistency as its first problem
> rather than its last, because a comparison between demand-side and
> infrastructure savings is only meaningful once both sit on a declared common
> basis.

The constraints below are operative regardless of the sample.

## Hard Constraints

- **No first or second person.** No I, we, our, us, you, your. Write impersonally.
  Not "we searched four databases" but "four databases were searched", or better,
  "the search covered four databases".
- **No bare `they`.** Use it only where a named plural antecedent sits in the same or
  previous sentence. Replace a vague `they` with the actor: the studies, the authors,
  the operators.
- **Audience is ICT examiners and academic readers.** Clear, businesslike, efficient.
- **Formal academic prose.** No colloquialisms, can be a litle slang, no conversational asides,
  no rhetorical questions.
- **No self-praise.** Never describe this paper or its method as innovative, robust,
  powerful, rigorous, comprehensive, novel or state of the art. Report what was done
  and what was found. A reader decides whether it was good.
- **No em dashes.** Use a comma, a colon, or a full stop.
- **No banned vocabulary.** The lists below are absolute, not advisory.

## Sentence Rules

- **Active voice by default**, within the no-first-person rule. "Batching reduces
  energy" beats "energy is reduced by batching". Passive is acceptable when the actor
  is irrelevant or unknown.
- **15 to 25 words.** Split anything longer. A sentence carrying three clauses is
  usually two sentences.
- **Precision over evaluation.** Give the number, the mechanism, or the condition.
  Not "a significant reduction" but "a 31% reduction in watt-hours per task".
- **One stance per sentence.** Stacked hedging is the clearest marker of machine
  prose. Each of the following layers a qualifier on a qualifier:

      Weak:     While prompt design offers considerable potential, it could
                arguably be suggested that under certain conditions some
                reduction may possibly occur.
      Required: Prompt design reduces per-task energy by 10% to 40% in the
                eight studies that report a baseline [F-02].
      Required: Three studies report no measurable effect [F-11].

  One hedge is fine where the evidence is genuinely thin. Two is a defect.
- **Asymmetric lists.** Do not make every bullet match the same grammatical mould.
  Use lists for specifications and ordered procedures, not as decoration. Prose
  carries an argument better than bullets do.

## Pacing

- **Topic sentence first.** Every paragraph opens with its claim. A reader skimming
  only first sentences should follow the argument.
- **One formal transition per page, maximum.** Moreover, Furthermore, Additionally,
  Consequently, Subsequently, Notably. Logical order usually removes the need for
  any of them. If a paragraph needs Furthermore to connect, it probably belongs
  inside the previous paragraph.
- **No paragraph shorter than two sentences** outside a deliberate pivot.

## Banned Verbs

| Banned | Use instead |
|--------|-------------|
| delve, delve into | examine, investigate, analyse, inspect, review |
| underscore | show, indicate, highlight, demonstrate |
| leverage, utilise, utilize | use, apply, adopt, employ |
| foster, bolster | encourage, support, strengthen, develop |
| elucidate | clarify, explain, show, detail |
| facilitate | enable, allow, assist, simplify |
| harness | use, apply, direct, convert |
| pivotal | important, crucial |
| realm | area |
| harness | use |
| illuminate | explain |
| differentiate | distinguish |
| streamline | simplify |
| revolutionize | transform |
| innovative | creative |

## Banned Adjectives

Adjectives that evaluate importance instead of reporting it. State the operational
reason or the measured change, or delete the sentence.

| Banned | What to write instead |
|--------|----------------------|
| pivotal, paramount | The actual reason. Not "this step is crucial" but "this step prevents double counting" |
| groundbreaking, transformative | The quantitative change |
| novel, paradigm-shifting | What specifically is new |
| comprehensive, multifaceted | The scope in numbers. "Thirty-one studies across four measurement boundaries" |
| invaluable, profound, significant | Delete, or give the figure. Reserve "significant" for statistical significance only |

## Banned Nouns and Metaphors

landscape, realm, tapestry, catalyst, testament, interplay, synergy, beacon,
cornerstone, deep dive, game changer.

"In the current AI landscape" becomes "in recent work on AI energy use", or is cut.

## Banned Sentence Openers

Each of these carries no information. Delete the opener and state the point.

| Banned | Fix |
|--------|-----|
| It is important to note that | Delete. State the fact |
| It is worth mentioning that | Delete. State the point |
| In today's rapidly evolving... | Delete the whole clause |
| In conclusion, these findings highlight | State the deduction directly |
| This paper seeks to explore | "This paper examines", or name the question |
| A key takeaway is... | The main point is... |
| From a broader perspective... | On a larger scale... |

## Checklist

Run before any section leaves stage 06.

- [ ] Zero occurrences of delve, leverage, utilise, utilize, harness, elucidate, etc
- [ ] Zero occurrences of crucial, pivotal, vital, paramount, groundbreaking
- [ ] Zero occurrences of landscape, realm, tapestry, testament, synergy
- [ ] Zero occurrences of I, we, our, us, you, your
- [ ] Every `they` has a named plural antecedent
- [ ] No em dashes
- [ ] No "It is important to note that" or "It is worth mentioning that"
- [ ] No two formal transitions on the same page
- [ ] Every paragraph opens with its claim
- [ ] No sentence carries two or more hedges
- [ ] Every evaluative adjective replaced by a figure, a mechanism, or nothing
- [ ] "Significant" appears only in the statistical sense
