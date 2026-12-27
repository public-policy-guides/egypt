# Ligne Takāful-Karāma propre dans le budget : recherche du 2026-12-27

Verdict : **indécidable avec les sources atteintes** (35 min). Aucune série de réalisé « تكافل وكرامة »
séparée de la ligne ضمان n'a été trouvée ; aucun fichier ajouté au corpus (copie de travail en /tmp).

## Étape 0 : ce que le local contient
- Registre : le tableau n° 7 du البيان المالي (2012/13-2024/25) ne donne que la ligne fondue
  « معاش الضمان الاجتماعى (وتكافل وكرامة) » (17 512 ; 18 500 ; 19 000 ; 19 000 ; 23 736/23 806 ;
  35 337 ; 43 440 M EGP, 2018/19-2024/25) ; seule 2017/18 sépare « برنامج تكافل وكرامة » (réalisé
  2015/16 : 1 700 M). Comptes définitifs 2015/16-2019/20 et 2021/22 du corpus : `pdftotext | grep تكافل` = 0 occurrence
  (fichiers de 11 à 94 p.) ; البيان التحليلي 2022/23-2026/27 : 0 occurrence ; loi de budget 2024/25-2026/27 : 0.
- Écarts CAPMAS/audités (0,5 à 2,6 Md) : déjà instruits au registre ; la piste « budget-programme » restait ouverte.

## Piste nouvelle : ختامى موازنة البرامج والأداء 2023/24 (MOF)
- URL d'origine : https://assets.mof.gov.eg/files/8704b4b0-e15f-11ef-9d84-4fcf645fb8ee.pdf
  (TLS refusé depuis ici : « connection reset »). Copie Wayback lue : horodatage 20250725150845
  (`…/web/20250725150845id_/<url>`), 65 p., 3 112 684 o, sha256 7555f99a…e86d4. CDX : 3 copies, même digest.
- Seule occurrence : **PDF p.35 (folio ٦٢٤)**, « مصفوفة البرامج المخصصة للمرأة (موازنة عامة – هيئات
  اقتصادية) », ختامى 2023/24 : وزارة التضامن, البرنامج الفرعي 01 « الدعم النقدي المشروط وغير المشروط
  (تكافل وكرامة ومعاش الضمان الاجتماعي) » : **12 125 727 569 EGP**, soit 12,1 Md.
  Statut : `annonce` quant à la nature (couche texte arabe en formes de présentation, lue sans image) ;
  c'est une **matrice « genre »** : probablement la part marquée femmes, **pas** le réalisé total de la ligne
  (à comparer aux 35 337 M du tableau 7 pour 2023/24 : ≈ 34 %). Ne pas citer comme coût du programme.
- Le document ne donne pas le tableau complet par ministère/programme avec cette activité : p.35 seulement.

## Tableau des montants retenus (aucun nouveau « réalisé » propre)
| Exercice | Montant | Nature | Source | Statut |
|---|---|---|---|---|
| 2023/24 | 12 125,7 M EGP | réalisé (ختامى), part « genre » | budget-programme ختامى, PDF p.35 | annonce (nature de la part) |
| 2023/24 | 19 444 + 13 135 M | versé (ministère via CAPMAS) | registre, bulletin CAPMAS 2024 p.20 | verifie (registre) |
| 2015/16-2024/25 | ligne fondue ضمان+T&K | réalisé | registre, البيان المالي tableau 7 | verifie (registre) |
Presse 2025/26 (youm7, 27/9/2026) : crédit T&K ≈ 54 Md ; non officiel, annonce.

## Commandes proposées (NON exécutées)
```
scripts/ppg-capture egypt corpus/mof mof-budget-programme-khitami-2023-24-ar.pdf \
  'https://web.archive.org/web/20250725150845id_/https://assets.mof.gov.eg/files/8704b4b0-e15f-11ef-9d84-4fcf645fb8ee.pdf' \
  'ختامى موازنة البرامج والأداء 2023/24 ; origine assets.mof.gov.eg (TLS refusé), copie Wayback 2025-07-25 ; T&K seulement p.35 (matrice genre)'
```
(syntaxe à adapter à `ppg-capture` ; lecture de l'image p.35 à faire avant de promouvoir en `verifie`.)

## Proposition pour la page (anglais)
> The Ministry of Finance publishes no separate outturn line for Takaful and Karama: the actual-spending
> table of the Financial Statement merges them with the Social Security pension (EGP 19.0 bn in 2020/21,
> 23.7 bn in 2022/23, 35.3 bn in 2023/24). Ministry payments reported by CAPMAS (EGP 19.4 bn for Takaful and
> 13.1 bn for Karama in 2023/24) are the best available measure of the programme's own cost.

## Reports et lacunes
- Reports : budget-programme (ختامى) des autres exercices (2018/19-2022/23, 2024/25) non cherchés (une seule
  recherche web) ; lecture sur image de p.35 ; compte définitif détaillé 2022/23-2024/25 (non au corpus) ;
  rapports du الجهاز المركزي للمحاسبات et sites Parlement (bloqués, cf. registre).
- Lacunes : réalisé propre T&K par exercice ; le budget-programme ختامى de la Solidarité ne semble publier que
  des matrices thématiques ; sous-programme « الدعم النقدي » non chiffré en entier.
