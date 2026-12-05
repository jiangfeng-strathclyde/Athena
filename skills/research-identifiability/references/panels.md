# Which measurements can settle the target?

Use this optional check only for a finite list of complete scenarios with
simultaneously feasible measurements and additive positive integer costs.
It solves a fixed design with worst-case guarantees. It has no probability,
power, adaptive scheduling or continuous model solver. Python 3.10+ suffices.

## A sign calibration exercise

A synthetic apparatus records slope t × a × b, where t is the sign of the
physical effect and a and b are unknown signs of two readout stages. Offset
is zero. The observed slope is +1. The four compatible sign combinations
are enumerated by choosing a and b independently and setting t=a×b.
The deliberately invalid fifth row predicts −1. An orientation check reads a,
a polarity check reads b, and an independent reference reads t.
All readings in this example are exact.

Predict whether knowing a alone settles t. Then run from the skill directory

```sh
python scripts/identify.py examples/worlds.json
```

The checker rejects the fifth row on slope. Both target signs remain.
Either buy the reference or measure both stages. Both options cost 3.
One stage alone leaves opposite targets possible. Learning the sign
suffices even if multiple stage configurations survive.

Try widening the reference prediction to [−1,1] in every row of a copy.
Only the two-stage plan now guarantees the answer. Also widen one stage
to [−1,1] everywhere. The report returns an opposing pair and a common
possible reading, demonstrating why even all measurements may fail.

## Input contract

- `observed` maps every current constraint to a closed [low, high] interval.
  Use equal ends for exact equality. Record independent joint cells if the
  scientific claim concerns a distribution. A tolerance match demonstrates
  compatibility at that tolerance.
- `costs` maps up to 16 proposed measurement names to positive integer
  costs in one common unit. An empty map permits a current-evidence check.
- `worlds` contains 1 to 128 entries. Each has a unique string `id`, a
  string `target` giving the answer of interest, a `fit` value for every
  observed constraint, and a `predict` interval for each proposed measurement.
  Supply all fields even for rejected rows. Use JSON numbers or exact
  fraction strings for values and endpoints. Closed intervals touching at
  one point overlap. Use a common convention for target labels.

Keep the bundled `scripts/_exact.py` beside the helper. Numeric inputs
allow up to 512 digits per integer, decimal mantissa or fraction component.
Decimal exponents must lie between −512 and 512. For larger magnitudes,
check units and rescale the observations and predictions together.

Derive these predictions independently from the proposed mechanisms.
The script checks supplied values and cannot validate the equations, costs,
coverage or target labels. Retain that derivation with the input digest.
Within a row every combination of future readings in its intervals must
be jointly possible. For shared nuisance values, split into complete rows
where justified. Ignoring dependence can make an apparent collision
impossible. Marginal confidence intervals are unsuitable as guaranteed
simultaneous error limits.

## Reading the report

- `inconsistent` means every supplied row failed a current constraint.
  Inspect excluded IDs and failed fields. Revisit data and assumptions.
- `identified` means every survivor gives the same target. Stop for this
  decision if the catalog is exhaustive. The empty panel costs zero.
- `distinguishable` lists all cheapest fixed panels separating every
  opposite-target pair. A panel separates a pair when at least one selected
  measurement has disjoint intervals. Enumeration checks all subsets.
- `unresolved` supplies a pair and one possible common reading under all
  measurements. No fixed panel guarantees a decision in this catalog.

After measurement keep only rows whose predictions contain the joint
reading. Report their target labels. If none survive, check controls and
model coverage. Never force assignment to the nearest row. If multiple
labels survive, preserve uncertainty. A proof for the listed rows extends
to the scientific question only with a separate coverage argument.
