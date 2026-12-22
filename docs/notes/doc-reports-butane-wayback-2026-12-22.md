# Note — décisions butane : piste Wayback / alamiria (2026-12-22)

Aucun fichier du site, du registre ni du corpus modifié. Cartes lues : `docs/notes/doc-reports-facsimiles-2026-12-22.md` (§ 3 et reports).

## Verdict : indécidable par ce moyen (4 fenêtres épuisées, aucun texte butane lu)

| Fenêtre CDX (`alamiria.com/Sec/TashTxt*`, `collapse=urlkey`) | Captures / URL distinctes | Lues (HTTP 200 avec texte) | Butane ? |
|---|---|---|---|
| 18-25/9/2024 | 72 / 41 | 7 (décisions PM 2437 et 2219/2024 sur des terres, Intérieur 1602, Industrie 374, Gharbiya 814…) | non |
| 17-24/10/2025 | 82 / 42 | 2 (Habitat 657/2024 ; PM 2496/2024, terrain) | non |
| 10-15/3/2026 | 62 / 33 | 2 (Intérieur 211/2026 ; solidarité sociale 12614/2026) | non |
| 9-15/12/2026 | 0 | 0 | — |

Constat technique : la grande majorité des captures `TashTxt.aspx?id=…` sont des **redirections 302 « Object moved » (145 octets)** vers `/Sec/TashTxt?id=…` ; la cible sans `.aspx` n'est pas archivée (CDX vide, fetch vide). Le taux de pages lisibles est ~5 %, et le crawl d'archive.org est un échantillon aléatoire de pages : aucune raison qu'il contienne la décision butane. Les ids étant chiffrés, on ne peut pas cibler. Le CDX est « Temporarily Offline » environ une fois sur deux (retries à 20-30 s). Rythme tenu ≈ 8 pages/min.
Fenêtre 17-20/3/2022 non retentée (vide dans la passe précédente).

## Faits nouveaux (presse, statut `annonce`)

- **3945/2026 est une décision du Premier ministre** (« قرار رئيس مجلس الوزراء »), non du ministre du Pétrole : cairo24 (https://www.cairo24.com/2544371, lu le 22/12/2026) : « العدد 49 مكرر د الصادر في 9 ديسمبر 2026 قرار رئيس مجلس الوزراء رقم 3945 لسنة 2026 … 12.5 كيلوجرام 300 جنيه … 25 كيلوجرام 600 جنيه … طن الغاز الصب 24 ألف جنيه غير شامل نولون النقل … شاملة رسم الدمغة ». Les carburants et le GNC du même jour sont, eux, des décisions du ministre (Waqa'i n° 275 تابع ب). À corriger dans l'intitulé de tbl-butane et dans la mission (« ministre du Pétrole »). Texte JO non lu.
- **Divergence sur septembre 2024** : almasdar (https://www.almasdar.com/146645, résultat de recherche non ouvert) écrit « 25 kg de 150 à 200 EGP » et vetogate (https://www.vetogate.com/5240939) « 200 EGP », contre 300 retenu par la note précédente (Osoul Misr/Manassa citant le texte). Le texte officiel reste nécessaire pour trancher ; la décision attribuée au « ministre du Pétrole » dans ces articles de 2024 pourrait aussi être un autre acte (à vérifier).
- Recherche avec le visa exact de 3945/2026 : uniquement de la presse (twaslnews, Youm7, cairomubasher, youlyou, elwatannews, al-ain), aucune page alamiria.

## Références proposées

Aucune : aucun texte officiel lu. Fichier `scripts/references/reports-butane-wayback-2026-12-22.json` = `[]`.

## Reports / lacunes

- [ ] Texte officiel de 3945/2026, 3752/2025, 3001/2024, 1056/2022, 1131/2018, 1436/2017, décision 4/11/2016 : non trouvés.
- [ ] Pistes : navigateur humain sur alamiria (bibliothèque « بوابة التشريعات » : recherche par numéro) ; manshurat (une seule décision butane, 917/2024) ; recherche DSpace/ CAPMAS en navigateur ; Wayback pour d'autres jours d'une même semaine ne vaut pas l'effort (échantillon aléatoire).
- [ ] Vérifier le prix 25 kg de septembre 2024 (200 vs 300) et le numéro 3001/2024.
- [ ] Fenêtre mars 2022 et décembre 2026 (CDX vide) non rouvrables ; les redirections 302 sans cible archivée expliquent l'échec.
