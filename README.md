# Romain Peter — site pilote Quarto

Site éditorial personnel en français : présentation, recherches, thèse,
publications filtrables, communications et carnet.

## Consulter le pilote

Le dossier `apercu` livré dans l’archive contient le site déjà construit.
Pour profiter de la recherche et des scripts sans les restrictions `file://`,
ouvrez un terminal dans ce dossier et lancez :

```bash
python3 -m http.server 8000
```

Sur Windows, si `python3` n’est pas disponible, utilisez `py -m http.server 8000`.
Ouvrez ensuite http://localhost:8000.

## Installer et travailler

1. Installer Quarto : https://quarto.org/docs/get-started/
2. Ouvrir un terminal à la racine du projet.
3. Lancer :

```bash
quarto preview
```

Quarto 1.11.9 a été utilisé pour construire cette version. Le générateur de
bibliographie requiert Python 3, sans paquet supplémentaire.

## Modifier le contenu

- `index.qmd` : accueil et présentation courte.
- `recherches.qmd` : axes de recherche.
- `these.qmd` : résumé complet de la thèse.
- `a-propos.qmd` : présentation biographique.
- `data/publications.json` : bibliographie et statuts.
- `data/communications.json` : interventions scientifiques.
- `carnet.qmd` : accueil du carnet.
- `assets/theme.scss` : apparence du site.

Le catalogue public, la sélection de l’accueil, les communications et le
fichier BibTeX sont reconstruits automatiquement avant chaque rendu depuis
les fichiers JSON. Les fichiers `_catalogue.qmd`, `_selected-publications.qmd`
et `_communications.qmd` sont générés : ne pas les modifier directement.

Les 13 publications parues, 2 travaux en cours et 19 communications proviennent
du PDF fourni par Romain Peter. Les DOI présents dans le document ont été
transformés en liens ; aucun DOI absent n’a été inventé. Les notices n’ont pas
fait l’objet d’une vérification bibliographique externe. Le résumé de thèse
est repris du document source ; les pages de présentation en proposent une
synthèse éditoriale. Le rattachement au CRePhAC est présenté comme le cadre de
préparation de la thèse et non comme une nouvelle affiliation postdoctorale.

### Ajouter un billet

1. Copier `templates/billet.qmd.txt` vers `carnet/mon-premier-billet.qmd`.
2. Modifier titre, date, description et texte.
3. Ajouter un lien dans `carnet.qmd`, puis lancer `quarto preview`.

Quand plusieurs billets seront disponibles, la page Carnet pourra devenir
une liste automatique avec catégories et flux RSS. Aucun billet fictif n’a
été publié pour remplir cette première version.

Les fichiers du sous-dossier `carnet/` utilisent une inclusion de script
relative adaptée, déclarée dans `carnet/_metadata.yml`.

## Publier sur GitHub Pages

Le workflow `.github/workflows/publish.yml` construit et déploie le site à
chaque modification de `main`.

1. Créer un dépôt GitHub public pour bénéficier de GitHub Pages gratuit.
2. Y placer le contenu de ce projet **sans le dossier `apercu/`**.
3. Dans **Settings → Pages → Build and deployment**, choisir **GitHub Actions**.
4. Lancer le workflow « Publier le site Quarto » depuis l’onglet Actions,
   ou pousser une modification dans `main`.
5. Vérifier la réussite du workflow et l’URL affichée dans le déploiement.

```bash
git init -b main
git add .
git commit -m "Créer le site pilote Quarto de Romain Peter"
git remote add origin https://github.com/VOTRE-COMPTE/VOTRE-DEPOT.git
git push -u origin main
```

Le site fonctionne avec un chemin de projet, par exemple
`https://romainpeter.github.io/romain-peter-pilote/` : les liens internes
utilisent des chemins relatifs. Aucun domaine payant n’est nécessaire.

Après avoir fixé l’adresse définitive, renseigner `website.site-url` dans
`_quarto.yml` pour obtenir les URL canoniques et le plan du site.

## Périmètre et droits

Pas de dépendance à un service payant, pas de compte lecteur, pas de traceur
ajouté et pas de formulaire qui collecte des données. Les polices sont les
polices système. La recherche est celle de Quarto, exécutée dans le navigateur.

Les textes et documents de recherche restent la propriété de leurs auteurs.
Aucune licence ouverte n’est attribuée aux publications sans décision de
l’auteur et vérification des droits des éditeurs. Le projet publie uniquement des notices et des pages web. Aucun PDF du
document source ni de la thèse n’est mis en ligne.

