"""Local, bounded retrieval. No network or model dependencies."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import tempfile
import tomllib

GROUPS = ('projects', 'profile', 'experience', 'knowledge', 'candidates')


def atomic(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
        tmp.write(data)
    os.replace(tmp.name, path)


def save_json(path, value):
    atomic(path, json.dumps(value, ensure_ascii=False, indent=2).encode())


def index(home):
    records = []
    for group in GROUPS:
        for path in sorted((home / group).rglob('*.md')):
            if not path.resolve().is_relative_to(home):
                raise ValueError('External file: ' + path.name)
            header, body = path.read_text(encoding='utf-8-sig').split('\n+++\n', 1)
            meta = tomllib.loads(header.removeprefix('+++\n'))
            if meta['status'] not in ('active', 'candidate', 'stale', 'disabled'):
                raise ValueError(path.name)
            records.append(dict(meta, file=path.relative_to(home).as_posix(),
                                digest=hashlib.sha256(''.join(body.split()).encode()).hexdigest()))
    return records


def check(records):
    seen = {}
    issues = []
    for r in records:
        for k in ['digest', 'root']:
            v = r.get(k)
            if v:
                key = (k, os.path.normcase(v))
                if key in seen:
                    issues.append([k, seen[key], r['file']])
                seen[key] = r['file']
        if r.get('root') and not Path(r['root']).is_dir():
            issues.append(['missing root', r['file']])
    return issues


def find(records, query, cwd, candidates=False, limit=5):
    hits = []
    query = query.casefold()
    for r in records:
        if r['status'] != ('candidate' if candidates else 'active'):
            continue
        root = Path(r['root']) if r.get('root') else None
        local = root and cwd.is_relative_to(root)
        matches = [tag for tag in r['tags'] if tag and tag.casefold() in query]
        if not (local or matches or (candidates and not query)):
            continue
        score = (100 + len(root.parts) if local else 0) + sum(map(len, matches))
        hits.append((score, r['file'], r['title']))
    return sorted(hits, key=lambda h: (-h[0], h[1]))[:limit]


def read(home, name, chars=1200):
    path = (home / name).resolve()
    if not path.is_relative_to(home) or path.suffix != '.md':
        raise ValueError('Outside private records')
    return path.read_text(encoding='utf-8-sig').split('\n+++\n', 1)[1][:chars]


def pending(old, current):
    return [k for k, v in current.items() if old.get(k) != v]


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    p = argparse.ArgumentParser()
    p.add_argument('action', choices=['lookup','show','candidates','reindex','check','pending'])
    p.add_argument('value', nargs='?', default='')
    p.add_argument('--cwd', type=Path, default=Path.cwd())
    p.add_argument('--home', type=Path)
    a = p.parse_args()
    if a.home:
        home = a.home.resolve()
    else:
        pointer = Path(__file__).resolve().parents[1] / 'home.local.json'
        home = Path(json.loads(pointer.read_text(encoding='utf-8'))).resolve()
    if not (home / 'config.toml').is_file():
        p.error('Private store unavailable. Continue without ContextDock.')
    cfg = tomllib.loads((home / 'config.toml').read_text(encoding='utf-8-sig'))
    cache = home / '.state/index.json'
    if a.action == 'pending':
        checkpoint = home / '.state/history.json'
        old = json.loads(checkpoint.read_text(encoding='utf-8')) if checkpoint.exists() else {}
        print(json.dumps(pending(old, json.loads(Path(a.value).read_text(encoding='utf-8-sig')))))
        return
    if a.action in ('check','reindex') or not cache.exists():
        records = index(home)
        if a.action == 'reindex':
            save_json(cache, records)
        if a.action in ('check','reindex'):
            print(len(records), 'records', check(records))
            return
    else:
        records = json.loads(cache.read_text(encoding='utf-8'))
    if a.action == 'show':
        if a.value not in [r['file'] for r in records if r['status'] in ('active','candidate')]:
            p.error('Unknown or inactive record')
        print(read(home, a.value, cfg.get('max_chars', 1200)))
    else:
        for _, path, title in find(records, a.value, a.cwd.resolve(), a.action == 'candidates', cfg.get('max_hits', 5)):
            print(path, title)


if __name__ == '__main__':
    main()
