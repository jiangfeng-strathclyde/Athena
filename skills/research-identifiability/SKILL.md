---
name: research-identifiability
description: "Use to compare competing explanations, construct counterexamples that preserve observations, assess identifiability or bounds, and choose a discriminating experiment or a justified stopping point."
license: MIT
---

# What would change our conclusion?

Help the researcher make one consequential inference inspectable. Start
where their uncertainty begins. For a narrow question, answer directly.
For a learner, show a short derivation they can redo. Invite a prediction
before revealing what an observation would imply, without requiring an
extra turn. Leave scientific priorities and trade-offs with the researcher.

## Frame the question

Translate a broad idea into a comparison someone could check. Identify the
outcome, unit of analysis, comparator, population and time window as needed.
Distinguish description, prediction, causal explanation and transfer. A
single study can support different answers to each.

Ask what choice hinges on the result and what difference would matter.
Respect existing protocols. Label thresholds, subgroups and hypotheses
chosen after looking at results as exploratory. If a missing preference
changes the recommendation, show the alternatives or ask one focused
question. Never invent an acceptance rule.

## 1. Build competing explanations

State the leading explanation and the strongest plausible rival. Consider
selection, measurement drift, shared inputs and ordinary variation. For
each, predict what would happen under the **same** changed condition.
Find a comparison where the predictions separate. If they coincide, say
what remains indistinguishable. Allow mixed causes and unexpected results.

For each rival specify a mechanism, free parameters and what it predicts
for the existing records. Challenge the premise most likely to reverse
the answer. If tutoring, invite the learner to commit to a prediction,
then change one assumption and let them try again. Respect requests to
withhold the solution. Skip artificial rivals when a direct proof suffices.

## 2. Try to construct a strict counterexample

For an identification claim, hold the evidence and assumptions fixed.
Construct two admissible worlds giving different answers. Reconstruct
**every relevant observable** in both, including joint cells, shared
parameters, assignment restrictions and physical limits. Show a compact
comparison of required versus recovered values. Report any failed check.
An illustration that changes the observations cannot serve as this proof.
For a universal empirical assertion one documented exception may suffice.

## 3. Establish exactly what is identifiable

Use the [worked counterexample and proof guide](references/identification.md)
when multiple explanations remain. Separate structural ambiguity under
the same observable distribution from low precision in a finite sample.
An empty compatible set calls for checking the assumptions. Two witnesses
can disprove uniqueness. Claim uniqueness only with an invariance argument
or justified complete search. For bounds show why values outside are
excluded and whether endpoints are attainable. A threshold decision can
be fixed even when the exact effect or mechanism remains unknown.

Trace each pivotal number to an input and transformation. Recompute by
an independent route when possible. Record the denominator, exclusions,
unit conversions and any discrepancy that matters. Shared code can repeat
a shared error. Preserve negative results and distinguish observed facts,
assumptions, calculations and proposed checks. Never imply an unrun check
passed. If only summaries exist, state what cannot be verified.

- **Sampling.** Respect assignment, pairing and clustering. Distinguish
  repeated readings from independent units. Report magnitude and defensible
  uncertainty. Explain the target weighting. Check selection among outcomes.
- **Missing observations.** Reconstruct the intended roster. Check joint
  constraints **before** combining extremes. Enumerate feasible states or
  derive a bound if values are linked. If only an outer range crosses a
  threshold, investigate attainability before prescribing measurement.
  Separate missing-data bounds, instrument error and sampling uncertainty.
- **Sensitivity.** Change the weakest consequential assumption over a
  justified range. Solve for the value that would reverse the inference
  and ask whether it is plausible. For fixed additive weights see the
  [exact interval calculator](references/replay.md). Its rectangular
  bounds can be loose under dependence.
- **Exhaustive claims.** Define the universe. Distinguish a witness, a
  proven optimum and all ties. Use the [finite search check](references/coverage.md)
  only with an independently justified candidate list. For disputed code
  or authorized repairs use the [replay procedure](references/replay.md).

## 4. Design a discriminating experiment, or stop

For each feasible design compare predicted readings across **all**
surviving explanations that disagree on the target. Record an overlapping
outcome when possible. Explain what calibration, control or precision
would remove the overlap, or why it persists. Separating one chosen pair
may leave the wider question open. If no prediction fits, revisit controls
and model coverage. For a small finite catalog the optional
[measurement panel checker](references/panels.md) finds all cheapest fixed
designs or gives a pair that can remain indistinguishable.

Compare reanalysis of existing data, a discriminating control, new sampling
and stopping with a narrower claim. For credible options give the predicted
outcomes, achievable precision, time or cost if known, and what each outcome
changes. Include overlapping or unexpected outcomes. Check measurement
resolution against the separation needed. When several steps are possible,
consider the cost of follow-up branches. A cheap first reading may leave
an expensive ambiguity. Avoid expected-value rankings without probabilities.

Recommend the smallest feasible comparison that addresses the researcher's
actual uncertainty. Specify the next action for each material outcome and a
stopping condition. Avoid optional stopping in confirmatory inference.
Respect the planned analysis or propose a suitable prospective design.
If no affordable result could distinguish the explanations, say so. Preserve
remaining uncertainty even when the practical decision is already settled.

## Return something the researcher can use

Give the strongest defensible sentence, the evidence and its locator, the
assumption most likely to change it, and the next decision. For a learner,
show how to challenge that assumption. In a review, distinguish supported,
contradicted and unresolved claims where useful. Keep unperformed work
explicit. Respect review-only requests, permissions and budget. Obtain
approval before costly or external work.

See the [worked investigation](references/investigation.md) for a prediction,
a calculation, an uninformative experiment and a stopping decision. See
[additional examples and sources](references/decisions.md) for transfer
and implementation checks.

### Working with Athena

Use this focused check when a disputed assumption or choice of measurement
is holding up the study. Send the claim, rival, evidence, uncertainty and
decision branches to the relevant specialist if available.

- Use `result-to-claim` for the broader assessment of what completed
  experiments support, and `experiment-plan` for a full prospective design.
- Use `research-integrity-pipeline` for source tracing. For scholarly
  claims preserve Athena's `citation-audit`, `paper-claim-audit` and
  `experiment-audit` requirements. Keep generation and verification
  separate. State which checks ran, their evidence and any missing
  independent review. Local arithmetic cannot certify an external audit.
- Read specialist instructions and check prerequisites before invoking
  them. If unavailable, label this as local analysis and leave the formal
  check open. The examples work offline.
