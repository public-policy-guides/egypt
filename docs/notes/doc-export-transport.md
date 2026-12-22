# Note documentaire — aide aux exportations, transport de voyageurs, engrais

Passe du 2026-12-22 (budget 40 min). Pour `site/en/subsidies/_subsidies.qmd`. Aucun fichier du site ni du registre modifié.
Statuts de lecture : **document officiel lu** (texte de la couche texte d'un PDF officiel, lu par la session), **reproduction** (texte d'un JO retranscrit, site tiers), **presse** (à noter, non publiable seule).
Remarque : `${POLICY_GUIDES_SOURCES}` est vide dans l'environnement de cette session ; le dépôt de sources lu est `/home/benjello/projets/sources-mena` (registre : `sources/registre.yml`, corpus : `corpus/egypte/`).
Avertissement de lecture : les PDF du البيان المالي ont une couche texte en ordre visuel (chiffres arabes parfois altérés par la police) ; seuls les chiffres confirmés par deux lectures (tableau et texte) sont donnés comme lus. Les numéros de page sont ceux **imprimés** du volume, à ±1 (marqueur de bas de page voisin) : à recontrôler sur l'image avant publication.

## 0. Lignes du chapitre 4 (data/series/chapitre4-realise.csv) concernées

Libellés arabes du CSV, réalisé en millions d'EGP (édition la plus récente donnant l'année) :

| code CSV | libellé | 2018/19 | 2019/20 | 2020/21 | 2021/22 | 2022/23 | 2023/24 | 2024/25 |
|---|---|---|---|---|---|---|---|---|
| `promotion_exportations` | دعم تنشيط الصادرات | 3 657 | 5 682 | 3 927 | 2 528 | 1 959 | 12 840 | 17 990 |
| `transport_voyageurs` | دعم نقل الركاب | 1 850 | 1 850 | 1 800 | 1 848 | 1 901 | 2 228 | 2 459 |
| `lignes_non_rentables_rail` | دعم الخطوط غير االقتصادية | 664 | 527 | 639 | 5 200 | 5 199 | 5 200 | 5 200 |
| `fonds_vehicules_transport_rapide` / `fonds_vehicules` | صندوق مركبات النقل السريع | 4 | 0 | 57 | 407 | 204 | 49 | 0 |
| `agriculteurs` | دعم المزارعين | 575 | 140 | 151 | 704 | 301 | 540 | 3 198 |
| `abonnements_etudiants` | دعم أشتراكات الطلبة | (voir CSV) | | | | | | |

(Les valeurs 2018/19-2024/25 sont celles des éditions les plus récentes du CSV ; à régénérer par le script de page, pas à recopier.) Ne concerne ni export ni transport : `fonds_vehicules_transport_rapide` est le fonds de remplacement des véhicules (voir §3.4).
Rupture à signaler : la ligne « lignes non rentables » passe de 639 (2020/21) à **5 200** (2021/22) : c'est le début de la contribution du Trésor au titre du protocole Finances–Transports–Développement local pour les lignes ferroviaires non économiques (voir §2.1). Le CSV n'a pas la ligne « avantages / concessions » (دعم اإلمتيازات) ni les sous-lignes d'abonnements étudiants rail/métro, que le tableau 7 de l'édition 2026/27 détaille (§2.1).
Budget (prévu, non réalisé) pour l'export : voir §1.4.

## 1. Aide aux exportations (دعم تنشيط الصادرات)

### 1.1 Base légale — loi 155/2002 (texte lu en reproduction)
- **Loi n° 155 de 2002 « بشأن تنمية التصدير »** (« بإصدار قانون تنمية التصدير »), JO n° **24 مكرر**, 18 juin 2002 (7 rabi' II 1423), publiée sous Moubarak ; en vigueur trois mois après la publication (art. 10). **Reproduction** : lawyeregypt.net (« محدثاً حتى 2025 », texte intégral lu ; sha256 6c03e107cac0…, copie `corpus/egypte/lawyeregypt-loi-155-2002-tanmiyat-tasdir-ar.html`). Le texte JO (fac-similé) n'a pas été lu. Autres reproductions repérées (non lues) : aldhshan.com, qadaya.net, parlmany.com, cc.gov.eg (404).
- **Art. 2** : création du « صندوق تنمية الصادرات », personnalité juridique publique, rattaché au ministre chargé du commerce extérieur ; but : accroître le volume des exportations, élargir leurs champs, relever la compétitivité des exportations de biens et services, **« خفض أعباء عمليات التصدير »** ; moyens (a-g), dont (d) « التخفيف من الأعباء التمويلية على المصدرين لتتساوى مع المنافسين في الأسواق العالمية ».
- **Art. 3** : ressources : (1) contributions volontaires des exportateurs ; (2) **« ما يتم تخصيصه له من اعتمادات في الموازنة العامة للدولة »** ; (3)-(4) produits des services/frais administratifs ; (5) mesures compensatoires définitives (loi 161/1998) ; (6) indemnités de l'art. 15 de la loi 118/1975. Budget autonome, exercice = exercice de l'État ; dépenses selon les fins fixées par son conseil d'administration **après accord du Premier ministre** ; contrôle de l'Organisme central de comptabilité ; statut du fonds par décret présidentiel.
- **Art. 8** : abolit le « صندوق موازنة الأسعار » de l'Organisme général de contrôle des exportations et importations (décret présidentiel 1770/1971), dont droits et obligations passent au nouveau fonds → **antécédent** (1971).
- **Art. 4** : unité centrale au ministère des Finances pour l'**admission temporaire** et la **restitution des droits de douane** (« السماح المؤقت ورد الضرائب الجمركية »).
- **Art. 1** : le ministre du Commerce extérieur fixe règles et procédures de promotion des exportations « avec le Conseil suprême des exportations ». La loi **ne fixe aucun taux** de soutien : les taux viennent des règlements des programmes (§1.2).
- **Le lien budget ↔ loi** est établi par le البيان المالي lui-même : « هذا الدعم يتم تدبير جانب منه من خلال ما يتم تحويله لصندوق دعم تنشيط الصادرات من كل من وزارة التجارة والصناعة وهيئة الرقابة على الصادرات والواردات، وفقا للمادة رقم (3) من القانون رقم 155 لسنة 2002 » — البيان المالي 2022/23, tableau « دعم تنشيط الصادرات » (p. imprimée ≈105, **document officiel lu**, couche texte ; la version 2021/22 de la même phrase a des chiffres altérés par la police : « 24 لسنة 0220 » pour 155/2002 est une erreur d'extraction). Le budget décrit la ligne comme ce que « تتحمله الدولة لدعم الصادرات المصرية ».
- Loi 155/2002 : lue ici par recherche web sur mises à jour jusqu'en 2025 ; amendements éventuels non relevés (**à vérifier** : la reproduction dit « محدثاً حتى 2025 » sans lister les lois modificatrices). Le dispositif de 2026 (loi 165/2026 sur l'agence de garantie des exportations et l'investissement, JO 13/12/2026, citée par lawyeregypt) est une autre institution (EGAC/ECGA, loi 178/2023), non étudiée.

### 1.2 Programmes successifs de soutien (presse + communiqués ; aucun texte JO trouvé)
Les programmes sont des **règlements administratifs** (décision du conseil du fonds, approuvée par le Conseil des ministres/PM), non des lois ni des arrêtés publiés au JO, pour autant que cherché. **Aucune valeur de taux n'est donc publiable** à ce stade.
- **2016 (programme « المساندة التصديرية »)** : le conseil d'administration du fonds approuve les « القواعد الجديدة لبرنامج المساندة التصديرية » — ministre du Commerce et de l'Industrie Tarek Kabil — Almasryalyoum 994366 / Almasdar 53885 (**presse**, date et nombre exact non relevés). Texte du programme : **introuvable** (cf. fiche §5).
- **Oct. 2019** : le Conseil des ministres approuve **6 initiatives de remboursement des arriérés** des exportateurs auprès du fonds (cité par البيان المالي 2024/25 : « في ضوء موافقة مجلس الوزراء في شهر أكتوبر 2019 على إطلاق 6 مبادرات لرد مستحقات المصدرين لدى صندوق تنمية الصادرات » — **document officiel lu**, p. imprimée ≈ 56 ; couche texte ; chiffres lus avec une police altérée : « 6 » à confirmer sur l'image). Communiqués du Conseil des ministres (cabinet.gov.eg/News/Details/75377, 75597, 75936, 76109 : « منذ بدء مبادرات سداد المستحقات المتأخرة … في أكتوبر 2019 » ; cumuls 54,5 puis ~60 Md EGP) : seulement résultats de recherche lus, les pages n'ont pas pu être ouvertes (échec de fetch). Chaîne : alhanews (« 8 Md EGP via 5 initiatives d'oct. 2019 à nov. 2020 ») — presse.
- **Juillet 2019** : conseil du fonds approuve le « nouveau programme de remboursement » pour 2019/20, budget 6 Md EGP (Youm7 4338817 ; Masrawy 1603272 — **presse**). **Déc. 2019** : le PM Madbouly « approuve » le règlement d'exécution du programme (Alborsaa 1271253 du 1/12/2019 ; règlements sectoriels : meubles 1271435, industries alimentaires 1271527, médical 1272206, cuir 1272009, ingénierie 1271442 — **presse**, qui dit « ننشر النص الكامل » : texte à lire en reproduction, non fait).
- **Du 1/3/2024 au 30/6/2025** : « برنامج جديد » transitoire (communiqué du Conseil des ministres 77480 : « الإجراءات المتبعة ضمن البرنامج الجديد التي بدأت في 1 مارس 2024 وتمتد حتى 30 يونيو 2025 » ; ancien programme jusqu'au 29/2/2024) — cité par Youm7 20/10/2024 (**presse**, reprenant un communiqué officiel non ouvert).
- **Programme « nouveau » approuvé par le Conseil des ministres (oct. 2024 – 2025)**, « برنامج رد الأعباء التصديرية الجديد » : « زيادة المساندة التصديرية بمتوسط 35 % » ; quote-part budgétaire par secteur ; composante locale minimale portée à 35 % (Youm7 20/10/2024) ; durée de cinq ans, objectif 100 Md$ d'exportations en 2030 (البيان المالي 2025/26 projet : « تستهدف مصر … 100 مليار دولار صادرات سنويا بحلول عام 2030 », p. ≈ 25, **document officiel lu**). Presse : aleqaria 356907 / 357688, commoditymarkts, Alborsaa 1833488. Le cabinet.gov.eg/News/Details/77370 (cité par la recherche) n'a pas pu être ouvert.
- **Taux par secteur (presse, à noter)** : Youm7 24/11/2026 (7630515) « خريطة نسب المساندة التصديرية » d'après « القواعد المنظمة لصرف المساندة التصديرية الصادرة عن وزارة الاستثمار والتجارة الخارجية » : de 40 % à 70 % du **mécanisme** ; 70 % : produits agricoles, cosmétiques, artisanat, certains matériaux de construction ; 60 % : agroalimentaire, chimie, ameublement ; 50 % : emballage, meubles, médicaments, cuir, confection, filature et textiles, accessoires de confection ; 40 % : industries d'ingénierie, etc. (liste tronquée à la lecture). **Presse, non publiable** ; le document source (règles du ministère de l'Investissement et du Commerce extérieur, 2024/25) est à trouver (goeic.gov.eg, edf.gov.eg, mti.gov.eg).

### 1.3 Initiatives de paiement en espèces des arriérés, 2019-2024 (chiffres officiels du budget)
Source : **البيان المالي 2025/26 (projet), section « أهم مبادرات تعزيز النشاط الاقتصادي خلال العام المالي 2025/2024 », p. imprimée ≈ 25** (**document officiel lu**, couche texte) :
- « مبادرة السداد الفوري » : environ **5 Md EGP versés de juillet à août 2024**, « ليصبح إجمالي ما تم سداده **68,5** مليار جنيه » (cumul depuis 2019) ;
- « آلية سداد المستحقات المتأخرة للمصدرين » : **50 % en espèces** sur **4 exercices consécutifs** à partir de l'exercice courant (estimation **60 Md EGP**), et **50 % par compensation** (« تسويات ومقاصة ») avec les dettes de ces sociétés envers les administrations ;
- programme de remboursement 2024/25 : 3 Md EGP déjà versés (sur les expéditions de 2024/25) ; crédit de **44,5 Md EGP** retenu au projet 2025/26, contre 21 Md EGP prévus pour 2024/25 (texte p. ≈ 25 ; chiffres lus avec police altérée : « 44,5 » et « 21 » concordent avec le tableau 7 de 2026/27 pour 44,5).
Autres mentions : البيان المالي 2020/21 (p. imprimée 87, **lu sur image** le 2026-12-22) : le budget 2020/21 propose **7 000 M** contre 6 000 M en 2019/20 ; البيان 2021/22 (p. 111, image) : 4 200 M contre 7 000 M (modifié 2020/21), après règlement d'arriérés de **21,0 à 25,0 Md** sur les deux exercices précédents (les « 5 000 » et « 12,5-14,5 » antérieurs étaient des artefacts de police) ; البيان المالي 2022/23 (p. 105) : 6 000 M contre 4 200 M en 2021/22 (+42,9 %, **lu**) ; البيان المالي 2023/24 : « زيادة دعم تنشيط الصادرات ليصل إلى نحو 28 مليار جنيه » (**lu**, narratif ; le tableau analytique 2023/24 donne 28 124,8 M) ; البيان المالي 2024/25 : « برنامج دعم ومساندة تنشيط الصادرات بموازنة العام المالي 2024/2025 … مخصصاته بنحو **23 مليار جنيه** » (**lu**). Le texte note l'existence de la **mission** « زيادة دعم الصادرات من 6 مليار » (البيان 2023/24, narratif).
Presse : cnbcarabia 1/8/2025 (« 70 Md EGP d'arriérés payés à plus de 2 800 sociétés de 2019 à 2025 », « آلية جديدة 60 مليار ») : **presse**, à rapprocher du 68,5 officiel (écart de périmètre/date).

### 1.4 Montants budgétés / réalisés (EGP million, ligne « دعم تنشيط الصادرات » du tableau 7)
| Exercice | Budget (prévu) | Réalisé (CSV) | Source |
|---|---|---|---|
| 2019/20 | 6 000 (base de comparaison du بيان 2020/21, image) | 5 682 | CSV ; بيان 2020/21 |
| 2020/21 | 7 000 (projet ; = modifié d'après بيان 2021/22, image) | 3 927 | CSV |
| 2021/22 | 4 200 | 2 528 | بيان 2022/23 p. ≈105 ; CSV |
| 2022/23 | 6 000 | 1 959 | بيان 2022/23 ; CSV |
| 2023/24 | 28 125 | 12 840 | تحليلي 2023/24 (28 124,8) ; CSV |
| 2024/25 | 23 000 | 17 990 | بيان 2024/25 ; CSV |
| 2025/26 | 44 500 | — | بيان 2026/27 tab. 7 (« متوقع » = « موازنة » = 44 500) |
| 2026/27 | 48 043 | — | بيان 2026/27 p. ≈139 : « نحو 48،043 مليون جنيه بزيادة مبلغ 3.543 مليار جنيه عن المدرج بموازنة 2025/2026 والبالغ نحو 44.5 مليار » (**lu**) |
Lecture : forte sous-exécution 2022/23 (1 959 contre 6 000) puis réalisation partielle 2023/24 (45 %) et 2024/25 (78 %) ; les budgets 2025/26 et 2026/27 sont les plus hauts de la série. Le « réalisé » est la dépense de l'exercice (budget de l'État), **pas** le montant versé aux exportateurs par le fonds (le fonds a une trésorerie propre et paie aussi par compensation) : famille budgétaire (règle 10) ; ne pas rapprocher du 68,5 Md cumulé.
L'ancienne série (2011/12-2016/17) : 2 595 (2011/12), 3 067, 3 072, 2 580, 3 700 (2015/16), 3 301, 2 305 (2017/18) selon les éditions : même ligne. La nature des dépenses avant 2019 (remboursements rétroactifs) n'est pas documentée ici.

## 2. Transport de voyageurs

### 2.1 Subvention de l'État (documents officiels lus : البيان المالي)
Libellé du bloc (tableau 7, « الدعم والمنح للخدمات الاجتماعية ») : « دعم نقل الركاب لهيئتي النقل العام والسكك الحديدية ومترو الأنفاق », en quatre postes.
**البيان المالي 2026/27, p. imprimées ≈ 130-131** (**document officiel lu**) :
- (a) **دعم نقل الركاب** : subvention aux organismes de transport de voyageurs du Caire et d'Alexandrie (CTA et Alexandrie) « لتغطية جانب من العجز الجاري … الناتج عن توفير خدمة نقل الركاب بأقل من تكلفتها الاقتصادية » : **2,7 Md EGP** (2026/27) ; 1 780 M en 2022/23 (بيان 2022/23, p. ≈ 101) ;
- (b) **اشتراكات الطلبة** : écart entre l'abonnement commercial et l'abonnement réduit des élèves/étudiants (y compris Al-Azhar) sur les lignes ferroviaires et le métro du Grand Caire : **1,075 Md EGP** 2026/27 (275 M ENR + 800 M métro ; +13,2 % sur 950 M en 2025/26) ; 600 M en 2022/23 (200 ENR + 400 métro, identique à 2021/22) ;
- (c) **اﻹمتيازات** : concessions aux porteurs de handicap, blessés de la révolution et de guerre, familles de martyrs, anciens combattants, etc., « وفقا للبروتوكولات الموقعة بين وزارة المالية ووزارة النقل » : **975 M** 2026/27 (125 ENR + 850 métro) ; 500 M en 2022/23 (100 + 400) ; (2022/23 incluait aussi les fonctionnaires dans la liste des bénéficiaires) ;
- (d) **الخطوط غير الاقتصادية بالمحافظات** : « إصلاح الخلل في الهيكل التمويلي لهيئة سكك حديد مصر » : le Trésor prend en charge l'écart entre le **coût standard** fixé par le protocole Finances–Transports–Développement local et les recettes : **5,2 Md EGP** (2026/27 et 2022/23) ; total ENR 2026/27 : **5,6 Md** ; 2022/23 : 5,5 Md « وفقا لقرار مجلس الوزراء رقم (1/20/12/13) » (numéro du **conseil des ministres**, lu, forme à vérifier).
Table de lecture (tableau 7, 2026/27, **lu** : réalisé 2022/23, 2023/24, 2024/25 ; attendu 2025/26 ; budget 2025/26 ; projet 2026/27) : دعم نقل الركاب 1 901 / 2 228 / 2 459 / 2 759 / 2 459 / 2 700 ; اشتراكات الطلبة (سكك حديد) 85 / 301 / 96 / 95 / 200 / 275 ; (مترو الأنفاق) 385 / 656 / 511 / 900 / 750 / 800 ; الخطوط غير الاقتصادية 5 199 / 5 200 / 5 200 / 5 200 / 5 200 / 5 200 ; الإمتيازات 219 / 681 / 737 / 894 / 850 / 975. (Les colonnes « attendu » et « budget » 2025/26 sont lues sur la couche texte ; l'ordre est contrôlé par la somme 2 459 + 241 = 2 700.) Famille budgétaire : le total n'est **pas** un coût complet de l'exploitation (l'ENR et le métro ont des déficits propres, financés ailleurs) — à ne pas présenter comme « la subvention du rail ».
**Antécédent** de la ligne (d) : jusqu'en 2020/21, 411-890 M (2011/12-2018/19 : 411, 635, 887, 795, 890, 816, 794, 664) ; 527 (2019/20) ; 639 (2020/21) puis 5 200 : changement de méthode (coût standard), à dater par le protocole (non trouvé).
Le texte du protocole Finances-Transports-Développement local : **introuvable** (cf. §5).

### 2.2 Tarifs du métro du Caire (الهيئة القومية للأنفاق / الشركة المصرية لإدارة وتشغيل مترو الأنفاق)
**Aucun texte officiel de fixation n'a été trouvé** : les hausses sont **annoncées** par le ministère des Transports / l'Autorité nationale des tunnels (NAT) et reprises par la presse ; aucun numéro de décision, ni JO ne figure dans les sources lues. (Le ministre signe d'ordinaire un « قرار »… non retrouvé au Waqai'.) Presse seule, **non publiable** ; EGP par voyage, selon le nombre de stations (« tranche » ou « zone ») :
| Date | Tranche 1 (≤ 9 st.) | T2 (≤ 16) | T3 (≤ 23) | T4 (> 23) | Source (presse) |
|---|---|---|---|---|---|
| avant 24/3/2017 | 1 | 1 | 1 | 1 | Almanassa 15471, 18750 (« 1 → 2 pour toutes lignes ») |
| 24/3/2017 | 2 (ticket complet unique ; 1,5 réduit ; 1 handicap) | | | | Nilemotors ; elseiasy (Hicham Arafat) |
| 11/5/2018 | 3 | 5 | 7 (> 16) | — | Almanassa 18750 ; daaarb |
| 2019 (juillet-août ?) | 3 → 5 | | | | Almanassa (« في 2019 فرفعت وزارة النقل تعريفة… », troncature) — détail à lire |
| début 2023 / 2024 | 5 → 6 (1/2024) | 7 → 8 | 10 → 12 | 15 (nouvelle) | Almanassa 18750 |
| 1/8/2024 | 8 | 10 | 15 | 20 | Almanassa 18750 (image Facebook) ; egypttelegraph ; Masry Al-Youm 3227629 |
| 27/3/2026 | 10 | 12 | 15 | 20 | Youm7 7355148 / 7354908 (ministère des Transports : « تحريك أول شريحتين » après hausse de carburants ; trains longue distance +12,5 %) |
Dernier état : « تستقر أسعار التذاكر عند 10 و12 و15 و20 جنيهًا » (Elbalad 7212852) ; abonnements réduits inchangés. Almanassa 15471 (2023 ?) : un responsable de la NAT : le métro « لا يزال مدعوماً بـ 40 % » (presse). Ne pas inférer de taux de subvention.
Autres éléments officiels : **concession** (manshurat.org/node/74747, 74746 — « منح التزام إدارة وتشغيل وصيانة الخط الأول/الثاني … بنظام التكلفة بالإضافة إلى الأتعاب (Cost Plus Fee) للشركة المصرية لإدارة وتشغيل مترو الأنفاق لمدة خمسة عشر عاما ») : décisions ministérielles trouvées par résultat de recherche, **non lues** ; elles donnent le cadre juridique de l'exploitation (le tarif n'en fait pas partie à ce stade).

### 2.3 Chemins de fer (الهيئة القومية لسكك حديد مصر)
- Hausse des billets des trains en **27/3/2026** : « تحريك أسعار تذاكر القطارات بالخطوط الطويلة بنسبة 12,5 % » et lignes courtes (Youm7 7354908, **presse** reprenant un communiqué du ministère) ; hausses précédentes citées 2020, 2023, 2024, 2025 (Almanassa stories/33079 ; **presse**), août 2024 : « 20 % à 40 % » (Almanassa news/18691 : « مصدران »). Le vice-ministre pour la traction électrique et le rail déclare que, sans hausse, l'ENR demanderait une **subvention de ≈ 7 Md EGP** l'an prochain (Elwatan 8312838 ; **presse**, date non relevée).
- Barème officiel des billets : **introuvable** (décision du ministre des Transports/ENR non lue).

### 2.4 Transport public du Caire (هيئة النقل العام بالقاهرة — CTA)
- **Waqai** : *Al-Waqai' al-Misriya* n° **70 (تابع)** du **30/3/2026** a publié la **décision du gouverneur du Caire n° 4691 de 2026** « بشأن تعديل تعريفة خطوط هيئة النقل العام وشركات النقل الجماعي » (almasdar.com/168625, 31/3/2026 : **presse reprenant le JO** ; visas : lois 43/1979 et 66/1973 ; décisions du gouverneur 11748/2016, 6708/2017, 5019/2018, 5499/2019, 4513/2022, 2224/2024, 4998/2024, 7116/2024, 9422/2025, 19057/2025 — **séquence officielle des décisions antérieures**, à retrouver sur le JO). Tarifs : bus ordinaire **13 EGP** (avant 12), bus climatisé 25 (avant 23), 186 lignes (Youm7 7334986, 10/3/2026 — **presse**, antérieur de quelques semaines à la décision 4691/2026 : décision intermédiaire non identifiée). Le texte du JO du 30/3/2026 (tableau) : **non lu**.
- La subvention budgétaire : ligne (a) du §2.1 (2,7 Md EGP, 2026/27 ; réalisé 1 901 / 2 228 / 2 459). Le budget alloue aux deux organismes ; l'**Organisme public de transport du Caire** apparaît avec 114,3 (M ?) dans une liste de la même édition (البيان 2026/27, p. ≈ 150 : unité non vérifiée).

### 2.5 Fonds de remplacement des véhicules (صندوق مركبات النقل السريع / إحلال المركبات)
Ligne CSV `fonds_vehicules_transport_rapide` : programme de remplacement des taxis/véhicules par le gaz naturel (« المشروع القومي لإحلال المركبات لتعمل بالغاز الطبيعي بدلا من السولار والبنزين ») : crédit **400 M EGP** au budget 2026/27 (**lu**, بيان 2026/27 p. ≈ 139). Hors transport public stricto sensu ; à mentionner brièvement ou omettre.

## 3. Engrais et agriculture

### 3.1 Texte officiel
- **Aucun texte officiel** (décision du ministre de l'Agriculture, JO) fixant le prix du sac d'urée ou les quotas n'a été trouvé. La presse, qui cite des « ضوابط وأسعار الأسمدة الزراعية للموسم الشتوي »…, donne 269 EGP (Elwatan 8375084 ; Cairo Mubasher 257952 : urée 269, nitrates 264, distribution via les coopératives) et 290/285 (sinai.news ; banker.news) : **écart non résolu** (voir `doc-gaz-eau.md` §1.4 ; ne pas refaire la presse). Autre fait presse : « 4 500 EGP la tonne subventionnée » (banker.news 158306) ; hausse de 80 EGP/tonne après le relèvement des carburants (egyptwindow 4885757) ; ministre : 700 000 t subventionnées, urée libre 900-1 000 EGP le sac (commoditymarkts).
- **Ce que dit le budget (document officiel lu)** : البيان المالي 2026/27, p. imprimée ≈ 129 : **دعم المزارعين** = **1 072 M EGP** (projet 2026/27), qui « يتمثل » dans la **différence de taux d'intérêt** des crédits de production agricole (dettes dues à la Banque agricole égyptienne) **1 000**, la contribution de l'État à la lutte contre les ravageurs du coton **50**, le soutien au « صندوق الموازنة الزراعية » **22**. Le même texte énonce la politique : « دعم مستلزمات الإنتاج الزراعي من أسمدة وبذور ومبيدات », prise en charge de la lutte contre les ravageurs, baisse du prix des semences, prêts bonifiés — **sans montant par intrant**. Donc l'engrais n'est **pas isolé** dans le budget ; le subventionnement du sac d'urée est vraisemblablement un effet de prix administré supporté par les producteurs (ressources gazières/sociétés), non budgétisé au chapitre 4 (**hypothèse non sourcée**).
- Séries : agriculteurs 301 / 540 / 3 198 (réalisé 2022/23-2024/25), 1 465 (attendu 2025/26), 1 020 (budget 2025/26), 1 072 (projet 2026/27). Le pic 2024/25 (3 198) n'est pas expliqué par le texte lu (à chercher : compte définitif 2024/25).

## 4. Notions à glossaire (anglais ; arabe)
export development fund (صندوق تنمية الصادرات) ; export promotion subsidy / export support (دعم تنشيط الصادرات) ; export rebate / export burden refund programme (برنامج رد أعباء الصادرات / رد الأعباء التصديرية) ; export support rate (نسبة المساندة التصديرية) ; export arrears (مستحقات المصدرين المتأخرة) ; immediate payment initiative (مبادرة السداد الفوري) ; temporary admission (السماح المؤقت) ; duty drawback (رد الضرائب الجمركية) ; local content (المكون المحلي) ; passenger transport subsidy (دعم نقل الركاب) ; Egyptian National Railways (الهيئة القومية لسكك حديد مصر) ; National Authority for Tunnels (الهيئة القومية للأنفاق) ; Cairo Metro operating company (الشركة المصرية لإدارة وتشغيل مترو الأنفاق) ; Cairo Public Transport Authority (هيئة النقل العام بالقاهرة) ; uneconomic railway lines (الخطوط غير الاقتصادية) ; student travel pass subsidy (دعم اشتراكات الطلبة) ; concessions (concessionary fares) (الامتيازات) ; farmers' subsidy (دعم المزارعين) ; interest-rate differential (فرق سعر الفائدة) ; fare tranche (شريحة التذكرة / عدد المحطات). Source canonique pressentie : loi 155/2002 ; البيان المالي (tableau 7) ; décisions du gouverneur du Caire (Waqai').

## 5. Lacunes (et où chercher)
- **Loi 155/2002** : fac-similé du JO n° 24 مكرر du 18/6/2002 non lu (reproduction seule) ; liste des lois modificatrices non relevée. Où : JO via manshurat.org / alamiria ; cc.gov.eg ; Waqai'.
- **Règlement d'exécution** de la loi 155/2002 (art. 9 : décision du ministre sous trois mois) et **décret présidentiel sur le statut du fonds** (art. 3) : non cherchés. Où : EDF (edf.gov.eg), goeic.gov.eg.
- **Programmes de soutien 2016, juillet 2019, déc. 2019, 2024 (nouveau programme, taux par secteur)** : aucun texte officiel (règlement de programme ou décision du PM/du ministre) ouvert. Les communiqués du Conseil des ministres (cabinet.gov.eg News 75377, 75597, 75936, 76109, 77370, 77480, 78123) n'ont pas pu être chargés (échec réseau). Alborsaa 1271435 et suivants : « texte complet » du règlement 2019 à lire en reproduction.
- ~~Chiffres altérés~~ : relus sur l'image le 2026-12-22 (voir dernière section) ; publiés dans #sec-sub-export-transport.
- **Montants versés** par le fonds (par exercice, par secteur) : non trouvés ; le compte du fonds n'est pas dans le البيان المالي. Où : comptes définitifs des fonds spéciaux ; rapport annuel du fonds.
- **Métro** : décisions ou communiqués officiels de la NAT / du ministère des Transports (numéros, dates, JO) ; hausse de 2019 non détaillée ; règle d'abonnements (tarifs des cartes). Où : site de la NAT (nat.gov.eg), ministère des Transports (mot.gov.eg), JO.
- **Chemins de fer** : barème officiel des billets ; hausses 2020, 2023, 2024, 2025, 2026 par décision.
- **CTA / Caire** : texte du JO du 30/3/2026 (décision 4691/2026) ; décision de mars 2026 (13 / 25 EGP) ; décisions 2016-2025 listées en visa.
- **Protocole Finances–Transports–Développement local** (ligne « lignes non économiques ») : texte, date, formule du « coût standard » ; et la décision du Conseil des ministres « 1/20/12/13 » (forme à vérifier).
- **Engrais** : texte officiel du prix et des quotas ; source des 269/290.
- Séries à proposer à `catalog.yml` : `eg_ch4_export_promotion_budget_vs_realise` (budget 2019/20-2026/27 : valeurs du §1.4) ; `eg_ch4_passenger_transport_detail` (tableau 7 de 2026/27 : 5 sous-lignes ci-dessus, réalisé 2022/23-2024/25 + budget 2025/26-2026/27) ; instantané à verser dans `data/seriescache/`.

## 6. Recherches infructueuses (fiches rejouables, à verser au backlog)
- **recherche-eg-export-programmes-textes** : objet : règlements officiels des programmes de soutien (2016, 2019, 2024) et taux par secteur ; requêtes : « القانون رقم 155 لسنة 2002 صندوق تنمية الصادرات نص », « قرار رئيس مجلس الوزراء برنامج رد الأعباء التصديرية 2019 … الجريدة الرسمية », « برنامج رد الأعباء التصديرية 2019 نسب الدعم القطاعات », « قرار مجلس الوزراء برنامج رد أعباء الصادرات الجديد أكتوبر 2024 … الوقائع », « برنامج مساندة الصادرات 2016 … قرار رقم » ; passe 2026-12-22 ; couverture : presse jusqu'au 24/11/2026 ; non cherché : edf.gov.eg, mti.gov.eg, Waqai' 2019-2025 par numéro ; pages cabinet.gov.eg non chargées. Résultat : aucun texte officiel.
- **recherche-eg-metro-tarifs-textes** : requêtes : « الوقائع المصرية قرار وزير النقل تعريفة ركوب مترو الأنفاق », « قرار وزير النقل رقم لسنة 2017 تعريفة مترو … », « manshurat.org مترو الأنفاق تعريفة ركوب قرار » ; couverture : presse jusqu'à 3/2026 ; résultat : concessions (manshurat 74746-7) seules, pas de décision tarifaire.
- **recherche-eg-rail-billets-textes** : requête « قرار وزير النقل تعديل تعريفة ركوب قطارات السكة الحديد الوقائع المصرية » ; résultat : presse seulement.
- **recherche-eg-engrais-prix-texte** : requête « قرار وزير الزراعة سعر طن اليوريا حصة الأسمدة المدعمة … الوقائع » ; résultat : presse seulement (269/290 non résolu).
- Le silence de ces recherches ne prouve pas l'absence des textes.

## 7. Fichiers téléchargés
- `corpus/egypte/lawyeregypt-loi-155-2002-tanmiyat-tasdir-ar.html` (262 742 o, sha256 6c03e107cac09fbf67621466e0328cb75447eb09e870a76c9b02d396d9f538a3 ; source https://lawyeregypt.net/قانون-تنمية-التصدير/ ; **reproduction**, 2026-12-22) → ligne de provenance à ajouter dans `sources/` (non modifié ici).
- Aucun autre téléchargement. Les PDF du البيان المالي 2020/21, 2021/22, 2022/23, 2023/24, 2024/25, 2025/26 (projet), 2026/27 et le تحليلي 2023/24 sont déjà au corpus.

## Références candidates

À confirmer par `ppg-bibliography` (non vérifié si déjà dans `references.json`).

```json
[
 {"id":"eg-loi-155-2002","type":"legislation","title":"قانون رقم 155 لسنة 2002 بشأن تنمية التصدير","issued":{"date-parts":[[2002,6,18]]},"note":"الجريدة الرسمية، العدد 24 مكرر، 18 يونية 2002 ; texte lu en reproduction (lawyeregypt.net)","URL":"https://lawyeregypt.net/%D9%82%D8%A7%D9%86%D9%88%D9%86-%D8%AA%D9%86%D9%85%D9%8A%D8%A9-%D8%A7%D9%84%D8%AA%D8%B5%D8%AF%D9%8A%D8%B1/"},
 {"id":"mof-bayan-maly-2026-27","type":"report","title":"البيان المالي عن مشروع الموازنة العامة للدولة للسنة المالية 2026/2027","author":[{"literal":"وزارة المالية"}],"issued":{"date-parts":[[2026]]},"note":"tableau 7 ; دعم تنشيط الصادرات ; دعم نقل الركاب ; دعم المزارعين"},
 {"id":"mof-bayan-maly-2025-26","type":"report","title":"البيان المالي عن مشروع الموازنة العامة للدولة للسنة المالية 2025/2026","author":[{"literal":"وزارة المالية"}],"issued":{"date-parts":[[2025]]},"note":"مبادرات رد أعباء الصادرات ; 68,5 مليار جنيه"},
 {"id":"mof-bayan-maly-2022-23","type":"report","title":"البيان المالي عن مشروع الموازنة العامة للدولة للسنة المالية 2022/2023","author":[{"literal":"وزارة المالية"}],"issued":{"date-parts":[[2022]]},"note":"دعم تنشيط الصادرات ; دعم نقل الركاب"},
 {"id":"eg-waqai-70-tabi-2026-cairo-4691","type":"legislation","title":"قرار محافظ القاهرة رقم 4691 لسنة 2026 بشأن تعديل تعريفة خطوط هيئة النقل العام وشركات النقل الجماعي","issued":{"date-parts":[[2026,3,30]]},"note":"الوقائع المصرية، العدد 70 (تابع), 30/3/2026 ; connu par almasdar.com (presse) ; texte JO non lu","URL":"https://www.almasdar.com/168625"},
 {"id":"youm7-metro-tarifs-2026","type":"article-newspaper","title":"تعرف على أسعار تذاكر المترو الجديدة بعد تعديل أول شريحتين","issued":{"date-parts":[[2026,3,27]]},"note":"Youm7 ; presse ; 10/12/15/20 EGP","URL":"https://www.youm7.com/story/2026/3/27/7355148"},
 {"id":"almanassa-metro-tarifs-2024","type":"article-newspaper","title":"للمرة الثانية في 2024.. الحكومة ترفع أسعار تذاكر المترو","issued":{"date-parts":[[2024,8,1]]},"note":"Almanassa ; presse ; historique 2017-2024","URL":"https://almanassa.com/news/18750"},
 {"id":"youm7-export-rates-2026","type":"article-newspaper","title":"خريطة نسب المساندة التصديرية وفق برنامج رد الأعباء الجديد","issued":{"date-parts":[[2026,11,24]]},"note":"Youm7 ; presse ; taux de 40 à 70 %","URL":"https://www.youm7.com/story/2026/11/24/7630515"}
]
```

## Entrées de registre candidates

```yaml registre
- nom: Loi 155/2002 sur le développement des exportations (Export Development Fund)
  url: https://lawyeregypt.net/%D9%82%D8%A7%D9%86%D9%88%D9%86-%D8%AA%D9%86%D9%85%D9%8A%D8%A9-%D8%A7%D9%84%D8%AA%D8%B5%D8%AF%D9%8A%D8%B1/
  pilier: finances
  statut: annonce
  verifie_le: 2026-12-22
  fichier: corpus/egypte/lawyeregypt-loi-155-2002-tanmiyat-tasdir-ar.html
  notes: >
    Reproduction (texte intégral, « محدثا حتى 2025 ») de la loi 155/2002, JO n° 24 مكرر du 18/6/2002 : art. 2 (fonds),
    art. 3 (ressources : crédits du budget de l'État), art. 4 (admission temporaire), art. 8 (abolit le fonds de
    péréquation des prix, décret 1770/1971). Statut annonce tant que le JO n'est pas lu.
- nom: Tarifs du métro du Caire et des trains (presse) et décision du gouverneur du Caire 4691/2026 (CTA)
  url: https://almanassa.com/news/18750
  pilier: finances
  statut: annonce
  notes: >
    Presse seule : métro 1/2 EGP (2017), 3/5/7 (mai 2018), 6/8/12/15 (janv. 2024), 8/10/15/20 (1/8/2024), 10/12/15/20
    (27/3/2026). CTA : décision du gouverneur du Caire 4691/2026 (Waqai' n° 70 تابع du 30/3/2026) connue par almasdar.com ;
    bus 13/25 EGP. Aucun texte officiel lu.
```

## Lecture rattachée à l'entrée existante « Ministère des Finances — budgets »

(Candidat retiré du bloc : même url que l'entrée générale du registre.)

    - nom: Subventions de transport de voyageurs et d'export — البيان المالي 2026/27 (tableau 7 et notes)
      url: https://mof.gov.eg/ar/financial-data/citizens-budget
      pilier: finances
      statut: verifie
      verifie_le: 2026-12-22
      fichier: corpus/egypte/mof-bayan-maly-2026-27-ar.pdf
      notes: >
        Lu (couche texte) : دعم تنشيط الصادرات 48 043 M (2026/27), 44 500 (2025/26) ; دعم نقل الركاب 2,7 Md ; اشتراكات الطلبة 1,075 Md
        (275 ENR + 800 métro) ; الامتيازات 975 M (125 + 850) ; الخطوط غير الاقتصادية 5,2 Md ; ENR total 5,6 Md ; دعم المزارعين 1 072 M
        (1 000 intérêts Banque agricole, 50 coton, 22 fonds). Pages imprimées à recontrôler sur l'image.

## Reports pour le backlog
1. Lire le fac-similé du JO n° 24 مكرر (2002) et lister les lois modificatrices de 155/2002.
2. Ouvrir les communiqués cabinet.gov.eg (75377, 75597, 75936, 76109, 77370, 77480, 78123) par Wayback ; trouver les règlements officiels des programmes de 2019 et 2024 et leurs taux ; vérifier les 70/60/50/40 % (Youm7).
3. ~~Relire sur l'image les montants de بيان 2020/21 et 2021/22~~ — fait le 2026-12-22 (dernière section).
4. Trouver les décisions officielles de tarif du métro, du rail et du CTA (JO 2017-2026, notamment n° 70 تابع du 30/3/2026) ; protocole « coût standard » (lignes non économiques).
5. Rapprocher le 68,5 Md (officiel, cumul) et le 70 Md (CNBC) ; expliquer le pic 2024/25 de دعم المزارعين (3 198) par le compte définitif.
6. Verser les fiches §6 ; ajouter la provenance de la copie loi 155/2002 ; proposer les deux séries du §5.

## Relecture sur image des البيان 2020/21 et 2021/22 (2026-12-22)

Méthode : pages repérées par `pdftotext -layout` (les mots arabes sont souvent mutilés : « ر » perdu, ordre visuel), rendues en PNG à 110 dpi, chiffres lus sur l'image (9 pages). Fichiers : `~/projets/sources-mena/corpus/egypte/mof-bayan-maly-2020-21-ar.pdf` (projet 2020/21) et `…-2021-22-ar.pdf` (projet 2021/22). Statut : **verifie** (image).

**Correction majeure** : les chiffres « 5 000 M » et « 12,5 à 14,5 Md » du §1.3/§1.4 sont **faux** (artefacts de police). Le PDF 2020/21 est à la p. imprimée **87** (PDF 91), pas ≈104.

| Chiffre | Lu sur image | Page PDF / imprimée | Concordance |
|---|---|---|---|
| دعم تنشيط الصادرات, projet 2020/21 | **7 000 M** (« نحو ٧،٠٠٠ مليون جنيه ») | 2020/21 : PDF 91 / 87 | texte altéré, image nette ; remplace « 5 000 » |
| id., budget 2019/20 de comparaison | **6 000 M**, « بزيادة قدرها ١،٠٠٠ مليون … ١٦,٧٪ » (1 000/6 000 = 16,7 % ✓) | PDF 91 / 87 | cohérent |
| Engagement « رد الأعباء التصديرية المتأخرة » | hausse **16,7 %**, « توفير **7 مليارات** » pour la promotion des exportations | PDF 44 / 40 | concorde avec le tableau |
| Arriérés d'export 2020/21 | **aucun montant** : « سداد جزء كبير من المتأخرات الخاصة بمساندة الصادرات » ; 12,5-14,5 Md introuvable | PDF 27 / 23 | « 12,5-14,5 » non confirmé, à retirer |
| Initiative de règlement des arriérés 2021/22 | État supporte **6,0 Md** d'échéances aux banques ; règlement en espèces aux exportateurs **21-25 Md** sur 2020/21 | 2021/22 : PDF 59 / 55 | concorde avec p. 111 |
| دعم تنشيط الصادرات, projet 2021/22 | **4 200 M** contre **7 000 M** (budget modifié 2020/21) | PDF 115 / 111 | texte = tableau |
| Arriérés réglés sur les 2 exercices précédents | **21,0 à 25,0 Md** (« من نحو ٢١,٠ إلى ٢٥,٠ مليار جنيه ») | PDF 115 / 111 | 21-25 (et non 12,5-14,5) |
| Transport de voyageurs, projet 2020/21 | 1 800 M (ONT Le Caire/Alexandrie) ; 600 M (étudiants : 200 SNCF Égypte + 400 métro) ; **700 M** lignes ferroviaires non économiques ; 300 M concessions | 2020/21 : PDF 85 / 81 | lu sur image seule |
| Transport de voyageurs, projet 2021/22 | 1 795 M ; 600 M (200 + 400) ; 300 M concessions (100 + 200) ; lignes non économiques **5 200 M** (total ONCF 5,5 Md, décision du Conseil des ministres) | PDF 109 / 105 | lu sur image seule |
| دعم المزارعين, projet 2021/22 | **665 M** = 600 (écart de taux, Banque agricole) + 50 (coton) + 15 (fonds) (somme ✓) | PDF 107 / 103 | texte = tableau |
| Autres (hors sujet) | pain 44 884 + farines 2 558 + points 3 180 + cartes 36 600 = **87 222 M** (✓) | PDF 107 / 103 | somme ✓ |

À reporter dans les §1.3-1.4 : 2020/21 budget = 7 000 (projet) ; 2019/20 projet = 6 000 ; 2021/22 = 4 200 ; supprimer « 5 000 ? » et « 12,5-14,5 Md ». Pas de budget modifié 2019/20 lu (seul 6 000 « 2019/20 » comme base de comparaison). Les pages du dépôt ne sont pas modifiées.
