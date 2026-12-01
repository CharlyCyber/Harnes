"""Distribution/integrity checks for the adapted guide, not agent-behavior tests."""
import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
WEB = ROOT / 'skills/web'
spec = importlib.util.spec_from_file_location('web_polish_sync', ROOT / 'sync/harnes.py')
harnes = importlib.util.module_from_spec(spec)
spec.loader.exec_module(harnes)


class WebPolishTests(unittest.TestCase):
    def test_adapted_material_matches_recorded_hashes(self):
        # The JSON is a provenance contract for distributed bytes, not evidence
        # that natural-language instructions influence a model.
        record = json.loads((WEB / 'references/unslop-provenance.json').read_text(encoding='utf-8'))
        self.assertEqual(len(record['commit']), 40)
        expected = {'references/polish-existing.md', 'licenses/unslop-CC-BY-4.0.txt'}
        self.assertEqual(set(record['local_files']), expected)
        for name, digest in record['local_files'].items():
            with self.subTest(file=name):
                target = (WEB / name).resolve()
                self.assertTrue(target.is_relative_to(WEB.resolve()))
                self.assertEqual(hashlib.sha256(target.read_bytes()).hexdigest(), digest)
        self.assertEqual(record['sources']['LICENSE'],
                         record['local_files']['licenses/unslop-CC-BY-4.0.txt'])

    def test_both_profiles_deliver_guide_and_license_without_extra_skill(self):
        cfg = json.loads((ROOT / 'sync/targets.json').read_text(encoding='utf-8'))
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp) / 'home aislado'
            foreign = home / '.agents/skills/foreign/SKILL.md'
            foreign.parent.mkdir(parents=True)
            foreign.write_bytes(b'user-owned')
            (home / '.claude').mkdir()
            for profile in ('core', 'all'):
                with self.subTest(profile=profile):
                    harnes.sync(ROOT, home, profile=profile)
                    harnes.sync(ROOT, home, check=True)
                    for parent in ('.agents/skills', '.claude/skills'):
                        installed = home / parent / 'web'
                        self.assertTrue(harnes.same_link(installed, WEB))
                        for name in ('references/polish-existing.md',
                                     'references/unslop-provenance.json',
                                     'licenses/unslop-CC-BY-4.0.txt'):
                            self.assertEqual((installed / name).read_bytes(), (WEB / name).read_bytes())
                        # Internal design module remains reachable from the real
                        # canon path but is not registered as a separate public skill.
                        self.assertTrue((installed.resolve().parent / 'charli-design/SKILL.md').is_file())
                        self.assertFalse(harnes.exists(home / parent / 'charli-design'))
                        self.assertFalse(harnes.exists(home / parent / 'unslop'))
                    public = {p.name for p in (ROOT / 'skills').iterdir()
                              if (p / 'SKILL.md').is_file() and not (p / '_DORMIDA.md').exists()}
                    public -= set(cfg['internal_skills'])
                    expected = public if profile == 'all' else set(cfg['profiles'][profile])
                    actual = {p.name for p in (home / '.agents/skills').iterdir()} - {'foreign'}
                    self.assertEqual(actual, expected)
                    self.assertEqual(foreign.read_bytes(), b'user-owned')


if __name__ == '__main__':
    unittest.main()
