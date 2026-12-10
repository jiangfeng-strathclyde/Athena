"""Check a finite inverse problem and find all cheapest separating fixed panels."""
import argparse
import hashlib
import itertools
import json
from pathlib import Path
import runpy

# Isolated Python (-I) excludes the script directory from the import path.
_exact = runpy.run_path(str(Path(__file__).with_name("_exact.py")))
number = _exact["number"]


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate JSON key")
    return obj


def load(raw):
    return json.loads(raw, object_pairs_hook=unique, parse_float=number,
                      parse_int=_exact["integer"], parse_constant=number)


def label(value):
    if not isinstance(value, str) or not value or value != value.strip():
        raise ValueError("names and target labels must be nonempty trimmed strings")
    return value


def interval(value, field):
    if not isinstance(value, list) or len(value) != 2:
        raise ValueError(f"{field}: expected [low, high]")
    low, high = number(value[0], field + ".low"), number(value[1], field + ".high")
    if low > high:
        raise ValueError(f"{field}: reversed interval")
    return low, high


def keys(obj, expected, where):
    if not isinstance(obj, dict) or set(obj) != set(expected):
        raise ValueError(f"{where} requires exactly {sorted(expected)}")


def analyze(data):
    keys(data, ["observed", "costs", "worlds"], "input")
    obs, costs, worlds = data["observed"], data["costs"], data["worlds"]
    if not isinstance(obs, dict) or not obs:
        raise ValueError("provide at least one observed constraint")
    bounds = {label(k): interval(v, f"observed.{k}") for k, v in obs.items()}
    if not isinstance(costs, dict) or len(costs) > 16:
        raise ValueError("provide a cost object with at most 16 measurements")
    for k, cost in costs.items():
        label(k)
        if type(cost) is not int or cost <= 0:
            raise ValueError("costs must be positive integers")
    if not isinstance(worlds, list) or not 1 <= len(worlds) <= 128:
        raise ValueError("provide 1 to 128 complete worlds")

    targets, excluded, predictions = {}, {}, {}
    for w in worlds:
        keys(w, ["id", "target", "fit", "predict"], "world")
        name, target = label(w["id"]), label(w["target"])
        if name in predictions:
            raise ValueError(f"duplicate world {name}")
        keys(w["fit"], bounds, name + " fit")
        keys(w["predict"], costs, name + " predict")
        predictions[name] = {k: interval(v, f"{name}.predict.{k}")
                             for k, v in w["predict"].items()}
        failed = [k for k, (lo, hi) in bounds.items()
                  if not lo <= number(w["fit"][k], f"{name}.fit.{k}") <= hi]
        if failed:
            excluded[name] = sorted(failed)
        else:
            targets[name] = target

    pairs = [(a, b) for a, b in itertools.combinations(sorted(targets), 2)
             if targets[a] != targets[b]]
    out = dict(scope="supplied worlds, simultaneous closed boxes, additive fixed panel costs",
               survivors=targets, excluded=excluded, opposing_pairs=len(pairs),
               witness=list(pairs[0]) if pairs else None, inseparable_pair=None,
               minimum_cost=None, panels=[])
    if not targets:
        return dict(out, status="inconsistent")
    if not pairs:
        return dict(out, status="identified", minimum_cost=0, panels=[[]])

    # Each bit denotes one opposing pair. Disjoint intervals separate that pair.
    separated = dict.fromkeys(costs, 0)
    for i, (a, b) in enumerate(pairs):
        shared = {}
        for k in costs:
            x, y = predictions[a][k], predictions[b][k]
            if max(x[0], y[0]) > min(x[1], y[1]):
                separated[k] |= 1 << i
            else:
                shared[k] = max(x[0], y[0])
        if len(shared) == len(costs):
            return dict(out, status="unresolved", inseparable_pair=[a, b],
                        common_reading={k: str(v) for k, v in shared.items()})

    full = (1 << len(pairs)) - 1
    best, panels = sum(costs.values()), []
    for size in range(1, len(costs) + 1):
        for panel in itertools.combinations(sorted(costs), size):
            cost = sum(costs[k] for k in panel)
            if cost > best:
                continue
            mask = 0
            for k in panel:
                mask |= separated[k]
            if mask == full:
                if cost < best:
                    best, panels = cost, []
                panels.append(list(panel))
    return dict(out, status="distinguishable", minimum_cost=best, panels=sorted(panels),
                pairs_separated_by_single_measurement={k: v.bit_count() for k, v in separated.items()})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        raw = args.file.read_bytes()
        result = analyze(load(raw))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    result["input_sha256"] = hashlib.sha256(raw).hexdigest()
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
