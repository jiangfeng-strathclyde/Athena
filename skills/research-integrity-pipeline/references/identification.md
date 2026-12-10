# Can two explanations fit everything we know?

Start with a prediction. Write down the observation that you think forces
your conclusion. Now try to reproduce that observation while changing
the conclusion. Let the learner attempt one construction, then show the
arithmetic and the assumption doing the work.

## A complete counterexample

Synthetic example. Half of students choose optional practice X. Passing Y
is observed for 75% of users and 25% of nonusers. Treat these as exact
population probabilities for this exercise. Would assigning practice raise
the average pass probability?

| Observable | X=0,Y=0 | X=0,Y=1 | X=1,Y=0 | X=1,Y=1 |
|---|---:|---:|---:|---:|
| Required probability | 3/8 | 1/8 | 1/8 | 3/8 |
| World A | 3/8 | 1/8 | 1/8 | 3/8 |
| World B | 3/8 | 1/8 | 1/8 | 3/8 |

- A. Choice is a fair coin independent of potential outcomes. Draw an
  independent uniform U in [0,1]. A student passes if U is below
  1/4 + X/2. Assigning practice raises the population rate by 1/2.
- B. Half are prepared. Prepared students choose practice with probability
  3/4, others with probability 1/4. A student passes exactly when prepared,
  under either assignment. For instance P(X=1,Y=1) = (1/2)(3/4).
  The assignment effect is zero.

Both reproduce every observed cell and respect binary outcomes. The
association is identified. The assignment effect differs. The two values
are witnesses only. They need not be the extremes.

**Can you bound the effect?** Under consistency and unrestricted selection,
the missing half of each potential outcome can contribute between 0 and
1/2. E[Y(1)] lies in [3/8,7/8] and E[Y(0)] in [1/8,5/8]. The effect lies
in [−1/4,3/4]. Both endpoints are attainable. Keep every observed outcome
fixed. For the upper endpoint set all missing treated outcomes to one and
all missing untreated outcomes to zero. Reverse for the lower endpoint.
Mixing the constructions preserves the observed law and fills the interval.
A strictly positive population effect is therefore unresolved. No compatible
effect exceeds 3/4. Dropping consistency changes the argument.

**Try to break the counterexample.** If X was independently randomized
and delivered as assigned, B violates the assignment rule. Verify the
design record first. Merely observing more self-selected students cannot
separate these two worlds. Recording preparation may help but leaves other
selection pathways possible.

**A prospective test.** If appropriate and authorized, randomize delivery
of practice versus control in the target population, prevent spillovers or
assign intact groups, and measure the same endpoint with comparable follow-up.
Under stable mechanisms A predicts +1/2 and B predicts zero. Choose independent
units and precision prospectively. If delivery can differ from assignment,
specify the new estimand. An offer effect alone does not recover an effect
of receipt. Check missing outcomes and differential adherence.

For illustration a prespecified compatible-effect interval of [0.42,0.57]
favors A over B, and [−0.07,0.06] favors B over A. An interval containing
both leaves this contrast open. One excluding both suggests revisiting the
models, population or measurement. These are illustrative outcomes. Actual
error rates, precision and practical thresholds need a justified design.
Separating A and B does not exhaust all mechanisms.

## General procedure for difficult cases

1. Write the target g(w), admissible assumptions and forward map F(w)
   from a complete world w to what is observed. Include joint cells,
   assignment, missingness, units, calibration, exclusions and nuisance
   parameters shared across observations. Keep measured values separate
   from hypothetical latent values.
2. For each candidate, recompute F independently. Return a row per
   constraint with expected, reconstructed, residual and tolerance.
   Verify normalization, physical bounds and every invariant. Mark failed
   candidates as near misses. Changing the very evidence being explained
   can illustrate a mechanism but cannot establish observational equivalence.
3. Seek two admissible worlds with identical observable laws and different
   targets. For a decision, put them on opposite sides of its exact boundary.
   In a linear system try moving along a null direction while preserving
   inequalities. For latent mixtures solve for nonnegative masses that
   recover each observed cell. For unrestricted distributions, ask which
   moments are fixed and construct distinct distributions sharing them.
4. No feasible world signals inconsistency within the model. A nonempty
   feasible set identifies the target only if g is constant throughout.
   Prove invariance, exhaust a justified finite universe or optimize both
   extremes with certified bounds. Check endpoint inclusion and feasibility
   near strict inequalities. Mark outer bounds and numerical tolerances.
   Reporting a range does not imply every intermediate value is feasible.
   Failed searches and local rank checks alone cannot certify global uniqueness.
5. Exact equality of a population law establishes a structural ambiguity.
   Similar finite-sample fits may reflect weak precision. Compare likelihoods
   or sampling uncertainty as appropriate. Matching a selected statistic
   need not match the full observable distribution. Repeat under a credible
   relaxation of the most consequential assumption.
6. For each feasible intervention or measurement, propagate nuisance and
   measurement uncertainty under each surviving explanation. Preserve joint
   restrictions. Identify which opposing pairs still overlap, including
   mixtures. Check what an extra repeat can and cannot resolve. Distinguish
   a structural guarantee from probabilistic power. Specify actions for a
   decisive result, overlap, failed controls and an observation outside
   every prediction. If nothing affordable changes the decision, stop or
   narrow the claim.

For a small explicit catalog, use the [offline panel check](panels.md).
For a classroom exercise hide the worked solution until the learner has
predicted one new observation. Then change one assumption and invite an
independent attempt on a different problem.

Method background includes [Rothenberg on identification](https://pages.stern.nyu.edu/~dbackus/Identification/Rothenberg_id_Econometrica_71.pdf)
and [Pearl on causal identification](https://ftp.cs.ucla.edu/pub/stat_ser/ACMBook-published-2022.pdf).
The examples and exercises here are original illustrations.
