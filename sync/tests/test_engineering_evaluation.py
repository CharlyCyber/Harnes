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

    def test_real_profiles_keep_engineering_dormant_and_links_portable(self):
        home = self.base / 'isolated home'
        foreign = home / '.agents/skills/foreign/SKILL.md'
        foreign.parent.mkdir(parents=True)
        foreign.write_text('user content', encoding='utf-8')
        (home / '.claude').mkdir()
        self.assertTrue((ROOT / 'skills/engineering/_DORMIDA.md').is_file())
        for profile in ('core', 'all'):
            harnes.sync(ROOT, home, profile=profile)
            harnes.sync(ROOT, home, check=True)
            for parent in ('.agents/skills', '.claude/skills'):
                # The dormant candidate is never linked, in either profile.
                self.assertFalse((home / parent / 'engineering').exists())
                # A live skill keeps its references reachable through the installed link.
                installed = home / parent / 'web'
                self.assertTrue(harnes.same_link(installed, ROOT / 'skills/web'))
                self.assertTrue((installed / 'references/polish-existing.md').is_file())
                self.assertTrue((installed.resolve() / '../../knowledge/engineering-evaluation.md').is_file())
            cfg = json.loads((ROOT / 'sync/targets.json').read_text(encoding='utf-8'))
            public = {p.name for p in (ROOT / 'skills').iterdir()
                      if (p / 'SKILL.md').is_file() and not (p / '_DORMIDA.md').exists()}
            public -= set(cfg['internal_skills'])
            selected = public if profile == 'all' else set(cfg['profiles'][profile])
            actual = {p.name for p in (home / '.agents/skills').iterdir()} - {'foreign'}
            self.assertEqual(actual, selected)
            self.assertEqual(foreign.read_text(encoding='utf-8'), 'user content')

    def test_export_variants_differ_only_in_engineering_and_both_pass_audit(self):
        out = self.base / 'ab'
        result = subprocess.run([sys.executable, str(CASES / 'export_variants.py'), '--out', str(out)],
                                capture_output=True, text=True, timeout=300)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        a, b = out / 'A', out / 'B'

        def files(root):
            return {p.relative_to(root).as_posix(): p.read_bytes() for p in root.rglob('*')
                    if p.is_file() and p != root / 'manifest.json'}
        fa, fb = files(a), files(b)

        # Only Git-tracked files are exported (ignored files such as .env never leave the checkout),
        # minus the graders and every dormant skill; a tracked file named manifest.json survives.
        tracked = subprocess.run(['git', '-C', str(ROOT), 'ls-files', '-z'], capture_output=True,
                                 check=True).stdout.decode('utf-8').split('\0')
        dormant = {p.name for p in (ROOT / 'skills').iterdir() if (p / '_DORMIDA.md').exists()}
        self.assertIn('engineering', dormant)
        expected_a = {rel for rel in tracked if rel and not rel.startswith('knowledge/evaluations/')
                      and not any(rel.startswith(f'skills/{name}/') for name in dormant)
                      and (ROOT / rel).is_file()}
        self.assertEqual(set(fa), expected_a)
        self.assertIn('skills/media-use/audio/assets/sfx/manifest.json', fa)
        for variant in (a, b):
            self.assertFalse((variant / '.git').exists())
            self.assertFalse((variant / 'knowledge/evaluations').exists())
            for name in dormant - {'engineering'}:
                self.assertFalse((variant / 'skills' / name).exists())
            audit = subprocess.run([sys.executable, str(variant / 'sync/harnes.py'), 'audit'],
                                   capture_output=True, text=True, timeout=300)
            self.assertEqual(audit.returncode, 0, audit.stdout + audit.stderr)

        # A never contains the candidate; B contains it activated and nothing else changes.
        self.assertFalse((a / 'skills/engineering').exists())
        self.assertTrue((b / 'skills/engineering/SKILL.md').is_file())
        self.assertFalse((b / 'skills/engineering/_DORMIDA.md').exists())
        core_a = json.loads((a / 'sync/targets.json').read_text(encoding='utf-8'))['profiles']['core']
        core_b = json.loads((b / 'sync/targets.json').read_text(encoding='utf-8'))['profiles']['core']
        self.assertNotIn('engineering', core_a)
        self.assertEqual(core_b, sorted(set(core_a) | {'engineering'}))
        self.assertNotIn('`engineering`', (a / 'instructions/global.md').read_text(encoding='utf-8'))
        self.assertIn('`engineering`', (b / 'instructions/global.md').read_text(encoding='utf-8'))
        registro_b = (b / 'skills/REGISTRO.md').read_text(encoding='utf-8')
        self.assertNotIn('Dormidas (en el canon, sin enlazar): `engineering`', registro_b)
        differing = {k for k in fa.keys() | fb.keys() if fa.get(k) != fb.get(k)}
        skill_files = {k for k in fb if k.startswith('skills/engineering/')}
        self.assertTrue(skill_files)
        self.assertEqual(differing, skill_files | {'sync/targets.json', 'instructions/global.md',
                                                   'skills/REGISTRO.md'})
        ma = json.loads((a / 'manifest.json').read_text(encoding='utf-8'))
        mb = json.loads((b / 'manifest.json').read_text(encoding='utf-8'))
        self.assertEqual(ma['transform'], [])
        self.assertEqual(len(mb['transform']), 4)
        self.assertEqual(set(ma['dormant_removed']), dormant)
        self.assertEqual(set(mb['dormant_removed']), dormant - {'engineering'})
        self.assertNotEqual(ma['tree_sha256'], mb['tree_sha256'])
