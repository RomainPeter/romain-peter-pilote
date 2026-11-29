# Romain Peter — Publications et blog / labo

https://romainpeter.github.io/romain-peter-pilote/

Site Quarto minimal : exactement deux sections, Publications (l’index) et Blog / labo, sans séparateurs, flèches, cartes,
images, filtres ni texte de présentation ajouté. Corps de texte : 13 px.
La thèse est une notice du même listing que les articles et chapitres ; son
lien ouvre le résumé HTML. Aucun PDF n’est publié.

## Modifier

- `data/publications.json` : notices et liens, dont la thèse.
- `index.qmd` : unique page Publications, également index et page d’accueil du site.
- `carnet.qmd` : section Blog / labo.
- `these.qmd` : résumé original de la thèse.
- `assets/theme.scss` : présentation typographique.
- `assets/header.html` : nom et deux liens de navigation.

Les notices sont générées par `scripts/build_catalogue.py` avant chaque rendu.
Les anciennes pages de présentation et communications restent dans les sources
mais ne sont plus construites ni affichées dans la navigation.

## Ligne éditoriale

Reprendre les textes de Romain Peter mot pour mot. Ne pas ajouter de slogans,
synthèses conceptuelles ni prose de présentation. Les ajouts nécessaires se
limitent aux libellés de navigation et aux informations factuelles.
Conserver la thèse au même niveau visuel que les autres publications.

## Construire et publier

Installer Quarto 1.11.9 et Python 3, puis lancer `quarto preview` ou `quarto render`.
Le workflow `.github/workflows/publish.yml` publie chaque modification de `main`
sur GitHub Pages. Aucun service payant ni nom de domaine acheté n’est requis.

Pour un premier billet, copier `templates/billet.qmd.txt` dans `carnet/`, remplacer
le texte, puis ajouter son lien dans `carnet.qmd`. Les formules mathématiques
et les notes sont prises en charge par Quarto.

Les notices viennent du document de présentation fourni. Les statuts des travaux
en cours sont ceux de ce document ; aucune vérification bibliographique externe
n’est supposée. Les textes restent la propriété de leurs auteurs.

Publications et l’accueil sont une seule page : `index.qmd`. Ne pas créer de
page `publications.qmd`, de vue intermédiaire ou de page d’accueil distincte.
Le lien Publications doit ramener au listing depuis toute autre page.

Les liens de `assets/header.html` sont relatifs à la racine du projet Quarto
(`/index.html`, `/carnet.html`). Ne pas y préfixer le nom du dépôt : Quarto
ajuste lui-même les chemins lors du rendu pour GitHub Pages.
