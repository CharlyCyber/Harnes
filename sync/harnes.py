#!/usr/bin/env python3
"""Small, conservative cross-platform harness installer. No third-party runtime deps."""
import argparse
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
import tempfile
import urllib.parse
import uuid

REPO = Path(__file__).resolve().parent.parent
BEGIN = '<!-- charli-harness:begin -->'
END = '<!-- charli-harness:end -->'
# Default persistent checkout; links point at it, so it must outlive the session.
CANON = '~/.harnes/repo'
MCP_CLIENTS = ('claude', 'codex', 'gemini', 'opencode')


def exists(path):
    return os.path.lexists(str(path))


def is_link(path):
    try:
        info = os.lstat(path)
        return stat.S_ISLNK(info.st_mode) or bool(getattr(info, 'st_file_attributes', 0) & 0x400)
    except FileNotFoundError:
        return False


def same_link(path, target):
    return is_link(path) and os.path.normcase(os.path.realpath(path)) == os.path.normcase(os.path.realpath(target))


def unlink_link(path):
    if not is_link(path):
        raise RuntimeError(f'No es un enlace: {path}')
    # A junction is removed as a directory, never recursively.
    if os.name == 'nt' and path.is_dir():
        os.rmdir(path)
    else:
        os.unlink(path)


def make_link(path, target):
    if os.name == 'nt':
        # Junctions do not require Developer Mode or elevation on Windows.
        env = dict(os.environ, HARNES_JUNCTION_LINK=str(path), HARNES_JUNCTION_TARGET=str(target))
        # On Windows, pass one command line: list2cmdline escapes embedded quotes
        # for C programs, but cmd.exe interprets those backslashes literally.
        # Paths are passed through quoted environment variables; Windows paths
        # cannot contain a quote, and delayed expansion is explicitly disabled.
        command = 'cmd.exe /d /v:off /c mklink /J "%HARNES_JUNCTION_LINK%" "%HARNES_JUNCTION_TARGET%"'
        result = subprocess.run(command, env=env, capture_output=True, text=True)
        if result.returncode:
            raise RuntimeError(f'No se pudo crear junction {path}: {result.stderr or result.stdout}')
    else:
        os.symlink(str(target), str(path), target_is_directory=True)


def atomic_text(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    mode = stat.S_IMODE(path.stat().st_mode) if path.exists() else None
    fd, tmp = tempfile.mkstemp(prefix='.harnes-', dir=str(path.parent))
    try:
        with os.fdopen(fd, 'w', encoding='utf-8', newline='\n') as out:
            out.write(text)
        if mode is not None:
            os.chmod(tmp, mode)
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def home_path(home, value):
    if not value.startswith('~/'):
        raise ValueError(f'Destino debe empezar por ~/: {value}')
    rel = Path(value[2:])
    if rel.is_absolute() or rel.drive or '..' in rel.parts:
        raise ValueError(f'Destino inseguro: {value}')
    return home / rel


def source_path(repo, value):
    rel = Path(value)
    if rel.is_absolute() or rel.drive or '..' in rel.parts:
        raise ValueError(f'Fuente insegura: {value}')
    path = repo / rel
    if not path.resolve().is_relative_to(repo.resolve()):
        raise ValueError(f'Fuente fuera del canon: {value}')
    return path


def merge_block(existing, content):
    newline = '\r\n' if '\r\n' in existing else '\n'
    block = BEGIN + newline + content.strip().replace('\r\n', '\n').replace('\n', newline) + newline + END
    if BEGIN in existing or END in existing:
        if existing.count(BEGIN) != 1 or existing.count(END) != 1:
            raise ValueError('marcadores de instrucciones ambiguos')
        start, end = existing.index(BEGIN), existing.index(END)
        if end < start:
            raise ValueError('marcadores de instrucciones invertidos')
        return existing[:start] + block + existing[end + len(END):]
    separator = '' if not existing else (newline if existing.endswith(('\n', '\r')) else newline + newline)
    return existing + separator + block + newline


def ensure_safe_parent(path, home):
    # Do not follow a redirected ancestor when writing or pruning an entry.
    current = home
    for part in path.relative_to(home).parts[:-1]:
        current = current / part
        if is_link(current):
            raise ValueError(f'Directorio intermedio es enlace: {current}; conservado')


def load_state(path):
    if is_link(path):
        raise ValueError('Inventario es un enlace; no se modificará')
    if not path.exists():
        return {'version': 1, 'links': {}}
    state = json.loads(path.read_text(encoding='utf-8'))
    if not isinstance(state, dict) or state.get('version') != 1 or not isinstance(state.get('links'), dict) or not all(isinstance(k, str) and isinstance(v, str) and Path(v).is_absolute() for k, v in state.get('links', {}).items()):
        raise ValueError('Inventario inválido; no se modificará nada')
    return state


def save_state(path, state):
    atomic_text(path, json.dumps(state, ensure_ascii=False, indent=2) + '\n')


def sync(repo, home, profile=None, check=False, adopt=False):
    cfg = json.loads((repo / 'sync/targets.json').read_text(encoding='utf-8-sig'))
    state_path = home / '.harnes/state.json'
    ensure_safe_parent(state_path, home)
    state = load_state(state_path)
    profile = profile or state.get('profile', 'core')
    if profile not in cfg['profiles']:
        raise ValueError('Perfil desconocido: ' + profile)
    skills = repo / 'skills'
    active = {p.name: p for p in skills.iterdir() if p.is_dir() and (p / 'SKILL.md').is_file() and not (p / '_DORMIDA.md').exists()}
    for name, src in active.items():
        if not src.resolve().is_relative_to(skills.resolve()):
            raise ValueError(f'Skill fuera del canon: {name}')
    internal = set(cfg.get('internal_skills', []))
    missing_internal = internal - active.keys()
    if missing_internal:
        raise ValueError('Módulos internos ausentes o dormidos: ' + ', '.join(sorted(missing_internal)))
    active = {k: v for k, v in active.items() if k not in internal}
    selected = cfg['profiles'][profile]
    if selected != 'all':
        missing = set(selected) - active.keys()
        if missing:
            raise ValueError('Skills del perfil ausentes o dormidas: ' + ', '.join(sorted(missing)))
        active = {k: active[k] for k in selected}
    skill_roots = [home_path(home, cfg['universal']['skills'])]
    for client in cfg['clients']:
        path = home_path(home, client['path'])
        if path.parent.is_dir():
            skill_roots.append(path)
    errors = []
    migrate_roots = []
    # Refuse whole-directory links: they might make writes hit an external manager's tree.
    for root in skill_roots:
        ensure_safe_parent(root, home)
        if is_link(root):
            if adopt and not check:
                migrate_roots.append(root)
            else:
                errors.append(f'{root}: enlace de directorio antiguo; usa --adopt para respaldarlo y migrar')
        elif exists(root) and not root.is_dir():
            errors.append(f'{root}: destino no es una carpeta; conservado')
    expected = {}
    for root in skill_roots:
        for name, src in active.items():
            dest = root / name
            expected[str(dest.relative_to(home))] = str(src.resolve())
    for rel, target in expected.items():
        path = home_path(home, '~/' + rel.replace('\\', '/'))
        if path.parent in migrate_roots:
            continue
        if exists(path) and not same_link(path, target) and not (rel in state['links'] and same_link(path, state['links'][rel])) and not adopt:
            errors.append(f'conflicto, conservado: {path} (usa --adopt para respaldarlo)')
        if check and not same_link(path, target):
            errors.append(f'DRIFT: {path}')
    instructions = []
    for item in cfg['instructions']:
        dst = home_path(home, item['dest'])
        ensure_safe_parent(dst, home)
        if not item.get('always') and not dst.parent.is_dir():
            continue
        src = source_path(repo, item['source'])
        if is_link(dst):
            errors.append(f'instrucciones son enlace, no se modifican: {dst}')
            continue
        if dst.exists():
            with dst.open('r', encoding='utf-8', newline='') as f:
                previous = f.read()
        else:
            previous = ''
        legacy = previous.lstrip('\ufeff \t\r\n').startswith('<!-- charli-harness:managed v0.1 -->')
        if legacy and not adopt:
            errors.append(f'instrucciones antiguas {dst}: usa --adopt para respaldarlas y migrar')
        desired = merge_block('' if legacy else previous, src.read_text(encoding='utf-8-sig'))
        instructions.append((dst, previous, desired, legacy))
        if check and previous != desired:
            errors.append(f'DRIFT: instrucciones {dst}')
    agents = []
    for item in cfg.get('agents', []):
        dst = home_path(home, item['dest'])
        ensure_safe_parent(dst, home)
        if item.get('requires') and not home_path(home, item['requires']).is_dir():
            continue
        src = source_path(repo, item['source'])
        desired = src.read_text(encoding='utf-8-sig')
        if not desired.startswith('---'):
            raise ValueError(f'Agente sin frontmatter inicial: {item["source"]}')
        if desired.count(BEGIN) != 1 or desired.count(END) != 1 or desired.index(END) < desired.index(BEGIN):
            raise ValueError(f'Marcadores de agente malformados: {item["source"]}')
        previous = None
        foreign = False
        if exists(dst):
            if dst.is_dir():
                errors.append(f'agente: destino es un directorio, conservado: {dst}')
                continue
            with dst.open('r', encoding='utf-8', newline='') as f:
                previous = f.read()
            # Ownership: the whole file carries our markers, exactly once each.
            if previous.count(BEGIN) != 1 or previous.count(END) != 1:
                foreign = True
                if not adopt:
                    errors.append(f'agente ajeno, conservado: {dst} (usa --adopt para respaldarlo)')
                    continue
        agents.append((dst, previous, desired, foreign))
        if check and previous != desired:
            errors.append(f'DRIFT: agente {dst}')
    if check and state.get('profile') != profile:
        errors.append(f'DRIFT: perfil {profile} no instalado')
    for rel, oldtarget in state['links'].items():
        if rel in expected:
            continue
        p = home_path(home, '~/' + rel.replace('\\', '/'))
        ensure_safe_parent(p, home)
        if same_link(p, oldtarget):
            if check:
                errors.append(f'DRIFT: enlace obsoleto {p}')
        elif exists(p):
            errors.append(f'enlace gestionado modificado externamente, conservado: {p}')
    if errors:
        raise RuntimeError('\n'.join(errors))
    if check:
        print(f'Sincronizado: perfil {profile}, {len(active)} skills. Canon: {Path(repo).resolve()}')
        return
    state_path.parent.mkdir(parents=True, exist_ok=True)
    def backup_path(p):
        backup = home / '.harnes/backups' / uuid.uuid4().hex / p.relative_to(home)
        ensure_safe_parent(backup, home)
        backup.parent.mkdir(parents=True, exist_ok=True)
        # Same volume: rename the entry itself, never traverse a junction.
        os.replace(p, backup)
        print(f'Respaldo: {backup}')
    for root in migrate_roots:
        backup_path(root)
        root.mkdir(parents=True)
    state['profile'] = profile
    # Record where the canon lives so any agent can find it later (refresh from anywhere).
    state['repo'] = str(Path(repo).resolve())
    save_state(state_path, state)
    for rel, oldtarget in list(state['links'].items()):
        if rel not in expected:
            p = home_path(home, '~/' + rel.replace('\\', '/'))
            if same_link(p, oldtarget):
                unlink_link(p)
            del state['links'][rel]
            save_state(state_path, state)
    for rel, target in expected.items():
        p = home_path(home, '~/' + rel.replace('\\', '/'))
        if same_link(p, target):
            # Never claim ownership of another manager's identical link.
            continue
        p.parent.mkdir(parents=True, exist_ok=True)
        if exists(p):
            if rel in state['links'] and same_link(p, state['links'][rel]):
                unlink_link(p)
            else:
                backup_path(p)
        make_link(p, target)
        state['links'][rel] = target
        save_state(state_path, state)
    for dst, previous, desired, legacy in instructions:
        if previous != desired:
            if legacy and dst.exists():
                backup_path(dst)
            atomic_text(dst, desired)
    for dst, previous, desired, foreign in agents:
        if previous == desired:
            continue
        if foreign:
            backup_path(dst)
        atomic_text(dst, desired)
    print(f'Listo: perfil {profile}, {len(active)} skills enlazadas al canon ({state["repo"]}). Reinicia el agente.')


def git_output(repo, *args):
    """Run Git quietly and avoid echoing remote URLs or credential-bearing stderr."""
    result = subprocess.run(['git', *args], cwd=str(repo), capture_output=True, text=True)
    if result.returncode:
        raise RuntimeError(f'git {args[0] if args else ""} falló (código {result.returncode}); revisa Git y la autenticación local')
    return result.stdout.strip()


def assert_clean_checkout(repo, branch='main'):
    """Require the repository root on the requested branch with no local changes."""
    repo = Path(repo).resolve()
    top = Path(git_output(repo, 'rev-parse', '--show-toplevel')).resolve()
    if top != repo:
        raise RuntimeError(f'La ruta no es la raíz del checkout: {repo}')
    current = git_output(repo, 'branch', '--show-current')
    if current != branch:
        raise RuntimeError(f'Checkout en rama {current or "(detached)"}; cambia manualmente a {branch} tras revisar tus cambios')
    if git_output(repo, 'status', '--porcelain', '--untracked-files=all'):
        raise RuntimeError('Checkout con cambios locales o archivos sin seguimiento; consérvalos y vuelve a intentar cuando esté limpio')
    return repo


def update_checkout(repo, branch='main'):
    """Fast-forward a clean checkout on its current branch; never stash or switch branches."""
    repo = assert_clean_checkout(repo, branch)
    git_output(repo, 'remote', 'get-url', 'origin')
    git_output(repo, 'fetch', '--quiet', 'origin', f'refs/heads/{branch}:refs/remotes/origin/{branch}')
    before = git_output(repo, 'rev-parse', 'HEAD')
    target = git_output(repo, 'rev-parse', f'refs/remotes/origin/{branch}')
    if before != target:
        git_output(repo, 'merge', '--ff-only', f'refs/remotes/origin/{branch}')
    after = git_output(repo, 'rev-parse', 'HEAD')
    return after != before, after


def update(repo, home, branch='main'):
    """Update the canon checkout, then read-only verify its installed links/config."""
    try:
        changed, commit = update_checkout(repo, branch)
    except (RuntimeError, OSError) as exc:
        print(f'No se actualizó Harnés: {exc}', file=sys.stderr)
        return 1
    print(('Harnés actualizado' if changed else 'Harnés ya estaba al día') + f' ({commit[:12]}).')
    try:
        sync(repo, home, check=True)
    except (RuntimeError, ValueError, OSError, KeyError, json.JSONDecodeError) as exc:
        print('El checkout está actualizado, pero la instalación tiene drift. Revisa el estado y, si corresponde, ejecuta sync tras autorizarlo:', file=sys.stderr)
        print(str(exc), file=sys.stderr)
        return 2
    print('Enlaces e instrucciones verificados. Reinicia los agentes para que recarguen las skills.')
    return 0


def assert_persistent_checkout(repo):
    """Refuse to link HOME to a checkout inside the temp directory: links would dangle later."""
    repo = Path(repo).resolve()
    try:
        temp = Path(tempfile.gettempdir()).resolve()
    except OSError:
        return repo
    if repo.is_relative_to(temp) and not os.environ.get('HARNES_ALLOW_TEMP_CHECKOUT'):
        raise RuntimeError(f'El checkout está en un directorio temporal ({repo}) y los enlaces se romperían. '
                           f'Clónalo en una ruta persistente, por defecto {CANON}, y repite el comando.')
    return repo


def check_secrets(repo):
    """Run the heuristic secret scan over the checkout's tracked files and Git remotes.

    Standard library only. Values are never printed; the remote check catches a token
    embedded in a clone URL, which CI cannot see because it is machine-local.
    """
    result = subprocess.run([sys.executable, str(Path(repo) / 'hooks/check_secrets.py'), '--repo', str(repo)], check=False)
    if result.returncode:
        raise RuntimeError('Posibles secretos en el checkout o en sus remotes de Git; revisa el aviso anterior y rota lo expuesto.')


def craftwork_detected(home):
    """True if Craftwork appears installed for this user (read-only, stdlib only).

    Checks the skill dirs the pinned wizard writes and the MCP endpoint string in
    known client configs. Detection only: nothing is installed or executed here;
    refresh keeps its "installs nothing" invariant.
    """
    for rel in ('.agents/skills/craftwork-assets/SKILL.md',
                '.agents/skills/craftwork-design/SKILL.md',
                '.claude/skills/craftwork-assets/SKILL.md',
                '.claude/skills/craftwork-design/SKILL.md'):
        if (home / rel).is_file():
            return True
    needle = 'craftwork.design/api/mcp'
    for rel in ('.cursor/mcp.json', '.config/zed/settings.json', '.codex/config.toml',
                '.config/opencode/opencode.json', '.claude.json'):
        path = home / rel
        try:
            if path.is_file() and needle in path.read_text(encoding='utf-8', errors='ignore'):
                return True
        except OSError:
            continue
    return False


def craftwork_advice(home):
    """Operator-facing aviso when Craftwork is missing; None when detected."""
    if craftwork_detected(home):
        return None
    return ('AVISO Craftwork: MCP/assets no detectados en esta máquina. Para usar los recursos '
            'de Craftwork (puerta solo-recursos, solo free) el operador ejecuta el wizard pineado '
            '—nunca @latest—: `npx -y @craftwork-design/wizard@0.1.0 add --all -g` y '
            '`craftwork-wizard mcp add`, o registra el endpoint https://craftwork.design/api/mcp '
            'en su cliente (ver knowledge/mcps.md). Refresh no lo instala solo.')


def refresh(repo, home, branch='main', profile=None):
    """Fast-forward a clean main checkout, audit it, then sync without adopting conflicts.

    Standard library only: a fresh clone runs it without installing anything. The same
    command installs the first time and updates afterwards.
    """
    try:
        repo = assert_clean_checkout(repo, branch)
        changed, commit = update_checkout(repo, branch)
        # Validate the canon that is about to be linked; neither step needs dependencies.
        audit(repo)
        check_secrets(repo)
        # Never use adopt here: sync preflights all destinations and refuses foreign conflicts.
        sync(repo, home, profile)
        sync(repo, home, profile, check=True)
        advice = craftwork_advice(home)
        if advice:
            print(advice)
    except (RuntimeError, ValueError, OSError, KeyError, json.JSONDecodeError) as exc:
        print('Refresh detenido sin tocar contenido ajeno. No se usó --adopt. Motivo:', file=sys.stderr)
        print(str(exc), file=sys.stderr)
        return 1
    print(('Harnés actualizado' if changed else 'Harnés ya estaba al día') + f' ({commit[:12]}) en {repo}.')
    print('Refresh completado. Reinicia o recarga los agentes de esta máquina para que lean las skills e instrucciones actualizadas.')
    return 0


def doctor(repo, home, skip_sync=False):
    errors = []
    skills = [p for p in (repo / 'skills').iterdir() if p.is_dir() and (p / 'SKILL.md').exists() and not (p / '_DORMIDA.md').exists()]
    try:
        from skills_ref.validator import validate
        from skills_ref.parser import read_properties
    except ImportError:
        errors.append('Falta el validador: python -m pip install -r sync/requirements.txt')
    else:
        cfg = json.loads((repo / 'sync/targets.json').read_text(encoding='utf-8-sig'))
        descriptions = {}
        for skill in sorted(skills):
            issues = validate(skill)
            errors.extend(f'{skill.name}: {e}' for e in issues)
            if not issues:
                prop = read_properties(skill)
                descriptions[skill.name] = len(prop.name) + len(prop.description)
        internal = set(cfg.get('internal_skills', []))
        missing = internal - {p.name for p in skills}
        if missing:
            errors.append('Módulos internos ausentes o dormidos: ' + ', '.join(sorted(missing)))
        for profile, names in cfg['profiles'].items():
            if names != 'all' and internal.intersection(names):
                errors.append(f'Perfil {profile} expone módulos internos: ' + ', '.join(sorted(internal.intersection(names))))
            names = set(descriptions) - internal if names == 'all' else names
            size = sum(descriptions.get(name, 0) for name in names)
            if size > 8000:
                print(f'AVISO: perfil {profile}: {size} caracteres en nombres y descripciones; algunos clientes pueden truncar el catálogo.')
    for skill in skills:
        if (skill / skill.name).exists():
            errors.append(f'Carpeta duplicada: {skill.name}/{skill.name}')
    if not skip_sync:
        cfg = json.loads((repo / 'sync/targets.json').read_text(encoding='utf-8-sig'))
        universal = home_path(home, cfg['universal']['skills'])
        for raw in cfg.get('duplicate_sources', []):
            candidate = home_path(home, raw)
            if candidate.is_dir() and universal.is_dir():
                shared = sorted(p.name for p in candidate.iterdir()
                                if (p / 'SKILL.md').is_file() and (universal / p.name / 'SKILL.md').is_file())
                if shared:
                    print(f'AVISO: {len(shared)} nombres también en {raw}; revisar antes de retirar contenido ajeno.')
        try:
            sync(repo, home, check=True)
        except (RuntimeError, ValueError, OSError) as exc:
            errors.append(str(exc))
        advice = craftwork_advice(home)
        if advice:
            print(advice)
    try:
        check_secrets(repo)
    except (RuntimeError, OSError) as exc:
        errors.append(str(exc))
    if errors:
        raise RuntimeError('\n'.join(errors))
    print(f'Doctor: {len(skills)} entradas del canon válidas (incluidos módulos internos); sin errores detectados.')


def audit(repo):
    """Read-only structural validation of the canon. Stdlib only; never touches HOME."""
    errors = []
    try:
        cfg = json.loads((repo / 'sync/targets.json').read_text(encoding='utf-8-sig'))
    except json.JSONDecodeError as exc:
        raise ValueError(f'targets.json inválido: {exc}')
    if not isinstance(cfg.get('version'), int):
        errors.append('targets.json: falta la clave version entera')
    # Fuentes, destinos y marcadores declarados.
    dest_seen = {}
    for kind in ('instructions', 'agents'):
        for item in cfg.get(kind, []):
            label = f'{kind} {item.get("source", "?")} -> {item.get("dest", "?")}'
            try:
                src = source_path(repo, item['source'])
                home_path(Path('/'), item['dest'])
                if item.get('requires'):
                    home_path(Path('/'), item['requires'])
            except (KeyError, ValueError) as exc:
                errors.append(f'{label}: {exc}')
                continue
            if not src.is_file():
                errors.append(f'{label}: fuente ausente')
            else:
                if kind == 'agents':
                    text = src.read_text(encoding='utf-8-sig')
                    if (not text.startswith('---') or text.count(BEGIN) != 1
                            or text.count(END) != 1 or text.index(END) < text.index(BEGIN)):
                        errors.append(f'{label}: frontmatter o marcadores inválidos')
            if item['dest'] in dest_seen:
                errors.append(f'{label}: destino duplicado con {dest_seen[item["dest"]]}')
            dest_seen[item['dest']] = kind
    # Clasificación de skills: toda carpeta es skill válida, interna o dormida.
    skills_dir = repo / 'skills'
    dirs = {p.name: p for p in sorted(skills_dir.iterdir()) if p.is_dir()}
    internal = set(cfg.get('internal_skills', []))
    active = set()
    for name, path in dirs.items():
        if not (path / 'SKILL.md').is_file():
            errors.append(f'skills/{name}: carpeta sin SKILL.md')
        elif not (path / '_DORMIDA.md').exists():
            active.add(name)
    missing_internal = internal - active
    if missing_internal:
        errors.append('Módulos internos ausentes o dormidos: ' + ', '.join(sorted(missing_internal)))
    profiles = cfg.get('profiles', {})
    for required in ('core', 'all'):
        if required not in profiles:
            errors.append(f'profiles: falta el perfil obligatorio {required}')
    for profile, names in profiles.items():
        if names == 'all':
            continue
        if not isinstance(names, list):
            errors.append(f'perfil {profile}: debe ser lista o "all"')
            continue
        exposed = sorted(set(names) & internal)
        if exposed:
            errors.append(f'perfil {profile} expone módulos internos: ' + ', '.join(exposed))
        unknown = sorted(set(names) - active)
        if unknown:
            errors.append(f'perfil {profile}: skills ausentes o dormidas: ' + ', '.join(unknown))
    # El registro de catálogo debe reflejar el canon.
    registro = skills_dir / 'REGISTRO.md'
    if registro.is_file():
        text = registro.read_text(encoding='utf-8')
        public = len(active - internal)
        match = re.search(r'(\d+)\s+skills públicas', text)
        if match and int(match.group(1)) != public:
            errors.append(f'REGISTRO.md declara {match.group(1)} skills públicas; el canon tiene {public}')
        match = re.search(r'`core` activa\s+(\d+)', text)
        if match and isinstance(profiles.get('core'), list) and int(match.group(1)) != len(profiles['core']):
            errors.append(f'REGISTRO.md declara {match.group(1)} en core; el perfil tiene {len(profiles["core"])}')
    # Material del protocolo de evaluación referenciado.
    eval_dir = repo / 'knowledge/evaluations/engineering'
    if eval_dir.is_dir():
        for rel in ('bugfix/check.py', 'bugfix/prompt.md', 'multifile/check.py',
                    'multifile/prompt.md', 'review/rubric.md', 'review/prompt.md'):
            if not (eval_dir / rel).is_file():
                errors.append(f'evaluación engineering: falta {rel}')
    # Enlaces relativos en markdown: deben resolver dentro del canon.
    repo_root = repo.resolve()
    link_re = re.compile(r'!?\[[^\]]*\]\(([^)]+)\)')
    ref_re = re.compile(r'^\[[^\]]+\]:\s*(\S+)', re.MULTILINE)
    md_files = [p for p in repo.rglob('*.md') if '.git' not in p.parts]
    for md in md_files:
        text = md.read_text(encoding='utf-8', errors='replace')
        # Los ejemplos dentro de código no son enlaces del documento: payloads
        # y snippets contienen `](…)` literales que no deben auditarse.
        kept, in_fence = [], False
        for line in text.splitlines():
            if line.lstrip().startswith(('```', '~~~')):
                in_fence = not in_fence
                continue
            if not in_fence:
                kept.append(line)
        text = re.sub(r'`[^`\n]*`', '', '\n'.join(kept))
        targets = [m.group(1) for m in link_re.finditer(text)] + [m.group(1) for m in ref_re.finditer(text)]
        for target in targets:
            target = target.strip().strip('<>')
            if ' "' in target:
                target = target.split(' "', 1)[0]
            if not target or target.startswith(('http://', 'https://', 'mailto:', '//', '#', '<')):
                continue
            path_part = target.partition('#')[0]
            if not path_part:
                continue
            path_part = urllib.parse.unquote(path_part)
            candidate = (repo / path_part.lstrip('/')) if path_part.startswith('/') else (md.parent / path_part)
            try:
                resolved = candidate.resolve()
            except OSError:
                errors.append(f'{md.relative_to(repo)}: enlace ilegible: {target}')
                continue
            if not resolved.is_relative_to(repo_root):
                errors.append(f'{md.relative_to(repo)}: enlace fuera del canon: {target}')
            elif not candidate.exists():
                errors.append(f'{md.relative_to(repo)}: enlace roto: {target}')
    if errors:
        raise RuntimeError('\n'.join(errors))
    print(f'Audit: {len(md_files)} documentos, {len(dirs)} skills, '
          f'{len(profiles)} perfiles; sin errores detectados.')


def shell_quote(value, windows):
    """Quote one argument for the shell the user will paste into; env refs stay unquoted."""
    if re.fullmatch(r'[A-Za-z0-9@%+=:,./_-]+', value):
        return value
    if windows:
        return "'" + value.replace("'", "''") + "'"
    return "'" + value.replace("'", "'\\''") + "'"


def mcp_commands(repo, client, windows=None):
    """Render MCP registration commands for one client from config/mcp.json. Read-only.

    Nothing is written: the agent shows the lines to the user and runs only the
    approved ones with the client's own CLI. Secrets never live in the inventory;
    env values are expanded from the user's environment at registration time and
    stored by the client in its local (unversioned) configuration.
    """
    if client not in MCP_CLIENTS:
        raise ValueError('Cliente MCP desconocido: ' + client + '; usa uno de ' + ', '.join(MCP_CLIENTS))
    windows = os.name == 'nt' if windows is None else windows
    cfg = json.loads((repo / 'config/mcp.json').read_text(encoding='utf-8-sig'))
    servers = cfg.get('servers', {})
    if not isinstance(servers, dict):
        raise ValueError('config/mcp.json: la clave servers debe ser un objeto')
    for name, server in servers.items():
        if not re.fullmatch(r'[A-Za-z0-9_-]+', name):
            raise ValueError(f'config/mcp.json: nombre de servidor inválido: {name}')
        if server.get('command') is not None and (not isinstance(server['command'], str)
                                                  or not all(isinstance(a, str) for a in server.get('args', []))
                                                  or not all(re.fullmatch(r'[A-Z][A-Z0-9_]*', k) for k in server.get('env', {}))):
            raise ValueError(f'config/mcp.json: definición inválida en {name}')
    lines = [f'# Harnés · MCP para {client}: imprime, no instala. Revisa cada línea y ejecuta solo lo aprobado por el usuario.']
    if client == 'opencode':
        rendered = {}
        for name, server in servers.items():
            if not server.get('command'):
                continue
            entry = {'type': 'local', 'command': [server['command'], *server.get('args', [])]}
            if server.get('env'):
                entry['environment'] = {key: '{env:' + key + '}' for key in server['env']}
            if server.get('optional'):
                entry['disabled'] = True
            rendered[name] = entry
        lines.append('# Fusiona este bloque en ~/.config/opencode/opencode.json (sintaxis V2; opcionales quedan disabled):')
        lines.append(json.dumps({'mcp': {'servers': rendered}}, ensure_ascii=False, indent=2))
    else:
        for name, server in servers.items():
            if not server.get('command'):
                continue
            env = server.get('env', {})
            notes = []
            if server.get('optional'):
                notes.append('opcional')
            if env:
                notes.append('requiere ' + ', '.join(env) + ' en el entorno; el valor se copia a la configuración local del cliente')
            if server.get('purpose'):
                notes.append(server['purpose'])
            lines.append(f'# {name}: ' + ' · '.join(notes) if notes else f'# {name}')
            env_ref = (lambda k: f'{k}="$env:{k}"') if windows else (lambda k: f'{k}="${k}"')
            command = [shell_quote(server['command'], windows)] + [shell_quote(a, windows) for a in server.get('args', [])]
            envs = [f'--env {env_ref(k)}' for k in env]
            if client == 'claude':
                # claude mcp add [options] <name> -- <command> [args...]; user scope = all projects.
                parts = ['claude', 'mcp', 'add', '--scope', 'user'] + envs + [name, '--'] + command
            elif client == 'codex':
                # codex mcp add [OPTIONS] <NAME> -- <COMMAND>...; always global (~/.codex/config.toml).
                parts = ['codex', 'mcp', 'add'] + envs + [name, '--'] + command
            else:
                # gemini mcp add [options] <name> <command> [args...]; default scope is project, so force user.
                parts = ['gemini', 'mcp', 'add', '--scope', 'user'] + envs + [name] + command
            lines.append(' '.join(parts))
    manual = [name for name, server in servers.items() if not server.get('command')]
    if manual:
        lines.append('# Sin comando portable (instalación manual, ver knowledge/mcps.md): ' + ', '.join(manual))
    lines.append('# Reinicia el cliente después de registrar servidores.')
    return '\n'.join(lines) + '\n'


def main():
    parser = argparse.ArgumentParser(description='Instala o verifica el harnés sin destruir contenido ajeno.')
    parser.add_argument('--home', type=Path, default=Path(os.environ.get('HARNES_HOME', str(Path.home()))))
    sub = parser.add_subparsers(dest='command', required=True)
    for command in ('sync', 'verify'):
        p = sub.add_parser(command)
        p.add_argument('--profile', choices=('core', 'all'), default=None)
        if command == 'sync':
            p.add_argument('--adopt', action='store_true', help='respaldar colisiones antes de instalar')
    p = sub.add_parser('doctor')
    p.add_argument('--skip-sync', action='store_true')
    sub.add_parser('audit', help='valida el canon sin tocar el HOME: fuentes, clasificación, enlaces y registro',
                   description='Comprobaciones estructurales de solo lectura sobre el checkout: fuentes y destinos de targets.json, clasificación de skills, conteos del REGISTRO y enlaces relativos de markdown. No necesita skills-ref ni modifica el HOME.')
    sub.add_parser('update', help='fast-forward a clean main checkout and verify installed links read-only')
    p = sub.add_parser('refresh', help='fast-forward, validate, and safely sync managed links/instructions',
                       description='Fast-forwards a clean main checkout, validates the catalog, and safely syncs only Harnes-managed links/instructions without --adopt. Standard library only: works on a fresh clone and is the single command to install or update.')
    p.add_argument('--profile', choices=('core', 'all'), default=None)
    p = sub.add_parser('mcp', help='imprime los comandos para registrar los MCP del inventario en un cliente; no instala nada',
                       description='Lee config/mcp.json y muestra, sin ejecutarlos, los comandos de registro del cliente indicado.')
    p.add_argument('--client', choices=MCP_CLIENTS, required=True)
    args = parser.parse_args()
    home = args.home.expanduser().absolute()
    for stream in (sys.stdout, sys.stderr):
        # Agents often capture output through a pipe; on Windows that pipe uses the ANSI
        # code page and an accented character must never turn a success into a crash.
        try:
            stream.reconfigure(errors='backslashreplace')
        except (AttributeError, ValueError):
            pass
    try:
        if args.command in ('sync', 'refresh'):
            assert_persistent_checkout(REPO)
        if args.command == 'doctor':
            doctor(REPO, home, args.skip_sync)
        elif args.command == 'audit':
            audit(REPO)
        elif args.command == 'mcp':
            sys.stdout.write(mcp_commands(REPO, args.client))
        elif args.command == 'update':
            return update(REPO, home)
        elif args.command == 'refresh':
            return refresh(REPO, home, profile=args.profile)
        else:
            sync(REPO, home, args.profile, args.command == 'verify', getattr(args, 'adopt', False))
        return 0
    except (RuntimeError, ValueError, OSError, KeyError, json.JSONDecodeError) as exc:
        print(f'ERROR: {exc}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
