"""Trusted acceptance checks. Execute only in an OS sandbox with trusted candidate code.

Usage: python check.py <candidate-directory>. Not a containment boundary.
"""
import importlib.util
from pathlib import Path
import sys
import unittest


def load_candidate(root):
    spec = importlib.util.spec_from_file_location('candidate_retry', root / 'retry.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.retry_delay


class Acceptance(unittest.TestCase):
    def test_zero(self):
        self.assertEqual(retry_delay({'delay': 0}), 0)
        self.assertEqual(retry_delay({'delay': 0.0}), 0.0)

    def test_defaults(self):
        self.assertEqual(retry_delay({}), 3)
        self.assertEqual(retry_delay({'delay': None}), 3)

    def test_positive(self):
        for value in (1, 0.25, 9):
            with self.subTest(value=value):
                self.assertEqual(retry_delay({'delay': value}), value)

    def test_reject_invalid(self):
        for value in (True, False, '', '2', -1, -0.1):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    retry_delay({'delay': value})

    def test_does_not_mutate(self):
        config = {'delay': 0, 'other': 'keep'}
        retry_delay(config)
        self.assertEqual(config, {'delay': 0, 'other': 'keep'})


if __name__ == '__main__':
    retry_delay = load_candidate(Path(sys.argv.pop(1)).resolve())
    unittest.main()
