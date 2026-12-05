"""Check minimization claims relative to a supplied finite candidate list."""
import argparse
import csv
import hashlib
import io
import json
import runpy
from pathlib import Path

integer = runpy.run_path(str(Path(__file__).with_name("_exact.py")))["integer"]


def read_table(path, fields):
    data = path.read_bytes()
    rows = csv.reader(io.StringIO(data.decode("utf-8-sig"), newline=""), strict=True)
    if next(rows, None) != fields:
        raise ValueError(f"{path}: expected header {','.join(fields)}")
    values = {}
    for row in rows:
        if len(row) != 2 or any(not s or s != s.strip() for s in row):
            raise ValueError(f"{path}:{rows.line_num}: expected two nonblank, trimmed fields")
        key, value = row
        if key in values:
            raise ValueError(f"{path}:{rows.line_num}: duplicate id {key!r}")
        values[key] = value
    return values, hashlib.sha256(data).hexdigest()


def summarize(costs, outcomes):
    """Preconditions: fixed integer costs and mutually exclusive verified statuses."""
    if not costs:
        raise ValueError("candidate universe is empty")
    extra = sorted(outcomes.keys() - costs.keys())
    if extra:
        raise ValueError(f"unknown candidate ids: {extra}")
    if set(outcomes.values()) - {"feasible", "infeasible", "unresolved"}:
        raise ValueError("expected feasible, infeasible or unresolved")

    feasible = sorted(k for k, v in outcomes.items() if v == "feasible")
    missing = sorted(costs.keys() - outcomes.keys())
    pending = sorted(k for k in costs if outcomes.get(k, "unresolved") == "unresolved")
    best = min((costs[k] for k in feasible), default=None)
    cheaper = [k for k in pending if best is not None and costs[k] < best]
    same = [k for k in pending if best is not None and costs[k] == best]
    minimum_known = best is not None and not cheaper
    return {
        "scope": "Supplied candidates, fixed costs and reported outcomes only",
        "candidate_count": len(costs),
        "feasible_ids": feasible,
        "infeasible_ids": sorted(k for k, v in outcomes.items() if v == "infeasible"),
        "unresolved_ids": pending,
        "missing_rows": missing,
        "catalog_complete": not pending,
        "infeasibility_proven": not feasible and not pending,
        "best_observed_cost": best,
        "best_observed_ids": [k for k in feasible if costs[k] == best],
        "unresolved_below_best": cheaper,
        "unresolved_at_best": same,
        "minimum_cost_proven": minimum_known,
        "all_minimizers_proven": minimum_known and not same,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidates", type=Path)
    parser.add_argument("outcomes", type=Path)
    args = parser.parse_args()
    try:
        raw, candidate_hash = read_table(args.candidates, ["id", "cost"])
        costs = {}
        for key, value in raw.items():
            try:
                if value.startswith("+"):
                    raise ValueError("use an integer cost without a leading plus sign")
                costs[key] = integer(value)
            except ValueError as exc:
                raise ValueError(f"cost for {key!r}: {exc}") from exc
        outcomes, outcome_hash = read_table(args.outcomes, ["id", "status"])
        result = summarize(costs, outcomes)
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    result["candidates_sha256"] = candidate_hash
    result["outcomes_sha256"] = outcome_hash
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
