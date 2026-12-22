# Note documentaire — « Other taxes » (timbre, foncier bâti, douane, droit de développement)

Passe du 2026-12-22, budget 45 min **dépassé sans avoir tout lu** : voir « Reports ». Rien n'est modifié
(ni registre, ni site). Déjà publié : `site/en/budget/_budget.qmd` (#sec-budget-taxes, tbl-other-taxes) donne
les recettes par groupe ; `_vat.qmd` donne les douanes (111 Md EGP en 2024/25) et la TVA. Le timbre sur les
opérations de bourse (76/2017, 199/2020, 153/2026) est **déjà au registre** (`verifie`) et publié dans
`impot-revenu.qmd` : rien à refaire, seulement à renvoyer.

## 1. Lignes de recette (série `data/series/impots-realise.csv`, millions EGP, dernière édition de chaque exercice ; lecture « couche texte » du البيان المالي)

| Impôt | Code | Libellé | 2008/09 | 2012/13 | 2017/18 | 2020/21 | 2024/25 |
|:--|:--|:--|--:|--:|--:|--:|--:|
| Timbre, total | `timbre_total` (tableau « revenu ») | الدمغة — جملة | 6 039 | 8 044 | 18 142 | 22 158 | 62 896 |
| – timbre spécifique (نوعية) | `timbre_specifique` | الدمغة النوعية | 5 165 | 5 248 | 13 459 | 19 647 | 56 848 |
| – timbre sur salaires | `timbre_salaires` | الدمغة على المرتبات | 874 | 2 796 | 4 683 | 2 511 | 6 048 |
| Foncier bâti | `autres_batiments` | ضريبة المبانى | 334 | 346 | 2 827 | 5 019 | 6 295 |
| Terrains (agricole/ vacants ?) | `autres_terrains` | ضريبة الأراضى | 278 | 185 | 149 | 140 | 42 |
| Terrains + bâtiments fusionnés | `autres_terrains_batiments` | 2020/21-2022/23 seulement (5 159 ; 4 599 ; 6 121) | | | | | |
| Droit de développement des ressources | `autres_developpement_ressources` | رسوم تنمية الموارد | 3 626 | 3 643 | 5 139 | 19 938 | 33 733 |
| Douanes, total | `douanes` / `douanes_ad_valorem` | إجمالى الضرائب الجمركية | 14 091 | 16 771 | 37 908 | 36 130 | 110 727 |

Série complète 2008/09-2024/25 disponible dans le CSV (extraite le 2026-12-22 ; non recopiée ici). Remarques :
- Le timbre est rangé par le البيان المالي dans les « impôts sur le revenu et assimilés » (tableau « revenu »),
  pas dans « autres impôts » : à dire dans le volume. Le « timbre spécifique » (الدمغة النوعية) englobe
  tous les timbres sauf ceux sur salaires ; la ligne ne détaille ni crédit bancaire, ni assurance, ni bourse
  (**ventilation non trouvée** : à chercher dans les rapports du compte définitif ou de l'Autorité fiscale).
- Rupture 2018/19 : timbre salaires 4 683 → 2 243 ; 2020/21 : droit de développement ×2 (9 588 → 19 938). Les causes
  ne sont **pas** établies par une source ; ne pas les attribuer à une loi sans la lire (hypothèses : 147/1984 modifié
  en 2017-2020 ; non vérifié).
- Les douanes comprennent les droits ad valorem, le tabac, amendes et saisies ; 2024/25 : 108 430 ad valorem.
- « Foncier » : `autres_batiments` = impôt de la loi 196/2008 (« ضريبة المبانى »). Famille : budgétaire (réalisé).

## 2. Droits de timbre (loi 111/1980)

**Texte fondateur.** Loi 111/1980 « بإصدار قانون ضريبة الدمغة » ; art. 2 de la loi d'émission abroge la loi 224/1951
(lu sur la reproduction lawhub, https://lawhub.info/eg/?p=11574 ; **statut : reproduction**). Deux types :
« دمغة نوعية » (montant fixe) et « دمغة نسبية » (proportionnelle) (art. 2 de la loi, texte web).
Copie du texte consolidé téléchargée : `corpus/egypte/manshurat-loi-111-1980-timbre-ar.pdf` (10 p., **scan sans
couche texte, non lu** : l'OCR n'a pas abouti dans le temps imparti). Règlement : arrêté du ministre des Finances
525/2006, modifié (15/2007, 779/2010, 271/2013, 335/2013, 330/2014 — liste de blog, th3accountant / mobarknew,
**presse/blog**, non vérifiée).

**Modifications relevées** (statut entre parenthèses) :
| Texte | Objet | Statut |
|:--|:--|:--|
| Décret-loi 53/2014 (JO n° 26 مكرر (أ), 30/6/2014) | IR et timbre ; titre « et la loi du timbre 111/1980 » | titre lu (dspace.id.com.eg) ; corps non lu |
| Loi 76/2017, art. 3 (JO 24 مكرر (ب), 19/6/2017) | art. 83 bis, 83 bis (1) : timbre de bourse 1,25 ‰ → 1,75 ‰ | **fac-similé/PDF de composition, déjà au registre** |
| Loi 199/2020, art. 1, 5 (JO 39 مكرر (ز), 30/9/2020) | art. 83 bis : 1,25 ‰ non-résidents, 0,5 ‰ résidents ; résidents exonérés dès la fin du report | déjà au registre |
| Loi 206/2020, art. 4 | abroge dans la loi 111/1980 les art. 6 (sauf al. 1), 10 al. 3-4, 17-20, 25, 26, 37 (procédures) | déjà au registre |
| **Loi 3/2022** (JO 3 مكرر (هـ), 26/1/2022), art. 5 | les services de publicité passent à la TVA 14 % ; deux articles du timbre sont abrogés (numéros lus à l'OCR : « (..7) et (54) » — **illisibles, à relire sur l'image p. 9-10**) | PDF téléchargé `manshurat-loi-3-2022-tva-timbre-ar.pdf` (scan manshurat, OCR partiel) ; l'ancien taux de 20 % sur la publicité vient de l'ETA (actualité, `eta.gov.eg/ar/news/afa-alalanat-…`), **non lu au texte** |
| Loi de 2023 (JO n° 25 تابع, 15/6/2023 selon AHG ; adoptée par la Chambre le 24/5/2023 selon Maspero) | +1 point sur les primes d'assurance (art. 50, points 1-3 : assurance-vie 1 %, santé/accidents/responsabilité/obligatoires 1 %, transport 11 % minimum 1 EGP ; autres 11 %) ; droit de départ 100 EGP (50 pour les touristes vers 7 gouvernorats) ; 3 % sur achats en duty free (> 5 USD, minimum 1,5 USD) — ces deux derniers relèvent de **147/1984** ; modifie aussi la loi 24/1999 (spectacles) | **presse/cabinet** (a-h-g.net/en/the-stamp-tax-law-egypt ; lexismiddleeast 2021-12-14 pour le projet) ; **numéro de la loi non trouvé** ; ne pas confondre avec la loi 30/2023 (IR, JO 24 تابع) |
| Loi 153/2026 (JO 30 مكرر (أ), 28/7/2026) | art. 83 bis : 0,5 ‰ acheteur et vendeur, 0,25 ‰ le même jour | déjà au registre |

**Taux en vigueur lus seulement sur sources secondaires** (à contrôler sur le texte consolidé ou le JO avant tout
usage) : crédits et facilités bancaires : 0,4 % par an sur le solde de début de trimestre, partagé 50/50 banque-client
(PwC Worldwide Tax Summaries, https://taxsummaries.pwc.com/egypt/corporate/other-taxes ; openaccountants.com — indice
seulement). Les taux historiques depuis 2005 **ne sont pas établis** (« Antécédents » : taux d'origine 1980 ; relèvements
2006, 2014 non lus).

**Antécédents.** Loi 224/1951 (abrogée par l'art. 2 de la loi 111/1980, texte web lawhub) ; régime antérieur à 1951 et
époque coloniale : non cherché (renvoi : *Waqā'i‘ Miṣriyya*, à océriser).

## 3. Impôt sur les immeubles bâtis (loi 196/2008)

- **Texte** : loi 196/2008, JO n° 25 مكرر (ج), 23/6/2008 ; scan ETA déjà au registre
  (`eta-loi-196-2008-impot-foncier-ar.pdf`, 18 p. images, **fac-similé**, art. 2-3 et 9 lus). La loi annexée
  (art. 4-12…) **n'est pas lue sur l'image** dans le dépôt ; ci-dessous, lecture de la **consolidation Andersen**
  (traduction, avril-septembre 2025, `corpus/egypte/andersen-loi-196-2008-property-tax-en.pdf`, sha256 a65db497…,
  https://eg.andersen.com/wp-content/uploads/2025/09/Law-No.-196-of-2008.pdf ; **reproduction secondaire**, à
  confirmer au JO) :
  - taux : 10 % de la valeur locative annuelle, après abattement de 30 % (usage d'habitation) ou 32 % (autres usages)
    couvrant toutes les charges (art. 12 de la loi annexée) ;
  - valeur locative valable cinq ans ; réévaluation à lancer un an avant la fin et au plus trois ans après
    l'expiration (art. 4) ; hausse à la réévaluation plafonnée à 30 % (habitation) et 45 % (autres) (art. 5 ; confirmé
    par le décret-loi 117/2014, art. 2, qui réécrit l'art. 5, **déjà au registre**, `jo-dl-117-2014-impot-foncier-ar.pdf`) ;
  - exonération de la résidence principale dont la valeur locative nette annuelle est **inférieure à 24 000 EGP**
    (famille = contribuable, conjoint, enfants mineurs) ; unités commerciales, industrielles, administratives ou
    professionnelles sous 1 200 EGP ; excédent imposé (art. 18 de la loi annexée) ;
  - exonérations : biens de l'État affectés à l'utilité publique, lieux de culte, cimetières, immeubles expropriés, sièges
    de partis et syndicats.
- **Exigibilité** : 117/2014, art. 1 : impôt sur la première évaluation exigible dès le 1/7/2013, puis chaque 1er janvier ;
  première évaluation en usage jusqu'à fin 2018 (registre, lu sur image).
- **Rupture 2026** : loi 3/2026, JO n° 14 تابع (أ) du 2/4/2026, en vigueur le 3/4/2026 (eastlaws.com, mksegypt.org/ar/laws/24663,
  aldhshan.com/2026/11/147-2026.html : **reproductions**, non téléchargées ; PDF du JO non trouvé). Contenu rapporté par
  ADSERO (cabinet, 6/8/2026, https://adsero.me/egypts-2026-real-estate-related-tax-reforms-…) : taux de 10 % et cycle
  quinquennal maintenus ; cartes indicatives des prix publiées 90 jours avant les nouvelles évaluations ; seuil de la
  résidence principale fortement relevé ; règlement à modifier sous six mois ; incitations au dépôt/paiement anticipé,
  amnistie. **Seuil chiffré : presse** (Daily News Egypt 15/2/2026, Chef de l'Autorité RTA) : 100 000 EGP de valeur
  locative nette annuelle ≈ 8 M EGP de valeur vénale (contre 2 M EGP avant) ; règle de « un seul bien » maintenue ;
  recette visée ≈ 20 Md EGP, ~2 M d'unités imposables sur 55 M (déclarations d'un responsable, non vérifiées).
  **Écart à lever** : 24 000 EGP (Andersen) vs « 2 M de valeur vénale » (presse) : le rapport 24 000 → 2 M n'est pas
  vérifié ; relire l'art. 18 au JO 2008 et 3/2026.
- Famille de chiffres : recette = budgétaire (البيان المالي, `autres_batiments`).

## 4. Douane (en bref)
- **Loi 207/2020** (code des douanes), JO n° 45 مكرر (د), 11/11/2020 (en-tête de reproduction alberonsy.com ;
  **reproduction**) ; le site de l'administration (customs.gov.eg/Legislations/Manshorat?categoryId=2) liste la loi
  « avec toutes ses modifications » (consolidation du 20/10/2024) et une version anglaise : PDF repérés
  (`/Upload/ECAAdminace/…pdf`), **non téléchargés** (liens non attribués à une ligne). Règlement : arrêté du ministre
  des Finances (aecegypt.com/Uploaded/Pdf/207-2020.pdf, copie non officielle, non lue).
- **Tarif** : nomenclature harmonisée ; modifications par **décret présidentiel** (pouvoir du Président en matière de
  tarif) : **aucun décret lu**. Antécédent : loi 66/1963 (code des douanes), **non vérifié dans ce passage**.
- Statistiques : WTO World Tariff Profiles (indice, non lu).
- Série : `douanes` ci-dessus. À ne pas refaire : TVA/droit du tableau (`_vat.qmd`).

## 5. Droit de développement des ressources de l'État (loi 147/1984)
- Loi 147/1984 « بفرض رسم تنمية الموارد المالية للدولة », JO n° 40 تابع (أ) ?, 4 ou 11 oct. 1984 (**en-tête illisible
  à l'OCR : numéro et date à relire sur l'image**). Fichier : `corpus/egypte/manshurat-loi-147-1984-developpement-ressources-ar.pdf`
  (5 p., scan, **fac-similé** mais OCR médiocre). Texte consolidé (reproductions) : cc.gov.eg/legislation_single?id=126024
  (Cour de cassation, avec exposé des motifs : « fixe l'objectif »… à relire), manshurat.org/node/11817, mksegypt.org/ar/laws/24004.
- Structure lue (OCR, incomplète) : art. 1 « il est imposé un droit… sur les recettes et services suivants » : 1) sur les
  recettes des bénéfices commerciaux/industriels et non commerciaux, des jetons de présence, etc. (au-delà de 1 800 ? EGP,
  chiffre incertain) ; passeports (délivrance, renouvellement) ; séjour des étrangers ; permis de travail d'étrangers ;
  nationalité ; départ du territoire ; immatriculation des véhicules (cylindrée) ; carrières, permis de transport (registre
  p. 2421 mentionne « permis de transport, carrières »). Le registre classe ces postes en « resource development fee » ;
  `_budget.qmd` donne les composantes publiées (billets d'avion à l'étranger, départ, carrières, licences, voitures neuves).
- Modifications relevées : loi 2023 (voir § 2 : points 5 et 12 de l'art. 1 ; ajout d'un point 29) ; loi 206/2020 art. 1
  (champ des procédures unifiées inclut le droit, registre) ; règlement : décret exécutif (manshurat.org/node/11897,
  non lu). Historique des taux 2005-2023 : **non établi**.

## Entrées de registre candidates

```yaml registre
- nom: "Loi 111/1980 — ضريبة الدمغة (texte consolidé, reproduction manshurat)"
  url: https://www.manshurat.org/node/11789
  pilier: finances
  statut: a_verifier
  fichier: corpus/egypte/manshurat-loi-111-1980-timbre-ar.pdf
  notes: "10 p., scan sans couche texte, non lu (OCR non abouti) ; sha256 3e31e0c4… ; reproduction, JO d'origine non trouvé."
- nom: "Loi 147/1984 — رسم تنمية الموارد المالية للدولة (scan manshurat)"
  url: https://manshurat.org/node/11817
  pilier: finances
  statut: a_verifier
  fichier: corpus/egypte/manshurat-loi-147-1984-developpement-ressources-ar.pdf
  notes: "5 p., scan du JO (en-tête illisible à l'OCR : n° et date à relire) ; sha256 ef2bb309… ; autres copies cc.gov.eg/legislation_single?id=126024, mksegypt.org/ar/laws/24004."
- nom: "Loi 3/2022 (TVA et timbre, JO 3 مكرر (هـ) du 26/1/2022) — scan manshurat"
  url: https://manshurat.org/content/tdyl-bd-hkm-qnwny-ldryb-l-lqym-lmdf-wdryb-ldmg-blqnwn-rqm-3-lsn-2022
  pilier: finances
  statut: a_verifier
  fichier: corpus/egypte/manshurat-loi-3-2022-tva-timbre-ar.pdf
  notes: "11 p., couche texte en ancien encodage illisible, OCR ara partiel ; art. 5 (publicité → TVA 14 %, abrogation de deux articles du timbre) à relire sur l'image ; sha256 a85d7c34…. Peut compléter l'entrée TVA existante de 3/2022 si elle existe."
- nom: "Loi 196/2008 — consolidation Andersen (traduction anglaise, 2025)"
  url: https://eg.andersen.com/wp-content/uploads/2025/09/Law-No.-196-of-2008.pdf
  pilier: finances
  statut: annonce
  fichier: corpus/egypte/andersen-loi-196-2008-property-tax-en.pdf
  notes: "Source secondaire (cabinet), consolidée avant 3/2026 ? (date non précisée) ; sha256 a65db497… ; à confirmer au JO."
- nom: "Loi 3/2026 (impôt sur les immeubles bâtis, JO 14 تابع (أ) du 2/4/2026) — non téléchargée"
  url: https://mksegypt.org/ar/laws/24663
  pilier: jo
  statut: a_verifier
  notes: "Reproduction ; PDF du JO à chercher (eta.gov.eg, rta.gov.eg, manshurat, mof.gov.eg)."
- nom: "Loi 207/2020 — code des douanes (consolidation de l'administration des douanes)"
  url: https://customs.gov.eg/Legislations/Manshorat?categoryId=2
  pilier: finances
  statut: a_verifier
  notes: "Liste « قانون الجمارك 207 لسنة 2020 بكافة التعديلات » (20/10/2024) et version anglaise ; liens PDF /Upload/ECAAdminace/… non attribués ; JO n° 45 مكرر (د) du 11/11/2020 (reproduction alberonsy.com)."
```

## Références candidates

Clés non vérifiées contre `references.py` (non lu dans ce passage) : tester l'existence de `loi196-2008`, `dl117-2014`,
`loi76-2017`, `loi199-2020`, `loi153-2026`, `loi3-2022` avant versement ; seules les entrées ci-dessous sont proposées.

```json
[
 {
  "id": "egypt-loi-111-1980-timbre",
  "type": "legislation",
  "title": "قانون رقم 111 لسنة 1980 بإصدار قانون ضريبة الدمغة (نص معدل)",
  "issued": {
   "date-parts": [
    [
     1980
    ]
   ]
  },
  "note": "Reproduction manshurat.org ; JO d'origine non trouvé ; scan non lu",
  "URL": "https://www.manshurat.org/node/11789"
 },
 {
  "id": "egypt-loi-147-1984-developpement-ressources",
  "type": "legislation",
  "title": "قانون رقم 147 لسنة 1984 بفرض رسم تنمية الموارد المالية للدولة",
  "issued": {
   "date-parts": [
    [
     1984
    ]
   ]
  },
  "note": "الجريدة الرسمية، تابع (أ) ؛ n° et date à relire sur le scan manshurat",
  "URL": "https://manshurat.org/node/11817"
 },
 {
  "id": "egypt-loi-3-2026-immeubles-batis",
  "type": "legislation",
  "title": "قانون رقم 3 لسنة 2026 بتعديل بعض أحكام قانون الضريبة على العقارات المبنية الصادر بالقانون رقم 196 لسنة 2008",
  "issued": {
   "date-parts": [
    [
     2026,
     4,
     2
    ]
   ]
  },
  "note": "الجريدة الرسمية، العدد 14 تابع (أ) ; reproduction, PDF du JO non trouvé",
  "URL": "https://mksegypt.org/ar/laws/24663"
 },
 {
  "id": "egypt-loi-207-2020-douanes",
  "type": "legislation",
  "title": "قانون رقم 207 لسنة 2020 بإصدار قانون الجمارك",
  "issued": {
   "date-parts": [
    [
     2020,
     11,
     11
    ]
   ]
  },
  "note": "الجريدة الرسمية، العدد 45 مكرر (د) ; consolidation sur customs.gov.eg",
  "URL": "https://customs.gov.eg/Legislations/Manshorat?categoryId=2"
 },
 {
  "id": "andersen-loi-196-2008-property-tax-2025",
  "type": "report",
  "title": "Law No. 196 of 2008 on Real Estate Tax on Built Properties (English translation)",
  "author": [
   {
    "literal": "Andersen Egypt"
   }
  ],
  "issued": {
   "date-parts": [
    [
     2025,
     9
    ]
   ]
  },
  "note": "Traduction consolidée, source secondaire",
  "URL": "https://eg.andersen.com/wp-content/uploads/2025/09/Law-No.-196-of-2008.pdf"
 },
 {
  "id": "adsero-real-estate-tax-2026",
  "type": "webpage",
  "title": "Egypt's 2026 Real Estate-Related Tax Reforms: What Property Owners Need to Know",
  "author": [
   {
    "literal": "ADSERO"
   }
  ],
  "issued": {
   "date-parts": [
    [
     2026,
     8,
     6
    ]
   ]
  },
  "note": "Cabinet d'avocats ; indice",
  "URL": "https://adsero.me/egypts-2026-real-estate-related-tax-reforms-what-property-owners-need-to-know/"
 },
 {
  "id": "dailynewsegypt-property-tax-2026-02",
  "type": "article-newspaper",
  "title": "Only 2 million of Egypt's 55 million properties liable for tax after amendments: RTA",
  "container-title": "Daily News Egypt",
  "issued": {
   "date-parts": [
    [
     2026,
     2,
     15
    ]
   ]
  },
  "note": "Presse ; propos du chef de l'Autorité de l'impôt foncier",
  "URL": "https://www.dailynewsegypt.com/2026/02/15/only-2-million-of-egypts-55-million-properties-liable-for-tax-after-amendments-rta/"
 },
 {
  "id": "pwc-egypt-other-taxes",
  "type": "webpage",
  "title": "Egypt — Corporate — Other taxes (stamp tax)",
  "author": [
   {
    "literal": "PwC"
   }
  ],
  "container-title": "Worldwide Tax Summaries",
  "note": "Cabinet ; indice (0,4 % sur crédits)",
  "URL": "https://taxsummaries.pwc.com/egypt/corporate/other-taxes"
 },
 {
  "id": "ahg-stamp-tax-law-2023",
  "type": "webpage",
  "title": "Amending the stamp tax law in Egypt 2023",
  "author": [
   {
    "literal": "AHG Egypt"
   }
  ],
  "issued": {
   "date-parts": [
    [
     2023
    ]
   ]
  },
  "note": "Cabinet ; indice ; n° de la loi absent",
  "URL": "https://www.a-h-g.net/en/the-stamp-tax-law-egypt/"
 }
]
```

## Notions à glossaire
ضريبة الدمغة (stamp duty) ; الدمغة النوعية (specific/flat stamp) ; الدمغة النسبية (proportional stamp) ;
رسم تنمية الموارد المالية للدولة (State financial resources development fee) ; الضريبة على العقارات المبنية
(tax on built properties) ; القيمة الإيجارية السنوية (annual rental value) ; التعريفة الجمركية (customs tariff) ;
الضرائب الجمركية القيمية (ad valorem customs duties). Source canonique : textes de loi ci-dessus.

## Lacunes
1. Texte de 111/1980 non lu (scan) : art. 2 (types), art. 50 (assurance), crédits bancaires (art. 60 ?), publicité
   (art. 54 ?, 20 % abrogé par 3/2022 ?) — numéros d'articles **non vérifiés**. Historique des taux depuis 2005 : non établi.
2. Numéro et JO de la loi de 2023 sur timbre + 147/1984 + 24/1999 : non trouvés.
3. 147/1984 : n° et date du JO, liste des postes et taux (OCR à reprendre à 300 dpi + lecture sur image).
4. Loi 3/2026 : PDF du JO non téléchargé ; seuil exact (24 000 EGP ancien ? valeur nouvelle) non lu au texte.
5. Valeur locative : art. 18 de 196/2008 sur l'image du JO 2008 (p. 4-19) non lu ; seuil d'origine à confirmer.
6. Douane : tarif harmonisé, décrets présidentiels, taux moyens : non traités.
7. Ventilation de `timbre_specifique` (crédit, assurance, publicité, bourse) : introuvable dans les séries.
8. Causes des ruptures 2018/19 (timbre salaires) et 2020/21 (droit de développement) : non établies.

## Recherches infructueuses (fiches proposées pour le backlog)
- `intro-timbre-111-1980-texte` : objet : texte à jour de la loi 111/1980 avec taux ; où : manshurat.org/node/11789 (scan, OCR à
  faire), hamdyabdelghany.net/111-1980.htm (texte web **non ouvert**), almohasben.com/111-1980 ; requêtes lancées : « قانون رسم الدمغة
  رقم 111 لسنة 1980 نص كامل الجدول », « الدمغة النسبية التسهيلات الائتمانية 0.4% … » ; passe du 2026-12-22 ;
  couverture : aucun texte lu (OCR 111/1980 non abouti, timeout).
- `intro-loi-2023-timbre-147` : numéro de la loi 2023 : requêtes « القانون 30 لسنة 2023 الدمغة الإعلان … » ; résultats sans numéro.
- `intro-decrets-tarif-douanier` : décrets présidentiels du tarif : requêtes (FR/AR/EN) renvoyant à la Syrie, à la WTO ; rien d'égyptien.
- Les silences ne prouvent pas l'inexistence des textes.

## Reports (aussi à verser au backlog durable)
Relancer l'OCR de 111/1980 (10 p.) et 147/1984 (5 p.) à 300 dpi, avec `tesseract -l ara` en tâche de fond longue ; lire art. 18
de 196/2008 sur l'image ; télécharger 3/2026 ; télécharger la consolidation douanière 207/2020 ; relire l'art. 5 de 3/2022.
Fichiers créés : les quatre PDF cités dans `corpus/egypte/` (provenance CSV `sources/*-provenance.csv` **non mise à jour** : à
faire — url, date 2026-12-22, tailles : 701 912 ; 79 975 ; 167 072 ; 940 689 o).


## Lecture sur fac-similé (juriste, 2026-12-22)

Méthode : pages converties en PNG et lues à l'œil. Statut de tout ce qui suit : **lu sur fac-similé** (scans du JO
ou rendu numérique du JO), sauf mention. Les fichiers `manshurat-loi-111-1980…` (40 p., et non 10) et
`manshurat-loi-147-1984…` (5 p.) sont des **scans du JO lui-même** : le statut « reproduction » des entrées ci-dessus
est à corriger. Page JO = page imprimée en haut de la page.

### A. Loi 111/1980 (timbre) — texte d'origine
- **En-tête** : JO n° **22 مكرر (أ)**, **31 mai 1980**, pp. 3-42 (scan : page du PDF = page JO − 2). Loi 111/1980
  « بإصدار قانون ضريبة الدمغة », promulguée le 11 rajab 1400 (26 mai 1980), Sadate. Art. 1 : application du code annexé ;
  art. 2 : abroge la loi 224/1951 « بتقرير رسم دمغة » et ses modifications ; art. 3 : règlements du ministre ;
  art. 4 : publication, en vigueur le lendemain (JO p. 3).
- **Structure** (code annexé, art. 1…) : art. 1-2 : deux types (دمغة نوعية / نسبية) (p. 4) ; chap. IX assurances (art. 50-51,
  p. 19) ; chap. X effets de commerce (art. 52-53, p. 19-20) ; chap. XI quittances (art. 54-56, p. 20-21) ;
  chap. XII opérations bancaires (art. 57-59, p. 21-23) ; chap. XIII publicité (art. 60-66, p. 23-27) ;
  chap. XIV transports (art. 67-70, p. 27-30) ; chap. XV poste (art. 71-73, p. 30-31) ; chap. XVI paris (art. 74-78, p. 31-32) ;
  chap. XVII sommes versées par l'État et le secteur public, dont **salaires** (art. 79-82, p. 32-33) ; chap. XVIII valeurs
  mobilières (art. 83-84, p. 34).
- **Taux d'origine (1980)** — 1 livre = 1 000 millièmes :
  | Objet | Article, JO | Taux d'origine |
  |:--|:--|:--|
  | Primes d'assurance | art. 50, p. 19 | vie, maladie, dommages corporels, responsabilité civile : **1,5 %** (assurances obligatoires exclues) ; transport : **7,5 %**, minimum 20 millièmes ; autres : **10 %** ; rentes : 2 % du capital ; **4 ‰ par an** sur les primes brutes des sociétés d'assurance |
  | Ouverture de crédit | art. 57(1), p. 21 | **5 ‰** (contrats ; sur la part non couverte en espèces ; par année supplémentaire) |
  | Prêts, avances, reconnaissances de dette | art. 57(3), p. 21-22 | 1 ‰ (100-200 £) ; 3 ‰ (200-10 000 £) ; 4 ‰ (> 10 000 £) |
  | Virements | art. 57(2), p. 21 | 3 ‰, minimum 60 millièmes |
  | Compte bancaire | art. 58(1), p. 22 | 300 millièmes par an et par compte (50 pour un compte d'épargne) — droit fixe |
  | Cautions, garanties | art. 58(6), p. 23 | 500 millièmes par lettre de garantie |
  | Publicité | art. 60, p. 23-25 | droits fixes par exemplaire (ex. 60 millièmes par exemplaire sur papier affiché, 240 sur papier durable, 600 millièmes par an hors papier) et, pour la radio, la presse, le cinéma, la télévision, **proportionnels au prix** : radio 120 millièmes par livre (**12 %**), presse 80 millièmes par livre (**8 %**), cinéma/télévision 180 millièmes par livre (**18 %**) (pourcentages = calcul) ; exemptions art. 64, p. 26 |
  | **Salaires** (timbre sur salaires) | art. 79, p. 32 | 50 premières livres : exonérées ; 50-250 : **6 ‰** ; 250-500 : 6,5 ‰ ; 500-1 000 : 7 ‰ ; 1 000-5 000 : 7,5 ‰ ; 5 000-10 000 : 8 ‰ ; au-delà de 10 000 : **3 ‰ de l'excédent** (lu ainsi ; chiffre inattendu — à contrôler contre un texte consolidé) |
  | Valeurs mobilières | art. 83, p. 34 | 4 ‰ (cotées, moyenne de six mois) ; 6 ‰ (non cotées) ; art. 83 modifié ensuite (76/2017, 199/2020, 153/2026 : déjà au registre) |
- **Lecture de l'art. 79** : il vise les sommes versées par l'État et les entités du secteur public ; l'art. 80 (p. 33)
  étend aux autres sommes (hors salaires) versées par l'État un droit supplémentaire (trois fois) — non analysé. La ligne
  budgétaire « timbre sur salaires » correspond à ce chapitre.
- **Modifications** : non lues dans cette passe (aucun texte modificatif de 111/1980 hors 3/2022, 206/2020, 76/2017,
  199/2020 au corpus). Donc les taux actuels (crédits bancaires 0,4 % par an ; publicité 20 % avant 2022) restent
  **non établis au texte** : le « 20 % » de la publicité n'apparaît pas dans le texte d'origine (8-18 % + droits fixes) ;
  il vient d'une réforme intermédiaire non retrouvée.
- **Loi 3/2022, art. 5 (lu sur le JO)** : JO n° 3 مكرر (هـ), 26 janvier 2022 (`jo-loi-3-2022-tva-amendement-ar.pdf`, 11 p.
  JO pp. 7-17 ; art. 5, JO p. 17) : « تخضع الخدمات الإعلانية لضريبة القيمة المضافة بسعر (14 %) وتلغى المادتان (60)، (64)
  من قانون ضريبة الدمغة… 111 لسنة 1980 ». **Levée de l'indécidable** : ce sont les art. **60 (taux) et 64 (exemptions)**,
  et non « 7 et 54 » (lecture OCR). Le même JO : art. 4 ajoute le n° 15 (10 % sur le « nom commercial » facturé aux clients,
  JO p. 17) ; art. 6 supprime le n° 52 de la liste d'exonérations TVA (loi 10/2018) ; promulguée le 23 joumada II 1443
  (26/1/2022) ; en vigueur le lendemain de la publication (art. 7). Date d'effet de la bascule : 27 janvier 2022 (lecture de
  l'art. 7 ; effet sur les factures non vérifié).

### B. Loi 147/1984 (droit de développement des ressources financières de l'État)
- **En-tête** : JO n° **40 تابع (أ)**, **4 octobre 1984**, pp. 10-14 ; loi 147/1984 « بفرض رسم تنمية الموارد المالية
  للدولة » ; promulguée le 8 muharram 1405 (3 oct. 1984), Moubarak. **Lève l'indécidable du § 5** (en-tête).
- **Art. 1** (JO p. 10-13), droits : (1) sur les revenus annuels **> 18 000 £** (et non 1 800) : **2 %** de l'excédent
  sur le bénéfice net commercial et industriel, sur le bénéfice net des professions non commerciales, sur les salaires et
  assimilés, et (« ثانياً ») sur ce que perçoivent présidents et administrateurs de sociétés de capitaux (revenus de capitaux
  mobiliers) ; règle de non-cumul si plusieurs impôts cédulaires ; (2) passeports : 20 £ (délivrance/renouvellement) ;
  (3) séjour des étrangers : 20 £ (retard d'enregistrement, déclarations), 50 £ (séjour sans permis), 5 £ (demandes),
  30 £ par année du permis/carte ; visa de retour : 5 £ ; (4) nationalité : 50 £ ; (5) **départ du territoire : 5 £** ;
  (6) permis d'armes : 25 £ par pièce ; (7) permis de travail : 50 £ (délivrance), 100 £ par an (renouvellement) — exempt si
  revenus sous l'exonération de l'art. 60 de la loi 157/1981 ; (8) véhicules : **50 %** de l'impôt sur le permis de circuler
  (voitures particulières ≥ 2 000 cm³), **25 %** si moins ; (9) 5 piastres sur chaque document soumis au timbre
  spécifique de 5 piastres ou plus ; (10) 1 £ par copie de document officiel du Registre foncier ; (11) 1 £ par
  certificat d'exemption du service militaire.
- **Absent du texte d'origine** : droit sur les billets d'avion et les achats en duty free (nés de réformes ultérieures,
  non retrouvées) ; « carrières » et « permis de transport » (postes cités dans le registre du Journal) non lus dans
  l'art. 1 d'origine.
- **Art. 2** : le droit sur revenus se calcule sur la base de l'impôt cédulaire de la loi 157/1981 ; exclut les cessions
  immobilières (art. 19 de 157/1981) et l'exploitation agricole des cultures arboricoles ; les salariés > 18 000 £ déposent
  une déclaration annuelle sous deux mois. **Art. 3** : cumul avec impôts et droits existants ; **art. 4** : pas d'exonération
  non expresse ; **art. 5** : produit entièrement au Trésor ; **art. 6** : en vigueur le lendemain de la publication ;
  droit sur les revenus dû à compter de l'année fiscale 1984 (ou exercice se terminant dans l'année).
- **Modifications** : non lues. Loi 31/2023 (voir D) ; loi 157/1981 abrogée depuis (91/2005) : renvois de l'art. 2 à
  réinterpréter.

### C. Loi 196/2008 et décret-loi 117/2014 (lu sur le JO, `eta-loi-196-2008-impot-foncier-ar.pdf`, `jo-dl-117-2014-impot-foncier-ar.pdf`)
Loi 196/2008 : JO n° 25 مكرر (ج), 23 juin 2008 ; la loi annexée commence p. 7 (art. 1-19 lus, pp. 7-12).
| Point | Texte d'origine (2008) | Après 117/2014 |
|:--|:--|:--|
| Exigibilité | art. 3, p. 7 : au 1er janvier de chaque année | inchangé |
| Cycle | art. 4, p. 7 : estimation valable **5 ans**, réestimation à engager 1 an au plus tôt / 3 ans au plus tard avant la fin | art. 4 non modifié |
| Plafond de hausse | art. 5, p. 8 : **+30 %** (habitation) et **+45 %** (autres) du dernier quinquennal | art. 5 réécrit à l'identique (117/2014, art. 2, JO 33 مكرر (أ), 17/8/2014, p. 3) : **pas de changement de taux** |
| Taux | art. 12, p. 9 : **10 %** de la valeur locative annuelle, après abattement de **30 %** (habitation) ou **32 %** (autres) | inchangé |
| Exonération habitation | art. 18(د), p. 12 : unité d'habitation de valeur locative annuelle **< 6 000 £** | art. 18(1)(د) remplacé : unité foncière servant de **résidence principale** du contribuable et de sa famille, valeur locative annuelle **nette < 24 000 £** ; famille = contribuable, conjoint, enfants mineurs (JO p. 6) |
| Exonération commerciale | absente de l'art. 18 d'origine (lu sur les alinéas visibles) | art. 18(1)(هـ) : unité à usage commercial, industriel, administratif ou professionnel de valeur locative nette **< 1 200 £** |
- Les **art. 9 et 13** ne sont pas des articles de taux : art. 9 (p. 8) = biens assimilés aux immeubles bâtis ; art. 13 (p. 9)
  = comités de recensement et d'évaluation (réécrit en 2014, p. 4). Les chiffres « 24 000 » et « 1 200 » d'Andersen ne
  sont **pas dans le texte d'origine de 2008** : ils viennent de 117/2014 (donc de l'année d'effet **2014**, en vigueur
  le 18/8/2014, art. 5). Le seuil d'origine de 2008 (6 000 £) est une **rupture** à dater.
- **Écart à lever (§ 3)** : la question « 24 000 → 2 M » est inchangée (3/2026 non lue).

### D. Loi de 2023 (timbre, assurances, droit de développement)
- La loi est la **loi 31/2023** « بتعديل بعض أحكام قانون ضريبة الدمغة (111/1980) et de la loi 147/1984 et de la loi 24/1999 »,
  JO n° **24 (تابع)**, **15 juin 2023** (titre et date cités par rewaqaljamal.blogspot (2023/06/31-2023-111-1980-…), almasdar.com/129468,
  cairo24.com/1818989, aldhshan.com : **reproductions/presse**, non lue au JO). Même numéro de JO que la loi 30/2023 (IR),
  dont l'en-tête a été **lu sur le JO du corpus** (`jo-loi-30-2023-ir-ar.pdf`, JO 24 تابع, 15/6/2023). A-H-G donnait « n° 25 » : l'écart
  est tranché par le JO 24 de la loi 30/2023, mais l'en-tête de la loi 31 elle-même reste à vérifier. Le JO de la loi 31/2023
  n'est pas au corpus : **à télécharger**.

### Entrées de registre (à ajouter/corriger)

```yaml registre
- nom: "Loi 111/1980 — ضريبة الدمغة (JO n° 22 مكرر (أ), 31/5/1980, scan manshurat)"
  url: https://www.manshurat.org/node/11789
  pilier: jo
  statut: verifie
  fichier: corpus/egypte/manshurat-loi-111-1980-timbre-ar.pdf
  notes: "40 p., scan du JO d'origine (pp. 3-42) ; lu sur fac-similé : arts 50, 57-60, 64, 79 (taux d'origine 1980). Modifications ultérieures non lues."
- nom: "Loi 147/1984 — رسم تنمية الموارد المالية للدولة (JO n° 40 تابع (أ), 4/10/1984, scan manshurat)"
  url: https://manshurat.org/node/11817
  pilier: jo
  statut: verifie
  fichier: corpus/egypte/manshurat-loi-147-1984-developpement-ressources-ar.pdf
  notes: "5 p. = JO pp. 10-14, texte d'origine complet (art. 1-6) lu sur fac-similé. Modifications ultérieures non lues."
- nom: "Loi 3/2022 (JO n° 3 مكرر (هـ), 26/1/2022) — art. 5 : publicité à la TVA, abrogation des art. 60 et 64 du timbre"
  url: https://manshurat.org/content/tdyl-bd-hkm-qnwny-ldryb-l-lqym-lmdf-wdryb-ldmg-blqnwn-rqm-3-lsn-2022
  pilier: jo
  statut: verifie
  fichier: corpus/egypte/jo-loi-3-2022-tva-amendement-ar.pdf
  notes: "Art. 5 lu sur le JO p. 17 (rendu numérique du JO). Remplace l'entrée a_verifier du scan manshurat."
- nom: "Loi 196/2008 (texte d'origine) et décret-loi 117/2014 — exonération 6 000 → 24 000 EGP"
  url: https://www.eta.gov.eg
  pilier: jo
  statut: verifie
  fichier: corpus/egypte/eta-loi-196-2008-impot-foncier-ar.pdf
  notes: "Lu sur fac-similé : art. 3, 4, 5, 12, 18 d'origine (JO 25 مكرر (ج), 23/6/2008, pp. 7-12) ; 117/2014 (JO 33 مكرر (أ), 17/8/2014, art. 2 : art. 18(1)(د) 24 000 EGP net, (هـ) 1 200 EGP ; art. 5 inchangé quant aux plafonds). La traduction Andersen reflète le texte modifié."
- nom: "Loi 31/2023 (timbre, 147/1984, 24/1999 ; JO n° 24 تابع, 15/6/2023) — non téléchargée"
  url: https://ahmedazimelgamel.blogspot.com/2023/06/31-2023-111-1980-147-1984-24-1999.html
  pilier: jo
  statut: a_verifier
  fichier: ""
  notes: "Numéro et titre cités par presse et blog ; JO non lu. À télécharger via manshurat.org ou le JO 24 (تابع) du 15/6/2023."
```

```json
[
 {"id":"eg-loi-111-1980","type":"legislation","title":"قانون رقم 111 لسنة 1980 بإصدار قانون ضريبة الدمغة","container-title":"الجريدة الرسمية","issue":"22 مكرر (أ)","issued":{"date-parts":[[1980,5,31]]},"page":"3-42","jurisdiction":"EG"},
 {"id":"eg-loi-147-1984","type":"legislation","title":"قانون رقم 147 لسنة 1984 بفرض رسم تنمية الموارد المالية للدولة","container-title":"الجريدة الرسمية","issue":"40 تابع (أ)","issued":{"date-parts":[[1984,10,4]]},"page":"10-14","jurisdiction":"EG"},
 {"id":"eg-loi-3-2022","type":"legislation","title":"قانون رقم 3 لسنة 2022 بتعديل بعض أحكام قانون الضريبة على القيمة المضافة وقانون ضريبة الدمغة","container-title":"الجريدة الرسمية","issue":"3 مكرر (هـ)","issued":{"date-parts":[[2022,1,26]]},"page":"7-17","jurisdiction":"EG"},
 {"id":"eg-loi-196-2008","type":"legislation","title":"قانون رقم 196 لسنة 2008 بإصدار قانون الضريبة على العقارات المبنية","container-title":"الجريدة الرسمية","issue":"25 مكرر (ج)","issued":{"date-parts":[[2008,6,23]]},"page":"7-12","jurisdiction":"EG"},
 {"id":"eg-dl-117-2014","type":"legislation","title":"قرار بقانون رقم 117 لسنة 2014 بتعديل بعض أحكام قانون الضريبة على العقارات المبنية","container-title":"الجريدة الرسمية","issue":"33 مكرر (أ)","issued":{"date-parts":[[2014,8,17]]},"page":"3-7","jurisdiction":"EG"},
 {"id":"eg-loi-31-2023","type":"legislation","title":"قانون رقم 31 لسنة 2023 بتعديل بعض أحكام قانون ضريبة الدمغة والقانون 147 لسنة 1984 والقانون 24 لسنة 1999","container-title":"الجريدة الرسمية","issue":"24 (تابع)","issued":{"date-parts":[[2023,6,15]]},"note":"à vérifier au JO","jurisdiction":"EG"}
]
```

### Reports et lacunes (à verser au backlog)
- Textes modificatifs de 111/1980 (taux actuels : crédits bancaires, assurances +1 point, salaires, publicité 20 % entre 1980 et 2022 ;
  loi 53/2014 non lue) et de 147/1984 (billets d'avion, duty free, droit de départ 100 £) : non au corpus ; art. 80 de 111/1980,
  art. 83 d'origine (bourse) vérifiés seulement à basse résolution.
- JO de la loi 31/2023 à télécharger ; en-tête à confirmer.
- Loi 3/2026 (foncier) : JO non trouvé ; seuil chiffré non lu.
- Texte de 111/1980 de 1980 : 3 ‰ au-delà de 10 000 £ à confirmer sur texte consolidé ; art. 18 d'origine : alinéas (د) à (ط) lus, aucune exonération commerciale d'origine.
