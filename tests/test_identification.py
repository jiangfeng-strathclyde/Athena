"""Installed-copy checks, including an independent enumeration of possible readings."""
import hashlib
import importlib.util
import itertools
import json
import random
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from scripts import install_athena


class IdentificationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        root = Path(tmp.name)
        name = "research-integrity-pipeline"
        install_athena.install(root, False, install_athena.select_skills([name]))
        cls.folder = root / name
        cls.script = cls.folder / "scripts/identify.py"
        spec = importlib.util.spec_from_file_location("identify", cls.script)
        cls.helper = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cls.helper)

    def test_example_and_digest(self):
        f = self.folder / "examples/worlds.json"
        run = subprocess.run([sys.executable, "-I", "-B", str(self.script), str(f)],
                             cwd=self.folder, capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stderr)
        result = json.loads(run.stdout)
        self.assertEqual(result["input_sha256"], hashlib.sha256(f.read_bytes()).hexdigest())
        self.assertEqual(result["excluded"], {"bad": ["slope"]})
        self.assertEqual(result["minimum_cost"], 3)
        self.assertEqual(result["panels"], [["orientation", "polarity"], ["reference"]])
        self.assertEqual(result["status"], "distinguishable")

    def test_touching_and_fractional_endpoints(self):
        data = {"observed": {"x": [0, 1]}, "costs": {"a": 1}, "worlds": [
            {"id": "u", "target": "yes", "fit": {"x": 0}, "predict": {"a": [0, "1/3"]}},
            {"id": "v", "target": "no", "fit": {"x": 1}, "predict": {"a": ["1/3", 2]}}]}
        result = self.helper.analyze(data)
        self.assertEqual(result["status"], "unresolved")
        self.assertEqual(result["inseparable_pair"], ["u", "v"])
        self.assertIsNone(result["minimum_cost"])
        data["worlds"][0]["predict"]["a"][1] = "0.33333333333333333333"
        self.assertEqual(self.helper.analyze(data)["panels"], [["a"]])
        data["observed"]["x"] = [0, 0]
        self.assertEqual(self.helper.analyze(data)["panels"], [[]])
        data["observed"]["x"] = [2, 2]
        self.assertEqual(self.helper.analyze(data)["status"], "inconsistent")

    def test_validation(self):
        example = (self.folder / "examples/worlds.json").read_text()
        for edit in (
            lambda d: d["worlds"].append(d["worlds"][0]),
            lambda d: d["worlds"][0]["fit"].pop("slope"),
            lambda d: d["worlds"][0]["predict"].update(orientation=[1, 0]),
            lambda d: d["worlds"][0].update(target=" "),
            lambda d: d["costs"].update(orientation=True),
            lambda d: d.update(unrecognized=1),
            lambda d: d["observed"].update(slope=[0, "1/0"]),
        ):
            d = json.loads(example)
            edit(d)
            with self.assertRaises(ValueError):
                self.helper.analyze(d)
        with self.assertRaises(ValueError):
            self.helper.load(b'{"a":1,"a":2}')

    def test_numeric_limits_before_expansion(self):
        for token in (b"1e513", b"-1e-513", b"1"*513):
            with self.assertRaises(ValueError):
                self.helper.load(b'{"number":' + token + b'}')
        data = json.loads((self.folder / "examples/worlds.json").read_text())
        for text in ("1e513", "1/" + "1"*513):
            data["worlds"][0]["predict"]["orientation"] = [text, text]
            with self.assertRaisesRegex(ValueError, "orientation"):
                self.helper.analyze(data)

    def test_json_decimal_endpoints_are_exact(self):
        data = self.helper.load(b'{"observed":{"x":[0.1,"1/10"]},"costs":{},'
                                b'"worlds":[{"id":"w","target":"yes","fit":{"x":1e-1},"predict":{}}]}')
        self.assertEqual(self.helper.analyze(data)["status"], "identified")

    def test_common_reading_and_incomplete_evidence(self):
        d = json.loads((self.folder / "examples/worlds.json").read_text())
        for w in d["worlds"]:
            w["predict"]["reference"] = [-1, 1]
        self.assertEqual(self.helper.analyze(d)["panels"], [["orientation", "polarity"]])
        for w in d["worlds"]:
            w["predict"]["orientation"] = [-1, 1]
        result = self.helper.analyze(d)
        by_id = {w["id"]: w for w in d["worlds"]}
        a, b = [by_id[k] for k in result["inseparable_pair"]]
        self.assertNotEqual(a["target"], b["target"])
        self.assertEqual(set(result["common_reading"]), set(d["costs"]))
        for w in [a, b]:
            for k, value in result["common_reading"].items():
                lo, hi = w["predict"][k]
                self.assertTrue(lo <= float(value) <= hi)
        d["worlds"] = [by_id["bad"]]
        self.assertEqual(self.helper.analyze(d)["status"], "inconsistent")

    def test_malformed_cli_fails_without_a_decision(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.json"
            path.write_text('{"costs": {}, "costs": {}}')
            run = subprocess.run([sys.executable, "-I", "-B", str(self.script), str(path)],
                                 capture_output=True, text=True)
            self.assertEqual(run.returncode, 2)
            self.assertEqual(run.stdout, "")
            self.assertIn("duplicate JSON key", run.stderr)

    def test_discrete_reading_oracle(self):
        rng = random.Random(154)
        for _ in range(120):
            costs = {str(i): rng.randint(1, 4) for i in range(rng.randrange(6))}
            worlds = [{"id": str(i), "target": str(rng.randrange(3)), "fit": {"x": 0},
                       "predict": {k: sorted([rng.randrange(5), rng.randrange(5)]) for k in costs}}
                      for i in range(rng.randint(1, 6))]
            result = self.helper.analyze(dict(observed={"x": [0, 0]}, costs=costs, worlds=worlds))
            # Integer endpoints guarantee an integer witness whenever closed boxes intersect.
            valid = []
            for n in range(len(costs) + 1):
                for panel in itertools.combinations(costs, n):
                    labels = {}
                    for w in worlds:
                        axes = [range(w["predict"][k][0], w["predict"][k][1]+1) for k in panel]
                        for reading in itertools.product(*axes):
                            labels.setdefault(reading, set()).add(w["target"])
                    if all(len(v) == 1 for v in labels.values()):
                        valid.append((sum(costs[k] for k in panel), list(panel)))
            best = min((cost for cost, _ in valid), default=None)
            self.assertEqual(result["minimum_cost"], best)
            self.assertEqual(sorted(result["panels"]), sorted(x for cost, x in valid if cost == best))
