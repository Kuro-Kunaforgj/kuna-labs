"""Validate the public examples and project links with the standard library."""
from pathlib import Path
import re
import sqlite3
from build import load, ROOT
from analysis.escalation import evaluate

records = load()
assert len(records) == len(set(x['id'] for x in records)) == 30
for path in [ROOT / 'README.md', *ROOT.glob('projects/*.md')]:
    for url in re.findall(r'\]\(([^)]+)\)', path.read_text(encoding='utf8')):
        if not url.startswith('https://'):
            assert (path.parent / url).is_file(), url
metrics = evaluate(1224, 509, 381, 5886)
assert metrics['reviews'] + metrics['automated'] == 8000
assert round(100 * metrics['precision'], 2) == 70.63
assert round(100 * metrics['recall'], 2) == 76.26
db = sqlite3.connect(':memory:')
db.executescript((ROOT / 'analysis/inventory.sql').read_text(encoding='utf8'))
assert db.execute('SELECT unfilled_units,variance FROM stock_review ORDER BY sku').fetchall() == [(0,0),(6,0),(0,-1)]
print('Verified 30 studies, local links, escalation metrics and stock checks.')
