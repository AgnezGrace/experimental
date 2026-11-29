#!/usr/bin/env python3
"""Local format and package checks. Does not execute any skill instruction."""
import argparse
import re
from pathlib import Path
import yaml


def validate(root):
    root = Path(root).resolve()
    errors = []
    def check(ok, message):
        if not ok:
            errors.append(message)
    try:
        source = (root / 'SKILL.md').read_text(encoding='utf-8')
    except (OSError, UnicodeError) as exc:
        return [str(exc)]
    match = re.match(r'\A---\n(.*?)\n---\n(.+)\Z', source, re.S)
    if not match:
        return ['Missing YAML frontmatter or body']
    try:
        meta = yaml.safe_load(match[1])
    except yaml.YAMLError as exc:
        return [f'Invalid YAML: {exc}']
    if not isinstance(meta, dict):
        return ['Frontmatter must be a mapping']
    name, desc = meta.get('name'), meta.get('description')
    check(isinstance(name, str) and len(name) <= 64 and bool(re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name)), 'Invalid skill name')
    check(name == root.name, 'Name must match folder')
    check(isinstance(desc, str) and 0 < len(desc.strip()) <= 1024 and len(desc) <= 1024, 'Invalid description')
    check(set(meta) <= {'name','description','license','compatibility','metadata','allowed-tools'}, 'Unexpected frontmatter field')
    if 'metadata' in meta:
        m = meta['metadata']
        check(isinstance(m, dict) and all(isinstance(k, str) and isinstance(v, str) for k, v in m.items()), 'Metadata must map strings to strings')
    if 'compatibility' in meta:
        c = meta['compatibility']
        check(isinstance(c, str) and 0 < len(c) <= 500, 'Invalid compatibility field')
    check(len(source.splitlines()) < 500, 'Core file should remain below 500 lines')
    links = re.findall(r'\]\(([^)]+)\)', match[2])
    for link in links:
        if link.startswith(('https://','http://','#')):
            continue
        dest = (root / link.split('#')[0]).resolve()
        check(root in dest.parents and dest.is_file(), f'Missing or unsafe local link: {link}')
    refs = {str(p.relative_to(root)) for p in (root / 'references').glob('*.md')}
    check(refs <= set(links), 'Unlinked technical references')
    try:
        interface = yaml.safe_load((root / 'agents/openai.yaml').read_text(encoding='utf-8'))['interface']
        check(25 <= len(interface['short_description']) <= 64, 'UI description length')
        check(isinstance(name, str) and '$' + name in interface['default_prompt'], 'UI invocation mismatch')
        check(bool(interface['display_name'].strip()), 'Missing display name')
    except (OSError, ValueError, TypeError, KeyError, yaml.YAMLError) as exc:
        errors.append(f'Invalid client metadata: {exc}')
    return errors


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', nargs='?', default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    errors = validate(args.root)
    if errors:
        print('\n'.join('FAIL: ' + e for e in errors))
        raise SystemExit(1)
    print('PASS: format, metadata, reference links and UI invocation')
