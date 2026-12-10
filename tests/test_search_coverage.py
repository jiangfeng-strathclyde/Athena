"""Check the installed skill and compare its decisions with all completions."""
import hashlib
import importlib.util
import itertools
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from scripts import install_athena


class CoverageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(temp.cleanup)
        target = Path(temp.name) / "skills"
        selected = install_athena.select_skills(["research-integrity-pipeline"])
        install_athena.install(target, False, selected)
        cls.folder = target / "research-integrity-pipeline"
        cls.script = cls.folder / "scripts" / "check_coverage.py"
        spec = importlib.util.spec_from_file_location("coverage_helper", cls.script)
        cls.helper = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cls.helper)

    def run_cli(self, candidates, outcomes):
        return subprocess.run(
            [sys.executable, "-I", "-B", str(self.script), str(candidates), str(outcomes)],
            capture_output=True, text=True, cwd=self.folder,
        )

    def test_installed_example(self):
        candidates = self.folder / "examples" / "candidates.csv"
        outcomes = self.folder / "examples" / "outcomes.csv"
        run = self.run_cli(candidates, outcomes)
        self.assertEqual(run.returncode, 0, run.stderr)
        result = json.loads(run.stdout)
        self.assertEqual(result["candidates_sha256"], hashlib.sha256(candidates.read_bytes()).hexdigest())
        self.assertEqual(result["outcomes_sha256"], hashlib.sha256(outcomes.read_bytes()).hexdigest())
        self.assertEqual(result["best_observed_cost"], 3)
        self.assertEqual(result["best_observed_ids"], ["B"])
        self.assertEqual(result["missing_rows"], ["D"])
        self.assertEqual(result["unresolved_at_best"], ["C"])
        self.assertTrue(result["minimum_cost_proven"])
        self.assertFalse(result["all_minimizers_proven"])
        self.assertFalse(result["catalog_complete"])

    def test_all_completions(self):
        # Independently enumerate every way the unknown candidates might resolve.
        costs = {"a": -1, "b": 2, "c": 2, "d": 5}
        states = ["feasible", "infeasible", "unresolved", None]
        for values in itertools.product(states, repeat=len(costs)):
            with self.subTest(values=values):
                observed = {k: v for k, v in zip(costs, values) if v is not None}
                known = {k for k, v in observed.items() if v == "feasible"}
                unknown = [k for k, v in zip(costs, values) if v in (None, "unresolved")]
                minima, winners = set(), set()
                for flags in itertools.product([False, True], repeat=len(unknown)):
                    valid = known | {k for k, keep in zip(unknown, flags) if keep}
                    minimum = min((costs[k] for k in valid), default=None)
                    minima.add(minimum)
                    winners.add(frozenset(k for k in valid if costs[k] == minimum))
                got = self.helper.summarize(costs, observed)
                self.assertEqual(got["minimum_cost_proven"], len(minima) == 1 and None not in minima)
                self.assertEqual(got["all_minimizers_proven"], len(winners) == 1 and bool(known))
                self.assertEqual(got["catalog_complete"], not unknown)
                self.assertEqual(got["infeasibility_proven"], minima == {None})
                self.assertEqual(set(got["feasible_ids"]), known)
                self.assertEqual(set(got["unresolved_ids"]), set(unknown))
                if got["all_minimizers_proven"]:
                    self.assertEqual(winners, {frozenset(got["best_observed_ids"])})

    def test_reject_ambiguous_inputs(self):
        good = "id,cost\na,1\n"
        valid = "id,status\na,feasible\n"
        cases = [
            ("id,cost\n", "id,status\n"),
            (good + "a,2\n", valid),
            ("id,cost\na," + "9"*513 + "\n", valid),
            (good, valid + "a,infeasible\n"),
            (good, "id,status\nb,feasible\n"),
            (good, "id,status\na,maybe\n"),
            ("id,cost\na,1.2\n", valid),
            ("id,cost\na,1,extra\n", valid),
            ("id,cost\n a,1\n", valid),
            ("name,cost\na,1\n", valid),
        ]
        with tempfile.TemporaryDirectory() as temp:
            candidates = Path(temp) / "a.csv"
            outcomes = Path(temp) / "b.csv"
            for left, right in cases:
                with self.subTest(left=left, right=right):
                    candidates.write_text(left, encoding="utf-8")
                    outcomes.write_text(right, encoding="utf-8")
                    run = self.run_cli(candidates, outcomes)
                    self.assertEqual(run.returncode, 2)
                    self.assertEqual(run.stdout, "")

    def test_missing_verdict_with_bom_and_large_cost(self):
        with tempfile.TemporaryDirectory() as temp:
            candidates = Path(temp) / "a.csv"
            outcomes = Path(temp) / "b.csv"
            candidates.write_text("id,cost\na,9007199254740992\nb,9007199254740993\n", encoding="utf-8-sig")
            outcomes.write_text("id,status\nb,feasible\n", encoding="utf-8-sig")
            result = json.loads(self.run_cli(candidates, outcomes).stdout)
            self.assertEqual(result["unresolved_below_best"], ["a"])
            self.assertFalse(result["minimum_cost_proven"])
