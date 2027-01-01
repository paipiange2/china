"""导出全部资源标题的中英对照表 translations/titles-zh-en.csv。

用法：
    python3 scripts/export_bilingual_titles.py

说明：
- 通过 OpenAI 兼容的对话接口批量翻译新标题，默认连接本地 llama-server
  （http://127.0.0.1:8081/v1，模型名 local），也可用环境变量覆盖：
  TRANSLATE_BASE_URL、TRANSLATE_MODEL、TRANSLATE_API_KEY（可选）、
  TRANSLATE_WORKERS（并发数，默认 4）。
- 已存在于缓存/CSV 中的英文标题会复用原译文，不会重复调用接口。
- 输出为带 BOM 的 UTF-8 CSV，可直接用 Excel / WPS 打开。
"""
import csv
import json
import os
import re
import sys
import threading
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from catalog import LEVELS, TYPE_LABELS  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'translations' / 'titles-zh-en.csv'
CACHE = ROOT / 'translations' / '.title-cache.json'
FIELDS = ['序号', '主题', '技能编号', '技能名称', '类型', '难度', '英文原标题', '中文译文', '资源文件']
BATCH = 40
WORKERS = int(os.environ.get('TRANSLATE_WORKERS', '4'))
BASE_URL = os.environ.get('TRANSLATE_BASE_URL', 'http://127.0.0.1:8081/v1').rstrip('/')
MODEL = os.environ.get('TRANSLATE_MODEL', 'local')
API_KEY = os.environ.get('TRANSLATE_API_KEY', '')
LOCK = threading.Lock()

TOPICS = {
    'ads': '广告、增长与电商',
    'agents': '智能体与自动化',
    'audio': '音频与语音',
    'creators': '内容与创作者',
    'evals': '评估与安全',
    'filmmaking': 'AI 影视制作',
    'foundations': 'AI 基础入门',
    'gamedev': '游戏开发',
    'imagegen': '图像生成与 ComfyUI',
    'localai': '本地与端侧 AI',
    'ml': '机器学习与研究',
    'motion': '动效设计',
    'professions': '行业应用',
    'quant': '交易与金融',
    'robotics': '机器人与智能家居',
    'spatial': '3D 与空间',
    'vibecoding': 'Vibecoding 与开发',
}

LINE_RE = re.compile(r'^\s*(\d+)\s*[.、:：)）]\s*(.+?)\s*$')


def clean_title(value):
    return ' '.join(str(value).split())


def chat(prompt, max_tokens=2048):
    payload = {
        'model': MODEL,
        'messages': [{'role': 'user', 'content': prompt}],
        'temperature': 0.2,
        'max_tokens': max_tokens,
    }
    headers = {'Content-Type': 'application/json'}
    if API_KEY:
        headers['Authorization'] = 'Bearer ' + API_KEY
    req = urllib.request.Request(
        BASE_URL + '/chat/completions',
        data=json.dumps(payload, ensure_ascii=False).encode('utf-8'),
        headers=headers,
    )
    with urllib.request.urlopen(req, timeout=180) as resp:
        body = json.load(resp)
    return body['choices'][0]['message']['content']


def parse_numbered(text, n):
    found = {}
    for line in text.split('\n'):
        m = LINE_RE.match(line)
        if not m:
            continue
        idx = int(m.group(1))
        value = clean_title(m.group(2))
        if 1 <= idx <= n and value and idx not in found:
            found[idx] = value
    if len(found) == n:
        return [found[i] for i in range(1, n + 1)]
    return None


def translate_single(title):
    prompt = ('把下面的英文标题翻译成简体中文，保留产品名、模型名、缩写和数字，'
              '不要解释，只输出译文：\n' + title)
    for attempt in range(4):
        try:
            out = chat(prompt, max_tokens=512)
            lines = [clean_title(x) for x in out.split('\n') if x.strip()]
            if lines:
                return re.sub(r'^译文[:：]\s*', '', lines[-1]).strip('"“”')
        except Exception:
            time.sleep(2 ** attempt)
    return title


def translate_batch(batch):
    n = len(batch)
    lines = '\n'.join(f'{i + 1}. {title}' for i, title in enumerate(batch))
    prompt = (f'把下面的 {n} 条编号英文标题逐条翻译成简体中文，保留产品名、模型名、缩写和数字，'
              f'不要解释。按相同编号逐行输出全部 {n} 条译文，不要输出原文。\n\n' + lines)
    for attempt in range(3):
        try:
            out = chat(prompt, max_tokens=max(1024, n * 96))
            parsed = parse_numbered(out, n)
            if parsed:
                return parsed
        except Exception:
            time.sleep(2 ** attempt)
    if n == 1:
        return [translate_single(batch[0])]
    mid = n // 2
    return translate_batch(batch[:mid]) + translate_batch(batch[mid:])


def load_rows():
    rows = []
    for path in sorted((ROOT / 'resources').glob('*/*.json')):
        topic = TOPICS[path.parent.name]
        skill_id = path.stem.upper()
        data = json.loads(path.read_text(encoding='utf-8'))
        for item in data['resources']:
            rows.append({
                '主题': topic,
                '技能编号': skill_id,
                '技能名称': data['skill'],
                '类型': TYPE_LABELS[item['type']],
                '难度': LEVELS[item['level'] - 1] if item.get('level') else LEVELS[-1],
                '英文原标题': item['title'],
                '资源文件': path.relative_to(ROOT).as_posix(),
            })
    return rows


def load_cache():
    if CACHE.exists():
        return json.loads(CACHE.read_text(encoding='utf-8'))
    cache = {}
    if OUT.exists():
        with OUT.open(encoding='utf-8-sig', newline='') as f:
            for row in csv.DictReader(f):
                if row['中文译文'] and row['中文译文'] != row['英文原标题']:
                    cache[row['英文原标题']] = row['中文译文']
    return cache


def save_cache(cache):
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    tmp = CACHE.with_suffix('.tmp')
    tmp.write_text(json.dumps(cache, ensure_ascii=False, indent=0), encoding='utf-8')
    tmp.replace(CACHE)


def write_csv(rows, cache):
    OUT.parent.mkdir(parents=True, exist_ok=True)
    tmp = OUT.with_suffix('.tmp')
    with tmp.open('w', encoding='utf-8-sig', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        for i, row in enumerate(rows, 1):
            row = dict(row)
            row['序号'] = i
            row['中文译文'] = cache.get(clean_title(row['英文原标题']), row['英文原标题'])
            writer.writerow(row)
    tmp.replace(OUT)


def main():
    rows = load_rows()
    cache = load_cache()
    missing = sorted({clean_title(r['英文原标题']) for r in rows} - set(cache))
    cache = {clean_title(k): v for k, v in cache.items()}
    print(f'总资源 {len(rows)} 条，去重标题 {len({clean_title(r["英文原标题"]) for r in rows})} 条，'
          f'已有译文 {len(cache)} 条，待翻译 {len(missing)} 条', flush=True)
    if missing:
        batches = [missing[i:i + BATCH] for i in range(0, len(missing), BATCH)]
        done = 0
        last_save = 0
        with ThreadPoolExecutor(max_workers=WORKERS) as pool:
            futures = {pool.submit(translate_batch, b): b for b in batches}
            for fut in as_completed(futures):
                batch = futures[fut]
                try:
                    results = fut.result()
                except Exception as exc:
                    print(f'批次翻译异常，保留原文：{exc}', file=sys.stderr, flush=True)
                    results = batch
                with LOCK:
                    for title, zh in zip(batch, results):
                        cache[title] = zh
                    done += len(batch)
                if done - last_save >= 400 or done == len(missing):
                    with LOCK:
                        save_cache(cache)
                    last_save = done
                    print(f'已翻译 {done}/{len(missing)}', flush=True)
    write_csv(rows, cache)
    print(f'已写入 {OUT.relative_to(ROOT)}（{len(rows)} 行）', flush=True)


if __name__ == '__main__':
    main()
