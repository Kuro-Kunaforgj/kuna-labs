"""Build Markdown project pages and a standalone offline directory."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ROOMS = {'data': 'Data Intelligence', 'automation': 'Automation Hub',
         'software': 'Software Studio', 'robotics': 'Robotics Lab'}
EXAMPLES = {'zomato': 'analysis/orders.py', 'customer-escalation': 'analysis/escalation.py',
            'inventory-analytics': 'analysis/inventory.sql'}


def load():
    records = [json.loads(line) for line in (ROOT / 'catalog.txt').read_text(encoding='utf8').splitlines()]
    slugs = set()
    for s in records:
        slug = s['slug']
        if not re.fullmatch('[a-z0-9-]+', slug) or slug in slugs:
            raise ValueError(slug)
        slugs.add(slug)
        s['room'] = ROOMS[s['room']]
    return records


def page(s):
    d = s['study']
    result = [f"# {s['title']}", f"{s['role']} · {s['tools']}", f"**{s['headline']}**",
              '## '+s['question'], s['approach'], '## Result', s['outcome']]
    if s['id'] in EXAMPLES:
        path = EXAMPLES[s['id']]
        result.append(f"[Read the runnable example](../{path})")
    for title, text in s['sections']:
        result.extend(['## '+title, text])
    result.extend(['## '+d['title'], d['intro']])
    if d.get('plot'):
        label, unit, values = d['plot']
        rows = ['| Measure | '+label+' |', '| --- | ---: |']
        for k, n in values:
            val = f'{n:,}%' if unit=='%' else f'{unit}{n:,}'
            rows.append(f'| {k} | {val} |')
        result.append('\n'.join(rows))
    for name, metric, text, note in d['items']:
        result.extend(['### '+name, '**'+metric+'**', text, '> '+note])
    result.extend(['## Next check',d['decision'],'## Evidence and scope',d['source'],'[All projects](../README.md)'])
    return '\n\n'.join(result)+'\n'


def build():
    records = load()
    directory = ROOT / 'projects'
    directory.mkdir(exist_ok=True)
    intro = (ROOT / 'intro.md').read_text(encoding='utf8').strip()
    index = [intro, f'## {len(records)} project studies']
    for room in ROOMS.values():
        index.append('### '+room)
        table = ['| Project | Evidence | Scope |','| --- | --- | --- |']
        for s in records:
            if s['room'] != room:
                continue
            path = 'projects/'+s['slug']+'.md'
            (ROOT / path).write_text(page(s),encoding='utf8')
            table.append(f"| [{s['title']}]({path}) | {s['headline']} | {s['role']} |")
        index.append('\n'.join(table))
    (ROOT / 'README.md').write_text('\n\n'.join(index)+'\n',encoding='utf8')
    template = (ROOT / 'layout.html').read_text(encoding='utf8')
    data = json.dumps(records,ensure_ascii=False).replace('<',r'\u003c')
    (ROOT / 'index.html').write_text(template.replace('/*DATA*/[]',data),encoding='utf8')


if __name__ == '__main__':
    build()
