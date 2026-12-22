# Documentation — comptes de la NOSI (A) et incidence d'après la HIECS (B)

Passe du 2026-12-22 (documentaliste, budget 40 min). Ni registre ni site modifiés.
**Statuts de lecture** : **OFF-FAC** = document officiel lu sur l'image du PDF original (CAPMAS, ministère des Finances) ;
**OFF-TXT** = document officiel lu sur la couche texte (arabe normalisé NFKC, chiffres arabes-indiens à contrôler) ;
**OFF-REPRO** = communiqué officiel lu sur une reproduction de presse (non sur le site de l'organisme) ;
**ORG-INT** = document d'organisation internationale (Banque mondiale) — étude, pas une source de droit ni un compte officiel ;
**PRESSE** = à noter seulement, non publiable.
Chemins : `SM` = `/home/benjello/projets/sources-mena` (`${POLICY_GUIDES_SOURCES}` n'est pas défini dans cet environnement ; le dépôt de sources se trouve là). Pages PDF = rang dans le PDF.

## Fichiers téléchargés (corpus `SM/corpus/egypte/`, non versionnés ; registre non touché)

| Fichier | Origine | Taille | sha256 |
|:--|:--|--:|:--|
| `worldbank-egypt-human-development-per-2022-en.pdf` | https://documents1.worldbank.org/curated/en/099445109262214705/pdf/P1759070aeb0780aa086f90926669758dba.pdf (Egypt *Public Expenditure Review for the Human Development Sectors*, 112 p., PDF créé le 25/9/2022) | 2 525 851 | 6f3f46b809b3dd777f4d7176ba539ce3a0675239f13c5c7c523f8c491f365127 |
| `worldbank-egypt-ccdr-background-people-centered-2022-en.pdf` | https://documents1.worldbank.org/curated/en/099222103142327400/pdf/P1772920918bba08e086cb028764b0d93b1.pdf (*Egypt CCDR background note, A people-centered green transformation*, 20 p.) | 527 790 | a2ea534fce60d9cc00f9150a267d2812ed2fbdb8217af1acb5c19ebe9b265bf8 |
| `worldbank-pwp8824-fiscal-policy-inequality-egypt-2019-en.pdf` | https://documents1.worldbank.org/curated/en/617221555617293604/pdf/Impact-of-Fiscal-Policy-on-Inequality-and-Poverty-in-the-Arab-Republic-of-Egypt.pdf (Lara Ibarra, Sinha, Fayez, Jellema, PWP 8824, avril 2019, 41 p.) | 1 078 570 | fd17e21373f2bb7981dcd374556eec18abd8001a9718f1aca8947ef15513f499 |

Lignes de provenance (url, date 2026-12-22, taille, sha) à verser à `SM/sources/<source>-provenance.csv` — non fait (consigne : pas de modification du registre).
Déjà au corpus et relus pour cette note (pas de nouveau téléchargement) : `mof-bayan-maly-*-ar.pdf` (2018/19 à 2026/27), `capmas-ihsaat-khadamat-ijtimaiya-2022-ar.pdf`, `capmas-nachra-khadamat-ijtimaiya-2023/2024-ar.pdf`, `capmas-statistiques-services-sociaux-2023-ar.txt`, `cabinet-nosi-compte-definitif-2022-23-ar.html`.

---
# PARTIE A — Comptes de la NOSI (الهيئة القومية للتأمين الاجتماعي)

**Verdict** : le **rapport annuel et le compte définitif de la NOSI ne sont pas accessibles en ligne** (voir fiche R-NOSI-1, § A6). Il n'existe pas de série officielle complète 2015/16-2024/25 de cotisations/réserves. Ce qui est lisible : (i) les **tableaux CAPMAS** sur les pensions NOSI (valeur et nombre de cas) ; (ii) les **notes du ministère des Finances** sur l'annuité de l'art. 111 et sa part en obligations (projets de budget 2022/23 à 2026/27) ; (iii) **deux exercices** de comptes NOSI (2019/20 et 2020/21) mais *seulement de seconde main* dans une étude de la Banque mondiale (ORG-INT) qui cite le rapport annuel NOSI 2020/21.

## A1. Pensions versées et nombre de bénéficiaires NOSI (secteurs public-entreprises et privé) — CAPMAS

Source : CAPMAS, *النشرة السنوية لإحصاء الخدمات الاجتماعية*, tableau « أهم البيانات » (ligne « المنتفعين من الهيئة القومية للتأمين الاجتماعي بالقطاع العام والخاص »). Valeur en **millions EGP**, bénéficiaires en **nombre**. Statut **OFF-FAC** (valeurs lues sur l'image).
Année du tableau = année de clôture de l'exercice (2023 = 2022/23 ; confirmé par le communiqué CAPMAS repris par la presse, qui écrit « 158,5 Md en 2022/2023 »).
**Rupture de définition** : la note du tableau dit « état des bénéficiaires du mois de juin seulement, pour les années antérieures jusqu'à 2019 » (note de bas de tableau, bulletin 2022). Les valeurs 2017-2019 (4 481 ; 5 224 ; 6 056) sont donc **d'un mois** (≈ ×12 non autorisé : ne pas annualiser), celles de 2020 à 2024 sont **annuelles**. Ne jamais raccorder 2019 et 2020.

| Exercice | Valeur (M EGP) | Bénéficiaires | Observation | Source (fichier, page PDF) |
|:--|--:|--:|:--|:--|
| 2016/17 | 4 481 | 3 173 000 | **mensuel (juin)** | bulletin 2022, p. 20 |
| 2017/18 | 5 224 | 3 280 000 | mensuel (juin) | idem |
| 2018/19 | 6 056 | 3 401 000 | mensuel (juin) | idem |
| 2019/20 | 100 790 | 5 024 000 (fichiers : 5 024 962) | annuel | idem |
| 2020/21 | 125 632 | 5 088 000 (fichiers : 5 087 498) | annuel | idem |
| 2021/22 | 142 297 | 5 168 316 | annuel ; dont orphelins/ayants droit : 73 142 M, 4 114 883 | idem |
| 2022/23 | 158 511 | 5 236 993 | annuel ; ayants droit : 83 057 M, 4 091 627 | bulletin 2024, p. 20 |
| 2023/24 | 212 205 | 5 259 476 | annuel ; ayants droit : 111 368 M, 4 192 449 | bulletin 2024, p. 20 |
| 2024/25 | — | — | non publié (bulletin 2025 absent du corpus) | — |

Fichiers : `SM/corpus/egypte/capmas-ihsaat-khadamat-ijtimaiya-2022-ar.pdf` (titre du tableau « 2017-2022 », p. 20) et `capmas-nachra-khadamat-ijtimaiya-2024-ar.pdf` (« 2023-2024 », p. 20). La couche texte de ces PDF **perd les chiffres** : lire sur image (rendu `pdftoppm -f 20 -l 20 -r 110`).
Recoupement : communiqué CAPMAS du 9/12/2025 (OFF-REPRO, parlmany.com/News/6/592717, capturé `capmas-statistiques-services-sociaux-2023-ar.txt`) : « 158,5 Md EGP et 5,2 M de cas en 2022/2023 » pour la NOSI — concorde avec le bulletin 2024.
**Points d'attention** : (1) le saut de +34 % entre 2022/23 et 2023/24 (158,5 → 212,2 Md) dépasse la hausse de 15 % de 2023 et celle du nombre de bénéficiaires (+0,4 %) : à expliquer (effet de la hausse de 2023, intégration de prestations, changement de périmètre) — **à ne pas commenter sans la source de la NOSI** ; (2) la ligne voisine « أرباب المعاشات من العاملين السابقين بالحكومة » (secteur gouvernemental, **autre caisse**, payée par le ministère des Finances) : 62 363 M (2016/17, 3,33 M) ; 72 863 (2017/18) ; 85 461 (2018/19) ; 116 080 (2019/20, 3,85 M) ; 123 268 (2020/21) ; 151 051 (2021/22, 4,23 M) ; 175 431 (2022/23, 4,45 M) ; 219 704 (2023/24, 4,67 M). Même rupture mensuel/annuel avant 2020 ? **Non indiquée** pour cette ligne : prudence ; (3) le libellé de la ligne gouvernementale précise « pensions, subventions, gratifications, indemnité forfaitaire et autres avantages » — périmètre plus large que celui de la NOSI.

## A2. Comptes de la NOSI 2019/20 et 2020/21 — **ORG-INT** (Banque mondiale), d'après le rapport annuel NOSI 2020/21

Source : World Bank, *Egypt Public Expenditure Review for the Human Development Sectors* (2022), chap. 3, tableaux 3.1, 3.3, 3.5 et § 174-175, « Source: Compilation by WB on the basis of NOSI Annual report 2020/21 ». **Statut : ORG-INT, de seconde main.** Le rapport NOSI 2020/21 lui-même n'est pas au corpus (introuvable en ligne). Non publiable comme valeur officielle ; utilisable comme repère et à marquer.

**Tableau 3.3 — NOSI Finances (Md EGP)** (PER, § 175) :

| Poste | 2019/20 | 2020/21 |
|:--|--:|--:|
| Cotisations d'assurance (insurance contributions) | 113,8 | 128,4 |
| dont assurance santé (« excluding Health Insurance of… », libellé tronqué) | 6,7 | 6,8 |
| Obligation du Trésor (art. 111) | 160,5 | 170,0 |
| — dont en espèces | 90,4 | 99,2 |
| — dont en obligations | 70,1 | 70,8 |
| Revenus de placement | 39,7 | 45,9 |
| Autres recettes (arriérés de cotisations 4,7 / 9,7 ; brevets etc. 3,3 / 3,9) | 8,0 | 13,6 |
| **Total recettes** | 322,0 | 357,9 |
| Dépenses d'assurance | 222,7 | 249,7 |
| dont pensions légales | 36,0 | 81,6 |
| dont indemnités de fin de service (EOS) | 5,5 | 8,0 |
| dont prestations des lois 79/1975 et 47/1984 | 95,4 | 75,6 |
| Dépenses administratives | 2,5 | 3,2 |
| Charges et pertes | 3,1 | 6,3 |
| **Total dépenses** | 228,3 | 259,2 |
| Excédent | 93,70 | 98,70 |

(Le tableau est imprimé tel quel : 322,0 − 228,3 = 93,7 ; 357,9 − 259,2 = 98,7. Les sous-lignes ne s'additionnent pas toujours aux totaux ; reprise telle que publiée.)
Cohérence interne : 113,8 + 160,5 + 39,7 + 8,0 = 322,0 ✓ ; 128,4 + 170,0 + 45,9 + 13,6 = 357,9 ✓.
Texte du PER : « fixed annual allocation from Treasury to NOSI was set at EGP 160.5 bn in 2019/20 (equivalent to 2.8 % of GDP) and EGP 170 bn in 2020/21. A significant part … (EGP 70.1 bn in 2019/20) was paid in the form of T-bonds issued at the market rate. The remaining part (EGP 90.4 bn) was paid in cash … the nominal amount subject to an annual increase of 5.7 % » (§ 174). Concorde avec l'art. 111 (160,5 Md × 5,7 %, lu au JO p. 66, voir `doc-prestations-148-2019.md`).
« Investment returns … close to 13 % of total NOSI revenues in 2020/21 » (§ 175) — 45,9/357,9 = 12,8 % ✓.

**Tableau 3.5 — Réserves** (EGP, bilan NOSI) : placements financiers LT 190,76 Md (2019/20) → 249,43 Md (2020/21) ; placements CT 69,78 → 94,77 ; trésorerie 84,41 → 81,30 ; cotisations arriérées 50,95 → 41,92 ; débiteurs 10,70 → 10,16 ; divers 13,08 → 20,30 ; **total 419,69 → 497,88 Md**. Dont obligations d'État 244,6 Md (LT) et bons du Trésor 88,8 Md (CT) en 2020/21 ; « Close to 70 % … Government bonds and T-bills » (§ 198-199). Actifs totaux estimés à 696,5 Md fin 2019 (« stock of assets », 12 % du PIB) ; actifs liquides comptables 340 Md à l'accord de 2019 (§ 173-174).
**Tableau 3.1** (rapport NOSI 2020/21) : assurés 13 632 945 (2019/20), 13 630 269 (2020/21) ; pensionnés vieillesse-invalidité 4 214 405 → 4 292 105 (pension moyenne 1 956 → 2 230 EGP) ; veuves et orphelins 6 109 781 → 6 275 201 (moyenne 1 223 → 1 409). **Attention** : ces nombres de pensionnés (≈ 10,4 puis 10,6 M, *ensemble des caisses NOSI, gouvernemental compris*) ne sont **pas comparables** à la ligne CAPMAS « NOSI secteurs public-entreprises et privé » (5,0 M) : périmètres différents (gouvernemental inclus ; CAPMAS : secteur public-privé seul).
Part du Trésor : « contribution from the central budget … averaging 8.3 percent [of public expenditure] during FY2017-FY2021 » (§ 168) ; PER § 153 : dépenses de la NOSI ≈ 4 % du PIB.

## A3. Annuité du Trésor (art. 111 de la loi 148/2019) et part en obligations — **notes du ministère des Finances** (OFF-TXT)

Source : البيان المالي، projet de budget de chaque exercice, rubrique « المزايا الاجتماعية (مساهمة الخزانة العامة في صناديق المعاشات) », qui cite l'article 111 de la loi 148/2019. Ce sont des **crédits du projet de budget (ou budget initial)**, pas des réalisations. Le chapitre 4 (cash) figure déjà dans `data/series/chapitre4-realise.csv` (non refait) ; ici seulement la **décomposition ch. 4 / obligations (ch. 8, « سداد القروض »)**. Millions EGP. Fichiers : `SM/corpus/egypte/mof-bayan-maly-<exercice>-ar.pdf`.

| Exercice | Annuité (total) | Ch. 4, espèces | Obligations (ch. 8) | Part en obligations | Lieu (numéro de ligne du texte normalisé) |
|:--|--:|--:|--:|--:|:--|
| 2019/20 | 160 500 (art. 111) | — | — | — | loi 148/2019 art. 111 (FAC JO p. 66) ; décomposition 90,4 / 70,1 = **ORG-INT** (PER, § 174) |
| 2020/21 | 170 000 (WB) ; ch. 4 « مساهمات في صناديق المعاشات » = 82 200 au budget 2019/20 → 170 000 au projet 2020/21 d'après le tableau « الهيئات الاقتصادية » du البيان المالي 2020/21 | non lu dans la rubrique texte | non lu | — | bayan maly 2020/21, tableau « ما يؤول من الموازنة للهيئات الاقتصادية » (ligne « الهيئة القومية للتأمين الاجتماعي » : 82 200 000 → 170 000 000 milliers EGP) ; WB : 99,2 espèces / 70,8 obligations (ORG-INT) |
| 2022/23 | **190 600** | 127 000 | **63 600** | 33,4 % | bayan maly 2022/23, rubrique (4), l. 3393-3404 ; résumé l. 1355 (« 190,6 Md ») |
| 2023/24 | **202 055** | 134 703 | **67 352** | 33,3 % | bayan maly 2023/24, l. 3399-3412 ; « hausse de ≈ 6 % » par rapport au budget modifié 2022/23 |
| 2024/25 | **214 228** (214,2 Md) | 142 651 | **71 577** | 33,4 % | bayan maly 2024/25, l. 3582-3592 ; résumé l. 1545 : « dont 143 Md en espèces et le reste en obligations » ; tableau « هيئات اقتصادية » : 202 054 618 → 214 228 457 milliers |
| 2025/26 | **227 082** | 153 388 | 73 694 (**dérivé** : 227 082 − 153 388) | 32,5 % | bayan maly 2025/26 (projet), l. 3215-3224 : texte donne 227 082 et 153 388, « le reste en obligations » sans montant ; ch. 4 = ligne « مساهمات في صناديق المعاشات » du bayan 2026/27 (153 388) |
| 2026/27 | **254 232** | 169 211 | 85 021 (dérivé) | 33,4 % | bayan maly 2026/27, rubrique p. 134 ; ch. 4 : 169 211 (tableau, l. 4288) |

Contrôles : 160,5 × 1,057^7 = 236,6 Md pour 2026/27, **mais** le texte dit 254,2 Md → pour 2026/27, 254 232/160 500 = 1,584 (1,057^7 = 1,474) ; l'écart avec 227 082 (2025/26) est +12,0 %, pas +5,7 % : **l'annuité inscrite dépasse la formule +5,7 %** — l'annuité n'est donc pas le seul poste (le texte de la note parle de « كافة المبالغ المستحقة » ; ne pas conclure sans le texte de la loi). Autres ratios : 190,6/160,5 = 1,19 ; 202,055/190,6 = 1,06 ; 214,228/202,055 = 1,06 ; 227,082/214,228 = 1,06. Dérivés (2025/26, 2026/27) = **calcul ici, non publié**.
Autres textes du البيان المالي utiles :
- 2022/23 (l. 259) : « le ministère a fourni 135 Md aux caisses de pensions, … règlement de 180 Md pour l'exercice, portant le total transféré du Trésor au système de pensions à **510,5 Md au 30/6/2022** ». Texte du compte rendu du Trésor, OFF-TXT.
- 2023/24 (l. 316-318) : « 142 Md déjà fournis … règlement de 190,6 Md pour l'exercice ; total depuis l'accord de règlement (45 mois) = **653,5 Md**, plus de **701 Md au 30/6/2023** ».
- Pré-2019 : « مساهمات في صناديق المعاشات » 45 235 (2016/17 ?), 52 500, 69 043 (2018/19), etc. et « فوائد صكوك صناديق المعاشات » (intérêts sur titres des caisses : 28 164 → 22 324 → 40 872 → 33 179, puis 0) — tableaux de la section charges d'intérêts du البيان المالي 2018/19 (l. 2254-2309), 2020/21 (l. 2408-2416) et 2022/23 (l. 3078). **Lignes à confirmer sur image** (années des colonnes non identifiées dans l'extraction texte).
**Réalisé de la part en obligations** : non trouvé (ch. 8 « سداد القروض » des comptes définitifs : les PDF `jo-loi-compte-definitif-2023-24/2024-25` sont des scans sans texte ; non OCRisés ici). → fiche R-NOSI-2.

## A4. Compte définitif NOSI présenté au Conseil des ministres (OFF-REPRO / PRESSE)

- Conseil des ministres (cabinet.gov.eg/News/Details/75160, 15/2/2024, capturé `cabinet-nosi-compte-definitif-2022-23-ar.html`) : rapport annuel et compte définitif au 30/6/2023 : recettes +36,8 Md (+9,1 %), placements +66,6 Md (+13,3 %), revenus de placement +17,8 Md (+31 %) par rapport au 30/6/2022. **Aucun niveau.** (Niveaux implicites déjà calculés au registre : recettes ≈ 404 → 441 Md ; ne pas les publier.)
- Compte définitif 2023/24 : placements +44,2 Md (+7,8 %) (alborsaanews 2025/04/17/1882355, presse, lu au registre).
- Président de la NOSI à la télévision (presse, registre) : ≈ 250 Md de cotisations, 136 Md de revenus de placement, 550 Md de pensions « l'an dernier », Trésor 238 Md (2025/26). **PRESSE, non publiable.**
- Comparaison de cohérence (indicatif, à ne pas publier) : cotisations 2020/21 128,4 Md (WB/NOSI) ; ≈ 250 Md (2025/26, presse) = ×1,95 en 5 ans, plausible avec les bornes du salaire assurable (plafond 8 100 → 16 700 EGP, ×2,06).

## A5. Autres pistes lues

- **CAPMAS, bulletin « إحصاءات الخدمات الاجتماعية »** : le tableau « عدد المؤمن عليهم » (assurés NOSI, en millions) figure dans le même tableau récapitulatif (bulletin 2023, p. 21 environ) ; non extrait (chiffres perdus à la couche texte) — à lire sur image.
- **FMI** : `SM/corpus/egypte/fmi-gfs-ssuc-egy-2026-12-22-en.json` : cotisations sociales S1314 jusqu'en 1995 seulement (voir registre) ; CR 26/224 : seul le transfert du Trésor. Article IV et revues EFF 2023-2026 **non relus ici** (temps) : à chercher les tableaux « Social security funds / General government » : report.
- **Ministère de la Solidarité** : séries Takaful/Karama déjà au dépôt (`takaful-karama-transferts.csv`, `solidarite-versements.csv`) : pas refaites.
- **Central Auditing Organization** : aucun rapport NOSI trouvé (non interrogé sur le site ; report).
- **Ligne « Pensions Solidarité (ضمان) »** : CAPMAS : 7 416 M (2016/17, 1,73 M) … 1 468 M (2021/22) ; 1 337 M (2022/23) ; 1 584 M (2023/24, 229 380) — pensions de **Solidarité**, pas de la NOSI (bulletin 2022 p. 20 ; bulletin 2024 p. 20).

## A6. Fiches de recherches infructueuses

- **R-NOSI-1 (existante : voir `introuvables.md`, « Cotisations » ; à compléter)** — Objet : rapport annuel / compte définitif NOSI, 2015/16-2024/25. Passe du 2026-12-22 : requête web « الهيئة القومية للتأمين الاجتماعي التقرير السنوي 2022/2023 إيرادات الاشتراكات المعاشات الحساب الختامي » (6 résultats : cabinet.gov.eg 75160, nile.eg, youm7 6480990, alkhabrlive, fra.gov.eg — qui est l'annuaire de l'assurance privée, hors sujet —, budget.gov.eg/finals-category : *comptes de l'État*, pas de la NOSI). **Rien de nouveau** par rapport au registre ; le rapport annuel 2020/21 n'est cité que par la Banque mondiale. Couverture : résultats de recherche seulement (Brave), pas de lecture de nosi.gov.eg/NOSIlibrary ni de Wayback. À rejouer : `nosi.gov.eg/NOSIlibrary` au navigateur ; Wayback CDX sur `nosi.gov.eg/*`filtre `.pdf` (technique : `http://web.archive.org/cdx/search/cdx?url=nosi.gov.eg/*&filter=mimetype:application/pdf&collapse=urlkey`) ; demande directe au portail des données ouvertes (data.gov.eg).
- **R-NOSI-2 (proposée)** — Objet : réalisé de la part de l'annuité art. 111 payée en obligations (ch. 8 « سداد القروض », compte définitif) 2019/20-2024/25. Où : comptes définitifs du ministère des Finances (`mof-compte-definitif-*`, lois de règlement). Requêtes lancées : extraction texte de `jo-loi-compte-definitif-2020-21/2021-22/2023-24/2024-25` (scans : 15-18 octets de texte pour 2023/24 et 2024/25 ; 15 Ko pour 2021/22) ; `mof-compte-definitif-2021-22-ar.pdf` (632 Ko de texte, **aucune** occurrence de « المعاشات » / « التأمين الاجتماعي » — chiffres peut-être codés en glyphes) ; passe du 2026-12-22 ; couverture : non OCRisé. À faire : OCR page à page du compte définitif du ch. 8.
- **R-NOSI-3 (proposée)** — Objet : rapport annuel NOSI 2020/21 (source citée par la Banque mondiale, Tables 3.1, 3.3, 3.5) pour vérifier A2. Requêtes : aucune directe sur le PDF (temps) ; passe du 2026-12-22.

---
# PARTIE B — Incidence d'après la HIECS (بحث الدخل والإنفاق والاستهلاك, CAPMAS)

**Verdict** : **aucune publication CAPMAS lue ici** donnant la part des ménages bénéficiaires des cartes de rationnement, Takaful/Karama et pensions **par décile ou quintile** ; ces ventilations existent seulement dans des **études de la Banque mondiale** (graphiques non chiffrés, lus sur texte). Le site de microdonnées CAPMAS (`censusinfo.capmas.gov.eg/metadata-en-v4.2/index.php/catalog/747`, HIECS 2021/22, 26 000 ménages, « fourteenth ») est apparu dans les résultats de recherche mais **n'a pas été ouvert** (registre : domaine non résolu depuis script) — report.

## B1. Taux de pauvreté officiels (CAPMAS)

| Enquête | Taux national | Statut | Source |
|:--|--:|:--|:--|
| 1999/2000 | 16,7 % | PRESSE/ERF (repris) | ERF 2022 (erf.org.eg/app/uploads/2022/03/1648295758_595_1283574_69governmdinaelshahawany.pdf) cité en résultat de recherche |
| 2008/09 | 21,6 % | idem | idem |
| **2015** | **27,8 %** | CAPMAS (communiqué), relais secondaire | UNFPA Égypte (egypt.unfpa.org/sites/default/files/event-pdf/1.pdf : « de 27,8 % en 2015 à 32,5 % en 2017 »), ERF, presse ; **document CAPMAS non lu** |
| **2017/18** | **32,5 %** | idem | idem |
| **2019/20** | **29,7 %** (pauvreté extrême **4,5 %**) | **OFF-REPRO** (annonce CAPMAS du 3/12/2020, comptes rendus : Ahram Online 396107, Daily News Egypt 3/12/2020, vetogate 4717977, elbalad 4598031) | « 29,7 % en 2019/20 contre 32,5 % en 2017/18, baisse de 2,8 points, la première depuis 20 ans » ; fichier CAPMAS **non lu** |
| **2021/22** | **33,5 %** (calcul CAPMAS publié le 21/12/2026) | **PRESSE** (Reuters, repris par Zawia3 22/12/2026, Sowetan, Devdiscourse, Business Day) | CAPMAS n'avait **pas publié** le taux 2021/22 en 2022-2025 ; seul l'indice multidimensionnel (novembre 2024, 21,3 %) et la moitié des microdonnées ; document CAPMAS 2026 **non lu** |
| **2023/24** | **36,6 %** (46,9 % sans soutien public ; ligne de pauvreté 25 523-28 466 EGP/an/personne ; indice multidimensionnel 23,8 %) | **PRESSE** | idem ; échantillon 27 008 ménages prévus, 24 350 répondants (96 802 personnes) |

**Alerte de datation** : tous les éléments 2021/22 et 2023/24 viennent d'un seul article de presse du 22/12/2026 (date du jour de la passe) : à vérifier sur le communiqué/rapport CAPMAS avant tout usage. L'article affirme aussi, sans pièce lue ici, que l'agence a estimé que « le soutien public réduit la pauvreté de 10,3 points » et que « ≈ 70 % des bénéficiaires de Takaful et Karama appartiennent aux segments les plus pauvres » (PRESSE).
**Information de méthode (PRESSE)** : le Fonds monétaire international avait fixé en 2024 un jalon structurel (publication complète des résultats du dernier sondage au 31/7/2024) ; la 4ᵉ revue (juillet 2025) dit que le dernier rapport est paru en novembre 2024 (non lu : à confirmer dans le rapport du FMI).

## B2. Part des ménages couverts par les cartes de rationnement, Takaful/Karama, pensions

| Fait | Valeur | Statut | Source |
|:--|:--|:--|:--|
| Cartes de rationnement : couverture des ménages, 2019/20 | **84 %** des ménages (88,5 % « avant cette enquête », c.-à-d. 2017/18) ; **91,1 % rural, 74,9 % urbain** | **OFF-REPRO** (propos de Taher Hassan Saleh, directeur de l'enquête, et du président du CAPMAS, Khairat Barakat, 3/12/2020) | elbalad.news/4598031 ; la baisse est attribuée au « nettoyage » du fichier par le ministère de l'Approvisionnement. Document CAPMAS non lu |
| Revenu net moyen annuel des ménages 2019/20 | 115,8 mille EGP (2017/18 : 108,9) selon cette reprise ; **mais** Zawia3 écrit 60,4 → 69,1 mille EGP : **les deux versions diffèrent** ; non tranché | PRESSE | elbalad 4598031 ; zawia3.com/en/poverty-rate |
| Effet du soutien alimentaire sur la part de l'alimentation | −3 points de pourcentage ; « les pauvres reçoivent 1 420 EGP par an » de subvention | OFF-REPRO | elbalad 4598031 (Heba El-Laithy, conseillère CAPMAS) |
| Cartes et pain par décile | cartes : 88 % (2017/18) → **76 %** (2019/20) des ménages des **deux déciles supérieurs** ; pain subventionné : 74 % → **60 %** | **ORG-INT** (« HIECS 2019/2020 », calculs Banque mondiale) | PER § 74 ; CCDR p. ~6 |
| Couverture du programme alimentaire par décile (revenu de marché) | de **96 %** (décile le plus pauvre) à **74 %** (le plus riche) | ORG-INT | CCDR background note, § « Figure 3a » |
| Takaful et Karama | **86 %** des bénéficiaires dans les 40 % de ménages les plus pauvres ; incidence ≈ 10 % par décile, un peu moins aux déciles supérieurs ; couverture 3,37 millions de ménages (Table 2.2) | ORG-INT | PER § 74 et fig. 2.12 ; CCDR |
| Pensions NOSI par quintile | « plus de **trois fois plus** de ménages dans les quintiles supérieurs que dans le quintile inférieur ont au moins un bénéficiaire NOSI » ; figure 3.6 (valeurs non extraites : image) | ORG-INT | PER § 182, fig. 3.6 « HHs with at least one NOSI pension beneficiary (OA, DIS, Surv) » |
| Effet sur la pauvreté (HIECS 2017/18) | programmes d'assistance sociale : −6,5 points ; politique budgétaire nette (hors santé et éducation) : −2,4 points | ORG-INT | PER § 7 |
| Même étude, ancrage HIECS 2015 | PWP 8824 (avril 2019, HIECS 2015) ; allocation de la carte portée de 21 à 50 EGP/pers. en 2018 | ORG-INT | PWP 8824, § 149 |

Les valeurs par décile des figures du PER (2.12, 2.18, 3.6) sont en **graphiques** : à lire sur image si on veut publier des chiffres (non fait). **Aucune** part « pensions » par décile n'est donnée en chiffre dans les textes lus.

## B3. Études d'incidence (statut distinct : études)

| Étude | Données | Contenu pertinent | Statut |
|:--|:--|:--|:--|
| Lara Ibarra, Sinha, Fayez, Jellema, *Impact of Fiscal Policy on Inequality and Poverty in the Arab Republic of Egypt*, Policy Research Working Paper 8824, Banque mondiale, avril 2019 | HIECS 2015 | incidence fiscale (CEQ) ; baisse de l'inégalité due aux transferts directs | ORG-INT (étude) |
| Banque mondiale, *Egypt Public Expenditure Review for the Human Development Sectors* (2022), chap. 2 (assistance sociale) et 3 (pensions) | HIECS 2017/18 et 2019/20 ; rapport NOSI 2020/21 ; outil « Fiscal Incidence Analysis Tool » (World Bank & MoF 2022) | voir B2 | ORG-INT (étude) |
| Banque mondiale, *Egypt CCDR background note : A people-centered green transformation* (2022) | HIECS 2019/20 | couverture alimentaire par décile ; Takaful/Karama | ORG-INT (étude) |
| Breisinger et al., *From Food Subsidies to Cash Transfers: Assessing Economy-Wide Benefits and Trade-Offs in Egypt*, Journal of African Economies 33(2), 2024 (IFPRI/CGSpace) | enquête 2019 | « nearly 65 % of households still received food ration cards in 2019 and 73 % benefited [from bread ?] » (extrait de résumé de moteur de recherche, **non ouvert**) | IFPRI/OUP, étude (non lu : vérifier) |
| Banque mondiale, document P1759070… (PER ci-dessus) | idem | — | — |
| Banque mondiale, IFPRI, ERF (Heba El-Laithy, 2023) : estimations indépendantes 33,3 % (2021/22) et 35,7 % (2022/23) | HIECS | rapportées par Zawia3 (PRESSE) | non lu |

## B4. Fiches de recherches infructueuses (Partie B)

- **R-HIECS-1 (proposée)** — Objet : tableaux CAPMAS d'incidence par décile (cartes de rationnement, Takaful/Karama, pensions) dans les rapports HIECS 2017/18, 2019/20, 2021/22, 2023/24. Requêtes lancées le 2026-12-22 : « CAPMAS poverty rate 29.7% 2019/2020 … », « الجهاز المركزي … نسبة الفقر 29.7% … تكافل وكرامة بطاقات التموين », « Egypt HIECS 2019/20 incidence of subsidies … World Bank IFPRI », « CAPMAS poverty rate 2021/22 … » (4 recherches). **Aucun PDF CAPMAS** retrouvé (pas de lien vers le rapport de 2019/20 ; `capmas.gov.eg:8080/api/Publication/…` non testé pour la publication « بحث الدخل والإنفاق والاستهلاك »). Couverture : résultats de recherche seulement. À rejouer : API CAPMAS (cf. registre, entrée « versements du ministère de la Solidarité », motif `/api/Publication/Search`) avec le mot « الدخل والإنفاق » ; catalogue de microdonnées `censusinfo.capmas.gov.eg/metadata-en-v4.2` (catalogues 747 et antérieurs) ; ERF data portal (catalog/309).
- **R-HIECS-2 (proposée)** — Objet : taux de pauvreté 2021/22 et 2023/24 officiels : communiqué CAPMAS du 21/12/2026. Où : capmas.gov.eg, presse officielle (Ahram Online). Lu : presse seule.

---
## Références candidates

Clés déjà présentes : `loi148-2019`, `dec2437-2021`, `nosi-bornes-*`, `nosi-pension-increase-2022/2026`, `president-decision-*` (proposées par `doc-prestations-148-2019.md`). Ne pas doublonner.

```json
[
  {"id": "worldbank-egypt-per-human-development-2022", "type": "report", "title": "Egypt Public Expenditure Review for the Human Development Sectors", "author": [{"literal": "World Bank"}], "publisher": "World Bank", "issued": {"date-parts": [[2022, 9]]}, "language": "en", "note": "Chapter 3: NOSI finances 2019/20-2020/21 (Tables 3.1, 3.3, 3.5) from NOSI Annual Report 2020/21; HIECS 2017/18 and 2019/20 incidence. International-organisation study.", "URL": "https://documents1.worldbank.org/curated/en/099445109262214705/pdf/P1759070aeb0780aa086f90926669758dba.pdf"},
  {"id": "worldbank-egypt-ccdr-people-centered-2022", "type": "report", "title": "Egypt CCDR background note: A people-centered green transformation", "author": [{"family": "Cortes Rodriguez", "given": "Camila"}, {"family": "Genoni", "given": "Maria Eugenia"}, {"family": "Lozano Gracia", "given": "Nancy"}, {"family": "Sanchez Hernandez", "given": "Tania Evelyn"}], "publisher": "World Bank", "issued": {"date-parts": [[2022]]}, "language": "en", "URL": "https://documents1.worldbank.org/curated/en/099222103142327400/pdf/P1772920918bba08e086cb028764b0d93b1.pdf"},
  {"id": "worldbank-pwp8824-2019", "type": "report", "title": "Impact of Fiscal Policy on Inequality and Poverty in the Arab Republic of Egypt", "author": [{"family": "Lara Ibarra", "given": "Gabriel"}, {"family": "Sinha", "given": "Nistha"}, {"family": "Fayez", "given": "Rana"}, {"family": "Jellema", "given": "Jon"}], "collection-title": "Policy Research Working Paper", "number": "8824", "publisher": "World Bank", "issued": {"date-parts": [[2019, 4]]}, "language": "en", "URL": "https://documents1.worldbank.org/curated/en/617221555617293604/pdf/Impact-of-Fiscal-Policy-on-Inequality-and-Poverty-in-the-Arab-Republic-of-Egypt.pdf"},
  {"id": "capmas-social-services-bulletin-2022", "type": "report", "title": "النشرة السنوية لإحصاء الخدمات الاجتماعية 2022 (Annual Bulletin of Social Services Statistics 2022)", "author": [{"literal": "CAPMAS"}], "publisher": "Central Agency for Public Mobilization and Statistics", "issued": {"date-parts": [[2023]]}, "language": "ar", "note": "Summary table 2017-2022, p. 20: NOSI pensions paid and beneficiaries."},
  {"id": "capmas-social-services-bulletin-2024", "type": "report", "title": "النشرة السنوية لإحصاء الخدمات الاجتماعية 2024", "author": [{"literal": "CAPMAS"}], "publisher": "Central Agency for Public Mobilization and Statistics", "issued": {"date-parts": [[2025]]}, "language": "ar", "note": "Summary table 2023-2024, p. 20."},
  {"id": "mof-financial-statement-2024-25", "type": "report", "title": "البيان المالي عن مشروع الموازنة العامة للدولة للسنة المالية 2024/2025", "author": [{"literal": "Ministry of Finance (Egypt)"}], "language": "ar", "note": "Item (4): Treasury contribution to pension funds, Law 148/2019 art. 111: EGP 214,228 m, of which bonds EGP 71,577 m."},
  {"id": "mof-financial-statement-2022-23", "type": "report", "title": "البيان المالي عن مشروع الموازنة العامة للدولة للسنة المالية 2022/2023", "author": [{"literal": "Ministry of Finance (Egypt)"}], "language": "ar", "note": "Annuity EGP 190,600 m, of which bonds EGP 63,600 m."},
  {"id": "mof-financial-statement-2023-24", "type": "report", "title": "البيان المالي عن مشروع الموازنة العامة للدولة للسنة المالية 2023/2024", "author": [{"literal": "Ministry of Finance (Egypt)"}], "language": "ar", "note": "Annuity EGP 202,055 m, of which bonds EGP 67,352 m."},
  {"id": "capmas-poverty-announcement-2020", "type": "webpage", "title": "Egypt's poverty rate declines to 29.7%: CAPMAS", "author": [{"literal": "Ahram Online"}], "issued": {"date-parts": [[2020, 12, 3]]}, "note": "Press report of the CAPMAS announcement (HIECS 2019/20). Press, not an official document.", "URL": "https://english.ahram.org.eg/NewsContent/3/12/396107/Business/Economy/Egypt%E2%80%99s-poverty-rate-declines-to--CAPMAS.aspx"}
]
```
(Les clés `mof-financial-statement-*` pourraient déjà exister sous un autre nom : vérifier `scripts/references.py`. Les années de publication des البيان المالي ne sont pas portées ci-dessus : à compléter.)

## Entrées de registre candidates

```yaml registre
- nom: Banque mondiale — Egypt Public Expenditure Review for the Human Development Sectors (2022)
  url: https://documents1.worldbank.org/curated/en/099445109262214705/pdf/P1759070aeb0780aa086f90926669758dba.pdf
  pilier: securite_sociale
  statut: "annonce"
  verifie_le: 2026-12-22
  fichier: corpus/egypte/worldbank-egypt-human-development-per-2022-en.pdf
  notes: >
    Source non nationale (organisation internationale). Tableaux 3.1, 3.3, 3.5 (finances et réserves de la NOSI 2019/20 et 2020/21,
    compilés par la Banque mondiale d'après le rapport annuel NOSI 2020/21, introuvable) : cotisations 113,8 et 128,4 Md ;
    annuité du Trésor 160,5 et 170,0 Md dont obligations 70,1 et 70,8 Md ; revenus de placement 39,7 et 45,9 ; recettes 322,0 et 357,9 ;
    dépenses 228,3 et 259,2 ; réserves 419,7 et 497,9 Md. Incidence HIECS 2017/18 et 2019/20 (cartes 88 % → 76 % décile supérieur).
    sha256 6f3f46b8…
- nom: Banque mondiale — PWP 8824, Impact of Fiscal Policy on Inequality and Poverty in Egypt (avril 2019)
  url: https://documents1.worldbank.org/curated/en/617221555617293604/pdf/Impact-of-Fiscal-Policy-on-Inequality-and-Poverty-in-the-Arab-Republic-of-Egypt.pdf
  pilier: microdonnees
  statut: "annonce"
  fichier: corpus/egypte/worldbank-pwp8824-fiscal-policy-inequality-egypt-2019-en.pdf
  notes: Étude d'incidence sur HIECS 2015 (source non nationale).
```
Entrée de mise à jour pour l'entrée « Assurance sociale — loi 148/2019 » : décomposition espèces/obligations de l'annuité (tableau A3) 2022/23-2026/27 lue au البيان المالي.

## Notions à glossaire (arabe — anglais)

الهيئة القومية للتأمين الاجتماعي (National Organization for Social Insurance, NOSI) ; القسط السنوي المستحق للهيئة (Treasury annuity, Law 148/2019 art. 111) ; مساهمة الخزانة العامة في صناديق المعاشات (Treasury contribution to pension funds) ; سندات على الخزانة العامة (Treasury bonds issued to NOSI, ch. 8) ; سداد القروض (Loan repayment, chapter 8) ; الحساب الختامي (final account) ; بحث الدخل والإنفاق والاستهلاك (Household Income, Expenditure and Consumption Survey, HIECS) ; خط الفقر (poverty line) ; الفقر متعدد الأبعاد (multidimensional poverty) ; بطاقات التموين (ration cards / smart food cards) ; دعم الخبز البلدي (Baladi bread subsidy) ; تكافل وكرامة (Takaful and Karama) ; معاش الضمان الاجتماعي (Social-Solidarity pension) ; ورثة (heirs / survivors) ; أرباب المعاشات (pensioners).

## Lacunes

1. Rapport annuel et compte définitif NOSI (cotisations, placements, pensions, dépenses) pour 2015/16-2018/19 et 2021/22-2024/25 : **introuvables** ; seulement 2019/20-2020/21 en seconde main (ORG-INT).
2. Part des obligations dans l'annuité **réalisée** : non trouvée ; seules les prévisions de budget 2022/23-2026/27 et la décomposition 2019/20-2020/21 (ORG-INT).
3. Annuité 2021/22 : le البيان المالي 2021/22 (« mof-bayan-maly-2021-22-ar.pdf ») a été survolé (la rubrique texte n'a pas été trouvée par les motifs utilisés) ; ligne ch. 4 « مساهمات في صناديق المعاشات » = 130 000 (lu en l. 2930) mais décomposition non lue. 2019/20 et 2020/21 : décomposition seulement ORG-INT.
4. CAPMAS : pensions NOSI 2024/25 non publiées au corpus ; assurés NOSI (millions) non extraits ; la rupture mensuel/annuel avant 2020 interdit une série longue.
5. HIECS : aucun rapport/communiqué CAPMAS lu ; taux 2015, 2017/18, 2019/20 par presse ; 2021/22 et 2023/24 par une seule source de presse récente ; aucun décile/quintile chiffré pour les cartes, Takaful/Karama et pensions.
6. Études IFPRI (Breisinger et al.) non ouvertes ; FMI Article IV/EFF non relus ; CAO non interrogée.

## Reports pour le backlog

- [ ] Ouvrir `censusinfo.capmas.gov.eg/metadata-en-v4.2/index.php/catalog/747` (et 2019/20, 2017/18) : rapports HIECS, tableaux de couverture par décile ; tester l'API CAPMAS (publication « بحث الدخل والإنفاق »).
- [ ] Lire sur image les figures PER 2.12, 2.18, 3.6 (par décile/quintile) — étude, marquer ORG-INT.
- [ ] OCR page à page du compte définitif (ch. 4 et ch. 8) pour la part en obligations réalisée ; lire le البيان المالي 2021/22 pour l'annuité 2021/22 ; lire les tableaux « Social security funds » des revues FMI (EFF 2023-2026).
- [ ] Wayback CDX sur `nosi.gov.eg/*` (PDF) : rapports annuels ; demande au portail NOSI.
- [ ] Vérifier le bond de +34 % des pensions NOSI (2022/23 → 2023/24) dans le bulletin CAPMAS 2024 (tableaux détaillés) avant toute publication.
- [ ] Lire le tableau des assurés NOSI (millions) dans les bulletins CAPMAS 2019-2024.
- [ ] Verser les lignes de provenance des 3 PDF Banque mondiale ; décider s'ils entrent au registre.

## Lecture rattachée aux entrées existantes « CAPMAS — statistiques / bulletin des services sociaux »

(Candidat retiré du bloc : fichiers déjà au registre.)

    - nom: Égypte — CAPMAS, bulletin annuel des statistiques des services sociaux, tableau récapitulatif (pensions NOSI, 2016/17-2023/24)
      pilier: securite_sociale
      statut: "verifie"
      verifie_le: 2026-12-22
      fichier: corpus/egypte/capmas-ihsaat-khadamat-ijtimaiya-2022-ar.pdf (p. 20), corpus/egypte/capmas-nachra-khadamat-ijtimaiya-2024-ar.pdf (p. 20)
      notes: >
        Valeur annuelle et nombre de bénéficiaires NOSI (secteurs public-entreprises et privé) 2019/20-2023/24 ; 2016/17-2018/19 = mois de juin seulement.
        Chiffres lus sur image (la couche texte les perd). Voir tableau A1 de `docs/notes/doc-nosi-hiecs.md`.
