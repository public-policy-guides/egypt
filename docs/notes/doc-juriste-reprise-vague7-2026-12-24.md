# Vague 7 : juriste lancé avec le relais de la session (2026-12-24)

Lancé avec le texte du relais. D'autres juristes de la vague 7 travaillaient en même temps, sous les mêmes noms de lot
(transferts-2, logement-2, ct-3). Je n'ai fait **ni git, ni fusion du registre, ni ppg-verify-all** : ces étapes
reviennent à la session principale. J'ai fait une insertion d'essai dans le registre de sources-mena, puis je l'ai
annulée en recopiant le fichier sauvegardé juste avant (`/tmp/v7/registre-avant.yml`). Les modifications Maroc
non commitées de l'autre session sont intactes.

## Fait (publié dans les pages, clés dans scripts/references/)
- **Transferts** (`_cash_transfers.qmd`) : prolongation de 2020 (amwalalghad 27/9/2020 : 1 600 216 travailleurs ;
  500 EGP par mois de septembre à décembre ; plus de 3,2 Md EGP ; les trois premiers versements ont coûté 2,4 Md EGP) ;
  décision du Conseil des ministres du 17/4/2025 (amwalalghad et youm7 : 1 500 EGP, six versements par an) ; paquet de
  février 2024 (CNN Arabic 7 et 8/2/2024 : 180 Md EGP, Takāful et Karāma 5,5 Md, 41 Md en 2024/25, pensions 74 Md
  EGP pour environ 13 millions de personnes). Fragments : `registre-transferts-2-…yml` (6 premières entrées) et
  `transferts-2-….json` (6 premières clés), complétés ensuite par l'autre juriste des transferts.
- **Logement** (`_subsidies.qmd`) : décisions du ministre 575/2021 (règlement financier du Fonds) et 576/2021 (règlement
  des contrats), lues sur reproduction (aldhshan.com) ; approuvées par le conseil du Fonds en séance n° 13 du 20/6/2021 ;
  aucune ne fixe de critère ni de montant. Fragments : `registre-logement-3-…yml` et `logement-3-….json` (l'autre
  juriste a renommé mon logement-2 en logement-3).
- **IS** (`_corporate_tax.qmd`, commentaires TODO des art. 53 et 55) : balayage des lois 2019-2026. Aucune ne touche
  aux art. 53 et 55 : 10/2019, 26/2020, 199/2020, 206/2020, 30/2023, 175/2023, 7/2024 et 151/2026 sont lues ; 6/2025
  et 182/2020 sont des lois autonomes. Corroboration par la consolidation non officielle d'aldhshan.com (à jour de
  7/2024).

## Incident à signaler
J'ai écrasé `registre-ct-3-2026-12-24.yml` et `scripts/references/ct-3-2026-12-24.json` du juriste IS parallèle
(même nom de fichier). Sa clé `dec-mof-137-2016`, citée dans la page, manquait donc. Je l'ai refaite d'après l'image
archivée (Waqa'i n° 74 (تابع), 29/3/2016, p. 2 ; URL : almasdar 42242), avec son entrée au registre. Son candidat
« 199/2020 » était un doublon (selon doc-ct-3) : il n'est pas refait. Contrôle : toutes les clés citées dans les
pages se résolvent (332 références). Leçon : avant d'écrire un fragment, vérifier que le fichier n'existe pas déjà.

## Reports
- Fusion des fragments transferts-2, logement-2, logement-3 et ct-3 dans le registre ; références ; ppg-verify-all ;
  golden ; PR. Tout cela revient à la session principale.
- sis.gov.eg (communiqué du 17/4/2025) : l'adresse donne 404 (curl -k) ; maspero.eg n'a pas été cherché plus loin
  (amwalalghad et youm7 suffisent).
- shmff.gov.eg : seul l'accueil s'affiche (chromium) ; les pages « شروط الحصول على الدعم », « إحسب دعمك » et la
  FAQ renvoient une erreur 500. Un extrait de moteur de recherche cite « 5 000 à 120 000 EGP » de دعم نقدي sur ce
  site : page non lue.
- Numéro des الوقائع المصرية qui publient 575 et 576/2021 : non trouvé.

## Lacunes
- Pas de règlement d'exécution de 93/2018 pris par le Premier ministre ; le barème du دعم نقدي n'est fixé par aucun
  texte lu.
- Paquet de février 2024 : la presse parle d'un « seuil d'exonération » de 45 000 → 60 000 EGP (5 Md EGP), alors que
  la loi 7/2024 parle d'une tranche à taux zéro de 40 000 EGP. Les deux notions restent à rapprocher dans le chapitre
  de l'impôt sur le revenu (TODO juriste dans la page).
- Aucune consolidation officielle de la loi 91/2005 après 2018.
