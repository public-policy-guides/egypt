# Pensionnés NOSI et coût des hausses annuelles — série (2026-12-27)

Lecture seule ; aucune capture exécutée. Étape 0 : carte des sources non relue ; corpus local lu (`capmas/`, `nosi/`), série
`sources/series/egypte-nosi-pensions-capmas.csv` (2019/20-2023/24, déjà au registre) retrouvée.

## 1. Titulaires et masse versée (NOSI, secteurs public et privé), CAPMAS
Libellé : « توزيع المعاشات التى دفعتها الهيئة القومية للتأمين الاجتماعى على المنتفعين … طبقاً لأسباب الصرف » (المنتفعين بالألف ; المنصرف).
Copies officielles lues (`verifie`, 2026-12-27) : annuaire 2021 (`capmas-kitab-ihsai-2021-ar.pdf`, tableau 16-4, PDF p. 499), annuaire 2025
(`capmas-kitab-ihsai-2025-ar.pdf`, tableau 10-15, PDF p. 460), bulletins 2022 et 2024 (p. 20, déjà au registre).

| Exercice | Titulaires (milliers) | Masse (M EGP) | Source | Remarque |
|---|---|---|---|---|
| 2015/16 | 3 037 | 3 928,8 (col. « 000 LE » : 3 928 824) | annuaire 2021, t. 16-4 | **rupture**, voir ci-dessous |
| 2016/17 | 3 173 | 4 481,5 | idem | idem |
| 2017/18 | 3 280 | 5 224,3 | idem | idem |
| 2018/19 | 3 401 | 6 056,4 | idem | idem |
| 2019/20 | 5 025 | 100 790 | annuaire 2025 t. 10-15 ; bulletin 2022 p. 20 | |
| 2020/21 | 5 088 | 125 632 | idem | |
| 2021/22 | 5 168 | 142 297 | bulletin 2022 p. 20 | |
| 2022/23 | 5 237 | 158 511 | bulletin 2024 p. 20 | |
| 2023/24 | 5 259 | 212 205 | bulletin 2024 p. 20 | +33,9 % |

Total vérifié : en 2020/21, somme des lignes = 5 088 (milliers) ✓.
**Rupture 2018/19 → 2019/20** : titulaires 3,4 → 5,0 M ; la masse passe de 6,06 « Md » à 100,8 Md. Le tableau 16-2 du même annuaire donne
85 461 M EGP de prestations en 2018/19 (pensions légales 14 837 + subventions et augmentations 66 973 + …), donc 16-4 est dans une autre unité
ou un autre périmètre. Hypothèse **non vérifiée** : 16-4 donnerait la paie mensuelle (en milliers EGP) → 1 294 / 1 412 / 1 593 / 1 781 EGP par
titulaire et par mois, contre 1 671 en 2019/20 (100 790 M ÷ 5 025 k ÷ 12). À ne pas publier sans le tableau de définition. Pension moyenne
mensuelle dérivée (masse ÷ titulaires ÷ 12), 2019/20-2023/24 : 1 671 ; 2 058 ; 2 294 ; 2 522 ; 3 362 EGP (calcul de la session, pas une valeur publiée ;
le saut 2023/24 suit la masse, +33,9 %, inexpliqué). Titulaires = « ملفات المعاشات (أحياء وورثة) » : dossiers, pas personnes.
2024/25 : absent du corpus (bulletin CAPMAS 2025/2026 à capturer ; piste `scripts/capmas.py lister 59` du backlog). Aucun chiffre 2025/26
publié. Total des pensions annoncé par la NOSI pour 2022/23 : 321,5 Md EGP (`annonce`, communiqué 21/3/2022, définition plus large).

## 2. Coût annoncé des hausses (annonces ; lues sur le site NOSI sauf mention)
| Hausse | Taux ; plafond (EGP/mois) | Bénéficiaires annoncés | Coût annuel annoncé | Source / statut |
|---|---|---|---|---|
| 2020 (juillet) | 14 % ; 980 | n.d. | ≈ 25,1 Md | ministre de la Solidarité devant la Chambre, 1/2/2021, Masrawy : `annonce` (presse) |
| 2021 (juillet) | 13 % ; n.d. | n.d. | 31 Md | presse (Al-Watan, Akhbar al-Yom) : `annonce` |
| 2022 (1/4) | 13 % ; 120-1 222 | 10,7 M | 38,4 Md (3,8 Md/mois) ; avance de 3 mois : 11,4 Md | NOSI, 21/3/2022 : `verifie` (page web lue ; copie locale = page d'erreur, à recapturer) |
| 2023 (1/4) | 15 % ; 1 635 | ≈ 11 M | 55 Md ; avance ≈ 14 Md | presse (Youm7, Al-Watan), source NOSI citée : `annonce` |
| 2024 (1/3) | 15 % ; 1 890 | ≈ 11,5 M | 66 Md ; avance ≈ 22 Md (le titre dit « ≈ 38 Md ») | NOSI, 29/2/2024 : `verifie` |
| 2025 (1/7) | 15 % ; 2 175 | ≈ 11,5 M | 70 Md | NOSI, 25/6/2025 : `verifie` |
| 2026 (1/7) | 15 % ; 2 505 | ≈ 11,5 M | ≈ 70 Md | NOSI, 25/6/2026 : `verifie` (copie locale) |
Incohérence à noter : 70 Md en 2025 et en 2026 avec le même effectif, plafond plus haut ; le coût 2026 ressemble à une reprise ; ne pas en déduire une hausse du coût.

## 3. Captures proposées (non exécutées)
```
cd ~/data/policy-guides-sources/egypt && uv run --project ~/projets/public-policy-guides/egypt ppg-capture corpus/nosi nosi-communique-augmentation-pensions-2022-03-21-ar.html https://www.nosi.gov.eg/ar/News/Pages/21-3-2022.aspx --note 'remplace la copie locale (page d erreur serveur occupé)' --fallback
cd ~/data/policy-guides-sources/egypt && uv run --project ~/projets/public-policy-guides/egypt ppg-capture corpus/nosi nosi-communique-augmentation-pensions-2024-02-29-ar.html https://www.nosi.gov.eg/ar/News/Pages/2024-02-29.aspx --note 'hausse 15 % : 66 Md, 11,5 M' --fallback
cd ~/data/policy-guides-sources/egypt && uv run --project ~/projets/public-policy-guides/egypt ppg-capture corpus/nosi nosi-communique-augmentation-pensions-2025-06-25-ar.html https://www.nosi.gov.eg/ar/News/Pages/2025-06-25.aspx --note 'hausse 15 % : 70 Md, 11,5 M, plafond 2 175' --fallback
```
Presse 2020, 2021, 2023 : à capturer seulement si on les publie (Masrawy 1/2/2021 ; Youm7 21/3/2023).

## 4. Paragraphe proposé (anglais)
According to the statistical office, the National Organization for Social Insurance paid pensions to 5.0 million files (living pensioners and
survivors) in 2019/20 and 5.3 million in 2023/24, for 100.8 and 212.2 billion EGP. The Authority announced the cost of each yearly increase:
38.4 billion EGP for 13 % in 2022, 55 billion for 15 % in 2023, 66 billion in 2024 and about 70 billion in 2025 and 2026, for about 11.5
million pensioners and beneficiaries (announcements; the 2026 figure repeats that of 2025).

## Reports et lacunes
- 2024/25 et 2025/26 : titulaires et masse non trouvés ; 2015/16-2018/19 : unité/définition du tableau 16-4 non élucidée (rupture) ; coûts 2020, 2021, 2023 : presse seulement.
- Désaccord modèle/guide (`ppg-align`) : non lancé (aucun paramètre ciblé).
- Notre copie locale du communiqué 2022 est une page d'erreur : recapturer. Table `pensions_ayants_droit` de la série existante non recontrôlée.
