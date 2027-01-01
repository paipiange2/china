"""把仓库里的 Markdown 渲染成可直接托管的静态站点（输出到 docs/，供 GitHub Pages 使用）。"""
import html
import posixpath
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

import mistune

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'docs'
REPO = 'https://github.com/paipiange2/china'
BLOB = REPO + '/blob/main/'
TREE = REPO + '/tree/main/'

NAV = [
    ('index.html', '首页'),
    ('index.html#从这里开始', '从这里开始'),
    ('index.html#浏览主题', '全部主题'),
    ('translations/index.html', '中英对照表'),
    ('CONTRIBUTING.html', '参与贡献'),
    ('README.en.html', 'English'),
]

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
  font-family:system-ui,-apple-system,"Segoe UI","PingFang SC","Hiragino Sans GB","Microsoft YaHei",sans-serif;
  transition:background .2s ease,color .2s ease;
}
a{color:var(--accent);text-decoration:none;border-bottom:1px solid transparent}
a:hover{border-bottom-color:currentColor}
.topbar{
  position:sticky;top:0;z-index:50;background:var(--bar);backdrop-filter:saturate(180%) blur(12px);
  border-bottom:1px solid var(--line);
}
.topbar .inner{
  max-width:980px;margin:0 auto;padding:10px 20px;display:flex;align-items:center;gap:14px;flex-wrap:wrap;
}
.brand{display:inline-flex;align-items:center;gap:8px;color:var(--fg);font-weight:650;font-size:.98rem;white-space:nowrap}
.brand:hover{border-bottom-color:transparent}
.brand .dot{width:9px;height:9px;border-radius:50%;background:var(--accent);box-shadow:0 0 0 3px var(--accent-soft)}
.brand .tag{
  font-size:.72rem;font-weight:600;color:var(--accent);background:var(--accent-soft);
  padding:1px 7px;border-radius:999px;
}
.nav{display:flex;align-items:center;gap:2px;flex-wrap:wrap;flex:1 1 320px;min-width:0}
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
article ul{list-style:none;padding-left:0;margin:.6em 0 1.1em}
article ul li{position:relative;padding-left:1.15em;margin:.34em 0}
article ul li::before{
  content:"";position:absolute;left:.18em;top:.72em;width:5px;height:5px;border-radius:50%;
  background:var(--muted);opacity:.55;
}
article ol{padding-left:1.5em;margin:.6em 0 1.1em}
article ol li{margin:.3em 0}
article ul li a{word-break:break-word}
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
  .nav{order:3;flex-basis:100%;overflow-x:auto;flex-wrap:nowrap;padding-bottom:2px}
  .nav a{padding:3px 8px}
  .brand{flex:1}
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
  function sync(){ if(!btn) return; btn.textContent=isDark()?'浅色模式':'深色模式'; btn.title=isDark()?'切换到浅色模式':'切换到深色模式'; btn.setAttribute('aria-pressed', isDark()?'true':'false'); }
  if(btn){ sync(); btn.addEventListener('click',function(){
    var next=isDark()?'light':'dark';
    root.setAttribute('data-theme',next);
    try{localStorage.setItem(KEY,next);}catch(e){}
    sync();
  });}

  var input=document.getElementById('filter');
  if(input){
    var items=[].slice.call(document.querySelectorAll('article.md ul > li'));
    var count=document.getElementById('filterCount');
    var total=items.length;
    if(count) count.textContent='共 '+total+' 条';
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
        if(count) count.textContent=q?('匹配 '+shown+' / '+total+' 条'):('共 '+total+' 条');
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
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Ctext y='.9em' font-size='90'%3E%F0%9F%8C%B3%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="{prefix}assets/site.css">
</head>
<body>
<header class="topbar">
  <div class="inner">
    <a class="brand" href="{prefix}index.html"><span class="dot"></span>AI Skill Tree<span class="tag">中文版</span></a>
    <nav class="nav">{nav}</nav>
    <button id="themeBtn" class="iconbtn" type="button" aria-label="切换深浅色" title="切换深浅色">深色模式</button>
  </div>
</header>
<main>
{toolbar}<article class="md">
{body}</article>
</main>
<footer class="site">
  中文汉化版 · 内容来自上游开源项目 <a href="https://github.com/unicodef1wn/aiskilltree" target="_blank" rel="noopener">unicodef1wn/aiskilltree</a>，
  遵循 <a href="https://github.com/paipiange2/china/blob/main/LICENSE" target="_blank" rel="noopener">MIT + NO CLAUDE</a> 许可。<br>
  资源标题保留英文原文以便检索与溯源 · 本页由 <code>scripts/build_site.py</code> 从 Markdown 自动生成 ·
  <a href="https://github.com/paipiange2/china" target="_blank" rel="noopener">GitHub 仓库</a>
</footer>
<button id="toTop" type="button" aria-label="返回顶部" title="返回顶部">↑</button>
<script src="{prefix}assets/site.js"></script>
</body>
</html>
"""


def slugify(text: str) -> str:
    return re.sub(r'[^\w -]', '', text.lower()).replace(' ', '-')


def strip_tags(value: str) -> str:
    return html.unescape(re.sub(r'<[^>]+>', '', value))


class Renderer(mistune.HTMLRenderer):
    """重写链接与标题：生成本地 .html 链接、GitHub 兜底链接与标题锚点。"""

    def __init__(self, page):
        super().__init__(escape=False)
        self.page = page  # dict: rel, uri, prefix
        self.ids = {}

    # ---- 链接改写 ----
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

    # ---- 标题锚点（与 GitHub / check_docs.py 的规则一致）----
    def heading(self, text, level, **attrs):
        base = slugify(strip_tags(text)) or 'section'
        slug, n = base, self.ids.get(base, 0)
        self.ids[base] = n + 1
        if n:
            slug = f'{base}-{n}'
        return f'<h{level} id="{html.escape(slug, quote=True)}">{text}</h{level}>\n'


PAGE_URI: dict[str, str] = {}


def rel_href(from_uri: str, to_uri: str) -> str:
    base = posixpath.dirname(from_uri) or '.'
    href = posixpath.relpath(to_uri, base)
    return href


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


def title_of(body: str, rel: str) -> str:
    m = re.search(r'(?m)^# (.+)$', body)
    name = strip_tags(m.group(1)).replace('\\', '').strip() if m else rel
    return f'{name} · AI Skill Tree 中文版'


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
    return 'AI Skill Tree 中文版：按技能与难度整理的 AI 学习资源导航。'


def nav_html(prefix: str) -> str:
    items = []
    for target, label in NAV:
        extra = ''
        if target.startswith('http'):
            extra = ' class="out" target="_blank" rel="noopener"'
        items.append(f'<a href="{prefix}{target}"{extra}>{label}</a>')
    items.append(f'<a class="out" href="{REPO}" target="_blank" rel="noopener">GitHub</a>')
    return ''.join(items)


def build() -> dict[str, bytes]:
    global PAGE_URI
    pages = collect_pages()
    PAGE_URI = {rel: uri_for(rel) for rel in pages}

    files: dict[str, bytes] = {}
    for rel, path in pages.items():
        uri = PAGE_URI[rel]
        body_md = path.read_text(encoding='utf-8')
        prefix = '../' * uri.count('/')
        page = {'rel': rel, 'uri': uri, 'prefix': prefix}
        renderer = Renderer(page)
        md = mistune.create_markdown(
            renderer=renderer, escape=False,
            plugins=['table', 'strikethrough', 'url', 'task_lists'],
        )
        body = md(body_md)
        body = body.replace('<table>', '<div class="table-wrap"><table>').replace('</table>', '</table></div>')

        toolbar = ''
        if '## 选择难度' in body_md:
            toolbar = (
                '<div class="toolbar">'
                '<input id="filter" type="search" placeholder="筛选资源：输入工具名、作者或关键词，例如 python / 视频 / freeCodeCamp" '
                'autocomplete="off" aria-label="筛选资源">'
                '<span class="count" id="filterCount"></span></div>\n'
            )
        lang = 'en' if re.search(r'\.en\.md$', rel) or '/README.en.md' in rel else 'zh-CN'
        page_html = SHELL.format(
            lang=lang, title=html.escape(title_of(body_md, rel)),
            desc=html.escape(desc_of(body_md, rel)), prefix=prefix,
            nav=nav_html(prefix), toolbar=toolbar, body=body,
        )
        files[uri] = page_html.encode('utf-8')

    # 静态资源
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
            print('docs/ 与当前 Markdown 不一致，请运行 python3 scripts/build_site.py：', file=sys.stderr)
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
