# Consignes pour les agents

Repères socio-fiscaux de l'Égypte, sur le socle `socle-socio-fiscal`. Conventions du socle :
`../../socle-socio-fiscal/docs/conventions/` (rédiger-un-chapitre-court, sources-citations-datation).

- **Toujours `uv run`**. Site **multi-book** (`structure-en.yml`) : chapitres dans `site/en/<slug>/_*.qmd`,
  `_quarto.yml` et accueil engendrés par `uv run ppg-structure --manifest structure-en.yml --root site` (ne pas
  les éditer) ; rendu `uv run ppg-assemble --manifest structure-en.yml --root site --output site/_site --optimize`.
  Renvoi vers un autre volume : lien `[titre](../<slug>/_<fichier>.html#sec-…)`, pas `@sec-…`.
- **Site en anglais** (« Egypt Tax-Benefit Guide », comme `jordan-tax-benefit-guide`) : pages
  rédigées en anglais, nombres à l'anglaise (1,234.5), glossaire lu dans les blocs `en:` de
  `glossaire.yml`, style de citation du socle (`socle:guide`, défaut anglais). Ancres `#g-…` inchangées ;
  anciennes adresses du site mono-site redirigées (`redirections:` du manifeste). Commentaires `<!-- TODO -->` en français.
- **Sources** : registre et corpus dans `${POLICY_GUIDES_SOURCES}/mena` (`sources/registre.yml`, `corpus/egypte/`).
  Une valeur n'entre dans une page que si elle est `verifie` au registre ; un texte lu seulement
  sur reproduction est dit tel ; aucun barème publié sans la *Gazette*.
- **Séries** : instantanés dans `data/series/`, recopiés de `sources-mena/sources/series/` ; la
  cellule de page ne calcule rien d'autre que des regroupements et des parts (`site/series_eg.py`).
- **Publié** : ni nom de fichier interne, ni récit de recherche (`ppg-check-jargon`), ni modèle
  OpenFisca (`ppg-check-model`) ; manques en `<!-- TODO (rôle) : … -->`.
- **Backlog** : `docs/notes/backlog.md`, tenu dans le même changement que les pages.
- **Ne committe pas** sans relecture humaine, sauf consigne explicite.
