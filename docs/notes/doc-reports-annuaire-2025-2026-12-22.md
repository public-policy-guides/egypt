# Pensions NOSI 2024/25 — annuaire statistique 2025 et « Égypte en chiffres 2026 » (2026-12-22)

Conclusion : **indécidable** — aucune valeur 2024/25 dans ces documents. Dernière année disponible : 2023/24 (212 205 M EGP ; 5 259 mille dossiers). Ni page, ni registre, ni backlog modifiés. `SM` = `~/projets/sources-mena`.

Étape 0 : relu la note `doc-reports-capmas-2026-12-22.md`, `data/series/nosi-pensions-versees.csv`, `SM/corpus/egypte/`.

## Sources et pages (valeurs lues sur image, verifie)
1. **« مصر في أرقام 2026 »** (`capmas-misr-fi-arqam-2026-ar.pdf`, 233 p.), PDF p. 187 (page imprimée 154), « مؤشرات نشاط الخدمات الاجتماعية (2022-2024) » : pensions NOSI (public/affaires/privé), valeur : 2022 = 142 297 ; 2023 = 158 511 ; **\*2024 = 212 205** M EGP ; bénéficiaires (milliers) 5 168 ; 5 237 ; 5 259. Colonne 2024 marquée « \* » (probablement provisoire ; texte de la note non lu). Nombre d'assurés : 9,4 ; 13,7 ; 13,6 millions (2022/2023/2024). Ministère de la Solidarité : 1,5 ; 1,3 ; 1,6 Md EGP.
2. **Annuaire statistique 2025** (`capmas-kitab-ihsai-2025-ar.pdf`, 635 p.), tableau 15-10 « توزيع المعاشات التي دفعتها الهيئة… (2019/20-2022/23) », PDF p. 459 (colonnes 2022/23 et 2021/22) et p. 461 (2020/21, 2019/20) : **s'arrête à 2022/23** (158 511 ; 5 236 993). Le titre de l'annuaire (« 2025 ») ne signifie donc pas données 2025. Tableau 15-12/13 (assurés par gouvernorat) : année 2024, non exploité.
3. `capmas-kitab-ihsai-2024-ar.pdf` (623 p.) : p. non retrouvée pour le tableau des pensions (texte arabe encodé en glyphes de présentation ; seule la mention « معاشات قانونية » p. ~hors sujet trouvée) ; non poursuivi, le 2025 et le « en chiffres » étant plus récents.

## Cohérence de définition
2019/20 : 100 790 ; 2020/21 : 125 632 ; 2021/22 : 142 297 ; 2022/23 : 158 511 M EGP ; dossiers 5 024 ; 5 088 ; 5 168 316 ; 5 236 993 (milliers arrondis pour les deux premiers) : **identiques** au CSV du site (bulletin p. 20). Même libellé « قطاع عام / أعمال عام / خاص », « exercice N-1/N » : définition identique. 2023/24 : 212 205 / 5 259 identique à la page.

## Provenance
- `SM/corpus/egypte/capmas-kitab-ihsai-2025-ar.pdf`, 12,7 Mo, sha256 `c81dbcda6fbe1514f5347773b108934ab0447b78458e5b1eaf719fb2e1584356`, capturé le 2026-12-22 via `capturer.sh` (TLS non vérifié) depuis https://www.capmas.gov.eg:8080/Publication/Pdf/dacec270-fc23-4ee3-807c-9ca3c4ada68c.pdf (API `SearchPublicationDetail?PublicationId=166&Year=2025` : `pdfUrl` null, le PDF est dans `publicationDetailsFiles`, nom « 2025 » ; deux autres fichiers : « بيانات ومؤشرات تهمك », « معلومه في جراف », non ouverts). Piège : le fichier de l'annuaire n'est pas sous `pdfUrl`, `capmas.py lister` ne le voit donc pas.

## Proposition (optionnelle)
Pas de ligne 2024/25. Phrase anglaise à ajouter si l'on veut citer la 2ᵉ source : « *Egypt in Figures 2026* gives the same 2023/24 figures (212,205 million EGP; 5.26 million files) [@capmas-egypt-in-figures-2026, p. 154]; no source seen gives 2024/25. » Le TODO « pensions 2024/25 (bulletin 2025) » peut devenir : « absent des bulletins 2024, de l'annuaire 2025 et de *Égypte en chiffres 2026* ; chercher NOSI/ministère des Finances ».

```json
{"id":"capmas-egypt-in-figures-2026","type":"report","title":"Egypt in Figures 2026 (مصر في أرقام 2026)","author":[{"literal":"CAPMAS"}],"publisher":"Central Agency for Public Mobilization and Statistics","issued":{"date-parts":[[2026]]},"language":"ar","note":"Social Services Activities Indicators 2022-2024, p. 154. Corpus: capmas-misr-fi-arqam-2026-ar.pdf"}
```
Annuaire 2025 : entrée équivalente `capmas-statistical-yearbook-2025` (« Statistical Year Book 2025 », 2025 ; URL ci-dessus) si citée pour 2019/20-2022/23.

## Reports et lacunes
- Reste à chercher : NOSI (rapport annuel), ministère des Finances (bilan), annuaire 2026 / bulletin 2025 quand publié.
- Note « * » et note (1) de la p. 154 non lues (définition de « المنصرف »).
- Annuaire 2024 : tableau non localisé.
