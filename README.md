# Public Policy Guide — Egypt

**Site: <https://public-policy-guides.github.io/egypt/>** · part of [Public Policy Guides](https://public-policy-guides.github.io/)

An open, sourced guide to the tax and social benefit legislation of Egypt: what the law says, how it has changed, and where each rule comes from, with references to the official texts.

- **Status**: draft.
- **Read**: [English](https://public-policy-guides.github.io/egypt/).
- **Feedback**: corrections and comments are welcome as [issues](https://github.com/public-policy-guides/egypt/issues).

## العربية

<div dir="rtl">

دليل مفتوح وموثَّق للتشريع الجبائي والاجتماعي في مصر: ما ينصّ عليه القانون، وكيف تطوّر، ومن أين تأتي كلّ قاعدة، مع الإحالة إلى النصوص الرسمية. الحالة: مسودة. الموقع: <https://public-policy-guides.github.io/egypt/>. نرحّب بالتصويبات والملاحظات عبر *Issues* على GitHub.

</div>

## License

- **Code** (scripts, simulators, models): [GNU AGPL v3 or later](LICENSE). If you run a modified version as a service, you must offer its source code to its users.
- **Content** (texts, tables, series compiled for the guide): [Creative Commons Attribution-ShareAlike 4.0](LICENSE-content.txt) (CC BY-SA 4.0).
- Official texts quoted or reproduced remain subject to their own terms. To cite the guide, see [CITATION.cff](CITATION.cff).

Licence : code sous AGPL v3 ou ultérieure, contenu sous CC BY-SA 4.0.

<div dir="rtl">

الرخصة: الشيفرة البرمجية بموجب رخصة AGPL الإصدار 3 أو أي إصدار لاحق، والمحتوى بموجب رخصة CC BY-SA 4.0.

</div>

## For maintainers (notes in French)

Guide des politiques publiques — dépôt de l'**Égypte** (ébauche) : budget de l'État réalisé (lois de règlement),
subventions, dons et prestations sociales (chapitre 4 du budget), transferts monétaires Takāful et
Karāma. Bâti sur le cœur `socle-socio-fiscal` (shared core, private) ;
les sources sont inventoriées et capturées dans le dépôt `sources-mena` (registre, corpus).

### Contenu

| Élément | Rôle |
|---|---|
| `site/` | `en/<slug>/` : un volume Quarto par dispositif (`index.qmd` + chapitre `_*.qmd`, `_quarto.yml` engendré) ; `en/a-propos.qmd` (gabarit « à propos » du socle) ; `references.json` et `series_eg.py` (lecture des séries) communs |
| `data/series/` | instantanés versionnés des séries (le rendu ne lit jamais la source vive) |
| `scripts/budget_realise.py` | grandes masses réalisées, sommes contrôlées → `data/series/budget-realise.csv` |
| `scripts/references.py` | écrit `site/references.json` |
| `docs/notes/backlog.md` | reports et lacunes |

Provenance des séries (produites dans `sources-mena`) :

- `chapitre4-realise.csv` ← `sources-mena/sources/series/egypte-chapitre4-realise.csv`
  (`scripts/egypte_chapitre4.py`, البيان المالي 2015/16-2026/27) ;
- `solidarite-versements.csv` ← `egypte-mss-versements-capmas.csv` (bulletins CAPMAS) ;
- `takaful-karama-transferts.csv` ← `egypte-takaful-karama-transferts.csv` (états audités P145699) ;
- `budget-realise.csv` ← `scripts/budget_realise.py` (valeurs du registre de `sources-mena`, entrée
  « Ministère des Finances — budgets »).
- `impots-realise.csv` ← `egypte-impots-realise.csv` (البيان المالي ; 2009/10 tiré du البيان
  2011/12 depuis la 48e session, en remplacement du rapport financier mensuel de février 2012).
- `nosi-annuite-art111.csv` ← `egypte-nosi-annuite-art111.csv` (البيان المالي 2022/23-2026/27) ;
- `nosi-pensions-versees.csv` ← `egypte-nosi-pensions-capmas.csv` (bulletins CAPMAS 2022 et 2024) ;
- `chapitre4-transport-2026-27.csv` ← `egypte-chapitre4-transport-bayan-2026-27.csv` (البيان
  المالي 2026/27, tableau 7 : réalisé, budget, attendu, projet).

### Rendu

```bash
uv sync --extra site
uv run python scripts/budget_realise.py   # si les valeurs changent
uv run ppg-structure --manifest structure-en.yml --root site   # _quarto.yml des volumes + accueil
uv run ppg-assemble --manifest structure-en.yml --root site --output site/_site --optimize
uv run ppg-verify-all --manifest structure-en.yml --root site --output site/_site --golden golden/contenu.json --no-render
```

Site multi-book (manifeste `structure-en.yml`, depuis le 20/12/2026) : un volume par dispositif sous
`site/en/<slug>/`, accueil et fil d'Ariane engendrés ; les anciennes adresses du site mono-site
redirigent (`redirections:` du manifeste). Déploiement : GitHub Pages par `.github/workflows/pages.yml`
(`ppg-deploy install --manifest structure-en.yml`), cache `_freeze` non versionné ; secret `SOCLE_DEPLOY_KEY` (clé de lecture du socle).
