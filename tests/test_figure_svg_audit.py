import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills/figure-spec/scripts/audit_svg.py"
spec = importlib.util.spec_from_file_location("figure_audit", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

GRAPH = {"nodes": [{"id": "a", "label": "Samples"},
                   {"id": "b", "label": "Results"}],
         "edges": [{"from": "a", "to": "b", "relation": "measured by"}]}
SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 200">
<defs><marker id="arrow"/></defs>
<g id="a" data-node-id="a"><rect/><text>Samples</text></g>
<g id="b" data-node-id="b"><rect/><text>Results</text></g>
<path id="link" data-from="a" data-to="b" data-relation="measured by"
 marker-end="url(#arrow)" d="M 0 0 L 1 1"/>
</svg>"""


class SvgAuditTests(unittest.TestCase):
    def test_original_relationships(self):
        self.assertEqual(module.audit(SVG, GRAPH)["status"], "passed")

    def test_changed_label_rejected(self):
        r = module.audit(SVG.replace(">Results<", ">Causal proof<"), GRAPH)
        self.assertIn("node_labels", [e["code"] for e in r["failures"]])

    def test_reversed_relation_rejected(self):
        r = module.audit(SVG.replace('data-from="a" data-to="b"',
                                    'data-from="b" data-to="a"'), GRAPH)
        self.assertEqual(r["status"], "failed")

    def test_missing_relation_rejected(self):
        r = module.audit(SVG.replace('data-from="a" data-to="b" data-relation="measured by"', ""), GRAPH)
        self.assertEqual(r["status"], "failed")

    def test_image_is_reviewed_and_vector_claim_blocked(self):
        image = '<image href="data:image/png;base64,AAAA"/>'
        s = SVG.replace("</svg>", image + "</svg>")
        r = module.audit(s, GRAPH)
        self.assertEqual(r["status"], "passed")
        self.assertTrue(r["review"])
        self.assertEqual(module.audit(s, GRAPH, True)["status"], "failed")

    def test_external_resource_rejected(self):
        for addition in ['<image href="https://example.org/private.png"/>',
                         '<path fill="url(https://example.org/style)"/>',
                         '<script/>', '<g onclick="x()"/>', '<style/>']:
            with self.subTest(addition=addition):
                r = module.audit(SVG.replace("</svg>", addition + "</svg>"), GRAPH)
                self.assertEqual(r["status"], "failed")

    def test_invalid_viewbox(self):
        for box in ["0 0 0 10", "0 0 nan 10", "0 0 inf 20", "0 0 20"]:
            with self.subTest(box=box):
                r = module.audit(SVG.replace("0 0 500 200", box), GRAPH)
                self.assertEqual(r["status"], "failed")

    def test_duplicate_and_nested_ids(self):
        duplicate = SVG.replace('id="b" data-node-id="b"', 'id="a" data-node-id="b"')
        self.assertEqual(module.audit(duplicate, GRAPH)["status"], "failed")
        nested = SVG.replace('<g id="b"', '<g data-node-id="outer"><g id="b"').replace(
            '<path id="link"', '</g><path id="link"')
        self.assertEqual(module.audit(nested, GRAPH)["status"], "failed")

    def test_invalid_expected_relationships(self):
        for bad in [{"nodes": [], "edges": []},
                    {"nodes": GRAPH["nodes"], "edges": [{"from": "a", "to": "unknown", "relation": "x"}]},
                    {"nodes": GRAPH["nodes"], "edges": GRAPH["edges"] * 2}]:
            with self.assertRaises(ValueError):
                module.audit(SVG, bad)

    def test_unannotated_is_not_auditable(self):
        s = SVG.replace('data-node-id="a"', "").replace('data-node-id="b"', "")
        self.assertEqual(module.audit(s, GRAPH)["status"], "not_auditable")

    def test_outlined_label_is_not_live_text(self):
        s = SVG.replace("<text>Results</text>", "<path/>")
        self.assertEqual(module.audit(s, GRAPH)["status"], "failed")

    def test_dtd_rejected(self):
        with self.assertRaises(ValueError):
            module.audit('<!DOCTYPE svg>' + SVG, GRAPH)

    def test_installer_packages_both_skills(self):
        with tempfile.TemporaryDirectory() as td:
            folder = Path(td)
            target = folder / "skills"
            p = subprocess.run(
                [sys.executable, str(ROOT / "scripts/install_athena.py"),
                 "--target", str(target), "--skill", "paper-figure",
                 "--skill", "figure-spec", "--strict-packaging"],
                cwd=folder, capture_output=True, text=True)
            self.assertEqual(p.returncode, 0, p.stderr + p.stdout)
            self.assertTrue((target / "paper-figure/references/design-and-assembly.md").is_file())
            copied = target / "figure-spec/scripts/audit_svg.py"
            figure, graph = folder / "f.svg", folder / "g.json"
            figure.write_text(SVG, encoding="utf8")
            graph.write_text(json.dumps(GRAPH), encoding="utf8")
            p = subprocess.run([sys.executable, "-I", str(copied), str(figure),
                                "--expected", str(graph), "--vector-only"],
                               cwd=folder, capture_output=True, text=True)
            self.assertEqual(p.returncode, 0, p.stderr)
            self.assertEqual(json.loads(p.stdout)["status"], "passed")

    def test_installed_copy_and_cli_exit_codes(self):
        # Run only a copied helper, outside the checkout and without its import path.
        with tempfile.TemporaryDirectory() as td:
            folder = Path(td)
            tool = folder / "audit_svg.py"
            tool.write_bytes(SCRIPT.read_bytes())
            figure = folder / "figure.svg"
            graph = folder / "graph.json"
            graph.write_text(json.dumps(GRAPH), encoding="utf-8")
            for body, code in [(SVG, 0),
                               (SVG.replace(">Samples<", ">Other<"), 1),
                               ("not XML", 2)]:
                figure.write_text(body, encoding="utf-8")
                p = subprocess.run([sys.executable, "-I", str(tool), str(figure),
                                    "--expected", str(graph)], cwd=folder,
                                   capture_output=True, text=True)
                self.assertEqual(p.returncode, code, p.stderr)
                self.assertIn("status", json.loads(p.stdout))


if __name__ == "__main__":
    unittest.main()
