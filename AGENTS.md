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
- **Sources** : registre et corpus dans `${POLICY_GUIDES_SOURCES}/egypt` (`sources/registre.yml`, clé `egypte` ;
  `corpus/<producteur>/`, producteur = auteur du document ; catalogue `corpus/provenance.csv`). Ancien emplacement
  (`mena`, bloc `egypte`, `corpus/egypte/`) gardé en place jusqu'à son retrait (INF-22) : ne plus y écrire.
  Une valeur n'entre dans une page que si elle est `verifie` au registre ; un texte lu seulement
  sur reproduction est dit tel ; aucun barème publié sans la *Gazette*.
- **Séries** : instantanés dans `data/series/`, recopiés de `policy-guides-sources/egypt/sources/series/` ; la
  cellule de page ne calcule rien d'autre que des regroupements et des parts (`site/series_eg.py`).
- **Publié** : ni nom de fichier interne, ni récit de recherche (`ppg-check-jargon`), ni modèle
  OpenFisca (`ppg-check-model`) ; manques en `<!-- TODO (rôle) : … -->`.
- **Backlog** : `docs/notes/backlog.md`, tenu dans le même changement que les pages.
- **Commits, push, PR et fusion** : autorisés en mode autonome (consignes utilisateur, 2026-12-24) ; choix de fond notés au relais.
- **Mode par défaut pour enrichir le guide** (consigne du 2026-12-23) : handoff et autonomie maximale
  (règle « Mode handoff autonome » des consignes utilisateur) ; travail délégué à des sous-agents
  bornés, aux fichiers disjoints (une page ou un volume chacun ; registre et références en fragments
  `docs/notes/` / `scripts/references/<lot>.json`, fusionnés par la session principale) ; **questions
  rassemblées à la fin**, chacune avec options, avantages, inconvénients et recommandation.
