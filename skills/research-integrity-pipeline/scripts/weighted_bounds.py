"""Exact bounds for a fixed weighted mean with independently attainable intervals."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
import runpy
import sys


_exact = runpy.run_path(str(Path(__file__).with_name("_exact.py")))
number, bounded = _exact["number"], _exact["bounded"]


def total(values, field):
    result = 0
    for value in values:
        result = bounded(result + value, field)
    return result


def evaluate(data, threshold):
    threshold = number(threshold, "threshold")
    rows = csv.reader(io.StringIO(data.decode("utf-8-sig"), newline=""), strict=True)
    if next(rows, None) != ["id", "weight", "low", "high"]:
        raise ValueError("expected id,weight,low,high")
    units = {}
    for row in rows:
        if len(row) != 4:
            raise ValueError(f"expected four fields at line {rows.line_num}")
        key = row[0].strip()
        w, lo, hi = (number(value, f"line {rows.line_num} {field}")
                     for field, value in zip(("weight", "low", "high"), row[1:]))
        if not key or key in units or w <= 0 or hi < lo:
            raise ValueError(f"invalid ID, weight or interval at line {rows.line_num}")
        units[key] = w, lo, hi
    if total((w for w, _, _ in units.values()), "weight sum") != 1:
        raise ValueError("positive shares must sum exactly to one (fractions accepted)")
    low = total((w * lo for w, lo, _ in units.values()), "lower bound")
    high = total((w * hi for w, _, hi in units.values()), "upper bound")
    required = {
        key: {"possible": str(bounded(hi + (threshold - high) / w, key)),
              "guaranteed": str(bounded(lo + (threshold - low) / w, key))}
        for key, (w, lo, hi) in units.items() if lo != hi
    }
    return dict(low=str(low), high=str(high), threshold=str(threshold),
                decision="met" if low >= threshold else "missed" if high < threshold else "open",
                required=required, input_sha256=hashlib.sha256(data).hexdigest(),
                rule="weighted mean >= threshold, fixed shares, Cartesian product of intervals")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("table", type=Path)
    parser.add_argument("threshold")
    argv = sys.argv[1:]
    # Older argparse treats negative fractions and scientific notation as options.
    if len(argv) == 2 and argv[1].startswith("-") and argv[1] not in ("-h", "--help"):
        argv.insert(1, "--")
    args = parser.parse_args(argv)
    try:
        result = evaluate(args.table.read_bytes(), args.threshold)
    except (OSError, ValueError, ZeroDivisionError, csv.Error) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
