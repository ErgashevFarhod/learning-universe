"""Content integrity check + per-lesson continuity entry (no external reads)."""
import argparse,importlib,sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'backend'))
p=argparse.ArgumentParser();p.add_argument('module');p.add_argument('--record',action='store_true');args=p.parse_args()
data=importlib.import_module(args.module).LESSON
keys=set()
for block in data['blocks']:
    assert block['key'] not in keys, 'duplicate screen key'
    keys.add(block['key'])
    assert all(block[lang].strip() and '\n' in block[lang] for lang in ('ru','uz')), 'missing screen translation/body'
    assert block['ru']!=block['uz'], 'untranslated screen'
    if block['kind']=='practice':
        int(block['correct_answer'])
        assert all(block['hint_'+lang].strip() for lang in ('ru','uz'))
assert data['blocks'][-1]['config']['slide_type']=='summary'
assert any(b['code'] for b in data['blocks'])
assert any(b['kind']=='practice' for b in data['blocks'])
assert all(data[lang].get(field,'').strip() for lang in ('ru','uz') for field in ('title','summary','prerequisites','objectives'))
line=f"- Занятие {data['position']:02}: {data['ru']['title'].split(' · ',1)[1]} — контент готов; {len(data['blocks'])} экранов; RU/UZ заполнены; структурная проверка пройдена, общая API/UI-проверка ожидает. slug: `{data['slug']}`.\n"
if args.record:
    path=root/'docs/PROGRESS.md';text=path.read_text()
    marker=f"- Занятие {data['position']:02}:"
    if marker not in text:path.write_text('# Заполнение 16 занятий — 2026-10-26\n'+line+'\n'+text)
print(line.strip())
