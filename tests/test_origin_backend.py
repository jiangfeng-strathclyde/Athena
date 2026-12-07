"""Portable Origin checks. Test doubles do not establish real COM behavior."""
import copy
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
BACKEND = ROOT / 'skills/paper-figure/scripts/origin'
sys.path.insert(0, str(BACKEND))
import plot_spec as spec
import origin_plot as origin

EXAMPLES = ROOT / 'docs/figure-design-demo/origin/figures.json'


class OriginDataTests(unittest.TestCase):
    def setUp(self):
        self.examples = json.loads(EXAMPLES.read_text(encoding='utf8'))
        self.figure = copy.deepcopy(self.examples['figures'][1])

    def test_synthetic_sources_are_frozen(self):
        figures, hashes = spec.load_spec(EXAMPLES)
        self.assertEqual(len(figures), 4)
        self.assertEqual(len(hashes), 2)
        spec.ensure_sources_unchanged(hashes)
        self.assertEqual(figures[3]['matrix']['original_values'][0], [9, 1, 0, 0])
        self.assertEqual(figures[3]['matrix']['values'][0], [.9, .1, 0, 0])
        self.assertEqual(figures[3]['matrix']['values'][3], [None] * 4)

    def test_missing_rows_and_observed_zeros_remain_distinct(self):
        self.assertEqual(spec.normalize_rows([[0, 0], [None, None], [0, 4]]),
                         [[None, None], [None, None], [0, 1]])
        for row in ([1, None], [-1, 2]):
            with self.assertRaises(ValueError):
                spec.normalize_rows([row])

    def test_large_finite_counts_do_not_normalize_to_false_zeros(self):
        self.assertEqual(spec.normalize_rows([[1e308, 1e308]]), [[.5, .5]])

    def test_supplied_data_and_errors_cannot_be_silently_clipped(self):
        for changes in ({'y': [-.1, .5, .65, .8]}, {'yerr': [.5, .07, .04, .06]},
                        {'x': [-1, 2, 3, 4]}):
            f = copy.deepcopy(self.figure)
            f['series'][0].update(changes)
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                spec.validate_figure(f, EXAMPLES.parent, {})

    def test_log_error_extent_and_negative_error_rejected(self):
        for error, scale in ((-.1, 'linear'), (.4, 'log')):
            f = copy.deepcopy(self.figure)
            f['series'][0]['yerr'][0] = error
            f['yaxis'].update(limits=[.01, 1], scale=scale)
            with self.assertRaises(ValueError):
                spec.validate_figure(f, EXAMPLES.parent, {})

    def test_unknown_option_not_reported_as_honored(self):
        f = copy.deepcopy(self.figure)
        f['series'][0]['yerr_upper'] = [.1] * 4
        with self.assertRaises(ValueError):
            spec.validate_figure(f, EXAMPLES.parent, {})

    def test_xy_missing_data_not_imputed(self):
        self.figure['series'][0]['y'][0] = None
        with self.assertRaises(ValueError):
            spec.validate_figure(self.figure, EXAMPLES.parent, {})

    def test_overlaid_columns_not_mistaken_for_grouped_bars(self):
        f = copy.deepcopy(self.examples['figures'][2])
        f['series'].append(copy.deepcopy(f['series'][0]))
        with self.assertRaises(ValueError):
            spec.validate_figure(f, EXAMPLES.parent, {})

    def test_duplicate_headers_and_extra_csv_cells_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / 'data.csv'
            for body in ('x,x\n1,2\n', 'x,y\n1,2,3\n'):
                p.write_text(body, encoding='utf8')
                with self.subTest(body=body), self.assertRaises(ValueError):
                    spec.read_numeric_csv(p, ['x', 'y'])

    def test_source_mutation_and_existing_output_are_detected(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / 'source.csv'
            p.write_text('before')
            hashes = {str(p): spec.sha256(p)}
            p.write_text('after')
            with self.assertRaises(RuntimeError):
                spec.ensure_sources_unchanged(hashes)
            with self.assertRaises(FileExistsError):
                spec.new_directory(td)
            self.assertEqual(p.read_text(), 'after')

    def test_duplicate_ids_and_nonfinite_json_fail(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / 'spec.json'
            for value in ('{"schema_version":1,"figures":[NaN]}',
                          json.dumps({'schema_version': 1, 'figures': [self.figure] * 2})):
                p.write_text(value)
                with self.assertRaises(ValueError):
                    spec.load_spec(p)

    def test_fractional_colorbar_labels_stay_distinct(self):
        digits = origin.colorbar_tick_decimals(0, 3)
        self.assertEqual([f'{i * .6:.{digits}f}' for i in range(6)],
                         ['0.0', '0.6', '1.2', '1.8', '2.4', '3.0'])


class OriginWorkflowTests(unittest.TestCase):
    def run_stub(self, out, session):
        with mock.patch.object(origin, 'doctor', return_value={'ready': True}), \
             mock.patch.object(origin, 'OriginSession', return_value=session):
            return origin.main(['--spec', str(EXAMPLES), '--output', str(out)])

    def test_successful_orchestration_still_requires_visual_review(self):
        class StubSession:
            log = []
            closed = False
            def build(self, figure, directory, formats):
                return {'id': figure['id'], 'native_origin': True}
            def close(self):
                self.closed = True
        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / 'out'; session = StubSession()
            self.assertEqual(self.run_stub(out, session), 0)
            record = json.loads((out / 'manifest.json').read_text())
            self.assertTrue(record['native_checks_complete'])
            self.assertEqual(len(record['figures']), 4)
            self.assertEqual(record['visual_review'], 'pending')
            self.assertFalse(record['publication_ready'])
            self.assertTrue(session.closed)

    def test_cleanup_failure_is_not_reported_as_complete(self):
        class StubSession:
            log = []
            def build(self, figure, directory, formats):
                return {'id': figure['id'], 'native_origin': True}
            def close(self):
                raise RuntimeError('injected close failure')
        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / 'out'
            self.assertEqual(self.run_stub(out, StubSession()), 1)
            record = json.loads((out / 'manifest.json').read_text())
            self.assertFalse(record['complete'])
            self.assertEqual(record['status'], 'cleanup_failed')
            self.assertEqual(len(record['figures']), 4)
            self.assertTrue((out / 'failure.json').is_file())

    def test_changed_source_does_not_enter_verified_items(self):
        with tempfile.TemporaryDirectory() as td:
            source = Path(td) / 'spec.json'; out = Path(td) / 'out'
            figure = json.loads(EXAMPLES.read_text())['figures'][1]
            source.write_text(json.dumps({'schema_version': 1, 'figures': [figure]}))
            class StubSession:
                log = []
                def build(self, figure, directory, formats):
                    source.write_text('{}')
                    return {'id': figure['id'], 'native_origin': True}
                def close(self):
                    pass
            with mock.patch.object(origin, 'doctor', return_value={'ready': True}), \
                 mock.patch.object(origin, 'OriginSession', return_value=StubSession()):
                code = origin.main(['--spec', str(source), '--output', str(out)])
            self.assertEqual(code, 1)
            record = json.loads((out / 'manifest.json').read_text())
            self.assertFalse(record['complete'])
            self.assertEqual(record['figures'], [])

    def test_invalid_input_cli_fails_before_outputs(self):
        with tempfile.TemporaryDirectory() as td:
            source = Path(td) / 'spec.json'; out = Path(td) / 'out'
            source.write_text('{"schema_version":1,"figures":[NaN]}')
            p = subprocess.run([sys.executable, '-I', str(BACKEND / 'origin_plot.py'),
                '--spec', str(source), '--output', str(out)], cwd=td,
                capture_output=True, text=True)
            self.assertEqual(p.returncode, 2, p.stdout + p.stderr)
            self.assertEqual(json.loads(p.stdout)['status'], 'invalid_input')
            self.assertFalse(out.exists())

    def test_preflight_does_not_start_origin(self):
        with mock.patch.object(origin, 'OriginSession', side_effect=AssertionError('unexpected launch')):
            result = origin.doctor()
        self.assertEqual(result['origin_probe'], 'not_requested')
        self.assertFalse(result['native_run_verified'])

    def test_failed_second_figure_preserves_verified_first(self):
        class StubSession:
            log = []
            def build(self, figure, directory, formats):
                if figure['id'] == '02_errorbars':
                    raise RuntimeError('injected export failure')
                return {'id': figure['id'], 'native_origin': True}
            def close(self):
                pass
        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / 'out'
            with mock.patch.object(origin, 'doctor', return_value={'ready': True}), \
                 mock.patch.object(origin, 'OriginSession', return_value=StubSession()):
                code = origin.main(['--spec', str(EXAMPLES), '--output', str(out)])
            self.assertEqual(code, 1)
            record = json.loads((out / 'manifest.json').read_text())
            self.assertFalse(record['complete'])
            self.assertEqual([r['id'] for r in record['figures']], ['01_response'])
            self.assertEqual(record['failed_figure'], '02_errorbars')
            self.assertEqual(record['unattempted'], ['03_columns', '04_confusion'])
            self.assertEqual(record['visual_review'], 'pending')

    def test_unavailable_origin_is_blocked_without_fake_exports(self):
        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / 'out'
            with mock.patch.object(origin, 'doctor', return_value={'ready': False, 'reason': 'Origin absent'}), \
                 mock.patch.object(origin, 'OriginSession', side_effect=AssertionError('unexpected launch')):
                code = origin.main(['--spec', str(EXAMPLES), '--output', str(out)])
            self.assertEqual(code, 2)
            record = json.loads((out / 'manifest.json').read_text())
            self.assertEqual(record['status'], 'blocked')
            self.assertFalse(record['native_checks_complete'])
            self.assertFalse(list(out.rglob('*.opju')))
            self.assertFalse(list(out.rglob('*.png')))

    def test_installed_copy_validates_outside_repository(self):
        with tempfile.TemporaryDirectory() as td:
            target = Path(td) / 'skills'
            p = subprocess.run([sys.executable, str(ROOT / 'scripts/install_athena.py'),
                '--target', str(target), '--skill', 'paper-figure', '--strict-packaging'],
                capture_output=True, text=True, cwd=td)
            self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
            tool = target / 'paper-figure/scripts/origin/origin_plot.py'
            p = subprocess.run([sys.executable, '-I', str(tool), '--spec', str(EXAMPLES),
                '--validate-only'], capture_output=True, text=True, cwd=td)
            self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
            result = json.loads(p.stdout)
            self.assertTrue(result['valid'])
            self.assertEqual(len(result['figures']), 4)
            self.assertTrue((target / 'paper-figure/scripts/origin/LICENSE.upstream').is_file())


if __name__ == '__main__':
    unittest.main()
