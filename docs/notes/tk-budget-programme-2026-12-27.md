# Montant de Takāful et Karāma (تكافل وكرامة) dans un document budgétaire du MF : recherche du 2026-12-27

**Verdict : DÉCIDÉ (oui).** La « موازنة المواطن » (budget citoyen) du ministère des Finances (MF) donne le montant
pour au moins deux exercices. Elle est de nature **prévue** (crédit) en 2026/27 et 2024/25, **réalisée** en 2023/24.
Réserve : le prévu 2024/25 est une ligne fondue (ضمان + T&K) ; le prévu 2026/27 inclut تكافؤ الفرص (« Égalité des chances »).
Seul le **réalisé 2023/24 (32 499,0 M)** est le total T&K isolé de la pension ضمان.
Critère d'arrêt atteint après ~20 min ; piste (1) budgets-programmes des autres éditions : non poursuivie.
Aucune écriture dans `~/data` ; copies de travail en `/tmp` (supprimables).

## Tableau
| Exercice | Montant (M EGP) | Nature | Document, page | Statut |
|---|---|---|---|---|
| 2023/24 | **32 499,0** (T&K) ; 1 574,9 (معاشات الضمان) ; 34 073,9 (إجمالي) | réalisé (« المنصرف الفعلي », juil. 2023-juin 2024, mensuel) | budget citoyen 2024/25, PDF p.31 (folio ٣١), tableau « الدعم النقدي (تكافل وكرامة والمعاشات الضمانية) للعام المالي ٢٠٢٣/٢٠٢٤ » | `verifie` (image lue ; total de la colonne ; somme des 12 mois non refaite) |
| 2024/25 | 40 000 (ضمان + T&K fondus) | prévu | même document, PDF p.29 | `verifie` (texte lu ; ligne fondue, pas T&K seul) |
| 2026/27 | **55 200** (T&K + تكافؤ الفرص), 4,7 M familles | prévu | budget citoyen 2026/27 détaillé (13e édition, sept. 2026), p.21, § « ج) برامج الأمان الاجتماعي بموازنة 2026/2027 » | `verifie` (local, texte lu ; périmètre élargi) |

Recoupements (non officiels ou autres familles) : réalisé 2023/24 CAPMAS 19 444 + 13 135 = 32 579 M (note du 27/12, registre) : écart de 80 M (0,2 %) avec 32 499,0.
Presse 2025/26 : ≈ 54 Md, 4,7 M familles (youm7 27/9/2026, ministère de la Solidarité) : `annonce`, non MF. 2024/25 « 40 Md » : confirmé par un représentant du MF à la commission du plan (youm7 12/5/2024) : `annonce`.

## Citations (arabes, lues dans la couche texte/images)
- 2023/24, titre du tableau (p.31) : « الدعم النقدي (تكافل وكرامة والمعاشات الضمانية) للعام المالي 2023 / 2024 » ; colonnes « تكافل وكرامة : عدد المستفيدين / المنصرف الفعلي (مليون جنيه) » ; ligne « إجمالي » : **32,499.0** ; 1,574.9 ; 34,073.9.
  Mensuel (T&K, bénéficiaires ; M EGP) : juil. 2023 4 375 660 ; 2 444,4 … janv. 2024 4 578 034 ; 2 752,0 … juin 2024 4 423 792 ; 3 060,5.
- 2024/25, p.29, rubrique « تكافل وكرامة » : « تم توفير 40 مليار جنيه لتمويل برامج "معاش ضمان اجتماعي وتكافل وكرامة" بموازنة 2024/2025، مما يسمح بتقديم دعم نقدي شهري لنحو 5 مليون أسرة… » (source indiquée en bas de page : خطة التنمية الاقتصادية 2024/25, version préliminaire de mai 2024, وزارة التخطيط).
- 2026/27, p.21 : « برنامج تكافل وكرامة وبرنامج تكافؤ الفرص — عدد الأسر المستفيدة 4.7 مليون أسرة — المبلغ المخصص 55.2 مليار جنيه ».
  (p.? « حزم دعم الحماية الاجتماعية » : « تكافل وكرامة … التوسع في برنامج الدعم النقدي المشروط والغير [مشروط] », texte non vérifié en entier.)

## Documents et URL exacts
1. Budget citoyen 2024/25 (MF, publié sur budget.gov.eg, août 2024) : `https://budget.gov.eg/wp-content/uploads/2024/08/موازنة-المواطن-للعام-المالى-2024-2025.pdf`
   (version corrigée « المالي » : `…للعام-المالي-2024-2025.pdf`). L'origine répond « connexion refusée » depuis ici.
   Copies Wayback lues (60 p., 3 288 218 o, sha256 `353c4d79…c44811`, CDX 20240912002224) et (59 p., 3 282 899 o, sha256 `6e4a8056…18a90`, CDX 20251021203534).
   Le tableau p.31 et le texte p.29 sont identiques dans les deux. Un premier téléchargement « 2025id_ » était tronqué (2 734 360 o) : utiliser les horodatages exacts.
2. Budget citoyen 2026/27 détaillé : déjà au corpus `corpus/mof/mof-budget-citoyen-2026-27-detaille-ar.pdf` (provenance.csv l.349) ; le p.21 contient le 55,2 Md.
3. Pour mémoire : budget citoyen 2023/24 (anglais) `https://budget.gov.eg/wp-content/uploads/2023/09/Citizen-budget-2023-24-FINAL-x6-1.pdf` (Wayback 20240430105246, 2 572 947 o) : aucune occurrence « Takaful/Karama » (couche texte lue partiellement, `grep -i`) ; version arabe non repérée.

## Commandes proposées (NON exécutées)
```
cd ~/data/policy-guides-sources/egypt && uv run --project ~/projets/public-policy-guides/egypt ppg-capture corpus/mof mof-budget-citoyen-2024-25-ar.pdf 'https://web.archive.org/web/20240912002224id_/https://budget.gov.eg/wp-content/uploads/2024/08/موازنة-المواطن-للعام-المالى-2024-2025.pdf' --note 'budget citoyen 2024/25 (MF) ; origine budget.gov.eg refusée, copie Wayback 2024-09-12 ; réalisé T&K 2023/24 = 32 499,0 M p.31 ; prévu ضمان+T&K 2024/25 = 40 Md p.29' --fallback
```

## Notion à glossaire
- « موازنة المواطن » (budget citoyen), « المنصرف الفعلي » (dépense effective), « الدعم النقدي المشروط وغير المشروط » (transferts monétaires conditionnels et non conditionnels).

## Proposition de mise à jour de la page (anglais)
> The Ministry of Finance's Citizen's Budget 2024/25 reports actual Takaful and Karama payments of EGP 32.5 bn in 2023/24 (4.4 million households), separately from EGP 1.6 bn of Social Security pensions; it earmarks EGP 40 bn for both programmes together in 2024/25. The 2026/27 Citizen's Budget allocates EGP 55.2 bn to Takaful and Karama together with the Equal Opportunities programme, for 4.7 million households.
Cette formule remplace l'énoncé « le MF ne publie aucune ligne propre » de la note du 27/12 : il est faux pour le budget citoyen (la ligne n'est propre que dans ce document, pas dans le البيان المالي).

## À classer (règle 10, famille)
Le tableau p.31 est une famille « budget citoyen / exécution » (sources : probablement ministère de la Solidarité via le MF, non indiquée sous le tableau). À rapprocher du tableau 7 du البيان المالي (35 337 M en 2023/24, ضمان + T&K) : 32 499,0 + 1 574,9 = 34 073,9 contre 35 337 : écart 1 263 M (3,6 %), non expliqué (périmètre ou date de clôture ?). Ne pas raccorder les deux séries.

## Reports et lacunes
- Reports : budget citoyen 2022/23, 2023/24 (version arabe), 2025/26 (Wayback/budget.gov.eg/mof.gov.eg ; l'index CDX de `budget.gov.eg/wp-content/uploads/2023/*` et `/2024/*` a été listé, 2025 et 2026 non) ; piste (1) budgets-programmes 2020/21-2025/26 et piste (3) البيان المالي non ouverts ; CDX `assets.mof.gov.eg/files/*` : 614 PDF listés (sans titre, filtre par titre impossible sans télécharger) ; lecture de la mention de source sous le tableau p.31 ; somme des 12 mois du tableau à refaire ; calcul de l'écart de 1 263 M ; p.? de « حزم دعم الحماية الاجتماعية » 2026/27 ; capture des fichiers (commande ci-dessus).
- Lacunes : réalisé T&K isolé pour les exercices autres que 2023/24 ; prévu T&K isolé pour 2024/25 et 2025/26 chez le MF (le 2025/26 officiel manque) ; le budget citoyen est un document de communication, non un compte : le statut `verifie` porte sur sa teneur, pas sur la qualité de la dépense.
- Recherches infructueuses : budget citoyen 2023/24 (anglais) sans occurrence ; aucune fiche rejouable créée (pas d'outil de fiches utilisé ici) — proposer `tk-budget-citoyen-editions` : requêtes CDX ci-dessus, passe 2026-12-27, couverture : `budget.gov.eg/wp-content/uploads/2023/09` et `/2024`.
