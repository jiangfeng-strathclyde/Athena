"""Independent endpoint checks for the installed decision helper."""
import itertools
import json
import subprocess
import sys
import tempfile
import unittest
from fractions import Fraction
from pathlib import Path

from scripts import install_athena


class BoundsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        root = Path(tmp.name)
        name = "research-integrity-pipeline"
        install_athena.install(root, False, install_athena.select_skills([name]))
        cls.script = root / name / "scripts/weighted_bounds.py"
        cls.data = root / "data.csv"

    def call(self, rows, threshold="1"):
        self.data.write_text("id,weight,low,high\n" + rows, encoding="utf-8")
        return subprocess.run([sys.executable, "-I", "-B", str(self.script),
                               str(self.data), threshold], text=True, capture_output=True)

    def test_boundaries(self):
        for threshold, expected in [("0.1", "met"), ("0.3", "open"), ("0.30001", "missed")]:
            result = self.call("a,1/2,0.2,0.2\nb,0.5,0,0.4\n", threshold)
            self.assertEqual(result.returncode, 0, result.stderr)
            j = json.loads(result.stdout)
            self.assertEqual(j["decision"], expected)
            self.assertEqual((j["low"], j["high"]), ("1/10", "3/10"))
            self.assertEqual(Fraction(j["required"]["b"]["guaranteed"]),
                             2 * Fraction(threshold) - Fraction("0.2"))

    def test_signed_thresholds(self):
        for args, expected in [(["-1/2"], "-1/2"), (["-1e-3"], "-1/1000"),
                               (["--", "-1/2"], "-1/2"), (["-.25"], "-1/4")]:
            self.data.write_text("id,weight,low,high\na,1,-1,0\n")
            run = subprocess.run([sys.executable, "-I", "-B", str(self.script),
                                  str(self.data), *args], capture_output=True, text=True)
            self.assertEqual(run.returncode, 0, run.stderr)
            result = json.loads(run.stdout)
            self.assertEqual(result["threshold"], expected)
            self.assertEqual(result["decision"], "open")

    def test_numeric_limits(self):
        for rows, threshold, field in [
            ("a,1,0,1e513", "0", "high"),
            ("a,1/1" + "0"*512 + ",0,1", "0", "weight"),
            ("a,1,0,1", "-1e-513", "threshold"),
        ]:
            result = self.call(rows, threshold)
            self.assertEqual(result.returncode, 2)
            self.assertIn(field, result.stderr)
            self.assertEqual(result.stdout, "")
        ok = self.call("a,1,1e-512,1e512", "1")
        self.assertEqual(ok.returncode, 0, ok.stderr)
        self.assertEqual(json.loads(ok.stdout)["decision"], "open")

    def test_corner_enumeration(self):
        j = json.loads(self.call("a,1/3,-2,4\nb,2/3,-1,5\n").stdout)
        vals = [Fraction(a + 2*b, 3) for a, b in itertools.product([-2,4], [-1,5])]
        self.assertEqual([Fraction(j[k]) for k in ("low", "high")], [min(vals), max(vals)])
        self.assertEqual(j["required"]["a"], {"possible": "-7", "guaranteed": "5"})

    def test_reject_bad_inputs(self):
        for rows in ["", "x,1,2,1", "x,0,1,1", "x,1/2,1,1",
                     "x,1/2,1,1\nx,1/2,2,2", "x,1,nan,2", "x,1,1",
                     "x,1,1,2,3", "x,-1,1,1\ny,2,1,1", ",1,1,2"]:
            result = self.call(rows)
            self.assertEqual(result.returncode, 2)
            self.assertIn("error:", result.stderr)

    def test_large_accumulated_denominator(self):
        # Pairwise coprime denominators from disjoint prime powers can
        # outgrow the aggregate limit even though every input is small.
        primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
        rows = []
        for p in primes:
            d = p ** (1150 // p.bit_length() + 100)
            rows.append(f"{p},1/12,1/{d},1/{d}")
        result = self.call("\n".join(rows))
        self.assertEqual(result.returncode, 2)
        self.assertIn("12000 bits", result.stderr)
        self.assertEqual(result.stdout, "")
