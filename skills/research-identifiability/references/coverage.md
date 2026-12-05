# Which search results are settled?

Use the [offline checker](../scripts/check_coverage.py) when each alternative
has a fixed integer cost and an independent feasibility verdict for the
same request. One row must represent an entire alternative. With shared
resources that can mean a joint assignment across several jobs. Use an
independently specified universe. A truncated solver export used as both
inputs would hide missing candidates.

From the installed skill directory, with Python 3.10 or later, run

```sh
python scripts/check_coverage.py examples/candidates.csv examples/outcomes.csv
```

The synthetic example asks for the fewest staffed desks. Only plan B is
known feasible. A is cheaper and ruled out. C costs the same as B and has
timed out. D is more expensive and has no row.

| Question | Expected result | What could change it? |
|---|---|---|
| Can we staff with three desks? | Yes, witness B | A change in the reported verdict or inputs |
| Is three minimal? | Yes, every cheaper candidate is ruled out | A missing cheaper candidate in the supplied universe |
| Have we listed all minimizers? | Unresolved | Resolve C |
| Have we classified the full catalog? | Unresolved | Resolve both C and D |

In a copy, mark C infeasible. The minimum and the complete set of ties
are then settled even with D missing. Remove A's verdict instead and the
minimum becomes unresolved. With no witness, infeasibility is established
only when every candidate is ruled out.

## Input contract and limits

Supply UTF-8 CSV with the exact headers shown in the examples. IDs are
case-sensitive, unique and trimmed. Use a common exact integer unit such
as cents. Use at most 512 digits, with an optional leading minus.
Keep the bundled `scripts/_exact.py` beside the helper.
Avoid rounding distinct objectives into ties. Resolve conflicting
runs before constructing the table. Omitted verdicts and explicit
`unresolved` both remain open. Include every skipped candidate in the
universe. Invalid input exits nonzero. A successful run emits JSON even
when the decision remains open. Inspect the flags and IDs.

The checker trusts the universe, identity convention, objective and
reported verdicts. Independently check how the list was generated and
how a witness met the constraints. For continuous objectives, implicit
search spaces or uncertain costs, use a suitable bound or proof instead.
A hash identifies the bytes used. It cannot establish feasibility.
