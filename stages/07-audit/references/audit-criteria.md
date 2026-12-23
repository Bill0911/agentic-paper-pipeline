# Audit Criteria

How to judge a rubric criterion, what the traceability script cannot check, and what
to do when more than one criterion fails.

The criteria themselves are in `../../../assessment/rubric-style.md` and
`../../../assessment/rubric-content.md`. The bands are in
`../../../assessment/grading-bands.md`. The report format and the insufficiency rule
are in `../../../shared/templates/audit-report.md`.

## What the script catches, and what it does not

`verify-ledgers.py` resolves every cited ID against the ledgers. It catches two things:
an ID cited that no ledger defines, and an ID assigned to a section that was never
cited. Both are cheap to fix and both must be zero before submission.

It cannot read. These seven failures resolve cleanly and are still wrong:

| Failure | Looks like | How to find it |
|---------|-----------|----------------|
| Citation does not support the sentence | `[F-03]` resolves, but the sentence claims more than F-03 says | Read the ledger row beside the sentence |
| Magnitude drift | The prose says 40%, the ledger row says 31% | Compare every number in the prose to its row |
| Boundary dropped | The finding was server-level, the prose implies facility-level | Check the boundary column against the surrounding claim |
| Over-generalisation | One study becomes "studies show" | Check the count in the prose against the number of IDs cited |
| **Source not visible to the reader** | `[F-03]` resolves, but no author-year appears in the sentence or the one before it, so the reader cannot see whose result it is | Count data sentences, meaning sentences carrying an evidence marker, against those naming a source. A run of sentences from one study needs one citation plus an explicit "the same study" |
| **Two studies under one citation** | A sentence carries figures from two sources and one citation at the end, so the first figure reads as the second study's | Compare the author-year named in the prose against the Source column of **every** ID cited in that sentence, not just one |
| **Stale table or figure cross-reference** | "Table 5" resolves to a table that exists, but not the one meant, because the tables were renumbered | Audit every cross-reference against the defined captions after any renumbering. Check each table is referenced before it appears |

Magnitude drift is the most common and the most damaging, because a wrong number in the
results undermines B4.1 and every interpretation built on it.

The three rows in bold were added on 14 September 2026, after each had reached stage 07
twice undetected. The first is the widest: six subsections of Chapter 4 carried no citation
at all while every ID in them resolved, and B4.1 was scored satisfactory on that basis.
**ID resolution is not attribution.** The script proves a number is traceable to the
ledger; only an author-year proves it is traceable to a study.

## Check the deliverable, not only the sections

Every check above reads the polished markdown. That is not the document an examiner opens,
and some defect classes exist only in the rendered file:

| Check | Why the section files cannot show it |
|-------|-------------------------------------|
| Rendered reference list against `../../../house-style/apa7.md` | The list is generated from `references.bib` at build time. It exists in no section file |
| In-text citations resolve to a rendered entry | A same-author-same-year suffix can be present in the text and absent from the list, so the citation resolves to nothing |
| No markup escapes reach the page | LaTeX in a `.bib` author field passes every source-file check and prints verbatim |
| Evidence IDs stripped | The markers are meant to be in the sections and absent from the deliverable |

Run these once the document is built. On 14 September 2026 two author names were misspelled
on the page while every source-file check passed.

## Scoring a criterion

Two values only, satisfactory or unsatisfactory. The assessment form offers no middle
option, so a criterion that feels partial is unsatisfactory with a note saying what is
missing.

**Every satisfactory score names a location.** Section and paragraph, or a quoted
fragment. A score with no location is an opinion, and an opinion is not evidence.

**A criterion nobody can locate in under a minute is not satisfied.** An examiner will
not search longer than that, so neither should the audit.

**Score the weakest instance, not the best one.** If the introduction states the scope
cleanly and the method contradicts it, scope is unsatisfactory. Criteria are satisfied
by the paper as a whole, not by its best paragraph.

## Guarding against generous scoring

This stage audits work the same pipeline produced, so the default failure is leniency.
Three countermeasures, all cheap:

1. **Score by looking for the absence.** Ask what an examiner would say is missing, not
   whether something is present. The two questions produce different answers.
2. **An all-satisfactory audit has not run.** Practitioner experience with staged
   pipelines is that alignment defects cluster at the final stage, which is exactly
   where this one sits. Finding nothing means the audit looked at the wrong things.
3. **Put the count first.** The number of unsatisfactory criteria goes at the top of
   the report, because at most one may remain at submission. Burying it lets it pass.

## Cross-stage alignment

Most late-stage defects are drift between stages rather than faults inside one. Walk the
chain and check each link.

| Link | Question |
|------|----------|
| Meta to brief | Does the brief carry the research questions as stated, not a paraphrase? |
| Brief to draft | Does the draft answer what the brief asked, and stay inside its assigned IDs? |
| Draft to polished | Did polish preserve substance? Compare against the frozen stage 05 output and the edit log |
| Results to discussion | Does every interpretation rest on a finding reported in Results? |
| Conclusion to introduction | Is every sub-question the introduction posed answered? |
| Conclusion to abstract | Does the abstract match the conclusion, adding nothing? |

The last two carry the most weight. A sub-question posed and unanswered costs criteria
in B2, B4 and B5 at once, and it is invisible unless the chain is walked deliberately.

## Triage when more than one criterion fails

The insufficiency rule forces prioritisation: two or more unsatisfactory criteria and
the paper grades insufficient overall. Fix in this order.

1. **Form-check blockers.** A missing required part makes the paper unassessable, which
   outranks every graded criterion.
2. **Results page count.** Outside 8 to 10 pages is the same kind of hard failure.
3. **Traceability failures.** Unresolved IDs and magnitude drift. Cheap to fix, and they
   undermine B4.1 and everything downstream of it.
4. **Unsatisfactory criteria, widest-reaching first.** Prefer a fix that resolves several
   criteria. A missing scope paragraph can satisfy B2.5 and strengthen B5.6 together.
5. **Band improvements.** Only once nothing is unsatisfactory. A satisfactory criterion
   at band 3 is not a defect.

## Per-section procedure

One section per run, against the criteria the rubric map assigns it.

1. Run the script across the polished sections and record what it reports.
2. For each assigned criterion, look for the absence, then record score, band, evidence
   and location.
3. Check every number in the prose against its ledger row.
4. Walk the alignment links that touch this section.
5. Note which failures are fixable in this stage and which need an earlier stage.

## What to escalate

Return to an earlier stage rather than patching here when the cause sits upstream:

| Finding | Send back to |
|---------|-------------|
| A claim has no supporting source | Stage 02 |
| A magnitude is wrong in the ledger, not only in the prose | Stage 03 |
| A sub-question has no evidence assigned to it | Stage 04 |
| A section is missing a required element | Stage 05 |
| Register or consistency problems only | Stage 06 |

Editing the prose to hide an upstream fault fixes this run and leaves the fault in
place. Say where the cause is, even when the symptom is easier to patch.
