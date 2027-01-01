"""校验资源目录并生成中文阅读页面（GitHub 版）。"""
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
LEVELS = ['入门', '进阶', '高级', '专家', '未分级']
TYPES = 'Article Course Docs Paper Repo Tool Video X'.split()
TYPE_LABELS = {
    'Article': '文章',
    'Course': '课程',
    'Docs': '文档',
    'Paper': '论文',
    'Repo': '仓库',
    'Tool': '工具',
    'Video': '视频',
    'X': '推文',
}


def safe(url):
    p = urlsplit(url)
    return (p.scheme == 'https' and p.hostname and p.username is None
            and not re.search(r'[?&](expires|snoball_referral|utm_\w+|trk|wt.mc_id)=', url, re.I)
            and not re.search(r'[\s<>\\]|(?:signature|accesskey|authuser|token=|password=|x-amz-|api_key=|localhost|127\.0\.0\.1)', url, re.I))


def escape(value):
    return re.sub(r'([\\\[\]*_`<>~!])', r'\\\1', ' '.join(value.split()))


def label(item):
    text = TYPE_LABELS[item['type']]
    if item.get('author'):
        return f"{text} · 作者：{escape(item['author'])}"
    return text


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
                raise ValueError(f'{path.name} 第 {i} 条资源：条目无效或 URL 重复')
            seen.add(url)
            groups[level-1 if level else -1].append(f"- [{escape(item['title'])}](<{url}>) · {label(item)}")
        nav = '[全部主题](../../README.md#浏览主题) · [本主题技能](README.md) · [推荐资源](../../CONTRIBUTING.md#推荐一个链接) · [报告问题](../../CONTRIBUTING.md#修正条目)'
        lines = [f"# {escape(data['skill'])}", '', nav, '']
        if data['resources']:
            lines.extend(['## 选择难度', '', ' · '.join(
                f'[{name} ({len(entries):,})](#{name})'
                for name, entries in zip(LEVELS, groups) if entries), '',
                '点击标题即可打开。未分级表示难度尚未确定。可用 Ctrl+F 或 ⌘F 搜索。', ''])
        for name, entries in zip(LEVELS, groups):
            if entries:
                lines.extend([f'## {name}', '', '[切换难度](#选择难度) · [其他技能](README.md)', '', *entries, '', '[返回难度选择](#选择难度)', ''])
        page = ROOT / 'browse' / path.parent.name / (path.stem + '.md')
        if not data['resources']:
            lines.append('暂无资源。[推荐第一个资源](../../CONTRIBUTING.md#推荐一个链接)。\n')
        pages[page] = '\n'.join(lines)
        index = page.parent / 'README.md'
        if index not in pages:
            pages[index] = index.read_text().split('\n')[0] + '\n\n[全部主题](../../README.md#浏览主题) · [从这里开始](../../README.md#从这里开始)\n\n先选择一个技能，再选择难度等级。\n\n'
        pages[index] += f"- [{escape(data['skill'])}]({page.name}) · {len(data['resources']):,} 个资源\n"
    stale.extend(str(p) for p in (ROOT / 'browse').glob('*/*.md') if p not in pages)
    readme = ROOT / 'README.md'
    skills = [p for p in pages if p.name != 'README.md']
    stats = f'**{len(pages)-len(skills)} 个主题 · {len(skills)} 个技能 · {len(seen):,} 个资源**'
    pages[readme], matches = re.subn(r'(?m)^\*\*[\d,]+ 个主题 · [\d,]+ 个技能 · [\d,]+ 个资源\*\*$', stats, readme.read_text())
    if matches != 1:
        sys.exit('README.md 中应恰好包含一行目录统计信息')
    for page, body in pages.items():
        if '--check' in sys.argv:
            if not page.exists() or page.read_text() != body:
                stale.append(page.name)
        else:
            page.parent.mkdir(parents=True, exist_ok=True)
            page.write_text(body)
    if stale or not seen:
        sys.exit(f'请运行 python3 scripts/catalog.py。已过期的页面：{stale}')
    print(len(seen), '个资源')


if __name__ == '__main__':
    build()
