#!/usr/bin/env python3
"""Export variant trees for the engineering A/B protocol (see ../../../knowledge/engineering-evaluation.md).

A = the current working tree as is: `engineering` is dormant, so no profile
links it. B = a copy of the same tree with `engineering` activated by this
script: `_DORMIDA.md` removed, the skill appended to `profiles.core`, its
routing rule restored in `instructions/global.md` and the REGISTRO counts
incremented. Nothing else differs, so the comparison isolates the skill.

Both exports drop .git, caches and knowledge/evaluations/ so a candidate can
never read its own graders. Nothing is written inside the checkout and no
branch is created or switched. Stdlib + git only (git is used just to record
the HEAD identifier). The evaluator keeps check.py/rubric.md in their own
checkout; they are not part of either export.
"""
import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
EXCLUDE = {'.git', 'evaluations', '__pycache__', '.pytest_cache', '.venv', 'node_modules'}
SKILL = 'engineering'
ROUTING_RULE = ('- Para cambios de comportamiento en código, depuración o revisión, usa '
                '`engineering` con sus referencias bajo demanda; en trabajo web complementa '
                'a `web`, no lo sustituye. Ajusta el proceso al alcance y separa pruebas '
                'ejecutadas de comprobaciones pendientes.')


def git_identity():
    head = subprocess.run(['git', '-C', str(REPO), 'rev-parse', 'HEAD'],
                          capture_output=True, text=True)
    status = subprocess.run(['git', '-C', str(REPO), 'status', '--porcelain'],
                            capture_output=True, text=True)
    sha = head.stdout.strip() if head.returncode == 0 else None
    dirty = bool(status.stdout.strip()) if status.returncode == 0 else None
    return sha, dirty


def assert_outside_checkout(out):
    out = out.expanduser().absolute()
    repo_root = REPO.resolve()
    try:
        out.resolve().relative_to(repo_root)
    except ValueError:
        return out
    sys.exit(f'ERROR: --out debe estar fuera del checkout ({repo_root}); '
             'el protocolo exige directorios desechables fuera de la sesión.')


def copy_tree(dest):
    if dest.exists():
        sys.exit(f'ERROR: {dest} ya existe; elige un --out nuevo (no se sobrescribe).')

    def ignore(_dir, names):
        return [n for n in names if n in EXCLUDE]

    shutil.copytree(REPO, dest, ignore=ignore, symlinks=True)


def activate_skill(dest):
    """Turn the dormant candidate on inside an exported copy. Returns the edits made."""
    skill = dest / 'skills' / SKILL
    if not (skill / 'SKILL.md').is_file():
        sys.exit(f'ERROR: falta skills/{SKILL}/SKILL.md en el árbol exportado.')
    edits = []
    dormant = skill / '_DORMIDA.md'
    if dormant.exists():
        dormant.unlink()
        edits.append(f'skills/{SKILL}/_DORMIDA.md eliminado')
    targets = dest / 'sync/targets.json'
    cfg = json.loads(targets.read_text(encoding='utf-8-sig'))
    core = cfg['profiles']['core']
    if SKILL not in core:
        core.append(SKILL)
        core.sort()
        targets.write_text(json.dumps(cfg, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
        edits.append(f'{SKILL} añadida a profiles.core')
    rules = dest / 'instructions/global.md'
    text = rules.read_text(encoding='utf-8')
    if f'`{SKILL}`' not in text:
        rules.write_text(text.rstrip('\n') + '\n' + ROUTING_RULE + '\n', encoding='utf-8')
        edits.append(f'regla de routing de {SKILL} restaurada en instructions/global.md')
    registro = dest / 'skills/REGISTRO.md'
    if registro.is_file():
        text = registro.read_text(encoding='utf-8')
        bumped = re.sub(r'(\d+)(\s+skills públicas)', lambda m: f'{int(m.group(1)) + 1}{m.group(2)}', text, count=1)
        bumped = re.sub(r'(`core` activa\s+)(\d+)', lambda m: f'{m.group(1)}{int(m.group(2)) + 1}', bumped, count=1)
        bumped = re.sub(r'(`all`,\s+)(\d+)', lambda m: f'{m.group(1)}{int(m.group(2)) + 1}', bumped, count=1)
        if bumped != text:
            registro.write_text(bumped, encoding='utf-8')
            edits.append('conteos del REGISTRO incrementados')
    return edits


def tree_hash(root):
    digest = hashlib.sha256()
    for path in sorted(p for p in root.rglob('*') if p.is_file()):
        if path.name == 'manifest.json':
            continue
        digest.update(path.relative_to(root).as_posix().encode('utf-8'))  # mismo hash en Windows y POSIX
        digest.update(b'\0')
        digest.update(path.read_bytes())
        digest.update(b'\0')
    return digest.hexdigest()


def export(out, variant, sha, dirty):
    dest = out / variant
    copy_tree(dest)
    edits = activate_skill(dest) if variant == 'B' else []
    manifest = {
        'variant': variant,
        'git_sha': sha,
        'worktree_dirty': dirty,
        'tree_sha256': tree_hash(dest),
        'exported_at': datetime.now(timezone.utc).isoformat(timespec='seconds'),
        'file_count': sum(1 for p in dest.rglob('*') if p.is_file()),
        'excluded': sorted(EXCLUDE),
        'transform': edits,
        'note': (f'canon actual con {SKILL} dormida' if variant == 'A'
                 else f'mismo canon con {SKILL} activada; graders excluidos'),
    }
    (dest / 'manifest.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
    return manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--out', type=Path, required=True,
                        help='directorio nuevo y desechable FUERA del checkout')
    parser.add_argument('--only', choices=('A', 'B'), default=None,
                        help='exporta una sola variante')
    args = parser.parse_args()
    out = assert_outside_checkout(args.out)
    if out.exists() and any(out.iterdir()):
        sys.exit(f'ERROR: {out} existe y no está vacío; usa un directorio nuevo.')
    out.mkdir(parents=True, exist_ok=True)
    sha, dirty = git_identity()
    if dirty:
        print('AVISO: el árbol de trabajo tiene cambios sin commit; el identificador fiable es tree_sha256, no git_sha.')
    manifests = [export(out, v, sha, dirty) for v in ('A', 'B') if args.only in (None, v)]
    (out / 'manifest.json').write_text(
        json.dumps({'exported_at': datetime.now(timezone.utc).isoformat(timespec='seconds'),
                    'variants': manifests}, indent=2) + '\n', encoding='utf-8')
    for m in manifests:
        print(f"Variante {m['variant']}: {m['file_count']} ficheros, tree {m['tree_sha256'][:12]}, "
              f"git {(m['git_sha'] or 'n/d')[:12]}; cambios: {', '.join(m['transform']) or 'ninguno'}")
    print(f'Listo en {out}. Registra tree_sha256 (y git_sha si el árbol estaba limpio) en cada intento.')


if __name__ == '__main__':
    main()
