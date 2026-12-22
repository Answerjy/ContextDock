"""Install into a user skill directory. Undo only exact owned changes."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil

SOURCE = Path(__file__).resolve().parents[1]
START = b'<!-- contextdock:start -->'


def digest(folder):
    return {p.relative_to(folder).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in folder.rglob('*') if p.is_file() and '__pycache__' not in p.parts}


def setup(private, codex, skills, remove=False):
    private, codex, skills = (p.resolve() for p in (private, codex, skills))
    if private.is_relative_to(SOURCE) or SOURCE.is_relative_to(private):
        raise SystemExit('Keep private and framework directories separate')
    agents = codex / 'AGENTS.md'
    target = skills / 'contextdock'
    state = private / '.state'
    manifest = state / 'installation.json'
    before = agents.read_bytes() if agents.exists() else b''
    block = b'\n\n' + START + b'\n' + (SOURCE / 'templates/agents.md').read_bytes().strip() + b'\n<!-- contextdock:end -->\n'
    if remove:
        data = json.loads(manifest.read_text(encoding='utf-8'))
        block = data['block'].encode()
        if (str(target) != data['target'] or str(agents) != data['agents']
                or before.count(block) != 1 or digest(target) != data['files']):
            raise SystemExit('Installation changed. Review before removing.')
        rest = before.replace(block, b'')
        if rest or data['existed']:
            agents.write_bytes(rest)
        else:
            agents.unlink()
        for name in data['files']:
            (target / name).unlink()
        for directory in sorted(target.rglob('*'), reverse=True):
            if directory.is_dir() and not any(directory.iterdir()):
                directory.rmdir()
        if not any(target.iterdir()):
            target.rmdir()
        manifest.unlink()
        return
    if manifest.exists():
        data = json.loads(manifest.read_text(encoding='utf-8'))
        if (str(target)==data['target'] and str(agents)==data['agents']
                and digest(target)==data['files'] and before.count(block)==1
                and all(data['files'].get(k)==v for k,v in digest(SOURCE/'skills/contextdock').items())):
            print('Already installed')
            return
        raise SystemExit('Review existing installation first')
    if target.exists() or START in before or (codex / 'AGENTS.override.md').exists():
        raise SystemExit('Existing rules or skill conflict')
    state.mkdir(parents=True, exist_ok=True)
    config = private / 'config.toml'
    if not config.exists():
        shutil.copyfile(SOURCE / 'templates/config.toml', config)
    for name in ('profile','projects','knowledge','experience','candidates','archive'):
        (private/name).mkdir(exist_ok=True)
    (state / ('AGENTS-' + hashlib.sha256(before).hexdigest()[:12] + '.bak')).write_bytes(before)
    codex.mkdir(parents=True, exist_ok=True)
    shutil.copytree(SOURCE/'skills/contextdock', target, ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
    (target/'home.local.json').write_text(json.dumps(str(private)), encoding='utf-8')
    manifest.write_text(json.dumps(dict(files=digest(target), target=str(target), agents=str(agents),
                                        existed=agents.exists(), block=block.decode())), encoding='utf-8')
    with agents.open('ab') as f:
        f.write(block)


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('private', type=Path)
    p.add_argument('--uninstall', action='store_true')
    a = p.parse_args()
    setup(a.private, Path(os.environ.get('CODEX_HOME') or Path.home()/'.codex'),
          Path.home()/'.agents/skills', a.uninstall)
