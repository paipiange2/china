"""检查文档中的本地链接与锚点是否有效。"""
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
count = 0
for source in root.rglob('*.md'):
    body = source.read_text()
    for link in re.findall(r'\]\((?!<|https?://)([^)]+)\)', body):
        link_clean = link.split()[0] if ' ' in link else link
        path, _, anchor = link_clean.partition('#')
        target = (source.parent / path).resolve() if path else source
        if not target.is_relative_to(root) or not target.exists():
            raise SystemExit(f'{source.name}: 本地链接不存在 {link}')
        if anchor:
            doc = body if source == target else target.read_text()
            anchors = re.findall(r'<a name="([^"]+)"', doc)
            for h in re.findall(r'^#+ (.+)$', doc, re.M):
                anchors.append(re.sub(r'[^\w -]', '', h.lower()).replace(' ', '-'))
            if anchor not in anchors:
                raise SystemExit(f'{source.name}: 锚点不存在 {link}')
        count += 1
print(count, '个本地链接已检查')
