"""Shared helpers for the 2026-11-14 OOP revision (lessons 02–05; lesson 01 has its own module).

revise() keeps every code example of the source lesson unchanged and only replaces texts,
removes listed blocks, drops PDF page markers and attaches new visuals (config oop_visual).
"""
from copy import deepcopy
from .common import block

P = '\n\n'.join


def revise(old_blocks, texts, drop=(), visuals=None, extra=()):
    """texts: key -> (ru, uz) or (ru, uz, code_after). visuals: key -> oop_visual id."""
    visuals = visuals or {}
    result = []
    for old in old_blocks:
        key = old['key']
        if key in drop:
            continue
        item = deepcopy(old)
        # task links of old summaries pointed at homework; class practice now has its own link
        for k in ('pdf_page', 'diagram', 'table', 'task_slug'):
            item['config'].pop(k, None)
        if key in texts:
            ru, uz, *rest = texts[key]
            item['ru'], item['uz'] = ru, uz
            if rest and item['code']:
                item['config']['code_after'] = rest[0]
        if key in visuals:
            item['config']['oop_visual'] = visuals[key]
        result.append(item)
    missing = [k for k in list(texts) + list(visuals) if k not in {b['key'] for b in old_blocks}]
    if missing:
        raise ValueError(f'Unknown block keys: {missing}')
    result.extend(extra)
    return result


def class_tasks_block(slug, items_ru, items_uz):
    item = block('class-tasks', 'theory',
                 P(['Задачи на уроке', 'Решаем вместе в классе:'] + items_ru + ['Домашние задачи другие — они в разделе «Задачи».']),
                 P(['Darsdagi masalalar', 'Sinfda birga yechamiz:'] + items_uz + ['Uy vazifalari boshqa — ular «Masalalar» bo‘limida.']))
    item['config'].update(practice_tab=True, task_slug=slug)
    return item


def task(key, title, ru, uz, check, solution, output, hint=('', ''), source='', starter=''):
    """solution must be runnable as is (class + check) — it is the teacher's answer."""
    return dict(key=key, title=title, ru=ru, uz=uz, hint=hint, check=check, source=source,
                starter=starter, solution=solution, output=output)


def collection_blocks(tasks):
    result = []
    for t in tasks:
        result.append(block(t['key'] + '-instructions', 'theory', t['title'][0] + '\n\n' + t['ru'], t['title'][1] + '\n\n' + t['uz'],
                            hint_ru=t['hint'][0], hint_uz=t['hint'][1], output=t['output']))
        if t.get('source'):
            result.append(block(t['key'] + '-source', 'code', 'Код из задания', 'Masala kodi', code=t['source']))
        if t.get('check'):
            result.append(block(t['key'] + '-check', 'code', 'Проверь себя', 'O‘zingizni tekshiring', code=t['check']))
        result.append(block(t['key'] + '-starter', 'code', 'Ваш Python', 'Sizning Python', code=t['starter']))
    return result
