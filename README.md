# Romain Peter — site académique

https://romainpeter.github.io/

Site Quarto personnel : Publications, Thèse, Archives et English. Les publications et communications sont générées depuis leurs fichiers source ; les prépublications sont décrites dans `_preprints.qmd`.

## Modifier

- `data/publications.json` : notices publiées et à paraître.
- `data/communications.json` : communications et autres écrits.
- `index.qmd` : page Publications et ses trois onglets.
- `_preprints.qmd` : notices de prépublication.
- `these.qmd` : notice et résumé de la thèse.
- `archives.qmd` : repérages archivistiques.
- `en.qmd` : profil académique en anglais.
- `assets/theme.scss` : présentation typographique.
- `assets/header.html` et `assets/header-en.html` : présentation et navigation.

Les notices et les onglets Publications et Communications sont générés par `scripts/build_catalogue.py` avant chaque rendu.

## Construire et publier

Installer Quarto 1.11.9 et Python 3, puis lancer `quarto render`. Le workflow `.github/workflows/publish.yml` publie chaque modification de `main` sur GitHub Pages.
