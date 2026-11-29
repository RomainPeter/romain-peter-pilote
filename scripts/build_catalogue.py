"""Build the minimal bibliography from the author's source notices."""
from pathlib import Path
from html import escape
import json

ROOT = Path(__file__).resolve().parents[1]
items = json.loads((ROOT / 'data/publications.json').read_text())
ordered = sorted(items, key=lambda item: item['year'] or 0, reverse=True)
rows = []
for item in ordered:
    citation = item['citation'].removeprefix('Peter, Romain, ')
    text = escape(citation)
    url = item.get('url') or ('https://doi.org/' + item['doi'] if item.get('doi') else None)
    if url:
        title = escape(item['title'])
        text = text.replace(title, '<a href="' + escape(url, quote=True) + '">' + title + '</a>', 1)
    year = str(item['year']) if item.get('year') else ''
    label = ' aria-label="' + escape(item['kind'], quote=True) + '"'
    rows.append('<article class="publication" id="' + escape(item['id']) + '"' + label + '><span class="year">' + year + '</span><p>' + text + '</p></article>')
(ROOT / '_catalogue.qmd').write_text('```{=html}\n<div class="publication-list">\n' + '\n'.join(rows) + '\n</div>\n```\n')

def bib(value):
    return str(value).replace('&',r'\&').replace('%',r'\%')

records = []
for item in items:
    fields = {'author':'Peter, Romain','title':item['title'],'note':item['citation']}
    if item.get('year'): fields['year']=str(item['year'])
    if item.get('doi'): fields['doi']=item['doi']
    records.append('@misc{peter-'+item['id']+',\n'+',\n'.join('  '+k+' = {'+bib(v)+'}' for k,v in fields.items())+'\n}')
(ROOT / 'assets/publications.bib').write_text('\n\n'.join(records)+'\n')
print(f'{len(items)} notices, dont une thèse ; références originales conservées.')
