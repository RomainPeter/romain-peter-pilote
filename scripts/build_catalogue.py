"""Generate Quarto fragments and BibTeX from the editable source catalogues.

No third-party Python dependencies. The JSON files remain the single source of
truth; running `quarto render` rebuilds the public catalogue automatically.
"""
from pathlib import Path
from html import escape
import json
import re

ROOT = Path(__file__).resolve().parents[1]
PUBLICATIONS = json.loads((ROOT / 'data/publications.json').read_text())
COMMUNICATIONS = json.loads((ROOT / 'data/communications.json').read_text())
THEMES = {'maths': 'Philosophie des mathématiques', 'phenomenologie': 'Phénoménologie', 'litterature': 'Littérature'}
STATUSES = {'paru': 'Paru', 'a-paraitre': 'À paraître · accepté', 'preparation': 'En préparation'}

def e(value):
    return escape(str(value), quote=True)

def html_block(content):
    return '```{=html}\n' + content + '\n```\n'

def publication_card(item):
    venue = item['venue']
    # Keep the original full citation in the expandable reference. Avoid showing
    # an elapsed submission deadline as a current announcement in the main card.
    if item['status'] == 'preparation':
        venue = 'Revue de synthèse, numéro thématique consacré au « platonisme dynamique en philosophie des mathématiques ». Titre provisoire ; contribution en préparation selon le document source.'
    elif item['status'] == 'a-paraitre':
        venue = 'Dans Inga Römer et Édouard Mehl (dir.), Le tournant phénoménologique de la philosophie française. Lectures critiques des Méditations cartésiennes, Paris, Presses universitaires de France, coll. « Épiméthée ». Chapitre accepté par les responsables scientifiques du volume, en cours de traitement éditorial chez PUF selon le document source.'
    venue = re.sub(r'\s*DOI\s*:\s*\S+\.?', '', venue).strip()
    year = str(item['year']) if item['year'] else 'Travail en cours'
    doi_link = f'<a class="text-link" href="https://doi.org/{e(item["doi"])}" target="_blank" rel="noopener">Lire sur le site de la revue →</a>' if item['doi'] else ''
    return f'''<article class="publication" id="{e(item['id'])}" data-publication data-theme="{e(item['theme'])}" data-status="{e(item['status'])}">
<div class="pub-meta"><span>{e(year)}</span><span aria-hidden="true">/</span><span>{e(item['kind'])}</span><span aria-hidden="true">/</span><span>{e(THEMES[item['theme']])}</span><span class="pub-status">{e(STATUSES[item['status']])}</span></div>
<h2>{e(item['title'])}</h2>
<div class="pub-venue">{e(venue)}</div>
<div class="pub-tools">{doi_link}
<details class="citation-details"><summary>Référence complète</summary><p class="citation-text" id="citation-{e(item['id'])}">{e(item['citation'])}</p><button class="copy-button" type="button" data-copy-citation="citation-{e(item['id'])}" hidden>Copier la référence</button></details>
</div></article>'''

controls = '''<div class="catalogue-controls" data-filter-controls hidden>
<div class="filter-field"><label for="publication-search">Chercher dans les références</label><input id="publication-search" type="search" placeholder="Auteur, titre, revue…" autocomplete="off"></div>
<div class="filter-field"><label for="publication-theme">Domaine</label><select id="publication-theme"><option value="">Tous les domaines</option><option value="maths">Philosophie des mathématiques</option><option value="phenomenologie">Phénoménologie</option><option value="litterature">Littérature</option></select></div>
<div class="filter-field"><label for="publication-status">Statut</label><select id="publication-status"><option value="">Tous les statuts</option><option value="paru">Parus</option><option value="a-paraitre">À paraître · acceptés</option><option value="preparation">En préparation</option></select></div>
</div>
<div class="catalogue-feedback" data-filter-controls hidden><span id="publication-count" role="status" aria-live="polite"></span><button id="publication-reset" class="reset-button" type="button">Réinitialiser les filtres</button></div>'''
ordered = sorted(PUBLICATIONS, key=lambda p: (p['year'] or 0), reverse=True)
(ROOT/'_catalogue.qmd').write_text(html_block(controls + '<div data-catalogue>\n' + '\n'.join(publication_card(p) for p in ordered) + '</div>\n<p id="publication-empty" hidden>Aucune référence ne correspond à cette recherche. Essayez un autre terme ou réinitialisez les filtres.</p>'))

selection=[]
for pid in ['publication-01','publication-03','publication-04']:
    p = next(p for p in PUBLICATIONS if p['id']==pid)
    venue = re.sub(r'\s*DOI\s*:\s*\S+\.?', '', p['venue']).strip()
    selection.append(f'''<article class="selected-pub"><div class="pub-year">{p['year']}</div><div><h3><a href="publications.html#{p['id']}">{e(p['title'])}</a></h3><div class="pub-venue">{e(venue)}</div></div><a class="pub-arrow" href="publications.html#{p['id']}" aria-label="Voir la référence : {e(p['title'])}">→</a></article>''')
(ROOT/'_selected-publications.qmd').write_text(html_block('\n'.join(selection)))

groups={}
for c in COMMUNICATIONS:
    years=re.findall(r'\b20\d{2}\b',c['citation'])
    year=int(years[-1])
    groups.setdefault(year,[]).append(c)
parts=[]
for year in sorted(groups,reverse=True):
    parts.append(f'## {year}\n')
    for c in groups[year]:
        # An animation is a distinct activity and stays recognizable as such.
        prefix = 'Animation de la table ronde · ' if 'animation de la table ronde' in c['citation'] else ''
        parts.append(html_block(f'<article class="communication" id="{e(c["id"])}"><h3>{e(prefix+c["title"])}</h3><p>{e(c["venue"])}</p></article>'))
(ROOT/'_communications.qmd').write_text('\n'.join(parts))

def bib(value):
    return str(value).replace('\\', '\\textbackslash{}').replace('{','\\{').replace('}','\\}').replace('&',r'\&').replace('%',r'\%')

# Minimal, faithful records: do not invent journal metadata not separated in
# the supplied bibliography. Full original notices are preserved in `note`.
records=[]
for p in PUBLICATIONS:
    fields = {'author': 'Peter, Romain', 'title': p['title'], 'note': p['citation']}
    if p['year']: fields['year']=str(p['year'])
    if p['doi']: fields.update(doi=p['doi'],url='https://doi.org/'+p['doi'])
    records.append('@misc{peter-'+p['id']+',\n'+',\n'.join('  '+k+' = {'+bib(v)+'}' for k,v in fields.items())+'\n}')
(ROOT/'assets/publications.bib').write_text('\n\n'.join(records)+'\n')
print(f'Catalogue: {len(PUBLICATIONS)} references, {len(COMMUNICATIONS)} communications.')

