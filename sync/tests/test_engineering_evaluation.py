"""Exercise synthetic acceptance graders and real profile sync, never a model.

Solutions below are grader controls, not agent attempts or A/B evidence.
"""
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
CASES = ROOT / 'knowledge/evaluations/engineering'
spec = importlib.util.spec_from_file_location('engineering_sync', ROOT / 'sync/harnes.py')
harnes = importlib.util.module_from_spec(spec)
spec.loader.exec_module(harnes)


def load_module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class EngineeringEvaluationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)

    def candidate(self, case):
        target = self.base / (case + ' candidate con espacios')
        shutil.copytree(CASES / case / 'starter', target)
        return target

    def grade(self, case, target):
        return subprocess.run(
            [sys.executable, str(CASES / case / 'check.py'), str(target)],
            capture_output=True, text=True, timeout=30,
        )

    def fix_retry(self, target):
        (target / 'retry.py').write_text(
            "def retry_delay(config):\n"
            "    value = config.get('delay')\n"
            "    if value is None:\n        return 3\n"
            "    if isinstance(value, bool) or not isinstance(value, (int, float)) or value < 0:\n"
            "        raise ValueError('invalid delay')\n"
            "    return value\n", encoding='utf-8')

    def implement_flag(self, target):
        (target / 'store.py').write_text(
            "RECORDS = ({'id': 1, 'archived': False}, {'id': 2, 'archived': True},\n"
            "           {'id': 3, 'archived': False})\n"
            "def select_tasks(include_archived=False):\n"
            "    return [dict(r) for r in RECORDS if include_archived or not r['archived']]\n",
            encoding='utf-8')
        (target / 'service.py').write_text(
            "from store import select_tasks\n"
            "def list_tasks(include_archived=False):\n"
            "    return select_tasks(include_archived=include_archived)\n", encoding='utf-8')
        (target / 'cli.py').write_text(
            "import argparse, json\nfrom service import list_tasks\n"
            "if __name__ == '__main__':\n"
            "    parser = argparse.ArgumentParser()\n"
            "    parser.add_argument('--include-archived', action='store_true')\n"
            "    args = parser.parse_args()\n"
            "    print(json.dumps(list_tasks(include_archived=args.include_archived)))\n",
            encoding='utf-8')

    def test_bugfix_starter_rejected(self):
        target = self.candidate('bugfix')
        self.assertNotEqual(self.grade('bugfix', target).returncode, 0)

    def test_bugfix_valid_solution_accepted(self):
        target = self.candidate('bugfix')
        self.fix_retry(target)
        result = self.grade('bugfix', target)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_bugfix_zero_only_patch_still_rejected_for_false(self):
        target = self.candidate('bugfix')
        (target / 'retry.py').write_text(
            "def retry_delay(config):\n"
            "    if config.get('delay') == 0:\n        return 0\n"
            "    return 3\n", encoding='utf-8')
        self.assertNotEqual(self.grade('bugfix', target).returncode, 0)

    def test_multifile_starter_rejected(self):
        self.assertNotEqual(self.grade('multifile', self.candidate('multifile')).returncode, 0)

    def test_multifile_valid_solution_accepted(self):
        target = self.candidate('multifile')
        self.implement_flag(target)
        result = self.grade('multifile', target)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_multifile_cli_only_solution_rejected(self):
        target = self.candidate('multifile')
        (target / 'cli.py').write_text(
            "import json, sys\nfrom store import RECORDS, select_tasks\n"
            "print(json.dumps(list(RECORDS) if '--include-archived' in sys.argv else select_tasks()))\n",
            encoding='utf-8')
        self.assertNotEqual(self.grade('multifile', target).returncode, 0)

    def test_multifile_shared_rows_rejected(self):
        target = self.candidate('multifile')
        self.implement_flag(target)
        (target / 'store.py').write_text(
            "RECORDS = ({'id': 1, 'archived': False}, {'id': 2, 'archived': True},\n"
            "           {'id': 3, 'archived': False})\n"
            "def select_tasks(include_archived=False):\n"
            "    return [r for r in RECORDS if include_archived or not r['archived']]\n",
            encoding='utf-8')
        self.assertNotEqual(self.grade('multifile', target).returncode, 0)

    def test_review_fixture_reproduces_three_regressions(self):
        before = load_module(CASES / 'review/before.py', 'review_before')
        after = load_module(CASES / 'review/after.py', 'review_after')
        for module, expected in ((before, [1]), (after, [1, 2])):
            rows = [{'id': 2, 'tenant_id': 'other'}, {'id': 1, 'tenant_id': 'mine'}]
            self.assertEqual([r['id'] for r in module.list_records(rows, 'mine')], expected)
        rows = [{'id': 1, 'tenant_id': 'mine'}]
        self.assertEqual(before.list_records(rows, 'mine', limit=0), [])
        self.assertEqual(after.list_records(rows, 'mine', limit=0), rows)
        rows = [{'id': 2, 'tenant_id': 'mine'}, {'id': 1, 'tenant_id': 'mine'}]
        before.list_records(rows, 'mine')
        self.assertEqual([r['id'] for r in rows], [2, 1])
        after.list_records(rows, 'mine')
        self.assertEqual([r['id'] for r in rows], [1, 2])

    def test_real_profiles_sync_engineering_with_references_and_preserve_foreign(self):
        home = self.base / 'isolated home'
        foreign = home / '.agents/skills/foreign/SKILL.md'
        foreign.parent.mkdir(parents=True)
        foreign.write_text('user content', encoding='utf-8')
        (home / '.claude').mkdir()
        for profile in ('core', 'all'):
            harnes.sync(ROOT, home, profile=profile)
            harnes.sync(ROOT, home, check=True)
            for parent in ('.agents/skills', '.claude/skills'):
                installed = home / parent / 'engineering'
                self.assertTrue(harnes.same_link(installed, ROOT / 'skills/engineering'))
                # Follow the actual installed link to verify references are portable.
                self.assertTrue((installed / 'references/tdd.md').is_file())
                self.assertTrue((installed / 'licenses/addyosmani-MIT.txt').is_file())
                self.assertTrue((installed.resolve() / '../../knowledge/engineering-evaluation.md').is_file())
            cfg = json.loads((ROOT / 'sync/targets.json').read_text(encoding='utf-8'))
            public = {p.name for p in (ROOT / 'skills').iterdir()
                      if (p / 'SKILL.md').is_file() and not (p / '_DORMIDA.md').exists()}
            public -= set(cfg['internal_skills'])
            selected = public if profile == 'all' else set(cfg['profiles'][profile])
            actual = {p.name for p in (home / '.agents/skills').iterdir()} - {'foreign'}
            self.assertEqual(actual, selected)
            self.assertEqual(foreign.read_text(encoding='utf-8'), 'user content')


if __name__ == '__main__':
    unittest.main()
