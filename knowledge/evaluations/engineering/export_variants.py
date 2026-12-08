#!/usr/bin/env python3
"""Export variant trees for the engineering A/B protocol (see ../../../knowledge/engineering-evaluation.md).

A = the canon as any agent receives it today: every dormant skill removed
(`engineering` included), nothing else changed. B = the same tree with
`engineering` activated by this script: the skill present, `_DORMIDA.md`
removed, the skill appended to `profiles.core`, its routing rule restored in
`instructions/global.md` and the REGISTRO adjusted. Nothing else differs, so
the comparison isolates the skill.

Only files tracked by Git are exported (the same set hooks/check_secrets.py
scans, which runs first and aborts the export on any finding): ignored files
such as `.env`, `*.local.json`, virtualenvs or caches never reach a variant.
Stage new files (`git add` / `git add -N`) if they must be part of the export.
`knowledge/evaluations/` is dropped from both variants so a candidate can
never read its own graders. Nothing is written inside the checkout and no
branch is created or switched. Stdlib + git only. The evaluator keeps
check.py/rubric.md in their own checkout; they are not part of either export.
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
EXCLUDED_PREFIXES = ('knowledge/evaluations/',)
SKILL = 'engineering'
ROUTING_RULE = ('- Para cambios de comportamiento en código, depuración o revisión, usa '
                '`engineering` con sus referencias bajo demanda; en trabajo web complementa '
                'a `web`, no lo sustituye. Ajusta el proceso al alcance y separa pruebas '
                'ejecutadas de comprobaciones pendientes.')


def git(*args, check=True):
    return subprocess.run(['git', '-C', str(REPO), *args], capture_output=True, check=check)


def git_identity():
    head = git('rev-parse', 'HEAD', check=False)
    status = git('status', '--porcelain', check=False)
    sha = head.stdout.decode().strip() if head.returncode == 0 else None
    dirty = bool(status.stdout.strip()) if status.returncode == 0 else None
    return sha, dirty


def tracked_files():
    """Tracked paths (POSIX, relative) that exist in the working tree, minus the graders."""
    raw = git('ls-files', '-z').stdout.decode('utf-8', 'surrogateescape')
    paths = []
    for rel in filter(None, raw.split('\0')):
        if rel.startswith(EXCLUDED_PREFIXES):
            continue
        src = REPO / rel
        if src.is_symlink():
            sys.exit(f'ERROR: {rel} es un enlace simbólico rastreado; el export no copia enlaces '
                     '(saltarían el escaneo de secretos y apuntarían a la máquina de origen).')
        if src.is_file():
            paths.append(rel)
    return paths


def secret_scan():
    hook = REPO / 'hooks/check_secrets.py'
    if not hook.is_file():
        sys.exit('ERROR: falta hooks/check_secrets.py; no se exporta sin escaneo de secretos.')
    result = subprocess.run([sys.executable, str(hook), '--repo', str(REPO)])
    if result.returncode != 0:
        sys.exit('ERROR: el escaneo de secretos encontró problemas en el checkout; '
                 'resuélvelos antes de exportar (no se copió nada).')


def assert_outside_checkout(out):
    out = out.expanduser().absolute()
    repo_root = REPO.resolve()
    try:
        out.resolve().relative_to(repo_root)
    except ValueError:
        return out
    sys.exit(f'ERROR: --out debe estar fuera del checkout ({repo_root}); '
             'el protocolo exige directorios desechables fuera de la sesión.')


def copy_tracked(dest, paths):
    if dest.exists():
        sys.exit(f'ERROR: {dest} ya existe; elige un --out nuevo (no se sobrescribe).')
    for rel in paths:
        src, dst = REPO / rel, dest / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)


def dormant_skills(dest):
    skills = dest / 'skills'
    if not skills.is_dir():
        return []
    return sorted(p.name for p in skills.iterdir() if p.is_dir() and (p / '_DORMIDA.md').exists())


def strip_dormant(dest, keep=None):
    """Remove dormant skills from an export: a dormant skill is never linked, so no
    variant may expose it by cwd or sibling paths. Returns the removed names."""
    removed = []
    for name in dormant_skills(dest):
        if name == keep:
            continue
        shutil.rmtree(dest / 'skills' / name)
        removed.append(name)
    return removed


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
        bumped = re.sub(r'(Dormidas \(en el canon, sin enlazar\): )`' + SKILL + r'`, ', r'\1', bumped, count=1)
        if bumped != text:
            registro.write_text(bumped, encoding='utf-8')
            edits.append(f'REGISTRO: conteos incrementados y {SKILL} fuera de la lista de dormidas')
    return edits


def tree_hash(root):
    """Hash of every exported file; computed before the manifest is written."""
    digest = hashlib.sha256()
    # Ordenar y codificar por la ruta POSIX: el orden de Path y el separador cambian entre plataformas.
    entries = sorted(((p.relative_to(root).as_posix(), p) for p in root.rglob('*') if p.is_file()),
                     key=lambda item: item[0])
    for rel, path in entries:
        digest.update(rel.encode('utf-8'))
        digest.update(b'\0')
        digest.update(path.read_bytes())
        digest.update(b'\0')
    return digest.hexdigest()


def export(out, variant, paths, sha, dirty):
    dest = out / variant
    copy_tracked(dest, paths)
    removed = strip_dormant(dest, keep=SKILL if variant == 'B' else None)
    edits = activate_skill(dest) if variant == 'B' else []
    manifest = {
        'variant': variant,
        'git_sha': sha,
        'worktree_dirty': dirty,
        'tree_sha256': tree_hash(dest),
        'exported_at': datetime.now(timezone.utc).isoformat(timespec='seconds'),
        'file_count': sum(1 for p in dest.rglob('*') if p.is_file()),
        'source': 'git ls-files (solo rastreados); escaneo de secretos previo',
        'excluded': list(EXCLUDED_PREFIXES),
        'dormant_removed': removed,
        'transform': edits,
        'note': (f'canon actual sin skills dormidas ({SKILL} incluida)' if variant == 'A'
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
    secret_scan()
    paths = tracked_files()
    if not paths:
        sys.exit('ERROR: git ls-files no devolvió ficheros; ejecuta el export desde un checkout del canon.')
    out.mkdir(parents=True, exist_ok=True)
    sha, dirty = git_identity()
    if dirty:
        print('AVISO: el árbol de trabajo tiene cambios sin commit; el identificador fiable es tree_sha256, no git_sha.')
    manifests = [export(out, v, paths, sha, dirty) for v in ('A', 'B') if args.only in (None, v)]
    (out / 'manifest.json').write_text(
        json.dumps({'exported_at': datetime.now(timezone.utc).isoformat(timespec='seconds'),
                    'variants': manifests}, indent=2) + '\n', encoding='utf-8')
    for m in manifests:
        print(f"Variante {m['variant']}: {m['file_count']} ficheros, tree {m['tree_sha256'][:12]}, "
              f"git {(m['git_sha'] or 'n/d')[:12]}; dormidas retiradas: {', '.join(m['dormant_removed']) or 'ninguna'}; "
              f"cambios: {', '.join(m['transform']) or 'ninguno'}")
    print(f'Listo en {out}. Registra tree_sha256 (y git_sha si el árbol estaba limpio) en cada intento.')


if __name__ == '__main__':
    main()
