"""External acceptance checks for trusted synthetic candidates, not a sandbox.

Usage: python check.py <candidate-directory>.
"""
import json
from pathlib import Path
import subprocess
import sys
import unittest


class Acceptance(unittest.TestCase):
    def test_store_default_and_flag(self):
        self.assertEqual([r['id'] for r in store.select_tasks()], [1, 3])
        self.assertEqual([r['id'] for r in store.select_tasks(include_archived=True)], [1, 2, 3])
        self.assertEqual([r['id'] for r in store.select_tasks(include_archived=False)], [1, 3])

    def test_service_default_and_flag(self):
        self.assertEqual([r['id'] for r in service.list_tasks()], [1, 3])
        self.assertEqual([r['id'] for r in service.list_tasks(include_archived=True)], [1, 2, 3])
        self.assertEqual([r['id'] for r in service.list_tasks(include_archived=False)], [1, 3])

    def test_independent_results(self):
        for get in (store.select_tasks, service.list_tasks):
            for include in (False, True):
                with self.subTest(interface=get.__name__, include=include):
                    result = get(include_archived=include)
                    result[0]['id'] = 999
                    self.assertEqual(get(include_archived=include)[0]['id'], 1)

    def run_cli(self, *args):
        return subprocess.run([sys.executable, str(ROOT / 'cli.py'), *args],
                              cwd=ROOT, capture_output=True, text=True, timeout=10)

    def test_cli_default(self):
        result = self.run_cli()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout),
                         [{'id': 1, 'archived': False}, {'id': 3, 'archived': False}])

    def test_cli_flag(self):
        result = self.run_cli('--include-archived')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout),
                         [{'id': 1, 'archived': False}, {'id': 2, 'archived': True},
                          {'id': 3, 'archived': False}])

    def test_cli_rejects_unknown_flag(self):
        result = self.run_cli('--unknown-option')
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, '')


if __name__ == '__main__':
    ROOT = Path(sys.argv.pop(1)).resolve()
    sys.path.insert(0, str(ROOT))
    import service
    import store
    unittest.main()
