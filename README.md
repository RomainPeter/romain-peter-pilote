# Romain Peter — Publications et blog / labo

https://romainpeter.github.io/romain-peter-pilote/

Site Quarto minimal : deux sections principales, Publications et Blog / labo.
Publications est à la fois la page d’accueil et l’index ; elle contient deux onglets :
Publications, puis Communications et autres écrits. Pas de séparateurs, flèches,
cartes ni texte de présentation ajouté. Corps de texte : 13 px.

La thèse figure au même niveau que les autres notices, en tête des travaux datés.
Son lien ouvre le résumé HTML. Aucun PDF de la thèse ni numéro complet de revue
n’est hébergé. Les textes de communication joints sont proposés en PDF dans le
second onglet ; les fichiers issus des éditeurs restent liés à leurs pages officielles.

## Modifier

- `data/publications.json` : notices, statuts et documents associés.
- `data/communications.json` : communications et documents associés.
- `index.qmd` : page d’accueil et onglets Publications / Communications et autres écrits.
- `carnet.qmd` : section Blog / labo.
- `these.qmd` : résumé original de la thèse.
- `assets/textes/` : textes PDF sélectionnés et couverture du volume Jean Héring.
- `assets/theme.scss` : présentation typographique.
- `assets/header.html` : nom et deux liens de navigation.

Les notices et les onglets sont générés par `scripts/build_catalogue.py` avant
chaque rendu.

## Ligne éditoriale

Reprendre les textes de Romain Peter mot pour mot. Ne pas ajouter de slogans,
synthèses conceptuelles ni prose de présentation. Les ajouts nécessaires se
limitent aux libellés de navigation, aux liens documentaires et aux informations
factuelles. Conserver la thèse au même niveau visuel que les autres publications.

## Construire et publier

Installer Quarto 1.11.9 et Python 3, puis lancer `quarto preview` ou `quarto render`.
Le workflow `.github/workflows/publish.yml` publie chaque modification de `main`
sur GitHub Pages. Aucun service payant ni nom de domaine acheté n’est requis.

Pour un premier billet, copier `templates/billet.qmd.txt` dans `carnet/`, remplacer
le texte, puis ajouter son lien dans `carnet.qmd`. Les formules mathématiques
et les notes sont prises en charge par Quarto.

Les notices viennent des documents fournis. Les textes restent la propriété de
leurs auteurs ; les PDF d’éditeurs ne sont pas copiés dans le dépôt.

Publications et l’accueil sont une seule page : `index.qmd`. Ne pas créer de
page `publications.qmd`, de vue intermédiaire ou de page d’accueil distincte.
Le lien Publications doit ramener au listing depuis toute autre page.

Les liens de `assets/header.html` sont relatifs à la racine du projet Quarto
(`/index.html`, `/carnet.html`). Ne pas y préfixer le nom du dépôt : Quarto
ajuste lui-même les chemins lors du rendu pour GitHub Pages.
