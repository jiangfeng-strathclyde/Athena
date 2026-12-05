# What observation would change the answer?

Use only the branch that matters. Leave a short record someone else can
challenge. State the rule before inspecting the outcome when possible.
Mark a post hoc threshold or exploratory explanation as such.

## Decide whether more measurement is useful

Start with the intended population register. Join observations to it
and account for missing units, exclusions, revisions and repeated measures.
Reconcile counts before aggregating. Derive weights from the target.
Do not silently redistribute an absent group's weight. If no defensible
range exists, leave the estimate unidentified and state the assumption
needed. Separate sampling uncertainty from missing-data uncertainty.

For an additive mean with fixed positive shares summing to one, record
one row per contribution. Use equal endpoints for known values. Run

```sh
python scripts/weighted_bounds.py examples/intervals.csv 3
python scripts/weighted_bounds.py examples/intervals.csv -1/2
```

The second command illustrates a negative threshold. Both direct signed
values and an explicit `--` before the threshold work. For the first command,
the urban effect is 3 at weight 2/3. Rural evidence allows −3 to 6.
The mean spans 1 to 4. Meeting the inclusive target of 3 requires a rural
effect of at least 3. A follow-up that still straddles 3 leaves this open.
If feasible, design a comparison capable of resolving that boundary at
the required precision. Even a definitive descriptive result leaves
confounding to be addressed separately.

Keep the bundled `scripts/_exact.py` beside the helper. Use plain decimal
text, scientific notation or fractions with an integer numerator and a
positive integer denominator. Each integer or decimal mantissa is limited
to 512 digits. Exponents range from −512 to 512. Running sums and reported
cutoffs must fit 12,000 bits per numerator and denominator. If a limit is
exceeded, check units and rescale consistently.

The helper uses exact fractions. For share w,
value x and other contributions S, solve x ≥ (target − S)/w. For each
unknown the output substitutes the largest S for **possible** and the
smallest S for **guaranteed**. Compare each cutoff to its allowed interval.
A guaranteed cutoff above the maximum means measuring this unit alone
cannot guarantee success against every remaining completion. A result below
the possible cutoff rules success out. A result between the cutoffs may
require more data. These cutoffs are conditional, not estimates.

The bounds are sharp only when the endpoints can occur jointly. For linked
constraints, use them as outer bounds and check joint feasibility before
claiming either extreme is attainable. The script cannot validate the
roster, interval assumptions, causal identification or sampling design.
Keep the input construction and rule with the digest. Never round to pass.

## Verify a repair or disputed result

1. Record the reported symptom, exact input/version and independent expected
   behavior. Translate reviewer advice into a testable prediction. Pick a
   case where the proposed cause and a credible rival disagree.
2. Compare intermediate records across boundaries in order. Locate the
   first divergence. If both paths agree, check against the rule directly.
   When fixes keep failing, revisit the shared assumption before editing again.
3. When changes are authorized, retain a runnable regression. Run it on
   the original and confirm it fails for the predicted reason. A missing
   dependency or broken harness is inconclusive. Make the narrow repair.
4. Replay the identical check on the candidate, a nearby legitimate case
   and affected public paths. Rebuild or inspect the actual deliverable.
   Check identities, multiplicity and unexpected extras where membership
   matters. Include a changed input that should reverse the decision.
5. Save the command, versions, observed before/after values and remaining
   gap. Distinguish fresh runs, earlier reports and unrun checks. Explain
   which action changes. A passing replay establishes only its tested scope.

For example, a report promises one row per approved participant. The export
and preview both contain 80 rows. An independent roster comparison finds
one omission and one duplicate. Trace the first mismatch through selection,
join and rendering. A repair must restore the missing ID, preserve valid
multiple observations upstream and pass on the regenerated export.

These practices draw on the debugging, test-driven development, review and
verification workflows in [Superpowers](https://github.com/obra/superpowers)
(reviewed locally at plugin version 7.0.1). No plugin installation is needed.
