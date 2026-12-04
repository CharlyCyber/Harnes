#!/usr/bin/env python3
"""Export variant trees for the engineering A/B protocol (see ../../../knowledge/engineering-evaluation.md).

A = canon pinned before the engineering integration (git archive of a fixed
commit, fetched on demand). B = current working tree, minus .git and minus
knowledge/evaluations/ so a candidate can never read its own graders.

Neither export creates or switches branches, and nothing is written inside the
checkout. Stdlib + git only. The evaluator keeps check.py/rubric.md in their
own checkout; they are not part of either export.
"""
import argparse
import hashlib
import io
import json
import shutil
import subprocess
import sys
import tarfile
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
VARIANT_A_SHA = '67309726bf44fce89c75aaec735c751e4afafac5'
EXCLUDE_FROM_B = {'.git', 'evaluations'}


def ensure_commit(sha):
    probe = subprocess.run(['git', '-C', str(REPO), 'cat-file', '-t', sha],
                           capture_output=True, text=True)
    if probe.returncode == 0 and probe.stdout.strip() == 'commit':
        return
    print(f'El commit {sha} no está en el clone; solicitando a origin…')
    fetch = subprocess.run(['git', '-C', str(REPO), 'fetch', 'origin', sha],
                           capture_output=True, text=True)
    probe = subprocess.run(['git', '-C', str(REPO), 'cat-file', '-t', sha],
                           capture_output=True, text=True)
    if fetch.returncode != 0 or probe.returncode != 0 or probe.stdout.strip() != 'commit':
        sys.exit(f'ERROR: no se pudo obtener {sha} de origin. '
                 f'Ejecuta `git fetch origin {sha}` desde el checkout y repite.')


def assert_outside_checkout(out):
    out = out.expanduser().absolute()
    repo_root = REPO.resolve()
    try:
        out.resolve().relative_to(repo_root)
    except ValueError:
        return out
    sys.exit(f'ERROR: --out debe estar fuera del checkout ({repo_root}); '
             'el protocolo exige directorios desechables fuera de la sesión.')


def export_a(out, sha):
    ensure_commit(sha)
    dest = out / 'A'
    if dest.exists():
        sys.exit(f'ERROR: {dest} ya existe; elige un --out nuevo (no se sobrescribe).')
    dest.mkdir(parents=True)
    archive = subprocess.run(['git', '-C', str(REPO), 'archive', '--format=tar', sha],
                             check=True, capture_output=True).stdout
    with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
        try:
            tar.extractall(dest, filter='data')
        except TypeError:  # Python < 3.12 has no filter parameter
            tar.extractall(dest)
    manifest = {
        'variant': 'A',
        'git_sha': sha,
        'exported_at': datetime.now(timezone.utc).isoformat(timespec='seconds'),
        'file_count': sum(1 for p in dest.rglob('*') if p.is_file()),
        'excluded': [],
        'note': 'canon anterior a engineering',
    }
    (dest / 'manifest.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
    return manifest


def export_b(out):
    dest = out / 'B'
    if dest.exists():
        sys.exit(f'ERROR: {dest} ya existe; elige un --out nuevo (no se sobrescribe).')
    def ignore(_dir, names):
        return [n for n in names if n in EXCLUDE_FROM_B]
    shutil.copytree(REPO, dest, ignore=ignore, symlinks=True)
    manifest = {
        'variant': 'B',
        'git_sha': None,
        'tree_sha256': tree_hash(dest),
        'exported_at': datetime.now(timezone.utc).isoformat(timespec='seconds'),
        'file_count': sum(1 for p in dest.rglob('*') if p.is_file()),
        'excluded': sorted(EXCLUDE_FROM_B),
        'note': 'árbol de trabajo candidato; graders excluidos; fija el SHA del merge al publicar resultados',
    }
    (dest / 'manifest.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
    return manifest


def tree_hash(root):
    digest = hashlib.sha256()
    for path in sorted(p for p in root.rglob('*') if p.is_file()):
        if path.name == 'manifest.json':
            continue
        digest.update(str(path.relative_to(root)).encode('utf-8'))
        digest.update(b'\0')
        digest.update(path.read_bytes())
        digest.update(b'\0')
    return digest.hexdigest()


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
    manifests = []
    if args.only in (None, 'A'):
        manifests.append(export_a(out, VARIANT_A_SHA))
    if args.only in (None, 'B'):
        manifests.append(export_b(out))
    (out / 'manifest.json').write_text(
        json.dumps({'exported_at': datetime.now(timezone.utc).isoformat(timespec='seconds'),
                    'variants': manifests}, indent=2) + '\n', encoding='utf-8')
    for m in manifests:
        ident = m['git_sha'] or m['tree_sha256']
        print(f"Variante {m['variant']}: {m['file_count']} ficheros, identificador {ident}")
    print(f'Listo en {out}. Registra el identificador de cada intento en el record-template.')


if __name__ == '__main__':
    main()
