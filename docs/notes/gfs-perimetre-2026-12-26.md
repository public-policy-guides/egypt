# Écart GFS (FMI) / budget de l'État : périmètre, 2008/09–2014/15

Note de recherche du 2026-12-26 (lecture seule ; rien écrit sous ~/data). Chiffres : `data/series/budget-realise.csv`
(postes `depenses`, `interets`) et `corpus/imf/fmi-gfs-ssuc-egy-2026-12-22-en.json` (secteurs S13, S1311B, S1311, S1321,
S13112, S1314 ; base caisse, XDC). Convention : année GFS t = exercice (t−1)/t (2009 = 2008/09), comme dans `test_recoupements.py`.

## Étape 0 : carte des sources
Corpus local lu : `imf/` (CR 10/94, CR 15/33, CR 26/224, JSON GFS). Pas lu : `mof/` (le rapport financier mensuel n'y est pas ;
rien trouvé dans `mof/` sur la méthode GFS). Aucun GFS Yearbook ni note de métadonnées dans le corpus.

## Résultat principal (verifie, par calcul sur le JSON)
**Le budget de l'État égyptien (البيان المالي « فعلى ») est la série S1311B « administration centrale budgétaire » du FMI, et non S13.**
Le test compare donc le budget à un périmètre plus large (S13), d'où l'écart.

| GFS année | Dépenses S1311B | Budget | Dépenses S13 | S13/budget | Intérêts S1311B | Budget | Intérêts S13 | S13/budget |
|---|---|---|---|---|---|---|---|---|
| 2009 | 351,50 | 351,5 | 356,94 | +1,5 % | 52,81 | 52,81 | 43,76 | −17,1 % |
| 2010 | 365,99 | 365,99 | 396,69 | +8,4 % | 72,33 | 72,33 | 62,20 | −14,0 % |
| 2011 | 401,87 | 401,87 | 440,25 | +9,5 % | 85,08 | 85,08 | 76,36 | −10,2 % |
| 2012 | 470,99 | 470,99 | 516,42 | +9,6 % | 104,44 | 104,44 | 93,40 | −10,6 % |
| 2013 | 587,69 | 588,19 | 639,13 | +8,7 % | 146,86 | 147,00 | 135,33 | −7,9 % |
| 2014 | 701,51 | 701,51 | 754,62 | +7,6 % | 173,15 | 173,15 | 159,33 | −8,0 % |
| 2015 | 733,35 | 733,35 | 800,55 | +9,2 % | 193,01 | 193,01 | 179,04 | −7,2 % |

(Md EGP.) Les plages de l'énoncé (+1,5 à +9,6 % ; −7 à −17 %) sont retrouvées. S1311B = budget à 0,1 Md près, sauf 2013
(S1311B −0,5 Md en dépenses, −0,13 Md en intérêts : version du البيان المالي à confirmer ; hors sujet ici).

## Explications, avec source

1. **Couverture : S13 = secteur budgétaire + Banque nationale d'investissement (NIB) + caisses d'assurance sociale (SIF), consolidés.**
   Statut : **verifie** (définition) ; l'ordre de grandeur de chaque composante n'est pas décomposable (voir 5).
   - FMI, *Egypt: 2010 Article IV*, CR 10/94, tableau 3 note 1, p. 30 : « General government includes the budget sector, the national
     investment bank (NIB) and social insurance funds … cash basis consistent with the GFS 2001 classification ».
     Corpus : `imf/imf-cr10-94-egypte-article-iv-2010-en.pdf`.
   - FMI, CR 15/33 (Article IV 2014), tableau 6 note 1, p. 32 : même définition ; idem CR 26/224, tableau 4 note 1, p. 48–50.
2. **Le budget lui-même = secteur budgétaire : administration centrale, collectivités locales et « certaines entreprises publiques ».**
   Statut : **verifie**. CR 10/94 tableau 2 note 1, p. 29 ; CR 15/33 tableau 6 (budget sector, notes) ; CR 26/224 note 5.
   Conséquence : les collectivités locales sont déjà dans le budget, elles n'expliquent pas l'écart ; S1313 (locales) est vide dans le JSON
   et S1321 ≈ S13 (mêmes valeurs à 0,5 Md près en 2013-14).
3. **Extrabudgétaire et sécurité sociale** (ce qui s'ajoute au budget). Statut : **verifie** (arithmétique) pour 2009-2011 seulement.
   S13112 (extrabudgétaire central) : dépenses 9,9 / 9,2 / 10,7 Md ; S1314 (sécurité sociale) : 65,3 / 43,1 / 50,2 Md (2009/2010/2011).
   Ces séries s'arrêtent en 2011 dans le JSON. L'écart S13 − S1311B est de 5,4 / 30,7 / 38,4 Md ; la somme brute budget+EBU+SIF
   (426,7 ; 415,3 ; 462,8) dépasse S13 de 69,8 / 18,6 / 22,6 Md : ces montants sont éliminés par la consolidation (transferts du budget
   vers NIB/SIF, qui figurent en dépenses du budget et en recettes des caisses). Après 2011 : écart 45,4 → 67,2 Md, composantes **indécidables** (pas de série).
4. **Intérêts : consolidation des intérêts versés au sein du secteur.** Statut : **a_verifier** sur la cause, **verifie** sur le fait.
   - Fait (JSON) : S1311 (centrale hors sécurité sociale, consolidée) ≈ S13 : 44,2 / 62,8 / 77,2 Md contre 43,8 / 62,2 / 76,4 en 2009-11 ;
     S1314 : intérêts nuls. L'élimination (−8,6 / −9,5 / −8,0 Md entre S1311B et S1311) a donc lieu entre budget et unités extrabudgétaires
     (NIB). Elle représente l'essentiel de l'écart d'intérêts (−9,1 / −10,1 / −8,7 Md pour S13 en 2009-11).
   - Texte : CR 10/94, annexe d'information, § 7, p. 49 : la consolidation des opérations du secteur (budget, NIB, SIF) « is incomplete for
     below-the-line transactions » ; le budget paie des intérêts à la NIB et aux SIF (détenteurs de dette), ce qui n'est pas écrit en toutes
     lettres dans une source lue. Piste : SDDS/DQAF « data presented on a consolidated basis, eliminating the transactions among government
     units, NIB and SIFs » (extrait de recherche, **annonce**, page non lue : le HTML capturé est une coquille JavaScript).
5. **Brut ou net.** Les intérêts GFS ne sont pas nets des intérêts reçus (ceux-ci sont en recettes non fiscales, CR 15/33 tableau 6 : « Of which: Interest income »). **verifie** : pas une cause.
6. **Caisse contre engagements.** Les deux séries sont en caisse (GFS « Cash basis » ; CR 10/94 p. 30). Les intérêts courus ne sont pris
   en compte qu'à partir de 2024/25 (CR 26/224 note 6 tableau 1 p. ~45, note tableau 4 p. 48–50). **verifie** : pas une cause pour 2008/09-2014/15.
7. **Subventions/transferts et décalage d'exercice.** S1311B = budget au million près (sauf 2013) : classement et exercice (juillet-juin,
   mappé t/t+1) sont identiques ; non cause du tout, sauf éventuelle réaffectation S13 non observable. **verifie** (par l'égalité).
   Note : depuis 2005/06 le coût des subventions carburant d'EGPC est inscrit au budget avec des recettes fictives (CR 10/94 p. 29-30 note 2),
   des deux côtés.
8. **Autorités économiques** (non couvertes par S13 ni par le budget avant 2025) : CR 26/224 p. ~(PFM) signale leur intégration en cours (GFSM 2014). Pas d'effet 2008-15.

## Réponse à « S13 ou S1311 ? »
Les agrégats « dépenses totales » et « intérêts » du FMI portés à S13 comparent des secteurs différents ; pour un recoupement budget/FMI
utiliser **S1311B** (égal au budget) ; S13 sert à la dette/déficit du secteur général.

## À capturer (session principale)
- IMF, *Report on Government Finance & Statistics (HLS) Egypt 2024*, https://www.imf.org/-/media/files/publications/hls/2024/english/hlsea2024005.pdf
  (403 en wget/curl ; à ouvrir au navigateur ou par Wayback). « General Government consolidates the Budget Sector with the NIB and the National Authority for Social Insurance ».
- IMF DSBB/SDDS DQAF Égypte GGO00, https://dsbb.imf.org/sdds/dqaf-base/country/EGY/category/GGO00 (page rendue par script ; à lire au navigateur : couverture, consolidation, base).
- MoF Égypte, https://assets.mof.gov.eg/files/05e26e10-06d9-11ef-afb3-d92c6bef1e0b.pdf (« General economic and financial outlook » : consolidation budget/NIB/SIF ; non téléchargé, hors de portée du reste du temps).
- IMF GFS Yearbook, métadonnées Égypte (non trouvé).
- IMF-METAC, fiche 2025 (2 p.) : http://www.imfmetac.org/content/dam/METAC/Countries-Activities/FY25/Government%20Finance%20Statistics%20and%20Public%20Sector%20Debt%20FY25.pdf (lue : confirme la consolidation 2025, sans chiffres ; faible valeur).

## Indécidable / reporté
- Part de la NIB, des SIF et de l'extrabudgétaire dans l'écart après 2011 : pas de série ; le JSON s'arrête à 2011 pour S13112/S1314.
- Aucune source lue ne décompose l'élimination des intérêts (budget → NIB/SIF).
- Numéros de page de CR 26/224 approximatifs (notes sur 3 pages).
