"""Build the minimal bibliography from the author's source notices."""
from html import escape
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
items = json.loads((ROOT / 'data/publications.json').read_text())
ordered = sorted(items, key=lambda item: (item.get('group_year') or item.get('year') or 0, -item.get('order', 10)), reverse=True)


def render_piece(source, item):
    """Escape text and mark bibliographic italic spans without altering wording."""
    ranges = []
    for term in item.get('italics', []):
        start = 0
        while True:
            pos = source.find(term, start)
            if pos < 0:
                break
            ranges.append((pos, pos + len(term)))
            start = pos + len(term)
    boundaries = {0, len(source)}
    for start, end in ranges:
        boundaries.update((start, end))
    points = sorted(boundaries)
    rendered = []
    for start, end in zip(points, points[1:]):
        segment = escape(source[start:end])
        if any(a <= start and end <= b for a, b in ranges):
            segment = '<em>' + segment + '</em>'
        rendered.append(segment)
    return ''.join(rendered)


groups = {}
for item in ordered:
    group_year = item.get('group_year') or item.get('year')
    groups.setdefault(group_year, []).append(item)

rows = []
for group_year, group_items in groups.items():
    entries = []
    for item in group_items:
        citation = item['citation'].removeprefix('Peter, Romain, ')
        title = item['title']
        title_start = citation.find(title)
        if title_start < 0:
            raise ValueError(f"Titre absent de la notice : {item['id']}")
        title_end = title_start + len(title)
        before, title_text, after = citation[:title_start], citation[title_start:title_end], citation[title_end:]
        url = item.get('url') or ('https://doi.org/' + item['doi'] if item.get('doi') else None)
        rendered_title = render_piece(title_text, item)
        if url:
            rendered_title = '<a href="' + escape(url, quote=True) + '">' + rendered_title + '</a>'
        text = '<span class="pub-details">' + render_piece(before, item) + '</span>'
        text += '<span class="pub-title">' + rendered_title + '</span>'
        text += '<span class="pub-details">' + render_piece(after, item) + '</span>'
        label = ' aria-label="' + escape(item['kind'], quote=True) + '"'
        entries.append('<article class="publication" id="' + escape(item['id']) + '"' + label + '><p>' + text + '</p></article>')
    year = escape(str(group_year)) if group_year else ''
    rows.append('<section class="publication-year" aria-label="' + year + '"><span class="year">' + year + '</span><div class="year-publications">' + ''.join(entries) + '</div></section>')
(ROOT / '_catalogue.qmd').write_text('```{=html}\n<div class="publication-list">\n' + '\n'.join(rows) + '\n</div>\n```\n')

def bib(value):
    return str(value).replace('&',r'\&').replace('%',r'\%')


records = []
for item in items:
    fields = {'author':'Peter, Romain','title':item['title'],'note':item['citation']}
    if item.get('year'):
        fields['year'] = str(item['year'])
    if item.get('doi'):
        fields['doi'] = item['doi']
    records.append('@misc{peter-' + item['id'] + ',\n' + ',\n'.join('  ' + k + ' = {' + bib(v) + '}' for k, v in fields.items()) + '\n}')
(ROOT / 'assets/publications.bib').write_text('\n\n'.join(records) + '\n')
print(f'{len(items)} notices, dont une thèse ; références originales conservées.')
