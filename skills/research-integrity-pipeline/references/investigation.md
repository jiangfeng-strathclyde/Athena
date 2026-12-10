# Does the new retrieval method help on unfamiliar material?

Synthetic lab meeting exercise. Try predicting the result before reading
each calculation. The original question was “Can we say the retriever
improved?” Ask which readers and documents the claim concerns.

## Reconstruct the comparison

The same frozen queries were scored by both systems. Success means finding
a relevant document in the first five results. The two rows are disjoint.
The target service expects half of its queries in each group.

| Query family | Queries | Old successes | New successes |
|---|---:|---:|---:|
| Familiar wording | 90 | 54 | 72 |
| Unfamiliar wording | 10 | 6 | 4 |

Predict whether the sign survives the change of population. On the observed
mix the rates are 60/100 and 76/100. Within families the changes are +20 and
−20 percentage points. At familiar share p the standardized change is
40p − 20 points. It is zero at the proposed mix. Check independently by
averaging the two new rates (80% and 40%) and the two old rates (both 60%).
If p ranges from 0.4 to 0.6, the change ranges from −4 to +4 points.

This is sensitivity to composition. The table lacks paired disagreements
and query clusters. It cannot recover the paired sampling uncertainty or
demonstrate equivalence. The small unfamiliar subset warrants caution.
Verify whether the split was chosen after inspecting performance.

**Defensible wording.** The new system found a relevant document for 16
more queries on this benchmark. With equal family weights the observed
rates tie. A benefit on unfamiliar material remains unestablished.

## Choose a comparison

A collaborator suspects lexical memorization. Another thinks unfamiliar
queries have harder topics. Both predict a weak unfamiliar score in the
existing table. Repeating identical deterministic scoring can check a
pipeline discrepancy but cannot separate those explanations.

Before buying labels, check overlap with training sources and recover
paired query-level outputs, topic IDs and scoring versions. Ask the learner
which effect should persist if topic and relevance are held fixed.

If mechanism matters, compare semantically matched familiar and paraphrased
queries on held-out topics. Blind relevance judges to system identity,
balance presentation order and check that paraphrases preserve intent.
Freeze scoring and the primary contrast before examining new outcomes.
Estimate the difference between system gains on the two wordings, preserving
pairs and accounting for topic clustering. Plan independent topic counts
against a meaningful gap and plausible variability. The table cannot price
or power that study. Request those inputs before committing resources.

| Observation | Interpretation and action |
|---|---|
| A precise advantage confined to familiar wording within topics | Topic mix alone is inadequate. Check training overlap before attributing memorization. |
| A precise near-zero wording contrast within a justified equivalence margin | A large wording effect is disfavored. Examine topic composition and transport weights. |
| Wide uncertainty, changed meaning or a reversed pattern | Keep mechanism open. Check measurement validity and revisit explanations before scaling. |

If the decision only concerns the frozen equal-weight score, stop after
verifying the counts and weights. If deployment benefit matters, prioritize
an independent sample of actual target traffic. A mechanism study alone
does not establish population benefit.

## Reuse in a research notebook

Write one line for each item that affects the decision.

1. Claim, population, meaningful contrast and whether it was prespecified.
2. Strongest rival and a condition where predictions differ.
3. Evidence location, independent calculation and unresolved limitations.
4. Candidate observation, attainable precision, burden and outcome branches.
5. Wording justified today, stopping condition and who chooses the trade-off.

For related reasoning see [Platt on competing hypotheses](https://www.whoi.edu/cms/files/platt64sci_72743.pdf)
and [Pearl on causal assumptions](https://escholarship.org/content/qt9qf971fw/qt9qf971fw.pdf).
