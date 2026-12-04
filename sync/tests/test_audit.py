"""Structural audit checks against fixtures and the real canon; never touches HOME."""
import json
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]


def load_harnes():
    import importlib.util
    spec = importlib.util.spec_from_file_location('harnes_audit', ROOT / 'sync/harnes.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


h = load_harnes()


class AuditFixtureTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.repo = Path(self.tmp.name) / 'repo'
        (self.repo / 'sync').mkdir(parents=True)
        (self.repo / 'skills/alpha').mkdir(parents=True)
        (self.repo / 'skills/alpha/SKILL.md').write_text('alpha', encoding='utf-8')
        (self.repo / 'skills/beta').mkdir(parents=True)
        (self.repo / 'skills/beta/SKILL.md').write_text('beta', encoding='utf-8')
        (self.repo / 'skills/_mod').mkdir(parents=True)
        (self.repo / 'skills/_mod/SKILL.md').write_text('mod', encoding='utf-8')
        (self.repo / 'skills/alpha/references').mkdir()
        (self.repo / 'skills/alpha/references/detail.md').write_text('x', encoding='utf-8')
        (self.repo / 'global.md').write_text('RULES', encoding='utf-8')
        (self.repo / 'agents').mkdir()
        (self.repo / 'agents/reviewer.md').write_text(
            '---\nname: reviewer\n---\n' + h.BEGIN + '\nbody\n' + h.END + '\n', encoding='utf-8')
        self.cfg = {'version': 6,
                    'universal': {'skills': '~/.agents/skills'},
                    'instructions': [{'source': 'global.md', 'dest': '~/.agents/AGENTS.md', 'always': True}],
                    'agents': [{'source': 'agents/reviewer.md', 'dest': '~/.claude/agents/reviewer.md',
                                'requires': '~/.claude'}],
                    'clients': [],
                    'profiles': {'core': ['alpha'], 'all': 'all'},
                    'internal_skills': ['_mod']}
        self.write_cfg()
        (self.repo / 'skills/REGISTRO.md').write_text(
            'Estado: **2 skills públicas**; `core` activa 1, `all`, 2.', encoding='utf-8')
        (self.repo / 'README.md').write_text(
            'Ver [alpha](skills/alpha/SKILL.md) y [detalle](skills/alpha/references/detail.md#l1).\n',
            encoding='utf-8')

    def write_cfg(self):
        (self.repo / 'sync/targets.json').write_text(json.dumps(self.cfg), encoding='utf-8')

    def audit_errors(self):
        try:
            h.audit(self.repo)
        except (RuntimeError, ValueError) as exc:
            return str(exc)
        return None

    def test_valid_fixture_passes(self):
        self.assertIsNone(self.audit_errors())

    def test_broken_relative_link_is_reported(self):
        (self.repo / 'README.md').write_text('Ver [roto](skills/alpha/missing.md).\n', encoding='utf-8')
        self.assertIn('enlace roto', self.audit_errors())

    def test_link_escaping_the_canon_is_reported(self):
        outside = Path(self.tmp.name) / 'outside.md'
        outside.write_text('x', encoding='utf-8')
        (self.repo / 'README.md').write_text('Ver [fuera](../outside.md).\n', encoding='utf-8')
        self.assertIn('fuera del canon', self.audit_errors())

    def test_dormant_skill_in_profile_is_reported(self):
        (self.repo / 'skills/alpha/_DORMIDA.md').write_text('dormida', encoding='utf-8')
        self.assertIn('ausentes o dormidas', self.audit_errors())

    def test_internal_exposed_in_profile_is_reported(self):
        self.cfg['profiles']['core'] = ['alpha', '_mod']
        self.write_cfg()
        self.assertIn('expone módulos internos', self.audit_errors())

    def test_registro_count_mismatch_is_reported(self):
        (self.repo / 'skills/REGISTRO.md').write_text(
            'Estado: **9 skills públicas**; `core` activa 1, `all`, 1.', encoding='utf-8')
        self.assertIn('REGISTRO.md declara 9', self.audit_errors())

    def test_agent_source_without_frontmatter_is_reported(self):
        (self.repo / 'agents/reviewer.md').write_text(
            h.BEGIN + '\nbody\n' + h.END + '\n', encoding='utf-8')
        self.assertIn('frontmatter o marcadores inválidos', self.audit_errors())

    def test_duplicate_dest_is_reported(self):
        self.cfg['instructions'].append({'source': 'global.md', 'dest': '~/.agents/AGENTS.md'})
        self.write_cfg()
        self.assertIn('destino duplicado', self.audit_errors())

    def test_folder_without_skill_md_is_reported(self):
        (self.repo / 'skills/huerfana').mkdir()
        self.assertIn('sin SKILL.md', self.audit_errors())


class RealCatalogAuditTests(unittest.TestCase):
    def test_actual_catalog_passes_audit(self):
        h.audit(ROOT)


if __name__ == '__main__':
    unittest.main()
