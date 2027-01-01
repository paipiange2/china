"""Проверка локальных ссылок и якорей в документации."""
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
count = 0
for source in root.rglob('*.md'):
    body = source.read_text()
    for link in re.findall(r'\]\((?!<|https?://)([^)]+)\)', body):
        path, _, anchor = link.partition('#')
        target = (source.parent / path).resolve() if path else source
        if not target.is_relative_to(root) or not target.exists():
            raise SystemExit(f'{source.name}: missing local link {link}')
        if anchor:
            doc = body if source == target else target.read_text()
            anchors = re.findall(r'<a name="([^"]+)"', doc)
            for h in re.findall(r'^#+ (.+)$', doc, re.M):
                anchors.append(re.sub(r'[^\w -]', '', h.lower()).replace(' ', '-'))
            if anchor not in anchors:
                raise SystemExit(f'{source.name}: missing anchor {link}')
        count += 1
print(count, 'local links checked')
