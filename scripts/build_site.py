"""把仓库里的 Markdown 与资源目录渲染成可直接托管的静态站点（输出到 docs/，供 GitHub Pages 使用）。

- 中文页面：由仓库内 Markdown（README / CONTRIBUTING / browse/*.md 等）渲染，保持原有文档为唯一来源。
- English / 日本語 / 한국어 / Tiếng Việt 页面：由 resources/*.json + scripts/i18n.py 生成（首页、主题索引、技能页），
  资源标题保留英文原文，导航/难度/类型标签本地化。
"""
import html
import json
import posixpath
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

import mistune

import i18n as I18N

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'docs'
REPO = I18N.REPO
BLOB = REPO + '/blob/main/'
TREE = REPO + '/tree/main/'
SITE = 'https://paipiange2.github.io/china/'
NON_ZH = ['en', 'ja', 'ko', 'vi']

HOME_TITLES = {
    'zh': 'AI Skill Tree 中文版 · 按技能与难度整理的 AI 学习资源',
    'en': 'AI Skill Tree · AI learning resources by skill and difficulty',
    'ja': 'AI Skill Tree · スキルと難易度で探す AI 学習リソース',
    'ko': 'AI Skill Tree · 스킬과 난이도별 AI 학습 리소스',
    'vi': 'AI Skill Tree · Tài nguyên học AI theo kỹ năng và độ khó',
}

CSS = r"""*,*::before,*::after{box-sizing:border-box}
:root{
  --bg:#ffffff;--fg:#1b1f24;--muted:#5b6675;--line:#e5e8ec;--card:#f6f8fa;
  --accent:#2563eb;--accent-soft:#eff4ff;--bar:rgba(255,255,255,.86);--mark:#fff3b0;
  --radius:14px;--shadow:0 1px 2px rgba(16,24,40,.04),0 8px 24px rgba(16,24,40,.06);
}
:root[data-theme="dark"]{
  --bg:#0f1115;--fg:#e6e8eb;--muted:#98a2b3;--line:#262b33;--card:#161a20;
  --accent:#7cb3ff;--accent-soft:#182133;--bar:rgba(15,17,21,.84);--mark:#4a4113;
  --shadow:0 1px 2px rgba(0,0,0,.4),0 8px 24px rgba(0,0,0,.35);
}
@media (prefers-color-scheme: dark){
  :root:not([data-theme="light"]){
    --bg:#0f1115;--fg:#e6e8eb;--muted:#98a2b3;--line:#262b33;--card:#161a20;
    --accent:#7cb3ff;--accent-soft:#182133;--bar:rgba(15,17,21,.84);--mark:#4a4113;
    --shadow:0 1px 2px rgba(0,0,0,.4),0 8px 24px rgba(0,0,0,.35);
  }
}
html{scroll-behavior:smooth;scroll-padding-top:76px;-webkit-text-size-adjust:100%}
body{
  margin:0;background:var(--bg);color:var(--fg);line-height:1.75;font-size:16px;
  font-family:system-ui,-apple-system,"Segoe UI","PingFang SC","Hiragino Sans GB","Microsoft YaHei","Noto Sans KR","Noto Sans",sans-serif;
  transition:background .2s ease,color .2s ease;
}
a{color:var(--accent);text-decoration:none;border-bottom:1px solid transparent}
a:hover{border-bottom-color:currentColor}
.topbar{
  position:sticky;top:0;z-index:50;background:var(--bar);backdrop-filter:saturate(180%) blur(12px);
  border-bottom:1px solid var(--line);
}
.topbar .inner{
  max-width:980px;margin:0 auto;padding:10px 20px;display:flex;align-items:center;gap:10px;flex-wrap:wrap;
}
.brand{display:inline-flex;align-items:center;gap:8px;color:var(--fg);font-weight:650;font-size:.98rem;white-space:nowrap}
.brand:hover{border-bottom-color:transparent}
.brand .dot{width:9px;height:9px;border-radius:50%;background:var(--accent);box-shadow:0 0 0 3px var(--accent-soft)}
.brand .tag{
  font-size:.72rem;font-weight:600;color:var(--accent);background:var(--accent-soft);
  padding:1px 7px;border-radius:999px;
}
.nav{display:flex;align-items:center;gap:2px;flex-wrap:wrap;flex:1 1 300px;min-width:0}
.nav a{color:var(--muted);padding:4px 9px;border-radius:8px;font-size:.9rem;white-space:nowrap}
.nav a:hover{color:var(--fg);background:var(--card);border-bottom-color:transparent}
.nav a.out::after{content:" ↗";font-size:.78em;opacity:.7}
.iconbtn{
  border:1px solid var(--line);background:var(--card);color:var(--muted);cursor:pointer;
  height:32px;padding:0 12px;border-radius:999px;font-size:.82rem;font-weight:600;line-height:1;
  display:inline-flex;align-items:center;justify-content:center;flex:0 0 auto;font-family:inherit;
  white-space:nowrap;transition:background .15s ease,color .15s ease,border-color .15s ease;
}
.iconbtn:hover{color:var(--fg);border-color:var(--muted)}
.langmenu{position:relative;flex:0 0 auto}
.langmenu summary{
  list-style:none;cursor:pointer;font-size:.82rem;font-weight:600;color:var(--muted);
  border:1px solid var(--line);background:var(--card);padding:6px 11px;border-radius:999px;
  white-space:nowrap;user-select:none;line-height:1.2;
}
.langmenu summary::-webkit-details-marker{display:none}
.langmenu summary::after{content:" ▾";font-size:.72em;opacity:.7}
.langmenu summary:hover,.langmenu[open] summary{color:var(--fg);border-color:var(--accent)}
.langmenu .menu{
  position:absolute;right:0;top:calc(100% + 6px);min-width:156px;background:var(--bg);
  border:1px solid var(--line);border-radius:12px;box-shadow:var(--shadow);padding:6px;
  display:flex;flex-direction:column;z-index:80;
}
.langmenu .menu a{padding:7px 10px;border-radius:8px;color:var(--fg);font-size:.9rem;white-space:nowrap}
.langmenu .menu a:hover{background:var(--card);border-bottom-color:transparent}
.langmenu .menu a.on{color:var(--accent);font-weight:650;background:var(--accent-soft)}
main{max-width:900px;margin:0 auto;padding:34px 20px 96px}
article.md>h1:first-child{margin-top:.1em}
h1,h2,h3,h4{line-height:1.3;font-weight:700;letter-spacing:-.01em;scroll-margin-top:80px}
h1{font-size:2.05rem;margin:0 0 .5em}
h2{font-size:1.42rem;margin:2.1em 0 .7em;padding-bottom:.28em;border-bottom:1px solid var(--line)}
h3{font-size:1.14rem;margin:1.7em 0 .5em}
h4{font-size:1rem;margin:1.3em 0 .4em}
p{margin:.75em 0}
hr{border:0;border-top:1px solid var(--line);margin:2em 0}
strong{font-weight:650}
img{max-width:100%;height:auto;border-radius:var(--radius);display:block}
article img{margin:.4em 0 1em}
.banner{width:100%;border-radius:16px;margin:0 0 18px}
article ul{list-style:none;padding-left:0;margin:.6em 0 1.1em}
article ul li{position:relative;padding-left:1.15em;margin:.34em 0}
article ul li::before{
  content:"";position:absolute;left:.18em;top:.72em;width:5px;height:5px;border-radius:50%;
  background:var(--muted);opacity:.55;
}
article ol{padding-left:1.5em;margin:.6em 0 1.1em}
article ol li{margin:.3em 0}
article ul li a{word-break:break-word}
article ul.topiclist li{margin:.4em 0}
blockquote{
  margin:1em 0;padding:.4em 1em;border-left:3px solid var(--line);color:var(--muted);
  background:var(--card);border-radius:0 10px 10px 0;
}
code{
  font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:.9em;
  background:var(--card);border:1px solid var(--line);border-radius:6px;padding:1px 5px;
}
pre{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 16px;overflow-x:auto}
pre code{background:none;border:0;padding:0;font-size:.88rem;line-height:1.6}
.table-wrap{overflow-x:auto;margin:1.1em 0;border:1px solid var(--line);border-radius:12px}
table{border-collapse:collapse;width:100%;font-size:.94rem;min-width:420px}
th,td{padding:9px 14px;text-align:left;vertical-align:top;border-bottom:1px solid var(--line)}
th{background:var(--card);font-weight:650;white-space:nowrap}
tr:last-child td{border-bottom:0}
tbody tr:hover{background:var(--card)}
.toolbar{margin:0 0 6px;display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.toolbar input{
  flex:1 1 260px;min-width:0;font:inherit;font-size:.94rem;color:var(--fg);background:var(--card);
  border:1px solid var(--line);border-radius:11px;padding:10px 13px;outline:none;
}
.toolbar input:focus{border-color:var(--accent);box-shadow:0 0 0 3px var(--accent-soft)}
.toolbar .count{color:var(--muted);font-size:.86rem;white-space:nowrap}
li.hidden{display:none}
mark{background:var(--mark);color:inherit;border-radius:3px;padding:0 2px}
.lead{font-size:1.12rem;font-weight:500;margin:.2em 0 .7em}
.notice{font-size:.9rem;color:var(--muted);background:var(--card);border:1px solid var(--line);border-radius:10px;padding:10px 14px}
.cta{display:flex;flex-wrap:wrap;gap:10px;margin:16px 0 8px}
.btn{
  display:inline-flex;align-items:center;gap:6px;padding:8px 15px;border-radius:999px;
  border:1px solid var(--line);background:var(--card);color:var(--fg);font-size:.92rem;font-weight:600;
}
.btn:hover{border-color:var(--accent);color:var(--accent)}
.btn.primary{background:var(--accent);border-color:var(--accent);color:#fff}
.btn.primary:hover{color:#fff;opacity:.92}
.navline{font-size:.9rem;color:var(--muted);margin:.6em 0}
.muted{color:var(--muted);font-size:.92rem}
ul.res li{margin:.38em 0}
ul.res li .meta,ul.topiclist li .meta{color:var(--muted)}
footer.site{
  border-top:1px solid var(--line);color:var(--muted);font-size:.86rem;
  padding:22px 20px 34px;text-align:center;line-height:1.9;
}
footer.site a{color:var(--muted);text-decoration:underline;text-decoration-color:var(--line);text-underline-offset:3px}
footer.site a:hover{color:var(--accent)}
#toTop{
  position:fixed;right:18px;bottom:20px;width:40px;height:40px;border-radius:50%;
  border:1px solid var(--line);background:var(--bg);color:var(--muted);box-shadow:var(--shadow);
  cursor:pointer;font-size:1rem;opacity:0;pointer-events:none;transition:opacity .2s ease,transform .2s ease;
  transform:translateY(6px);z-index:60;
}
#toTop.show{opacity:1;pointer-events:auto;transform:none}
#toTop:hover{color:var(--fg)}
@media (max-width:640px){
  body{font-size:15.5px}
  main{padding:24px 16px 80px}
  h1{font-size:1.68rem}
  h2{font-size:1.28rem}
  .topbar .inner{padding:8px 14px;gap:8px}
  .brand{flex:1}
  .nav{order:3;flex-basis:100%;overflow-x:auto;flex-wrap:nowrap;padding-bottom:2px}
  .nav a{padding:3px 8px}
}
@media (prefers-reduced-motion: reduce){html{scroll-behavior:auto}*{transition:none!important}}
@media print{.topbar,#toTop,.toolbar,footer.site{display:none}main{max-width:none;padding:0}}
"""

JS = r"""(function(){
  var root=document.documentElement, KEY='ast-theme';
  try{var saved=localStorage.getItem(KEY); if(saved) root.setAttribute('data-theme',saved);}catch(e){}
  function isDark(){
    var t=root.getAttribute('data-theme');
    if(t) return t==='dark';
    return window.matchMedia&&window.matchMedia('(prefers-color-scheme: dark)').matches;
  }
  var btn=document.getElementById('themeBtn');
  function sync(){
    if(!btn) return;
    btn.textContent=isDark()?(btn.dataset.light||btn.textContent):(btn.dataset.dark||btn.textContent);
    btn.title=btn.textContent;
    btn.setAttribute('aria-pressed', isDark()?'true':'false');
  }
  if(btn){ sync(); btn.addEventListener('click',function(){
    var next=isDark()?'light':'dark';
    root.setAttribute('data-theme',next);
    try{localStorage.setItem(KEY,next);}catch(e){}
    sync();
  });}

  var menus=[].slice.call(document.querySelectorAll('details.langmenu'));
  if(menus.length){
    document.addEventListener('click',function(e){
      menus.forEach(function(d){ if(!d.contains(e.target)) d.open=false; });
    });
    document.addEventListener('keydown',function(e){ if(e.key==='Escape') menus.forEach(function(d){ d.open=false; }); });
  }

  var input=document.getElementById('filter');
  if(input){
    var items=[].slice.call(document.querySelectorAll('article.md ul > li'));
    var count=document.getElementById('filterCount');
    var total=items.length;
    var tplTotal=input.dataset.total||'{n}';
    var tplMatch=input.dataset.match||'{shown}/{total}';
    function fill(tpl,a,b){ return String(tpl).replace('{n}',a).replace('{shown}',a).replace('{total}',b); }
    if(count) count.textContent=fill(tplTotal,total,total);
    var timer=null;
    input.addEventListener('input',function(){
      clearTimeout(timer);
      timer=setTimeout(function(){
        var q=input.value.trim().toLowerCase(), shown=0;
        items.forEach(function(li){
          var ok=!q||li.textContent.toLowerCase().indexOf(q)!==-1;
          li.classList.toggle('hidden',!ok);
          if(ok) shown++;
        });
        if(count) count.textContent=q?fill(tplMatch,shown,total):fill(tplTotal,total,total);
      },90);
    });
  }

  var top=document.getElementById('toTop');
  if(top){
    var onScroll=function(){ top.classList.toggle('show', window.scrollY>620); };
    window.addEventListener('scroll',onScroll,{passive:true}); onScroll();
    top.addEventListener('click',function(){ window.scrollTo({top:0,behavior:'smooth'}); });
  }
})();
"""

SHELL = """<!DOCTYPE html>
<html lang="{lang_attr}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Ctext y='.9em' font-size='90'%3E%F0%9F%8C%B3%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="{prefix}assets/site.css">
{links}
</head>
<body>
<header class="topbar">
  <div class="inner">
    <a class="brand" href="{home_href}"><span class="dot"></span>AI Skill Tree<span class="tag">{brand_tag}</span></a>
    <nav class="nav">{nav}</nav>
    {langmenu}
    <button id="themeBtn" class="iconbtn" type="button" data-dark="{theme_dark}" data-light="{theme_light}" title="{theme_dark}">{theme_dark}</button>
  </div>
</header>
<main>
{toolbar}<article class="md">
{body}</article>
</main>
<footer class="site">
  {footer}
</footer>
<button id="toTop" type="button" aria-label="{to_top}" title="{to_top}">↑</button>
<script src="{prefix}assets/site.js"></script>
</body>
</html>
"""


def esc(value) -> str:
    return html.escape(str(value), quote=True)


def slugify(text: str) -> str:
    return re.sub(r'[^\w -]', '', text.lower()).replace(' ', '-')


def strip_tags(value: str) -> str:
    return html.unescape(re.sub(r'<[^>]+>', '', value))


def rel_href(from_uri: str, to_uri: str) -> str:
    base = posixpath.dirname(from_uri) or '.'
    return posixpath.relpath(to_uri, base)


class Renderer(mistune.HTMLRenderer):
    """重写链接与标题：生成本地 .html 链接、GitHub 兜底链接与标题锚点。"""

    def __init__(self, page):
        super().__init__(escape=False)
        self.page = page
        self.ids = {}

    def rewrite(self, url: str) -> str:
        if not url:
            return url
        parts = urlsplit(url)
        if parts.scheme in ('http', 'https', 'mailto', 'data') or url.startswith('//'):
            return url
        path, frag = unquote(parts.path), parts.fragment
        if not path:
            return '#' + frag if frag else url
        if path.startswith('/'):
            return url
        target = posixpath.normpath(posixpath.join(posixpath.dirname(self.page['rel']), path))
        tail = '#' + frag if frag else ''
        if target in PAGE_URI:
            href = rel_href(self.page['uri'], PAGE_URI[target])
            if href == posixpath.basename(self.page['uri']):
                return tail or href
            return href + tail
        index = target.rstrip('/') + '/README.md'
        if index in PAGE_URI:
            return rel_href(self.page['uri'], PAGE_URI[index]) + tail
        if (ROOT / target).is_dir():
            return TREE + target.rstrip('/') + '/'
        if target.startswith('assets/') and (ROOT / target).exists():
            return rel_href(self.page['uri'], target) + tail
        if (ROOT / target).exists():
            return BLOB + quote(target) + tail
        return url

    def link(self, text, url, title=None):
        return super().link(text, self.rewrite(url), title)

    def image(self, text, url, title=None):
        return super().image(text, self.rewrite(url), title)

    def heading(self, text, level, **attrs):
        base = slugify(strip_tags(text)) or 'section'
        slug, n = base, self.ids.get(base, 0)
        self.ids[base] = n + 1
        if n:
            slug = f'{base}-{n}'
        return f'<h{level} id="{html.escape(slug, quote=True)}">{text}</h{level}>\n'


PAGE_URI: dict[str, str] = {}
LOCAL_BASES: set[str] = set()
TOPIC_OF_SKILL: dict[str, str] = {}
CATALOG: dict[str, list[tuple[str, dict]]] = {}
TOTAL_RESOURCES = 0

# 根目录下的文档各有五种语言版本：中文版即站点默认页（README.md → index.html）
DOC_VERSIONS = {
    'README': {
        'zh': 'index.html',
        'en': 'README.en.html',
        'ja': 'README.ja.html',
        'ko': 'README.ko.html',
        'vi': 'README.vi.html',
    },
    'CONTRIBUTING': {
        'zh': 'CONTRIBUTING.html',
        'en': 'CONTRIBUTING.en.html',
        'ja': 'CONTRIBUTING.ja.html',
        'ko': 'CONTRIBUTING.ko.html',
        'vi': 'CONTRIBUTING.vi.html',
    },
}
DOC_TARGETS = {uri: (name, lang) for name, group in DOC_VERSIONS.items() for lang, uri in group.items()}

DOC_LANGS = ('en', 'ja', 'ko', 'vi')

# 无一级标题的根目录文档（README / CONTRIBUTING）的页面标题
DOC_TITLES = {
    'README.md': 'AI Skill Tree 中文版 · 按技能与难度整理的 AI 学习资源',
    'README.en.md': 'AI Skill Tree · AI learning resources by skill and difficulty',
    'README.ja.md': 'AI Skill Tree 日本語版 · スキルと難易度で探す AI 学習リソース',
    'README.ko.md': 'AI Skill Tree 한국어판 · 스킬과 난이도별 AI 학습 리소스',
    'README.vi.md': 'AI Skill Tree bản tiếng Việt · Tài nguyên học AI theo kỹ năng và độ khó',
    'CONTRIBUTING.md': '参与贡献 · AI Skill Tree 中文版',
    'CONTRIBUTING.en.md': 'Contributing · AI Skill Tree',
    'CONTRIBUTING.ja.md': 'コントリビュート · AI Skill Tree',
    'CONTRIBUTING.ko.md': '기여하기 · AI Skill Tree',
    'CONTRIBUTING.vi.md': 'Đóng góp · AI Skill Tree',
}

DEFAULT_DESC = {
    'zh': 'AI Skill Tree 中文版：按技能与难度整理的 AI 学习资源导航。',
    'en': 'AI Skill Tree: AI learning resources by skill and difficulty.',
    'ja': 'AI Skill Tree 日本語版：スキルと難易度で探す AI 学習リソース。',
    'ko': 'AI Skill Tree 한국어판: 스킬과 난이도별 AI 학습 리소스.',
    'vi': 'AI Skill Tree bản tiếng Việt: tài nguyên học AI theo kỹ năng và độ khó.',
}


def doc_lang(rel: str) -> str:
    """Markdown 文件名后缀决定语言：README.ja.md → ja，其余默认中文。"""
    for lang in DOC_LANGS:
        if rel.endswith(f'.{lang}.md'):
            return lang
    return 'zh'


def contributing_href(lang: str) -> str:
    """站点根目录下对应语言的贡献指南：zh → CONTRIBUTING.html，ja → CONTRIBUTING.ja.html。"""
    return 'CONTRIBUTING.html' if lang == 'zh' else f'CONTRIBUTING.{lang}.html'


def collect_pages() -> dict[str, Path]:
    pages = {}
    for path in sorted(ROOT.rglob('*.md')):
        rel = path.relative_to(ROOT).as_posix()
        if rel.startswith(('.github/', 'docs/', 'node_modules/')):
            continue
        pages[rel] = path
    return pages


def uri_for(rel: str) -> str:
    parts = rel.split('/')
    if parts[-1] == 'README.md':
        parts[-1] = 'index.html'
    else:
        parts[-1] = parts[-1][:-3] + '.html' if parts[-1].endswith('.md') else parts[-1]
    return '/'.join(parts)


def load_catalog() -> None:
    global CATALOG, LOCAL_BASES, TOPIC_OF_SKILL, TOTAL_RESOURCES
    CATALOG = {}
    LOCAL_BASES = {'index.html'}
    TOPIC_OF_SKILL = {}
    total = 0
    for topic in I18N.TOPIC_ORDER:
        rows = []
        for path in sorted((ROOT / 'resources' / topic).glob('*.json')):
            data = json.loads(path.read_text(encoding='utf-8'))
            rows.append((path.stem, data))
            TOPIC_OF_SKILL[path.stem] = topic
            total += len(data['resources'])
        CATALOG[topic] = rows
        LOCAL_BASES.add(f'browse/{topic}/index.html')
        for stem, _ in rows:
            LOCAL_BASES.add(f'browse/{topic}/{stem}.html')
    TOTAL_RESOURCES = total


def topic_name(topic: str, lang: str) -> str:
    return I18N.TOPICS[topic][I18N.LIDX[lang]]


def skill_name(stem: str, lang: str) -> str:
    return I18N.SKILLS[stem][I18N.LIDX[lang]]


def alt_map(uri: str) -> tuple[dict[str, str], str, bool]:
    """返回：各语言目标地址（相对 docs 根）、当前语言、是否具有真正对应的多语言页面。"""
    lang = None
    base = uri
    for l in NON_ZH:
        if uri.startswith(l + '/'):
            lang, base = l, uri[len(l) + 1:]
            break
    if lang is None:
        if uri in LOCAL_BASES:
            return {l: ('' if l == 'zh' else l + '/') + uri for l in I18N.LANGS}, 'zh', True
        if uri in DOC_TARGETS:
            name, doc_lang_ = DOC_TARGETS[uri]
            return dict(DOC_VERSIONS[name]), doc_lang_, True
        return {l: ('' if l == 'zh' else l + '/') + 'index.html' for l in I18N.LANGS}, 'zh', False
    if base in LOCAL_BASES:
        return {l: ('' if l == 'zh' else l + '/') + base for l in I18N.LANGS}, lang, True
    return {l: ('' if l == 'zh' else l + '/') + 'index.html' for l in I18N.LANGS}, lang, False


def anchors(lang: str) -> dict[str, str]:
    """首页锚点：中文首页来自 README.md，沿用其中文标题锚点；其他语言首页由脚本生成，使用 start / topics。"""
    if lang == 'zh':
        return {'start': '从这里开始', 'topics': '浏览主题'}
    return {'start': 'start', 'topics': 'topics'}


def nav_html(lang: str, langroot: str, root: str) -> str:
    t = I18N.TEXTS[lang]
    a = anchors(lang)
    contribute = contributing_href(lang)
    items = [
        (langroot + 'index.html', t['nav']['home'], False),
        (langroot + 'index.html#' + a['start'], t['nav']['start'], False),
        (langroot + 'index.html#' + a['topics'], t['nav']['topics'], False),
        (root + 'translations/index.html', t['nav']['glossary'], False),
        (root + contribute, t['nav']['contribute'], False),
        (REPO, 'GitHub', True),
    ]
    out = []
    for href, label, external in items:
        if external:
            out.append(f'<a class="out" href="{href}" target="_blank" rel="noopener">{esc(label)}</a>')
        else:
            out.append(f'<a href="{href}">{esc(label)}</a>')
    return ''.join(out)


def lang_menu_html(current: str, uri: str, alts: dict[str, str]) -> str:
    links = []
    for l in I18N.LANGS:
        href = rel_href(uri, alts[l])
        cls = ' class="on"' if l == current else ''
        links.append(
            f'<a href="{esc(href)}" hreflang="{I18N.LANG_HTML[l]}" lang="{I18N.LANG_HTML[l]}"{cls}>'
            f'{esc(I18N.LANG_LABEL[l])}</a>'
        )
    return (
        f'<details class="langmenu"><summary>{esc(I18N.LANG_LABEL[current])}</summary>'
        f'<div class="menu" role="menu">{"".join(links)}</div></details>'
    )


def hreflang_links(alts: dict[str, str], has_alt: bool) -> str:
    if not has_alt:
        return ''
    out = []
    for l in I18N.LANGS:
        out.append(f'<link rel="alternate" hreflang="{I18N.LANG_HTML[l]}" href="{esc(SITE + alts[l])}">')
    out.append(f'<link rel="alternate" hreflang="x-default" href="{esc(SITE + alts["zh"])}">')
    return '\n'.join(out)


def render_shell(lang: str, uri: str, title: str, desc: str, body: str, toolbar: str = '') -> str:
    t = I18N.TEXTS[lang]
    prefix = '../' * uri.count('/')
    langroot = prefix + ('' if lang == 'zh' else lang + '/')
    alts, current, has_alt = alt_map(uri)
    return SHELL.format(
        lang_attr=I18N.LANG_HTML[lang],
        title=esc(title),
        desc=esc(desc),
        prefix=prefix,
        links=hreflang_links(alts, has_alt),
        home_href=langroot + 'index.html',
        brand_tag=esc(t['brand_tag']),
        nav=nav_html(lang, langroot, prefix),
        langmenu=lang_menu_html(current, uri, alts),
        theme_dark=esc(t['theme_dark']),
        theme_light=esc(t['theme_light']),
        to_top=esc(t['to_top']),
        toolbar=toolbar,
        body=body,
        footer=t['footer'],
    )


def toolbar_html(t: dict) -> str:
    return (
        '<div class="toolbar">'
        f'<input id="filter" type="search" placeholder="{esc(t["filter_placeholder"])}" '
        f'data-total="{esc(t["filter_total"])}" data-match="{esc(t["filter_match"])}" '
        f'autocomplete="off" aria-label="{esc(t["filter_placeholder"])}">'
        '<span class="count" id="filterCount"></span></div>\n'
    )


# --------------------------------------------------------------------------- #
# Markdown（中文 + 英文文档）→ 页面
# --------------------------------------------------------------------------- #

def title_of(body: str, rel: str) -> str:
    lang = doc_lang(rel)
    m = re.search(r'(?m)^# (.+)$', body)
    suffix = ' · AI Skill Tree 中文版' if lang == 'zh' else ' · AI Skill Tree'
    if m:
        name = strip_tags(m.group(1)).replace('\\', '').strip()
        return name + suffix
    return DOC_TITLES.get(rel, rel + suffix)


def desc_of(body: str, rel: str) -> str:
    for line in body.splitlines()[1:]:
        line = line.strip()
        if not line or line.startswith(('#', '[', '!', '<', '|', '-', '*')):
            continue
        text = re.sub(r'!?\[([^\]]*)\]\([^)]*\)', r'\1', line)
        text = strip_tags(text).replace('**', '').replace('`', '')
        text = re.sub(r'\s+', ' ', text).strip()
        if len(text) >= 12:
            return text[:150]
    return DEFAULT_DESC[doc_lang(rel)]


def render_markdown_pages(pages: dict[str, Path], files: dict[str, bytes]) -> None:
    for rel, path in pages.items():
        uri = PAGE_URI[rel]
        body_md = path.read_text(encoding='utf-8')
        lang = doc_lang(rel)
        page = {'rel': rel, 'uri': uri}
        renderer = Renderer(page)
        md = mistune.create_markdown(
            renderer=renderer, escape=False,
            plugins=['table', 'strikethrough', 'url', 'task_lists'],
        )
        body = md(body_md)
        body = body.replace('<table>', '<div class="table-wrap"><table>').replace('</table>', '</table></div>')
        toolbar = toolbar_html(I18N.TEXTS[lang]) if '## 选择难度' in body_md or '## Choose a level' in body_md else ''
        files[uri] = render_shell(
            lang, uri, title_of(body_md, rel), desc_of(body_md, rel), body, toolbar
        ).encode('utf-8')


# --------------------------------------------------------------------------- #
# 多语言页面（由资源 JSON + i18n 词库生成）
# --------------------------------------------------------------------------- #

def res_count(t: dict, n: int) -> str:
    return t['topic']['count'].replace('{n}', f'{n:,}')


def home_html(lang: str, t: dict) -> str:
    prefix = '../' if lang != 'zh' else ''
    h = t['home']
    areas = []
    for area in h['areas']:
        links = ' · '.join(
            f'<a href="browse/{topic}/index.html">{esc(topic_name(topic, lang))}</a>'
            for topic in area['topics']
        )
        areas.append(f'<tr><td>{esc(area["name"])}</td><td>{links}</td></tr>')

    projects = []
    for label, a, b in h['projects']:
        ta, tb = TOPIC_OF_SKILL[a], TOPIC_OF_SKILL[b]
        projects.append(
            f'<tr><td>{esc(label)}</td>'
            f'<td><a href="browse/{ta}/{a}.html">{esc(skill_name(a, lang))}</a></td>'
            f'<td><a href="browse/{tb}/{b}.html">{esc(skill_name(b, lang))}</a></td></tr>'
        )

    steps = ''.join(f'<li>{s}</li>' for s in h['steps'])
    context = {'root': prefix, 'repo': REPO}
    doc_link = (
        f' · <a href="{prefix}README.{lang}.html">{esc(h["doc_link"])}</a>'
        if h.get('doc_link') else ''
    )
    parts = [
        f'<img class="banner" src="{prefix}assets/library-2.png" alt="AI Skill Tree">',
        '<h1>AI Skill Tree</h1>',
        f'<p class="lead">{esc(h["tagline"])}</p>',
        f'<p class="notice">{esc(h["notice"])}{doc_link}</p>',
        f'<p><strong>{esc(h["stats"].format(topics=len(I18N.TOPIC_ORDER), skills=len(I18N.SKILLS), resources=f"{TOTAL_RESOURCES:,}"))}</strong></p>',
        f'<p class="cta"><a class="btn primary" href="#start">{esc(h["start_head"])}</a>'
        f'<a class="btn" href="#topics">{esc(h["topics_head"])}</a>'
        f'<a class="btn" href="https://aiskilltree.xyz" target="_blank" rel="noopener">aiskilltree.xyz ↗</a></p>',
        f'<h2 id="start">{esc(h["start_head"])}</h2>',
        f'<p>{esc(h["start_lead"])}</p>',
        f'<ol>{steps}</ol>',
        f'<p class="muted">{h["search_tip"]}</p>',
        f'<h2 id="projects">{esc(h["projects_head"])}</h2>',
        '<div class="table-wrap"><table><thead><tr>'
        + ''.join(f'<th>{esc(x)}</th>' for x in h['projects_table'])
        + f'</tr></thead><tbody>{"".join(projects)}</tbody></table></div>',
        f'<p class="muted">{esc(h["labels_note"])}</p>',
        f'<h2 id="topics">{esc(h["topics_head"])}</h2>',
        '<div class="table-wrap"><table><thead><tr>'
        + ''.join(f'<th>{esc(x)}</th>' for x in h['topics_table'])
        + f'</tr></thead><tbody>{"".join(areas)}</tbody></table></div>',
        f'<h2 id="contribute">{esc(h["contribute_head"])}</h2>',
        f'<p>{h["contribute_html"].format(**context)}</p>',
        f'<h2 id="about">{esc(h["about_head"])}</h2>',
        f'<p>{h["about_html"].format(**context)}</p>',
    ]
    return '\n'.join(parts) + '\n'


def topic_body(lang: str, topic: str, t: dict) -> str:
    contribute = contributing_href(lang)
    home = ('../../index.html' if lang == 'zh' else '../../../' + lang + '/index.html') + '#'
    a = anchors(lang)
    rows = []
    for stem, data in CATALOG[topic]:
        rows.append(
            f'<li><a href="{stem}.html">{esc(skill_name(stem, lang))}</a> '
            f'<span class="meta">· {esc(res_count(t, len(data["resources"])))}</span></li>'
        )
    return '\n'.join([
        f'<h1>{esc(topic_name(topic, lang))}</h1>',
        f'<p class="navline"><a href="{home}{a["topics"]}">{esc(t["topic"]["all_topics"])}</a> · '
        f'<a href="{home}{a["start"]}">{esc(t["topic"]["start"])}</a> · '
        f'<a href="../../../{contribute}">{esc(t["topic"]["contribute"])}</a></p>',
        f'<p>{esc(t["topic"]["lead"])}</p>',
        f'<ul class="topiclist">{"".join(rows)}</ul>',
    ]) + '\n'


def skill_body(lang: str, topic: str, stem: str, data: dict, t: dict) -> str:
    levels = t['levels']
    groups = [[] for _ in levels]
    for item in data['resources']:
        lv = item.get('level')
        groups[lv - 1 if lv else -1].append(item)
    home = '../../index.html' if lang == 'zh' else '../../../' + lang + '/index.html'
    contribute = contributing_href(lang)
    a = anchors(lang)
    s = t['skill']
    parts = [
        f'<h1>{esc(skill_name(stem, lang))}</h1>',
        f'<p class="navline"><a href="{home}#{a["topics"]}">{esc(s["all_topics"])}</a> · '
        f'<a href="index.html">{esc(s["topic_index"])}</a> · '
        f'<a href="../../../{contribute}">{esc(s["contribute"])}</a></p>',
    ]
    nonempty = [(i, g) for i, g in enumerate(groups) if g]
    if nonempty:
        pick = ' · '.join(
            f'<a href="#level-{i + 1 if i < 4 else 0}">{esc(levels[i])} ({len(g):,})</a>' for i, g in nonempty
        )
        parts.append(f'<h2 id="level-picker">{esc(s["pick"])}</h2>')
        parts.append(f'<p class="navline">{pick}</p>')
        parts.append(f'<p class="muted">{esc(s["note"])}</p>')
        for i, group in nonempty:
            key = i + 1 if i < 4 else 0
            parts.append(f'<h2 id="level-{key}">{esc(levels[i])}</h2>')
            parts.append(
                f'<p class="navline"><a href="#level-picker">{esc(s["switch"])}</a> · '
                f'<a href="index.html">{esc(s["other"])}</a></p>'
            )
            items = []
            for item in group:
                title = ' '.join(item['title'].split())
                meta = t['types'][item['type']]
                author = (item.get('author') or '').strip()
                if author:
                    meta += f' · {t["by"]}{author}'
                items.append(
                    f'<li><a href="{esc(item["url"])}" target="_blank" rel="noopener">{esc(title)}</a> '
                    f'<span class="meta">· {esc(meta)}</span></li>'
                )
            parts.append(f'<ul class="res">{"".join(items)}</ul>')
            parts.append(f'<p class="navline"><a href="#level-picker">{esc(s["back"])}</a></p>')
    else:
        parts.append(f'<p class="muted">{esc(s["empty"])}</p>')
    return '\n'.join(parts) + '\n'


def render_localized_pages(files: dict[str, bytes]) -> None:
    for lang in NON_ZH:
        t = I18N.TEXTS[lang]
        uri = f'{lang}/index.html'
        files[uri] = render_shell(
            lang, uri, HOME_TITLES[lang], t['home']['tagline'], home_html(lang, t)
        ).encode('utf-8')
        for topic in I18N.TOPIC_ORDER:
            uri = f'{lang}/browse/{topic}/index.html'
            desc = f'{topic_name(topic, lang)} — {t["topic"]["lead"]}'
            files[uri] = render_shell(
                lang, uri, f'{topic_name(topic, lang)} · AI Skill Tree', desc, topic_body(lang, topic, t)
            ).encode('utf-8')
            for stem, data in CATALOG[topic]:
                uri = f'{lang}/browse/{topic}/{stem}.html'
                title = f'{skill_name(stem, lang)} · {topic_name(topic, lang)} · AI Skill Tree'
                desc = f'{skill_name(stem, lang)} — {res_count(t, len(data["resources"]))}'
                files[uri] = render_shell(
                    lang, uri, title, desc, skill_body(lang, topic, stem, data, t), toolbar_html(t)
                ).encode('utf-8')


def build() -> dict[str, bytes]:
    global PAGE_URI
    pages = collect_pages()
    PAGE_URI = {rel: uri_for(rel) for rel in pages}
    load_catalog()

    files: dict[str, bytes] = {}
    render_markdown_pages(pages, files)
    render_localized_pages(files)

    files['.nojekyll'] = b''
    files['assets/site.css'] = CSS.encode('utf-8')
    files['assets/site.js'] = JS.encode('utf-8')
    for asset in sorted((ROOT / 'assets').rglob('*')):
        if asset.is_file():
            files['assets/' + asset.relative_to(ROOT / 'assets').as_posix()] = asset.read_bytes()
    return files


def main() -> None:
    files = build()
    check = '--check' in sys.argv
    if check:
        stale = []
        for rel, data in files.items():
            target = OUT / rel
            if not target.exists() or target.read_bytes().replace(b'\r\n', b'\n') != data.replace(b'\r\n', b'\n'):
                stale.append(rel)
        for existing in OUT.rglob('*'):
            if existing.is_file():
                rel = existing.relative_to(OUT).as_posix()
                if rel not in files:
                    stale.append(rel + '（多余文件）')
        if stale:
            print('docs/ 与当前源文件不一致，请运行 python3 scripts/build_site.py：', file=sys.stderr)
            for item in sorted(stale)[:20]:
                print('  -', item, file=sys.stderr)
            sys.exit(1)
        print(f'{len(files)} 个站点文件均为最新')
        return

    if OUT.exists():
        shutil.rmtree(OUT)
    for rel, data in sorted(files.items()):
        target = OUT / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    print(f'已生成静态站点：{len(files)} 个文件 → {OUT}')


if __name__ == '__main__':
    main()
