# Consignes pour les agents

Guide socio-fiscal de l'Égypte, sur `core`. Ce que core porte (agents, commandes, conventions) n'est pas répété ici :
`../core/docs/conventions/core-et-surcharges.md` (générique dans core, particulier au pays, tout surchargeable) ; autres
conventions dans `../core/docs/conventions/` (rédiger-un-chapitre-court, sources-citations-datation).

- **Toujours `uv run`**. Site **multi-book** (`structure-en.yml`) : chapitres dans `site/en/<slug>/_*.qmd`,
  `_quarto.yml` et accueil engendrés par `uv run ppg-structure --manifest structure-en.yml --root site` (ne pas
  les éditer) ; rendu `uv run ppg-assemble --manifest structure-en.yml --root site --output site/_site --optimize`.
  Renvoi vers un autre volume : lien `[titre](../<slug>/_<fichier>.html#sec-…)`, pas `@sec-…`.
- **Site en anglais** (« Public Policy Guide — Egypt », titre de l'accueil, même forme que les autres guides) : pages
  rédigées en anglais, nombres à l'anglaise (1,234.5), glossaire lu dans les blocs `en:` de
  `glossaire.yml`, style de citation du socle (`socle:guide`, défaut anglais). Ancres `#g-…` inchangées ;
  anciennes adresses du site mono-site redirigées (`redirections:` du manifeste). Commentaires `<!-- TODO -->` en français.
- **Sources** : registre et corpus dans `${POLICY_GUIDES_SOURCES}/egypt` (`sources/registre.yml`, clé `egypte` ;
  `corpus/<producteur>/`, producteur = auteur du document ; catalogue `corpus/provenance.csv`). Ancien emplacement
  (`mena`, bloc `egypte`) : registre gardé pour l'historique, `corpus/egypte/` supprimé le 29/12 (Q336 a). Journaux
  officiels dans `corpus/official-gazettes/`, presse dans `corpus/press/` (Q208) ; `corpus/jo/` supprimé le 29/12
  (Q336 a) ; `corpus/presse/` gardé jusqu'à son retrait : ne plus y écrire.
  Une valeur n'entre dans une page que si elle est `verifie` au registre ; un texte lu seulement
  sur reproduction est dit tel ; aucun barème publié sans la *Gazette*.
- **Séries** : instantanés dans `data/series/`, recopiés de `policy-guides-sources/egypt/sources/series/` ; la
  cellule de page ne calcule rien d'autre que des regroupements et des parts (`site/series_eg.py`).
- **Publié** : ni nom de fichier interne, ni récit de recherche (`ppg-check-jargon`), ni modèle
  OpenFisca (`ppg-check-model`) ; manques en `<!-- TODO (rôle) : … -->`.
- **Backlog** : `docs/notes/backlog.md`, tenu dans le même changement que les pages.
- **Autonomie, délégation, questions à l'auteur** : consignes générales (`~/.pi/agent/AGENTS.md`) et conventions du
  socle (`../core/docs/conventions/`) ; particularité du pays : sous-agents aux fichiers disjoints (une page ou un
  volume chacun ; registre et références en fragments `docs/notes/` / `scripts/references/<lot>.json`, fusionnés par
  la session principale).
