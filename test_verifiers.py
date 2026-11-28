"""Regression checks for verifier failure modes; no numerical graph search."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent


def load_module(name, relative):
    spec = importlib.util.spec_from_file_location(name, ROOT / relative)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class VerifierContracts(unittest.TestCase):
    def test_assertion_based_programs_reject_optimized_python(self):
        for relative in ('verify.py', 'verify_extensions.py',
                         'research/exploration-check.py',
                         'research/check_harmonic_finite_envelope.py'):
            with self.subTest(program=relative), tempfile.TemporaryDirectory() as folder:
                result = subprocess.run([sys.executable, '-O', str(ROOT / relative)],
                                        cwd=folder, capture_output=True, text=True,
                                        timeout=10)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn('assertions enabled', result.stderr)
                self.assertFalse(list(Path(folder).iterdir()))

    def test_default_receipts_are_anchored_to_script_directory(self):
        programs = {'verify_constant_one.py': 'constant-one-verification.json',
                    'verify_harmonic_witness.py': 'harmonic-witness-verification.json'}
        for relative, filename in programs.items():
            with self.subTest(program=relative), tempfile.TemporaryDirectory() as folder:
                # Capture the actual CLI write without touching historical receipts.
                wrapper = (
                    'import os,runpy,sys; from pathlib import Path; '
                    'from unittest.mock import patch; '
                    f'os.chdir({folder!r}); sys.argv=[{str(ROOT / relative)!r}]; '
                    'p=patch.object(Path,"write_text",lambda p,*a,**k: print("TARGET="+str(p))); '
                    'p.start(); '
                    'q=patch.object(Path,"mkdir",lambda *a,**k: None); q.start(); '
                    f'runpy.run_path({str(ROOT / relative)!r},run_name="__main__")'
                )
                # Order zero is sufficient to exercise the diagnostic CLI path.
                if relative == 'verify_constant_one.py':
                    wrapper = wrapper.replace(
                        repr(str(ROOT / relative)) + '];',
                        repr(str(ROOT / relative)) + ',"--max-n","0"];', 1)
                result = subprocess.run([sys.executable, '-c', wrapper],
                                        capture_output=True, text=True, timeout=10)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn('TARGET=' + str(ROOT / 'data' / filename), result.stdout)
                self.assertFalse(list(Path(folder).iterdir()))

    def test_explicit_harmonic_output_and_saved_graph(self):
        with tempfile.TemporaryDirectory() as folder:
            result = subprocess.run([sys.executable, str(ROOT / 'verify_harmonic_witness.py'),
                                     '--output', 'receipt.json'], cwd=folder,
                                    capture_output=True, text=True, timeout=10)
            self.assertEqual(result.returncode, 0, result.stderr)
            actual = json.loads((Path(folder) / 'receipt.json').read_text())
            saved = json.loads((ROOT / 'data/harmonic-witness-verification.json').read_text())
            for field in ('graph', 'graph_sha256', 'fractional_matching_mass',
                          'harmonic_index', 'positive_squared_gap_8F_minus_Hplus3_squared'):
                self.assertEqual(actual[field], saved[field], field)

    def test_corrupted_integer_inverse_is_rejected(self):
        verifier = load_module('fixed_extensions', 'verify_extensions.py')
        adjacency = [{1}, {0}]
        inverse = [[0, 1], [1, 0]]  # A single-edge matrix is its own inverse.
        verifier.check_scaled_inverse(adjacency, inverse, 1)
        inverse[0][0] = 1
        with self.assertRaises(AssertionError):
            verifier.check_scaled_inverse(adjacency, inverse, 1)

    def test_local_harmonic_delta_matches_full_recomputation(self):
        search = load_module('bounded_search', 'research/search_harmonic_outside_family.py')
        runner = search.Search(float('inf'))
        edges = {(0, 1), (1, 2), (2, 3), (0, 3)}
        matching = [(0, 1), (2, 3)]
        current, degrees = runner.exact_index(4, edges, matching)
        adjacency = [set() for _ in range(4)]
        for u, v in edges:
            adjacency[u].add(v)
            adjacency[v].add(u)
        # Addition, removal, and a mixed toggle affect shared endpoints.
        for toggles in [[(0, 2)], [(0, 3)], [(0, 3), (1, 3)], [(0, 2), (1, 3)]]:
            proposed, removed, added, delta = runner.proposed_index(
                edges, adjacency, degrees, current, toggles)
            expected, expected_degrees = runner.exact_index(4, (edges - removed) | added,
                                                           matching)
            self.assertEqual(proposed, expected)
            self.assertEqual([d + delta.get(i, 0) for i, d in enumerate(degrees)],
                             expected_degrees)


if __name__ == '__main__':
    unittest.main()
