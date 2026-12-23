# Note — droit de développement des ressources (loi 147/1984) : lignée, 2026-12-23

**Fait** (page `_other_taxes.qmd`, § « Later amendments », tbl-development-amendments, tbl-development-current) : douze textes
modificatifs recensés ; lus à l'image du JO : 5/1986, 231/1989, 25/1994, 4/1997, 161/2004, 146/2006, 114/2008 (art. 7), 83/2020,
31/2023 (art. 2-3), 148/2026. Captures dans `sources-mena/corpus/egypte/` : `manshurat-loi-{5-1986,231-1989,25-1994,4-1997,161-2004,146-2006,83-2020}-developpement-ar.pdf`
(manshurat.org, nodes 11818-11824 et 67489), `eta-loi-148-2026-developpement-ar.pdf` (ETA, 2026-08). Registre : `registre-developpement-2026-12-23.yml` ;
références : `scripts/references/developpement-2026-12-23.json` (8 entrées, aucun doublon avec `site/references.json`).

**Découverte** : la loi 148/2026 (JO n° 30 مكرر (أ), 28/7/2026, en vigueur 29/7/2026) remplace le pt 5 (départ : 100 £ uniforme, fin de la
modulation 100/50 £ de 2023) et le pt 19 (carrières → ciment, 35 £/t). Le sujet de la tâche (« 100/50 £ depuis 31/2023 ») était donc périmé.

**Pièges** : (1) le PDF de 31/2023 au corpus a un xref cassé (poppler échoue) : lire avec `mutool draw`. (2) Le node manshurat 11822
(« 2004 », n° 90) est un doublon de la loi 4/1997 : la loi 90/2004 n'est pas lue. (3) Le texte consolidé secondaire (lawyeregypt, ~2006)
donne billets d'avion 300/150 £ ; le dernier texte lu (25/1994) donne 150/100 £ : l'amendement intermédiaire manque.

**Requêtes** : catalogue local (corpus, registre) ; web (manshurat nodes 11817 et relations, 11818-11824, 11766, 67489 ; lawyeregypt ; aldhshan ;
youm7 ; dspace.id.com.eg 15/2023 ; qadaya). Pas de recherche dans un catalogue JO local (aucun pour l'Égypte).

## Backlog
- Loi 90/2004 (pt 5 à 50 £, pt 17 véhicules neufs) : JO vers le 22/5/2004 ; texte non lu.
- Pt 14 billets d'avion : amendement du plafond (150/100 → 300/150 £) entre 1994 et ~2006, et texte en vigueur : non établis ; texte consolidé à jour (ETA).
- Pt 17 (véhicules neufs, 114/2008 art. 7 p. 8) et pt 8 (licences) : taux non transcrits ; pts 13, 16, 20-28, 30-31 non lus ; loi 15/2023 (pt 25, 5 % téléphones) : lire au JO (reproduction secondaire seulement).
- Date d'effet de la loi 83/2020 (art. 2, p. 4-5 du fichier non lues) ; lien éventuel avec la rupture des recettes 2020/21 (à ne pas affirmer).
- Pt 9 avant 2020 (5 piastres en 1984 ; 10 piastres selon texte secondaire) : texte intermédiaire.
- Registre : fusionner le YAML ; références : fusionner le JSON ; `eg-loi-31-2023` : compléter la note (art. 2-3 lus).
