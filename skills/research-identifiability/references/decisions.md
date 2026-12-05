# Worked decisions

Both examples are synthetic. The procedures below adapt published ideas
to everyday reviews. The linked authors did not evaluate this skill.

## Correct implementation, uncertain transfer

A prototype must reconcile deliveries after a retry on both the web form
and the batch importer. A separate field trial is required before rollout.
Both paths process the same synthetic order twice from identical starting
states. Stock starts at 10, each order uses 2, and a repeated ID represents
one order. The form ends at 8 and the importer at 6.

The contract predicts 8. The form passes this example. The importer fails
it, which blocks prototype acceptance even if every other example passes.
The final balance alone cannot locate the defect. Inspect the commits for
that ID. Two debits suggest duplicate application. One debit of 4 points
toward quantity handling. After repair, replay both paths with a repeated
ID and then with two distinct IDs (expected 6). Field effectiveness remains
open until the required trial. If asked only for a review, report those
checks as proposed.

This combines a reproducible failing example with a discriminating
comparison. See [Kent Beck on test-driven development](https://newsletter.kentbeck.com/p/canon-tdd)
and [John Platt on competing explanations](https://www.whoi.edu/cms/files/platt64sci_72743.pdf).

## A gain depends on the population

A tutor helped 36 of 40 novices and 18 of 60 experienced learners finish a
task. A later version helped 64 of 80 novices and 8 of 20 experienced
learners. Completion rose from 54% to 72%. Within the two observed groups
the changes were −10 and +10 percentage points respectively. At novice
share p the standardized difference in percentage points is 10 − 20p.
It is positive below 50% novices and negative above 50%. Ask which mix
the decision concerns if it changes the recommendation.

Different cohorts may differ even within the two groups. To evaluate
causal benefit, compare versions concurrently with assignment randomized
within experience groups where practical. Define completion and follow-up
in advance. If classrooms share instruction, consider classroom assignment
and account for clustering. Report uncertainty using the independent
assignment units. If target groups are absent, show bounds or request data.

See [Judea Pearl on causal assumptions](https://escholarship.org/content/qt9qf971fw/qt9qf971fw.pdf)
and [Esther Duflo on field implementation](https://www.nobelprize.org/uploads/2019/10/duflo-lecture.pdf).
