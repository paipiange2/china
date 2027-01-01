"""Проверка каталога и сборка страниц для GitHub."""
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
LEVELS = ['Beginner', 'Intermediate', 'Advanced', 'Expert', 'Unrated']
TYPES = 'Article Course Docs Paper Repo Tool Video X'.split()


def safe(url):
    p = urlsplit(url)
    return (p.scheme == 'https' and p.hostname and p.username is None
            and not re.search(r'[?&](expires|snoball_referral|utm_\w+|trk|wt.mc_id)=', url, re.I)
            and not re.search(r'[\s<>\\]|(?:signature|accesskey|authuser|token=|password=|x-amz-|api_key=|localhost|127\.0\.0\.1)', url, re.I))


def escape(value):
    return re.sub(r'([\\\[\]*_`<>~!])', r'\\\1', ' '.join(value.split()))


def build():
    seen = set()
    stale = []
    pages = {}
    for path in sorted((ROOT / 'resources').glob('*/*.json')):
        data = json.loads(path.read_text())
        groups = [[] for _ in LEVELS]
        for i, item in enumerate(data['resources'], 1):
            url = item.get('url', '')
            level = item.get('level')
            if not (set(item) <= {'title','author','level','type','url'}
                    and item.get('type') in TYPES
                    and (level is None or (type(level) is int and 1 <= level <= 4))
                    and all(isinstance(v, str) and v.strip() for v in
                            (item.get('title'), item.get('author', 'unknown'), url))
                    and safe(url) and url not in seen):
                raise ValueError(f'{path.name} resource {i}: invalid entry or duplicate URL')
            seen.add(url)
            by = ' by ' + escape(item['author']) if 'author' in item else ''
            groups[level-1 if level else -1].append(f"- [{escape(item['title'])}](<{url}>) · {item['type']}{by}")
        nav = '[All topics](../../README.md#browse-topics) · [Skills in this topic](README.md) · [Suggest a link](../../CONTRIBUTING.md#suggest-a-link) · [Report a problem](../../CONTRIBUTING.md#fix-a-listing)'
        lines = [f"# {escape(data['skill'])}", '', nav, '']
        if data['resources']:
            lines.extend(['## Choose a level', '', ' · '.join(
                f'[{name} ({len(entries):,})](#{name.lower()})'
                for name, entries in zip(LEVELS, groups) if entries), '',
                'Click a title to open it. Unrated means the difficulty is still unknown. Search with Ctrl+F or ⌘F.', ''])
        for name, entries in zip(LEVELS, groups):
            if entries:
                lines.extend([f'## {name}', '', '[Change level](#choose-a-level) · [Other skills](README.md)', '', *entries, '', '[Back to levels](#choose-a-level)', ''])
        page = ROOT / 'browse' / path.parent.name / (path.stem + '.md')
        if not data['resources']:
            lines.append('No resources yet. [Suggest the first one](../../CONTRIBUTING.md#suggest-a-link).\n')
        pages[page] = '\n'.join(lines)
        index = page.parent / 'README.md'
        if index not in pages:
            pages[index] = index.read_text().split('\n')[0] + '\n\n[All topics](../../README.md#browse-topics) · [Start here](../../README.md#start-here)\n\nChoose a skill, then select your level.\n\n'
        pages[index] += f"- [{escape(data['skill'])}]({page.name}) · {len(data['resources']):,} resources\n"
    stale.extend(str(p) for p in (ROOT / 'browse').glob('*/*.md') if p not in pages)
    readme = ROOT / 'README.md'
    skills = [p for p in pages if p.name != 'README.md']
    stats = f'**{len(pages)-len(skills)} topics · {len(skills)} skills · {len(seen):,} resources**'
    pages[readme], matches = re.subn(r'(?m)^\*\*[\d,]+ topics · [\d,]+ skills · [\d,]+ resources\*\*$', stats, readme.read_text())
    if matches != 1:
        sys.exit('Expected one catalog summary in README.md')
    for page, body in pages.items():
        if '--check' in sys.argv:
            if not page.exists() or page.read_text() != body:
                stale.append(page.name)
        else:
            page.parent.mkdir(parents=True, exist_ok=True)
            page.write_text(body)
    if stale or not seen:
        sys.exit(f'Run python3 scripts/catalog.py. Outdated pages: {stale}')
    print(len(seen), 'resources')


if __name__ == '__main__':
    build()
