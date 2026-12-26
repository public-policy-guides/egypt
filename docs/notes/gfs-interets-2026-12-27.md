# Intérêts GFS : élimination entre le budget et la NIB / les caisses d'assurance sociale

Note de recherche du 2026-12-27, qui fait suite à `gfs-perimetre-2026-12-26.md` (point 4). Lecture seule : **aucune capture
faite** (voir « Captures »). Pages : « PDF p. » = rang de la page dans le fichier ; « p. imprimée » = folio imprimé.

## Question

Les intérêts de S13 (FMI, GFS, base caisse) sont inférieurs de 8 à 10 Md EGP à ceux du budget (S1311B) en 2009-2011, et
l'élimination se fait entre S1311B et S1311, c'est-à-dire entre le budget et les unités extrabudgétaires (calcul de la note du
26/12). Une source établit-elle que la cause est l'élimination, à la consolidation, des intérêts versés par le budget à la NIB et
aux caisses d'assurance sociale (SIF) qui détiennent sa dette ?

## Sources lues

| # | Source | Accès | Lieu | Citation courte |
|---|---|---|---|---|
| S1 | FMI, *GFSM 2014* | https://www.imf.org/external/Pubs/FT/GFS/Manual/2014/gfsfinal.pdf (403 en direct) ; lu par Wayback : http://web.archive.org/web/20261202182923/https://www.imf.org/external/Pubs/FT/GFS/Manual/2014/gfsfinal.pdf | § 3.152, PDF p. 86 (p. imprimée 62) ; § 3.162, PDF p. 87 (p. 63) | § 3.152 : « if one general government unit owns a bond issued by a second general government unit […] the interest related to this bond is consolidated, so that the interest revenue and expense of the consolidated account exclude the interest paid by the debtor general government unit to the creditor general government unit » ; § 3.162 : « Interest income/expense » figure parmi les principales opérations à consolider |
| S2 | FMI, DSBB, SDDS Égypte, DQAF, catégorie « General government operations » (GGO00) | Page : https://dsbb.imf.org/sdds/dqaf-base/country/EGY/category/GGO00 (rendue par script). Lue par l'API JSON qui l'alimente : `https://dsbb.imf.org/api/report/getDQAFIndicators?countryType=SDDS&CountryCode=EGY&CategoryCode=GGO00&clientLocPath=<URL de la page>` (lue le 27/12/2026 ; métadonnées non datées dans la réponse) | rubrique 5.1.1 « Statistical presentation » ; 3.2.1 « Scope of the data » ; 3.3.2 « Other statistical procedures » | 5.1.1 : « The data are presented on a consolidated basis, eliminating the transactions among government units, National Investment Bank (NIB), and the Social Insurance Funds (SIFs) » ; 3.2.1 : « The main revenue sources for the NIB are the surpluses of the SIFs, savings certificates, and postal savings » |
| S3 | FMI, DSBB, SDDS Égypte, DQAF, catégorie « Central government debt » (CGD00) | même API, `CategoryCode=CGD00` | rubrique 5.1.1 | la dette de l'administration centrale publiée « exclude[s] the operations of extrabudgetary units, Social Insurance Funds (SIFs) » (dette du seul secteur budgétaire, non consolidée) |
| S4 | MoF Égypte, *General Economic and Financial Outlook* (section 1, 8 p., modifié le 29/04/2024 selon les métadonnées du PDF) | https://assets.mof.gov.eg/files/05e26e10-06d9-11ef-afb3-d92c6bef1e0b.pdf (404 en direct le 27/12) ; lu par Wayback : http://web.archive.org/web/20251223202953/https://assets.mof.gov.eg/files/05e26e10-06d9-11ef-afb3-d92c6bef1e0b.pdf | PDF p. 4, tableau D « Fiscal Sector », note 7/ | « Includes consolidated operations for the budget sector, National Investment Bank (NIB), and Social Insurance Funds (SIF). Data are prepared on consolidated basis; excluding financial interrelations between the three bodies » (les cellules « Consolidated General Government » sont vides : « -- ») |
| S5 | FMI, CR 15/33 (Article IV 2014) | corpus `imf/imf-cr15-33-egypte-article-iv-2014-en.pdf` | § 9, PDF p. 12 | « Budget sector debt rose to 95.5 percent of GDP, while general government debt rose to 90.5 percent of GDP (a lower level because of cross holdings of debt by social insurance funds) » |
| S6 | FMI, CR 26/224 | corpus `imf/imf-cr-26-224-egypte.pdf` | Figure 2 « Debt Coverage and Disclosures », PDF p. 67 (p. imprimée 62) ; tableau de dette, note 1/, PDF p. 63 (p. 58) ; TMU, PDF p. 126 (p. 121) | Fig. 2, « Reporting on Intra-government Debt Holdings » : dette émise par l'administration centrale budgétaire et détenue par les fonds extrabudgétaires 0,5, par les caisses de sécurité sociale 8,2, total 8,7 (unité non imprimée ; année non précisée sur la page). Note 1/ p. 63 : la dette du secteur budgétaire « does not consolidate with the pension fund (SIF) and the National Investment Bank of Egypt (NIB), unlike the general government debt concept ». TMU : données à transmettre sur la « Debt of the budget sector […] by debt holder, including debt to the NIB, the SIFs » et le « stock of bonds issued by the budget sector to the NIB and the SIFs » |
| S7 | FMI, *Report on Government Finance and Public Sector Debt Statistics TA, Egypt* (HLS n° 2024/005, février 2024) | https://www.imf.org/-/media/files/publications/hls/2024/english/hlsea2024005.pdf | **non lu** | 403 (web_fetch), page de notice 403, eLibrary 403, aucune copie Wayback (`archive.org/wayback/available` : vide) |

Sources du corpus relues pour ce point (aucune ne parle d'intérêts versés à la NIB ou aux SIF) : CR 10/94, CR 15/33, CR 26/224
(recherche plein texte « interest » croisée avec NIB / SIF / pension / social insurance / intra / holding).

## Affirmations et statut

1. **Règle** : la consolidation GFS élimine les intérêts versés par une unité des administrations à une autre qui détient sa dette. **verifie** (S1 § 3.152, § 3.162).
2. **Pratique égyptienne** : les statistiques des administrations publiques (budget + NIB + SIF) sont consolidées en éliminant les opérations entre ces unités. **verifie** (S2 rubrique 5.1.1 ; S4 note 7/). Les deux textes sont **génériques** : ils ne nomment pas les intérêts.
3. **Dette croisée** : la NIB et les SIF détiennent de la dette émise par le secteur budgétaire. **verifie** pour 2013/14 (S5 : écart de 5 points de PIB entre dette budgétaire et dette des administrations, attribué aux « cross holdings » des SIF) et pour la période récente (S6 : obligations émises par le budget au profit de la NIB et des SIF ; détentions intra-administrations de 0,5 + 8,2). **a_verifier** pour 2008/09-2010/11 (aucune source lue ne donne la détention à ces dates) et pour l'unité et l'année du tableau S6.
4. **Ressources de la NIB** : excédents des SIF, certificats d'épargne, épargne postale. **verifie** (S2 rubrique 3.2.1). Que la NIB prête au Trésor (et non seulement aux projets et aux autorités économiques) n'est pas écrit dans S2 ; il est implicite dans S6 (« debt to the NIB »). **annonce** (S6, sans montant pour 2009-11).
5. **Cause de l'écart d'intérêts de 2009-2011** : intérêts versés par le budget à la NIB (et, dans une moindre mesure, aux SIF), éliminés à la consolidation. **a_verifier, mais fortement étayé** : la cause découle de la combinaison 1 + 2 + 3 et du calcul de la note du 26/12 (élimination de 8,0 à 9,5 Md entre S1311B et S1311, où la NIB est la seule unité extrabudgétaire ; 0,4 à 0,8 Md de plus entre S1311 et S13, au niveau où entrent les SIF, dont les intérêts versés sont nuls). Aucune source lue n'écrit en toutes lettres « intérêts versés par le budget à la NIB » ni n'en donne le montant.
6. Lecture possible de la répartition NIB / SIF (dette des SIF placée à la NIB, puis prêtée par la NIB au budget, ce qui ferait passer la plus grande partie des intérêts par la NIB) : **à reconstituer**, aucune source. Ne pas l'écrire dans une page.

## Conclusion

Le **mécanisme** est établi : règle GFS (S1), pratique de consolidation déclarée par l'Égypte au FMI (S2, S4) et détention de dette
budgétaire par la NIB et les SIF (S5, S6). Le **montant** n'est pas établi : aucune source accessible ne décompose les intérêts éliminés,
et S7 (assistance technique FMI de 2024), qui pourrait le faire, est inaccessible. Pour une page publiée, on peut écrire sans risque :
« les intérêts des administrations publiques (FMI) sont inférieurs à ceux du budget parce que les statistiques des administrations sont
consolidées : les opérations entre le budget, la NIB et les caisses d'assurance sociale, qui détiennent une partie de la dette
budgétaire, sont éliminées » (sources S2, S5, S1). Il faut s'en tenir là : aucun montant ne doit être attribué à la NIB ou aux SIF.
Le statut de la cause passe de « a_verifier, aucune source » à « a_verifier, mécanisme sourcé, montant indécidable ».

<!-- TODO (documentaliste) : lire S7 (HLS 2024/005, 2 p.) au navigateur ; chercher une série MoF « interest paid to NIB » dans le
البيان المالي (chapitre فوائد : ventilation par détenteur, فوائد محلية لبنك الاستثمار القومي ?), non faite ici faute de temps. -->

## Captures

Aucune. Les appels `ppg-capture` (forme prescrite, puis `--list`) ont été arrêtés par le garde-fou de données de l'agent (« écriture sous
une racine de données, sans interface pour demander l'accord »), bien que `ppg-where --tool ppg-capture corpus/imf` réponde « allowed ».
Je n'ai pas contourné le garde-fou. Il reste à capturer, depuis `~/data/policy-guides-sources/egypt` (dossier producteur existant : `corpus/imf`, et non `corpus/fmi`) :

```
uv run --project ~/projets/public-policy-guides/egypt ppg-capture corpus/imf imf-gfsm-2014-en.pdf https://www.imf.org/external/Pubs/FT/GFS/Manual/2014/gfsfinal.pdf --note 'GFSM 2014 ; consolidation des intérêts § 3.152, 3.162' --fallback
uv run --project ~/projets/public-policy-guides/egypt ppg-capture corpus/imf imf-dsbb-sdds-egy-dqaf-ggo00-2026-12-27.json 'https://dsbb.imf.org/api/report/getDQAFIndicators?countryType=SDDS&CountryCode=EGY&CategoryCode=GGO00&clientLocPath=https%3A%2F%2Fdsbb.imf.org%2Fsdds%2Fdqaf-base%2Fcountry%2FEGY%2Fcategory%2FGGO00' --note 'DQAF Égypte, opérations des administrations publiques : consolidation budget/NIB/SIF (5.1.1)'
uv run --project ~/projets/public-policy-guides/egypt ppg-capture corpus/imf imf-dsbb-sdds-egy-dqaf-cgd00-2026-12-27.json 'https://dsbb.imf.org/api/report/getDQAFIndicators?countryType=SDDS&CountryCode=EGY&CategoryCode=CGD00&clientLocPath=https%3A%2F%2Fdsbb.imf.org%2Fsdds%2Fdqaf-base%2Fcountry%2FEGY%2Fcategory%2FCGD00' --note 'DQAF Égypte, dette de l administration centrale : couverture'
uv run --project ~/projets/public-policy-guides/egypt ppg-capture corpus/mof mof-general-economic-financial-outlook-2024-04-en.pdf https://assets.mof.gov.eg/files/05e26e10-06d9-11ef-afb3-d92c6bef1e0b.pdf --note 'MoF, General Economic and Financial Outlook, section 1 ; note 7/ consolidation budget/NIB/SIF' --fallback
uv run --project ~/projets/public-policy-guides/egypt ppg-capture corpus/imf imf-hls-2024-005-egypte-gfs-psds-en.pdf https://www.imf.org/-/media/files/publications/hls/2024/english/hlsea2024005.pdf --note 'IMF HLS 2024/005, AT GFS et dette du secteur public' --fallback
```

(Pour le JSON DQAF, `--accept-html` est inutile : la réponse est du JSON. Le paramètre `clientLocPath` est exigé par l'API.)

## Propositions d'entrées de registre

```yaml
- id: imf-gfsm-2014
  producteur: FMI
  titre: "Government Finance Statistics Manual 2014"
  date: 2014
  url: https://www.imf.org/external/Pubs/FT/GFS/Manual/2014/gfsfinal.pdf
  archive: http://web.archive.org/web/20261202182923/https://www.imf.org/external/Pubs/FT/GFS/Manual/2014/gfsfinal.pdf
  fichier: corpus/imf/imf-gfsm-2014-en.pdf   # à capturer
  langue: en
  usage: "consolidation des intérêts entre unités des administrations (§ 3.152, PDF p. 86 ; § 3.162, PDF p. 87)"
  statut: lu (Wayback), non capturé
- id: imf-dsbb-sdds-egy-dqaf-ggo
  producteur: FMI (DSBB) ; métadonnées fournies par le MoF égyptien
  titre: "SDDS, Égypte, DQAF, General government operations (GGO00)"
  date: consulté le 2026-12-27 (non daté dans la réponse)
  url: https://dsbb.imf.org/sdds/dqaf-base/country/EGY/category/GGO00
  url_donnees: "https://dsbb.imf.org/api/report/getDQAFIndicators?countryType=SDDS&CountryCode=EGY&CategoryCode=GGO00&clientLocPath=…"
  fichier: corpus/imf/imf-dsbb-sdds-egy-dqaf-ggo00-2026-12-27.json   # à capturer
  langue: en
  usage: "couverture des administrations publiques (budget, NIB, SIF) ; consolidation éliminant les opérations entre ces unités (5.1.1)"
  statut: lu, non capturé
- id: imf-dsbb-sdds-egy-dqaf-cgd
  producteur: FMI (DSBB)
  titre: "SDDS, Égypte, DQAF, Central government debt (CGD00)"
  date: consulté le 2026-12-27
  url: https://dsbb.imf.org/sdds/dqaf-base/country/EGY/category/CGD00
  fichier: corpus/imf/imf-dsbb-sdds-egy-dqaf-cgd00-2026-12-27.json   # à capturer
  langue: en
  usage: "dette publiée = secteur budgétaire, hors NIB et SIF (5.1.1)"
  statut: lu, non capturé
- id: mof-general-economic-financial-outlook-2024
  producteur: Ministère des Finances (Égypte)
  titre: "General Economic and Financial Outlook (section 1)"
  date: 2024-04-29   # date de modification du PDF (métadonnées), à confirmer
  url: https://assets.mof.gov.eg/files/05e26e10-06d9-11ef-afb3-d92c6bef1e0b.pdf
  archive: http://web.archive.org/web/20251223202953/https://assets.mof.gov.eg/files/05e26e10-06d9-11ef-afb3-d92c6bef1e0b.pdf
  fichier: corpus/mof/mof-general-economic-financial-outlook-2024-04-en.pdf   # à capturer
  langue: en
  usage: "note 7/ du tableau D (PDF p. 4) : administrations consolidées, hors relations financières entre budget, NIB et SIF"
  statut: lu (Wayback ; 404 en direct), non capturé
- id: imf-hls-2024-005-egypte
  producteur: FMI
  titre: "Arab Republic of Egypt: Report on Government Finance and Public Sector Debt Statistics Technical Assistance (HLS 2024/005)"
  date: 2024-02
  url: https://www.imf.org/-/media/files/publications/hls/2024/english/hlsea2024005.pdf
  langue: en
  statut: non lu (403 ; pas de copie Wayback)
```

## Propositions de références CSL-JSON

```json
[
  {
    "id": "imf-gfsm-2014",
    "type": "book",
    "author": [{"literal": "International Monetary Fund"}],
    "title": "Government Finance Statistics Manual 2014",
    "publisher": "International Monetary Fund",
    "publisher-place": "Washington, DC",
    "issued": {"date-parts": [[2014]]},
    "URL": "https://www.imf.org/external/Pubs/FT/GFS/Manual/2014/gfsfinal.pdf",
    "language": "en"
  },
  {
    "id": "imf-dsbb-sdds-egy-dqaf-ggo",
    "type": "webpage",
    "author": [{"literal": "International Monetary Fund"}],
    "title": "Egypt: DQAF view, General government operations",
    "container-title": "Dissemination Standards Bulletin Board (SDDS)",
    "URL": "https://dsbb.imf.org/sdds/dqaf-base/country/EGY/category/GGO00",
    "accessed": {"date-parts": [[2026, 12, 27]]},
    "language": "en"
  },
  {
    "id": "imf-dsbb-sdds-egy-dqaf-cgd",
    "type": "webpage",
    "author": [{"literal": "International Monetary Fund"}],
    "title": "Egypt: DQAF view, Central government debt",
    "container-title": "Dissemination Standards Bulletin Board (SDDS)",
    "URL": "https://dsbb.imf.org/sdds/dqaf-base/country/EGY/category/CGD00",
    "accessed": {"date-parts": [[2026, 12, 27]]},
    "language": "en"
  },
  {
    "id": "mof-general-economic-financial-outlook-2024",
    "type": "report",
    "author": [{"literal": "Ministry of Finance, Arab Republic of Egypt"}],
    "title": "General Economic and Financial Outlook",
    "publisher": "Ministry of Finance",
    "publisher-place": "Cairo",
    "issued": {"date-parts": [[2024, 4]]},
    "URL": "https://assets.mof.gov.eg/files/05e26e10-06d9-11ef-afb3-d92c6bef1e0b.pdf",
    "language": "en",
    "note": "Date tirée des métadonnées du PDF (modification du 29/04/2024), à confirmer"
  },
  {
    "id": "imf-hls-2024-005-egypte",
    "type": "report",
    "author": [{"literal": "International Monetary Fund"}],
    "title": "Arab Republic of Egypt: Report on Government Finance and Public Sector Debt Statistics Technical Assistance",
    "collection-title": "High-Level Summary Technical Assistance Report",
    "number": "2024/005",
    "publisher": "International Monetary Fund",
    "publisher-place": "Washington, DC",
    "issued": {"date-parts": [[2024, 2]]},
    "URL": "https://www.imf.org/-/media/files/publications/hls/2024/english/hlsea2024005.pdf",
    "language": "en",
    "note": "Non lu (403)"
  }
]
```

## Reports et lacunes

- S7 (HLS 2024/005) : non lu (403 partout, pas de Wayback). Au navigateur.
- Ventilation des intérêts du budget par détenteur (NIB, SIF) dans le البيان المالي ou le compte définitif de 2008/09-2010/11 : non cherchée
  (temps) ; c'est la seule piste qui donnerait le montant.
- Unité et année du tableau des détentions intra-administrations de CR 26/224 (Fig. 2) : non imprimées sur la page.
- Rapports Article IV de 2005-2008 (part de la dette détenue par la NIB/SIF à l'époque) : non cherchés.

## Addendum (session principale, 2026-12-27)

Les cinq captures ont été faites par la session principale (ppg-capture ; DQAF avec `--accept-html`) et versées au registre
(sources PR #13, `verifie`). La fiche HLS 2024/005 a été obtenue par repli (4 p.) : elle dit que les administrations publiques
consolident le secteur budgétaire avec la NIB et l'Autorité nationale d'assurance sociale, rien sur les intérêts éliminés ni
leur montant. Conclusion inchangée : mécanisme sourcé, montant indécidable sans ventilation des intérêts par détenteur.
