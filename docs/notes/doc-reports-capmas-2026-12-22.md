# Documentation — bulletin CAPMAS services sociaux (NOSI, Takaful, Karama) et volumes HIECS (2026-12-22)

Passe documentaire (budget 45 min) ; ni pages, ni registre, ni backlog modifiés. `SM` = `~/data/policy-guides-sources/mena`.
Étape 0 : relu `doc-reports-nosi-pauvrete-2026-12-22.md`, `SM/scripts/capmas.py`, `SM/corpus/egypte/` (déjà : bulletins 2012-2022 sous le nom `capmas-ihsaat-khadamat-ijtimaiya-<année>-ar.pdf`, et `capmas-nachra-khadamat-ijtimaiya-2023/2024-ar.pdf` venus de moss.gov.eg), `site/series_eg.py::nosi_pensions`, `data/series/nosi-pensions-versees.csv`.

## Tâche 1 — bulletin « 2025 » : **n'existe pas** ; le bulletin 2024 est le plus récent

- API : `SearchPublicationDetail?PublicationId=59&Year=2025` et `Year=2026` renvoient `year: 0, pdfUrl: null` ; `capmas.py lister 59` s'arrête à 2024 (2023 : publié 2025-11-15 ; 2024 : date de sortie 2025-12-15). Recherche web : le moss.gov.eg ne montre que « … لعام 2024, novembre 2025 ». **Indécidable par ce moyen** : pensions, Takaful et Karama de **2024/25** ne figurent dans aucun bulletin disponible. Piste : « الكتاب الإحصائي السنوي 2025 » (pub. 166, année 2025, non téléchargé), à tester.
- Téléchargé (via `capmas.py capturer 59 2024`, 2026-12-22) : `SM/corpus/egypte/capmas-ihsaat-khadamat-ijtimaiya-2024-ar.pdf` (103 p., 16 Mo, sha256 `1a80cbc3d7442cee8d652141c84ccb8a0c40800de4775558b75c4632f1d627a1`), URL https://www.capmas.gov.eg:8080/Publication/Pdf/c8e5a781-f8c7-4f3a-9190-d4f84e6d895a.pdf. C'est la version CAPMAS (API) ; la copie moss.gov.eg `…nachra…-2024-ar.pdf` (1,4 Mo, sha différent) était déjà au corpus.
- **Valeurs, p. 20 du PDF, tableau récapitulatif « أهم البيانات … 2023-2024 », lues sur image (pdftoppm 110 dpi) — statut verifie.** Colonnes 2023 puis 2024 ; la page n'a **pas de couche texte** pour les chiffres. Le bulletin étiquette ses tableaux détaillés « 2023/2024 » pour la colonne 2024 (tableaux 7-10, p. 37-38), ce qui confirme la lecture « colonne 2024 = exercice 2023/24 » du site.

| Poste (millions EGP ; bénéficiaires) | col. 2023 (2022/23) | col. 2024 (2023/24) |
|:--|--:|--:|
| Pensions NOSI (secteurs public/affaires et privé) | 158 511 ; 5 236 993 dossiers | **212 205 ; 5 259 476** |
| dont pensions d'ayants droit (personnes) | 83 057 ; 4 091 627 | 111 368 ; 4 192 449 |
| Pensions d'anciens fonctionnaires (vivants et ayants droit) | 175 431 ; 4 449 891 | 219 704 ; 4 671 929 |
| Pensions payées par le ministère de la Solidarité | 1 337 ; 299 274 | 1 584 ; 229 380 |
| **Takaful** | 14 432 ; 2 653 258 | **19 444 ; 2 652 388** |
| **Karama** | 9 431 ; 1 744 563 | **13 135 ; 1 771 405** |
| Aides du ministère de la Solidarité | 6 ; 15 610 | 7,6 ; 18 898 |
| Subventions du ministère des Awqaf | 223 ; 820 700 | 499 ; 1 606 300 |

Écart aux tableaux publiés (`nosi-pensions-versees.csv`, source bulletin 2024 p. 20) : **aucun** — 158 511 / 5 236 993 / 83 057 / 4 091 627 et 212 205 / 5 259 476 / 111 368 / 4 192 449 identiques. Le fichier 2022 (p. 20) n'a pas été relu : non refait ici. Recalcul : 212 205 / 158 511 − 1 = +33,9 % (✓ site) ; Takaful +34,7 % (19 444 / 14 432), Karama +39,3 % (13 135 / 9 431) ; effectifs Takaful stables (−0,03 %), Karama +1,5 % : la hausse est donc surtout de valeur par famille (calcul ici, non publié). Unités des effectifs Takaful/Karama : non précisées par la page (familles ou personnes) ; **a_verifier** avant usage.
Détail 2023/24 (p. 37-38, image, verifie) : tableau 8, pensions d'assurance 219 704 M EGP = vieillesse-invalidité-décès 218 142 (99,3 %) + accident du travail 349 (0,2 %) + compte personnel loi 148 : 1 213 (0,6 %) ; tableau 9 : 4 671 929 pensionnés = 2 195 659 vivants + 2 476 270 ayants droit. (La somme 218 142 + 349 + 1 213 = 219 704 ✓.)
**Explication de la hausse de ~34 % : non fournie** — le bulletin est un recueil de tableaux ; l'introduction méthodologique (p. 13-17) ne contient que des définitions ; aucun tableau 2023/24 ne ventile la hausse (indexations, nouveaux pensionnés). Lacune persistante pour le TODO du site.

## Tâche 2 — HIECS, cartes de rationnement et Takaful/Karama par décile : **indécidable pour 2023/24 par ce moyen ; 2019/20 confirmé par une autre pièce**

Listes API (`PublicationId=8`) : année 2020 → volumes I-V + 3 brochures (déjà au corpus : pauvreté, subventions) ; année 2024 (= 2023/24, sorti 2026-12-15) → volumes I-V. Tailles (Content-Length, octets) : 2023/24 I 5,96 M ; II 33,7 M ; III 47,5 M ; IV 80,5 M ; V 17,3 M. 2019/20 I 16,8 M ; II 5,0 M ; III 28,2 M ; IV 52,5 M ; V 34,8 M ; « مؤشرات الدخل والإنفاق » 3,5 M. Volumes 2023/24 I-V : https://www.capmas.gov.eg:8080/Publication/Pdf/ d5a82606-4765-4181-ba46-2998392b2853 (I), 6d7130d7-ca28-4347-b60d-a70b6b5d4022 (II), bb0f4b4c-0f9f-4f41-a109-1fa97fd51855 (III), 8854732a-640c-49fa-a22e-b27b1a440e4f (IV), b7f625bc-c4b7-4130-9ed8-ac1cbe2cfe6f (V) `.pdf`.
Plan des volumes (volume I, p. 9) : I méthodologie ; II caractéristiques des ménages, équipements, logement ; III structure de dépense ; IV dépense moyenne ; V revenu moyen.
- Téléchargés (`capturer.sh`, 2026-12-22, `CAPTURER_TLS=non-verifie`) : `SM/corpus/egypte/capmas-hiecs-2023-24-volume-1-ar.pdf` (235 p., sha256 `716ad153…d842d882`, texte natif, méthodologie : aucun tableau cherché) ; `capmas-hiecs-2023-24-volume-2-ar.pdf` (151 p., scan, sha256 `f8b77302…e9083df`). Vol. II : table des matières lue sur image (p. 3-9) : tableaux par âge, état civil, instruction, activité du chef de ménage, taille ; section 2 « équipements » (OCR du tableau 2-9, p. 78 : réfrigérateur, cuisinière, machines à laver, TV… **pas de carte de rationnement**) ; section 3 « conditions de logement » croisée par **tranches de dépense annuelle** (tableaux 3-32 à 3-35, p. 133-136), pas par déciles. Ni carte de rationnement ni Takaful/Karama dans les titres. Volumes III-V (48-80 Mo) non téléchargés : leurs titres (structure de dépense, dépense, revenu) ne portent pas sur la détention de cartes ; **non exclus**, pas de preuve de l'absence. 2019/20 : volumes non téléchargés.
- **Valeur 2019/20 reconfirmée sur image (200 dpi)** : `capmas-hiecs-indicateurs-subventions-2019-20-ar.pdf`, PDF p. 2 (page imprimée « ١ »), graphique « نسبة تغطية بطاقات التموين للأسر وفقاً للشرائح العشرية عام ٢٠١٩/٢٠٢٠ » — **verifie** (valeurs lues, 1 décimale) :

| Décile (dépense par personne ; déciles de personnes) | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Part couverte par une carte (%) | 90,6 | 89,6 | 89,1 | 88,0 | 85,5 | 87,5 | 84,6 | 83,2 | 80,6 | 72,7 |

Le 6ᵉ décile (87,5) dépasse le 5ᵉ (85,5) : la série n'est pas strictement décroissante ; à conserver tel quel (anomalie du graphique, vérifiée sur image). La page définit les déciles comme dix tranches de 10 % des **individus** classés par dépense annuelle par personne, et dit : ~90 % des personnes sous le parapluie du système jusqu'au 2ᵉ décile, plus de 80 % jusqu'au 9ᵉ, 72,7 % au 10ᵉ. Régions (même page, verifie) : rural Basse-Égypte 91,5 ; rural Haute-Égypte 90,7 ; urbain Basse-Égypte 84,8 ; Frontières 84,1 ; urbain Haute-Égypte 79,5 ; gouvernorats urbains 64,6 ; global 84 ; rural 91,1 ; urbain 74,9. Ceci **lève le « à reconfirmer »** de la note précédente (B3).

## Références proposées
`scripts/references/reports-capmas-2026-12-22.json` : deux entrées (volumes I et II HIECS 2023/24). Les bulletins 2024 (`capmas-services-sociaux-2024`) et HIECS 2019/20 existent déjà ; option : remplacer l'URL générique du bulletin 2024 par l'URL API ci-dessus.

## Reports et lacunes
- Pensions/Takaful/Karama 2024/25 : aucune source CAPMAS ; tester l'annuaire statistique 2025 (pub. 166) et la source NOSI / ministère de la Solidarité.
- Explication de la hausse de 34 % : introuvable dans le bulletin.
- Déciles 2023/24 de détention de carte et de Takaful/Karama : non trouvés dans les vol. I-II ; vol. III-V non examinés (taille).
- Bulletin 2022 p. 20 non relu (comparaison seulement avec le CSV, lui-même issu de ce bulletin).
