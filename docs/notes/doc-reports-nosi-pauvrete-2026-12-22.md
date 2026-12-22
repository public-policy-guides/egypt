# Documentation — comptes NOSI 2020/21-2024/25 et pauvreté HIECS (reprise du 2026-12-22)

Passe documentaire (budget 40 min). Complète `doc-nosi-hiecs.md` ; ni registre, ni pages, ni backlog modifiés.
`SM` = `/home/benjello/projets/sources-mena`. Statuts : **OFF-FAC** = document officiel national lu sur l'image du PDF ; **OFF-TXT** = officiel, couche texte ;
**ORG-NOSI** = tableau d'une organisation internationale (ESCWA) dont la source déclarée est « données fournies par la NOSI » (pas un document NOSI) ; **PRESSE** = non publiable ; **INDÉCIDABLE**.

## Étape 0 — carte des sources
Corpus local relu : `doc-nosi-hiecs.md`, `SM/corpus/egypte/` (bulletins CAPMAS services sociaux, bayan maly). Aucun rapport NOSI ni aucun rapport HIECS n'y figurait. `SM/scripts/capmas.py` et `capturer.sh` existent (le site CAPMAS est une application JavaScript ; **l'API `https://www.capmas.gov.eg:8080` donne les PDF** : `api/Publication/SearchPublicationDetail?PublicationId=8&Year=<année>`, publication 8 = بحث الدخل والإنفاق ; fichiers sous `https://www.capmas.gov.eg:8080/Publication/Pdf/<uuid>.pdf`).

## Fichiers ajoutés au corpus (`SM/corpus/egypte/`, via `capturer.sh`, date 2026-12-22)

| Fichier | URL d'origine | sha256 |
|:--|:--|:--|
| `capmas-hiecs-resultats-2023-24-ar.pdf` (25 p., présentation du 21/12/2026) | https://www.capmas.gov.eg:8080/Publication/Pdf/ae81c854-1f1f-4f85-a80b-fc423137bf8f.pdf | cb7f5234919d433138cbb9ade1465ce7cbf1f177070f81d1f54a5f753a291885 |
| `capmas-hiecs-note-explicative-2023-24-ar.pdf` (3 p.) | …/Pdf/f1bb1f8e-bd6e-4e1d-94f4-506997975718.pdf | 8754fea4138673b71f9471ae48e28ef6b322b3166c5bc99b90c3974915ed4470 |
| `capmas-hiecs-indicateurs-pauvrete-2019-20-ar.pdf` (7 p., « مؤشرات الفقر », déc. 2020) | …/Pdf/1aec8e0e-b8fc-481a-8a57-c7940fa10299.pdf | 75218d8ca99890f3a4da04d67d5cf5b3a1d226dedd1199a5c1d9c0f48c84ff35 |
| `capmas-hiecs-indicateurs-subventions-2019-20-ar.pdf` (7 p., « مؤشرات منظومة الدعم ») | …/Pdf/cb6e527b-f00e-4cf6-9c6c-6b2b9fcce9c0.pdf | 798eab190523d9b6e0c1a958869ab4a6b2dd73991704ada43c0c9f90c4b0d784 |
| `capmas-hiecs-pauvrete-multidimensionnelle-2021-22-ar.pdf` (10 p., publié 15/11/2024) — **non lu** (aucun taux monétaire attendu) | …/Pdf/b2e140a8-a8d9-440b-a273-c563a3bf1a40.pdf | 3a20874b7e7aa443ff6c1b28de1f751d05b60f71828f0d902b9443a1f9125ea9 |
| `escwa-social-protection-egypt-national-review-2025-en.pdf` (133 p.) | https://socialprotection.org/sites/default/files/publications_files/comprehensive-national-review-system-reforms-egypt-edition-1-english.pdf | 0b299503633fb493ac307cc5896d255c876aa5e9f42e32b70053113e67140f16 |

(Les quatre fichiers de la publication 8, année 2020 : volumes I-V et « مؤشرات الدخل والإنفاق » existent aussi, non téléchargés. Volumes 2023/24 : I-V, non téléchargés.)

---
# B — Pauvreté (CAPMAS, HIECS)

## B1. Taux de pauvreté monétaire — **vérifié sur document CAPMAS**

| Enquête | Valeur | Statut | Source (fichier, page) |
|:--|--:|:--|:--|
| 2019/20 | **29,7 %** (graphique : 29,74) ; pauvreté extrême **4,5 %** ; 2017/18 : 32,5 % | OFF-FAC | `capmas-hiecs-indicateurs-pauvrete-2019-20-ar.pdf`, p. 5 (graphiques « تطور نسبة الفقراء » 1999/2000-2019/20 et pauvreté extrême) |
| 2021/22 | **33,5 %** | OFF-TXT | `capmas-hiecs-resultats-2023-24-ar.pdf`, p. 15 (graphique : 33,5 / 36,6) ; `…note-explicative…`, p. 1 |
| 2023/24 | **36,6 %** ; sans l'ensemble des subventions : **46,9 %** (écart 10,3 points ; « environ 10 points » dans la note) | OFF-TXT | résultats p. 15 et p. 18 ; note p. 1 |
| Pauvreté multidimensionnelle (méthode nationale, 7 dimensions, 19 indicateurs) | 21,3 % (2021/22) ; 23,8 % (2023/24) | OFF-TXT | note p. 1 ; résultats |
| Par taille de ménage 2023/24 | 8,4 % (1-3 pers.) ; 26,6 % (4-5) ; 45,9 % (6-7) ; 77,4 % (9 et plus) | OFF-TXT | note p. 2 |
| Part des bénéficiaires de Takaful et Karama parmi les plus pauvres | environ 70 % | OFF-TXT | note p. 3 ; résultats p. 24 |

Contexte officiel : collecte d'octobre 2023 à novembre 2024, échantillon de 27 000 ménages (résultats p. 5) ; inflation annuelle de pointe 40,3 % en septembre 2023 (note p. 2). Prochaine enquête (2025/26) : résultats attendus au second semestre 2027 (note p. 2). Annonce : 21/12/2026.
Anomalie de forme : la diapositive p. 15 écrit « 2021/2020 » dans son texte alors que le graphique et la note disent 2021/22 ; retenir 2021/22.

## B2. Ligne de pauvreté (خط الفقر), EGP par personne et par an — **vérifié**

**2023/24** (`…resultats-2023-24-ar.pdf`, p. 16 ; OFF-TXT) :

| Région | Ligne totale | Ligne extrême |
|:--|--:|--:|
| Gouvernorats urbains | 27 246 | 18 203 |
| Basse-Égypte, urbain | 25 523 | 17 172 |
| Basse-Égypte, rural | 25 878 | 17 918 |
| Haute-Égypte, urbain | 25 611 | 17 049 |
| Haute-Égypte, rural | 25 621 | 17 544 |
| Frontières, urbain | 27 570 | 18 753 |
| Frontières, rural | 28 466 | 19 408 |

Le document ne donne **pas** de ligne nationale moyenne 2023/24 ni de montant mensuel (la presse l'a calculé : 2 127-2 372 EGP/mois = 25 523/12 et 28 466/12 ; recalcul : 2 126,9 et 2 372,2 ✓). Ces valeurs mensuelles sont un calcul, pas une publication.

**2019/20** (`…indicateurs-pauvrete-2019-20-ar.pdf`, p. 2, lu sur image ; OFF-FAC) : ligne **nationale 10 279 EGP/an = 857 EGP/mois** ; ligne extrême **6 604 EGP/an = 550/mois** (10 279/12 = 856,6 ✓ ; 6 604/12 = 550,3 ✓). Par région (totale / extrême) : urbain 11 285 / 7 071 ; Basse-Égypte urbain 9 755 / 6 304 ; Basse-Égypte rural 10 108 / 6 570 ; Haute-Égypte urbain 10 225 / 6 553 ; Haute-Égypte rural 10 068 / 6 484 ; Frontières urbain 10 409 / 6 696 ; Frontières rural 10 788 / 7 074.
2017/18 (8 827 EGP/an, 736/mois) : **presse seule** (amwalalghad 2020-12-04 ; source-7), non vérifié sur document.
Rapport 2023/24 ÷ 2019/20 par région (calcul ici) : Basse-Égypte urbain 25 523/9 755 = 2,62 ; Frontières rural 28 466/10 788 = 2,64 ; gouvernorats urbains 27 246/11 285 = 2,41.

## B3. Cartes de rationnement — **vérifié sur document CAPMAS (2019/20)**

`capmas-hiecs-indicateurs-subventions-2019-20-ar.pdf`, p. 2 (OFF-FAC, lu sur image) : « 84 % des ménages égyptiens sont couverts par le système de subvention [cartes de ration] » ; **rural 91,1 %, urbain 74,9 %** ; par région : rural Basse-Égypte 91,5 ; rural Haute-Égypte 90,7 ; urbain Basse-Égypte 84,8 ; Frontières 84,1 ; urbain Haute-Égypte 79,5 ; gouvernorats urbains 64,6. Par dixième de dépense : de 90,6 % (1ᵉʳ) à 72,7 % (10ᵉ) (valeurs lues sur graphique réduit : à reconfirmer avant usage). Le chiffre 84 % est donc confirmé ; la reprise de presse (elbalad) est superflue. **2021/22 et 2023/24 : aucune part de ménages titulaires de cartes dans les documents lus** (la présentation 2023/24 ne traite que l'effet des subventions sur la pauvreté).
Autres lignes du même document (OFF-FAC, non détaillées) : la subvention alimentaire réduit la pauvreté de 3 points (« أدى دعم الغذاء… بمقدار ٣ نقاط ») ; la subvention butane de 4,3 points ; l'électricité de 2,8 points ; l'ensemble 10 points ; subvention alimentaire moyenne 1 419 EGP/an par ménage (graphique p. 3-4 : à relire à plus fort grossissement avant publication).

---
# A — NOSI

**Verdict** : le rapport annuel et le compte définitif de la NOSI restent **introuvables en ligne** (nosi.gov.eg ; voir A4). Mais l'**ESCWA** (2025) publie les recettes et dépenses NOSI 2020/21-2022/23 « données fournies par la NOSI » : c'est la meilleure série disponible (statut ORG-NOSI, non officielle nationale).

## A1. Recettes et dépenses NOSI 2020/21-2022/23 (millions EGP) — **ORG-NOSI**

`escwa-social-protection-egypt-national-review-2025-en.pdf`, tableau 24 (p. 103 du PDF ; imprimé p. 101) et tableau 22 (p. 97 du PDF ; imprimé p. 96). Source des tableaux : « Data provided by the National Organization for Social Insurance ».

| Poste | 2020/21 | 2021/22 | 2022/23 |
|:--|--:|--:|--:|
| Cotisations d'assurance | 128 422 | 149 697 | 160 621 |
| — dont vieillesse-invalidité-décès | 105 468 | 129 840 | 140 300 |
| Obligations du Trésor | 169 970 | 179 998 | 190 663 |
| Revenus de placement | 45 937 | 57 398 | 75 228 |
| Autres recettes | 13 610 | 15 014 | 9 346 |
| **Total recettes** | 357 939 | 402 107 | 435 857 |
| Dépenses d'assurance | 249 717 | 294 273 | 334 889 |
| — dont pensions vieillesse-invalidité-décès | 248 942 | 293 370 | 332 095 |
| Droits de l'ancien système | 2 484 | 1 775 | — |
| Frais administratifs | 3 190 | 3 601 | 4 217 |
| Charges et pertes | −382 | 898 | 3 966 |
| **Total dépenses** | 255 010 | 300 547 | 343 072 |

Contrôles (recalcul) : recettes 128 422 + 169 970 + 45 937 + 13 610 = 357 939 ✓ ; 149 697 + 179 998 + 57 398 + 15 014 = 402 107 ✓ ; 160 621 + 190 663 + 75 228 + 9 346 = 435 858 (publié 435 857 : arrondi). Dépenses 2020/21 : 249 717 + 2 484 + 3 190 − 382 = 255 009 (publié 255 010 : arrondi) ✓ ; 2021/22 : 300 547 ✓ ; 2022/23 : 343 072 ✓. Excédent (calcul ici) : 102 929 ; 101 560 ; 92 785. Hausse des pensions V-I-D : +17,8 % (2021/22), +13,2 % (2022/23).
**Écarts avec la Banque mondiale** (PER, d'après le même rapport 2020/21, `doc-nosi-hiecs.md` A2) : recettes 2020/21 identiques (357,9 Md) ; **dépenses 259,2 Md (BM) contre 255,0 Md (ESCWA/NOSI)** ; la répartition entre « pensions légales » et lois 79/1975 et 47/1984 diffère (BM : 81,6 + 75,6 ; ESCWA : 248,9 en bloc). Ne pas mêler les deux sources dans une série.
Cohérence avec les notes budgétaires : « obligations du Trésor » 190 663 (2022/23) ≈ annuité du budget 190 600 (A3 de `doc-nosi-hiecs.md`) ✓ ; 169 970 (2020/21) ≈ 170 000 ✓.
Autres données de ces tableaux : nombre d'assurés 13 632 945 (2019/20) et 13 630 269 (2020/21) (tableau 19) ; placements 589,8 Md EGP en 2022 (p. 101 imprimée) ; effectifs NOSI 22 724 en 2021/22.

## A2. 2023/24 et 2024/25 — **non trouvé**
Aucun rapport annuel ni compte NOSI 2023/24-2024/25 : seulement des comptes rendus du Conseil des ministres (cabinet.gov.eg 75160 ; SIS 204113 : placements +7,8 % en 2023/24 ; sans niveaux). Pensions NOSI versées 2024/25 : le bulletin CAPMAS 2025 est absent du corpus ; l'API CAPMAS n'a pas été interrogée pour la publication 59 de l'année 2025 (report).

## A3. Le +33,9 % de 2023/24 — **INDÉCIDABLE**
CAPMAS : 158 511 → 212 205 M EGP (2022/23 → 2023/24) = **+33,9 %** (calcul : 212 205/158 511 = 1,3387 ✓), contre +0,4 % de bénéficiaires. Les données NOSI de l'ESCWA s'arrêtent en 2022/23 (hausse des pensions V-I-D de +13,2 % en 2022/23, +17,8 % en 2021/22 ; relèvement annuel de 15 % en juillet 2023 connu par ailleurs) ; elles couvrent un champ différent (332 Md en 2022/23, soit plus du double de la ligne CAPMAS 158,5 Md : champ gouvernemental + public-privé selon la NOSI, public-privé seul dans CAPMAS, sans qu'un document établisse la correspondance). Aucun texte ne dit si 2023/24 intègre un changement de périmètre, un rattrapage ou un effet de calendrier. Un relèvement de 15 % n'explique ni la moitié ni l'essentiel de +33,9 %. **Ne rien publier sur la cause.**

## A4. Tentatives infructueuses (NOSI)
- Wayback CDX `nosi.gov.eg/*` filtre PDF (200 résultats) : **seulement** formulaires (نماذج), lois et circulaires (`/ar/Lists/NOSILibrary/…`, `/ar/Services/SiteAssets/…`), un rapport de **septembre 2009** (`nosi.gov.eg/Arabic/AboutNOSI/Lists/List/Attachments/58/…2009.pdf`, copie 20141031052711) ; une page `AnnualReports.aspx` (2014) sans PDF de rapport annuel 2020-2025. Le service CDX est ensuite tombé (« Temporarily Offline ») pour la liste des pages, sans suite possible.
- `nosi.gov.eg/ar/Pages/AnnualReports.aspx` et `/ar/Lists/NOSILibrary/AllItems.aspx` : 404.
- Recherches web arabe et anglais : comptes rendus du Cabinet, SIS, presse ; la Banque mondiale (P507129, février 2025, *Reform of the national pension system of Egypt…*) n'a **pas** été ouverte (peut contenir des séries NOSI 2022-2024 : piste).
- Comptes définitifs du ministère des Finances : déjà tentés (scans) dans `doc-nosi-hiecs.md` R-NOSI-2 ; non repris.

---
## Références candidates

Clés déjà présentes dans `site/references.json` (ne pas doublonner) : `capmas-poverty-announcement-2020`, `capmas-social-services-bulletin-2022/2024`, `worldbank-egypt-per-human-development-2022`, `nosi-pension-increase-*`, `mof-financial-statement-*`.

```json
[
  {"id": "capmas-hiecs-results-2023-24", "type": "report", "title": "نتائج بحث الدخل والإنفاق والاستهلاك 2023/2024 (Results of the Income, Expenditure and Consumption Survey 2023/24)", "author": [{"literal": "CAPMAS"}], "publisher": "Central Agency for Public Mobilization and Statistics", "issued": {"date-parts": [[2026, 12, 21]]}, "language": "ar", "note": "Presentation of 21 Dec 2026, 25 p. Monetary poverty 36.6 % (2023/24), 33.5 % (2021/22); poverty lines by region (p. 16): 25,523-28,466 EGP per person per year; 46.9 % before subsidies (p. 18).", "URL": "https://www.capmas.gov.eg:8080/Publication/Pdf/ae81c854-1f1f-4f85-a80b-fc423137bf8f.pdf"},
  {"id": "capmas-hiecs-note-2023-24", "type": "report", "title": "مذكرة إيضاحية حول نتائج بحث الدخل والإنفاق والاستهلاك لعام 2023/2024", "author": [{"literal": "CAPMAS"}], "publisher": "Central Agency for Public Mobilization and Statistics", "issued": {"date-parts": [[2026, 12, 21]]}, "language": "ar", "note": "Explanatory note, 3 p.: poverty 36.6 %, multidimensional poverty 23.8 %, subsidies cut poverty by about 10 points.", "URL": "https://www.capmas.gov.eg:8080/Publication/Pdf/f1bb1f8e-bd6e-4e1d-94f4-506997975718.pdf"},
  {"id": "capmas-hiecs-poverty-indicators-2019-20", "type": "report", "title": "مؤشرات الفقر — بحث الدخل والإنفاق والاستهلاك 2019/2020 (Poverty indicators, HIECS 2019/20)", "author": [{"literal": "CAPMAS"}], "publisher": "Central Agency for Public Mobilization and Statistics", "issued": {"date-parts": [[2020, 12]]}, "language": "ar", "note": "Poverty 29.7 %, extreme poverty 4.5 %, national poverty line 10,279 EGP per person per year (857 per month).", "URL": "https://www.capmas.gov.eg:8080/Publication/Pdf/1aec8e0e-b8fc-481a-8a57-c7940fa10299.pdf"},
  {"id": "capmas-hiecs-subsidy-indicators-2019-20", "type": "report", "title": "مؤشرات منظومة الدعم — بحث الدخل والإنفاق والاستهلاك 2019/2020 (Subsidy system indicators, HIECS 2019/20)", "author": [{"literal": "CAPMAS"}], "publisher": "Central Agency for Public Mobilization and Statistics", "issued": {"date-parts": [[2020, 12]]}, "language": "ar", "note": "Ration-card coverage: 84 % of households (rural 91.1 %, urban 74.9 %), p. 2.", "URL": "https://www.capmas.gov.eg:8080/Publication/Pdf/cb6e527b-f00e-4cf6-9c6c-6b2b9fcce9c0.pdf"},
  {"id": "escwa-social-protection-egypt-2025", "type": "report", "title": "Social protection landscape and perspectives: Comprehensive national review of the system and reforms of Egypt, Edition 1", "author": [{"literal": "United Nations Economic and Social Commission for Western Asia (ESCWA)"}], "publisher": "ESCWA", "issued": {"date-parts": [[2025]]}, "language": "en", "note": "Tables 22 and 24 (pp. 96, 101): NOSI revenues and expenses 2020/21-2022/23, source 'Data provided by the National Organization for Social Insurance'. International-organisation compilation, not a NOSI document.", "URL": "https://socialprotection.org/sites/default/files/publications_files/comprehensive-national-review-system-reforms-egypt-edition-1-english.pdf"}
]
```

## Entrées de registre candidates

```yaml registre
- nom: Égypte — CAPMAS, résultats de la HIECS 2023/24 (présentation et note explicative du 21/12/2026)
  url: https://www.capmas.gov.eg:8080/Publication/Pdf/ae81c854-1f1f-4f85-a80b-fc423137bf8f.pdf
  pilier: statistiques
  statut: "verifie"
  verifie_le: 2026-12-22
  fichier: corpus/egypte/capmas-hiecs-resultats-2023-24-ar.pdf
  notes: >
    Note explicative (3 p.) : corpus/egypte/capmas-hiecs-note-explicative-2023-24-ar.pdf.
    Pauvreté monétaire 36,6 % (2023/24) et 33,5 % (2021/22) ; 46,9 % sans subventions ; lignes de pauvreté par région 25 523-28 466 EGP/personne/an
    (p. 16) ; pauvreté multidimensionnelle 23,8 % et 21,3 %. Publication 8 de l'API CAPMAS (port 8080). sha256 cb7f5234…, 8754fea4….
- nom: Égypte — CAPMAS, indicateurs de pauvreté et du système de subvention, HIECS 2019/20 (décembre 2020)
  url: https://www.capmas.gov.eg:8080/Publication/Pdf/1aec8e0e-b8fc-481a-8a57-c7940fa10299.pdf
  pilier: statistiques
  statut: "verifie"
  verifie_le: 2026-12-22
  fichier: corpus/egypte/capmas-hiecs-indicateurs-pauvrete-2019-20-ar.pdf
  notes: >
    Indicateurs du système de subvention : corpus/egypte/capmas-hiecs-indicateurs-subventions-2019-20-ar.pdf.
    Taux 29,7 % (extrême 4,5 %) ; ligne nationale 10 279 EGP/an (857/mois), extrême 6 604 (550) ; cartes de rationnement : 84 % des ménages
    (rural 91,1 %, urbain 74,9 %), lus sur image. sha256 75218d8c…, 798eab19….
- nom: Égypte — CAPMAS, pauvreté multidimensionnelle HIECS 2021/22 (15/11/2024)
  url: https://www.capmas.gov.eg:8080/Publication/Pdf/b2e140a8-a8d9-440b-a273-c563a3bf1a40.pdf
  pilier: microdonnees
  statut: "annonce"
  verifie_le: 2026-12-22
  fichier: corpus/egypte/capmas-hiecs-pauvrete-multidimensionnelle-2021-22-ar.pdf
  notes: Téléchargé, non lu (taux multidimensionnel 21,3 % lu dans la note 2023/24). sha256 3a20874b…
- nom: ESCWA — Comprehensive national review of the social protection system of Egypt (2025)
  url: https://socialprotection.org/sites/default/files/publications_files/comprehensive-national-review-system-reforms-egypt-edition-1-english.pdf
  pilier: securite_sociale
  statut: "annonce"
  verifie_le: 2026-12-22
  fichier: corpus/egypte/escwa-social-protection-egypt-national-review-2025-en.pdf
  notes: >
    Organisation internationale ; tableaux 22 et 24 : recettes et dépenses NOSI 2020/21-2022/23 (« données fournies par la NOSI »).
    Cotisations 128,4 / 149,7 / 160,6 Md ; Trésor 170,0 / 180,0 / 190,7 Md ; pensions V-I-D 248,9 / 293,4 / 332,1 Md. sha256 0b299503…
```

## Reports
- [ ] Lire les volumes I-V HIECS 2019/20 et 2023/24 (tableaux par décile : cartes, Takaful/Karama, pensions) ; lire `capmas-hiecs-pauvrete-multidimensionnelle-2021-22-ar.pdf`.
- [ ] Reconfirmer à fort grossissement les valeurs par dixième de dépense (cartes) et les montants de subvention alimentaire (graphiques p. 2-4 du fichier subventions 2019/20).
- [ ] Bulletin CAPMAS « إحصاءات الخدمات الاجتماعية » 2025 (pensions NOSI 2024/25) : `uv run scripts/capmas.py lister 59` dans sources-mena.
- [ ] Ouvrir Banque mondiale P507129 (février 2025, réforme des pensions) pour d'éventuelles séries NOSI 2022-2024.
- [ ] Rejouer le CDX NOSI quand Wayback est rétabli (liste complète des pages `NOSILibrary`) ; demande directe à la NOSI.
