# Backlog — repères socio-fiscaux de l'Égypte

Ébauche créée le 2026-12-08 (session sources-mena, 18e). Les TODO de chaque page
(`<!-- TODO … -->`) sont repris ici.

## Publication

- [ ] Socle (2026-12-16) : `socle-check-jargon` sans argument contrôle 0 fichier ; passer `site/*.qmd` en attendant. À signaler au développeur du socle.
- [x] 2026-12-08 : dépôt GitHub public `benjello/reperes-socio-fiscaux-egypte`, commit 1b37b0c,
      Pages « workflow », clé « CI repère Égypte (lecture) » (id 172491428) sur `socle-socio-fiscal`,
      secret `SOCLE_DEPLOY_KEY` ; action verte, https://benjello.github.io/reperes-socio-fiscaux-egypte/
      (6 pages en 200). Contrôle : les 110 montants de `scripts/budget_realise.py` sont au registre.
- [x] 2026-12-08 : glossaire (`glossaire.yml`, 6 entrées, annexe `_glossaire.qmd`, infobulles) :
      exercice budgétaire, compte définitif, exposé financier, chapitre 4, Takāful et Karāma,
      pension de sécurité sociale ; liens `#g-…` à la première occurrence dans les pages.
- [x] 2026-12-08 : **site passé en anglais, comme le guide jordanien** (demande de Mahdi, session
      diffusion ; non commité, relecture humaine d'abord). Titre « Egypt Tax-Benefit Guide » (calqué
      sur « Jordan Tax-Benefit Guide ») ; `_quarto.yml` : `lang: en`, Table/table/chapter,
      `csl: precis-en.csl` (copie locale du guide jordanien, locale en-GB) ; 6 pages traduites, noms
      de fichiers et ancres `#g-…` inchangés ; nombres à l'anglaise (1,234.5) dans le texte et les
      tableaux (`series_eg.fmt`, `to_markdown(disable_numparse=True)`) ; libellés de `series_eg.py`
      et notices de `scripts/references.py` en anglais ; `glossaire.yml` : blocs `en:` (fr gardés) ;
      rendu `socle-rendre --lang en` (AGENTS, README, `.github/workflows/pages.yml`). Contrôle :
      cellules des tableaux et nombres du texte identiques avant/après (normalisation des formats).
- [x] 2026-12-09 : langue de rendu au socle (choix : la langue décide, pas de couche régionale
      MENA, trop peu de fiscalité commune) : `precis-en.csl` empaquetée et `en` dans
      `CSL_PAR_LANGUE` ; `[rendu] langue = "en"` dans `socle.toml`, lu par `socle-rendre` ;
      `site/precis.csl` retiré ; `socle.chiffres_arabes` (٠-٩ → 0-9). Socle non commité : le
      `pyproject.toml` pointe vers `../../socle-socio-fiscal` (path) — revenir au git après push.
- [ ] À remonter au socle (traduction anglaise) : `glossaire.rendre_qmd` écrit en dur « Glossaire »,
      « Synonymes : », « Voir aussi : » (restent en français dans l'annexe ; glossaire.py en cours
      de modification par une autre session le 2026-12-09) ;
      `socle-check-jargon` n'a aucun motif anglais (contrôle vide en `--langue en`) ;
      `socle-verifier-liens` plante sur un `references.json` en liste (`'list' object has no
      attribute 'get'`).
- [ ] Relecture humaine de la traduction : termes à valider — *final account law* (loi de
      règlement), *financial statement* (البيان المالي), *ration goods*, *National Organization for
      Social Insurance*, *Prime Minister's decision* (رئيس مجلس الوزراء), *Waqā'i' Miṣriyya* laissé
      en translittération ; dates des tableaux en jour/mois/année (signalé en légende).
- [x] 2026-12-10 : 6 termes fiscaux ajoutés (exonération personnelle, tranche à taux zéro,
      réduction d'impôt 2017-2020, classes de revenu total, tableau de TVA, salaire de cotisation ;
      12 entrées) ; liens posés sur « classes » (impot-revenu) et « contribution wage » (cotisations).
      Synonymes arabes seulement quand lus dans les pages.
- [x] 2026-12-12 : glossaire, suite — liens posés (comment-constitue : final account, financial
      statement, fiscal year ; tva « table » ; impot-revenu : personal exemption, zero-rate band, tax
      reduction). Synonymes arabes lus : إعفاء شخصي (art. 13/1, lois 30/2023 et 7/2024, couche
      texte) ; الشريحة الأولى « معفاة من الضريبة » et خصم من الضريبة المستحقة (loi 82/2017, JO 24
      مكرر (ج), p. 12, image). Les « classes » n'ont pas de nom dans 26/2020 (en-têtes de colonnes
      « صافى الدخل الذى يتجاوز … ») : pas de synonyme arabe.
- [x] 2026-12-10 ter : 3 termes des cotisations (pension complémentaire, assurance santé
      universelle, ticket modérateur ; 15 entrées), liés dans cotisations.qmd. Synonymes arabes :
      seulement ceux lus dans la page (pas de terme arabe relevé pour le ticket modérateur, tableau 3
      de 2/2018 à relire).
- [ ] Ancres de registre `#r-…` pour les dates de réforme (règle 18a), lignée
      `dispositifs/takaful-karama.yml` (socle.dispositif).

## Budget (budget.qmd)
- [x] 2026-12-08 : IPC urbain de CAPMAS en moyenne d'exercice, vérifié (registre sources-mena,
      entrée « CAPMAS — bulletin mensuel de l'IPC ») → `data/series/ipc-urbain-exercice.csv`
      (indices 2015/16-2024/25, base 2018/19 = 100 ; taux seuls 2011/12-2014/15).
- [x] 2026-12-08 : EGP constants de 2024/25 (valeurs calculées, signalées) : `series_eg.ipc()` /
      `en_constants()`, tableaux `tbl-budget-constants` (2015/16-2024/25, indices publiés) et
      `tbl-chapitre4-constants` (2011/12-2014/15 rétropolés par chaînage des taux d'exercice
      publiés, marqués « (a) » ; contrôle : le chaînage reproduit les indices publiés à 0,15 pt) ;
      références `capmas-ipc-2019-12`, `-2020-07`, `-2025-12`.
- [x] 2026-12-11 (58e session) : plus aucun chaînage de taux. Indices d'exercice urbains publiés en
      base janv. 2010 (bulletins CAPMAS, annexe 4/4 : juin 2013 p. PDF 61, 2008/09 89,4 et 2009/10 99,9,
      lus à l'image ; juin 2015 p. PDF 61, 2010/11 110,9 ; juil. 2016 p. PDF 59, 2011/12-2015/16, lus
      à l'image), raccordés à la base 2018/19 en 2015/16 (173,5 / 58,8) → colonnes `indice_jan2010`… de
      ipc-urbain-exercice.csv, `series_eg.ipc()` (contrôle taux/indices dans les deux bases), notes de
      tbl-budget-constants, tbl-taxes-constants, tbl-chapitre4-constants ; réf. capmas-ipc-2013-06,
      -2015-06, -2016-07. Écart avec l'ancien chaînage < 0,1 % (tableaux inchangés à l'arrondi).
      Relevés : bulletins de juin et juil. 2015, 2014/15 imprimé 160,8 (13,4 %) = moyenne de janv.-juin
      2015 seulement (juil. 2016 : 157,4, 11,0 %) ; 2009/10 publié 99,9 alors que la moyenne des indices
      mensuels du bulletin de juin 2015 donne 99,77 (révision ou arrondi, non tranché, sans effet).
- [x] 2026-12-08 : part du PIB (valeurs calculées) : PIB aux prix du marché de l'annuaire
      statistique CAPMAS (2024, tab. 17-2 ; 2021, tab. 18-2 pour 2011/12), vérifié (registre
      sources-mena, entrée « CAPMAS — annuaire statistique ») → `data/series/pib-prix-marche.csv`,
      `series_eg.pib()` / `en_part_du_pib()`, tableaux `tbl-budget-pib` (2015/16-2022/23) et
      `tbl-chapitre4-pib` (2011/12-2022/23) ; références `capmas-annuaire-2021`, `-2024`.
- [x] 2026-12-08 : PIB 2023/24 (13 903) et 2024/25 (18 136,3), préliminaires, notes PIB T4 du
      MPED, tableau 3 → `pib-prix-marche.csv` ; `tbl-budget-pib` et `tbl-chapitre4-pib` étendus à
      2024/25 ; références `mped-pib-2023-24`, `-2024-25` ; registre sources-mena, entrée « MPED —
      notes trimestrielles du PIB ».
- [ ] PIB : remplacer les valeurs préliminaires 2023/24-2024/25 quand une version révisée paraîtra
      (annuaire CAPMAS 2025, notes MPED suivantes). Révision de 2016/17-2019/20 (+5 % entre
      annuaires 2021 et 2024) non expliquée ; raccord 2015/16-2016/17 douteux.
- [x] 2026-12-11 (38e session) : origine des « autres recettes » de 2023/24 et hausse des
      intérêts écrites dans budget.qmd (بيان 2024/25 p. 42, 44, 98 imprimée ; بيان 2026/27
      tableau 19, p. 167 PDF : « إيرادات أخرى مختلفة » 40,1 → 554,9 Md ; Ras El-Hekma,
      12 Md USD au Trésor). Reste : rattachement explicite de Ras El-Hekma à la ligne « divers »
      (compte définitif 2023/24 détaillé, FMI CR 24/98 non ouvert) ; décomposition des intérêts
      (devises, BCE) ; total du tableau 19 pour 2022/23 (298 384 M) ≠ tableau 1 du بيان تحليلي
      (299 907,3 M), non réconcilié.
- [x] 2026-12-11 (41e session) : tbl-budget et tbl-parts prolongés à 2008/09 et 2010/11-2014/15
      (tableau mixte, source par exercice : comptes définitifs du JO dès 2015/16, البيان المالي
      avant ; scripts/budget_realise.py lit sources-mena/sources/series/egypte-budget-realise-bayan.csv,
      dernière édition par exercice, sommes contrôlées à ±2 M) ; tbl-budget-constants et
      tbl-budget-pib étendus à 2011/12 (indice chaîné marqué (a)) ; tbl-taxes et tbl-other-taxes
      prolongés à 2008/09 et 2010/11 (instantané impots-realise.csv recopié de sources-mena ;
      2011/12+ inchangés, écart nul). Références bayan2010, 2012, 2013, 2014 (Wayback). Recoupement
      2015/16 بيان 2017/18 / JO : 0 à 4 M.
- [x] 2026-12-11 (42e session) : réalisé 2009/10 lu dans le rapport financier mensuel de février
      2012, tableau 11 (sources-mena : scripts/egypte_rapport_mensuel.py, série
      egypte-budget-realise-rapport-mensuel.csv ; 2008/09 et 2010/11 identiques au بيان) →
      scripts/budget_realise.py (MENSUEL, trous de la plage du بيان seulement), budget.qmd (texte,
      source, réf. mof-rapport-mensuel-2012-02).
- [x] 2026-12-11 (46e session) : 2009/10 partiel, tiré du tableau 12-a du rapport mensuel
      (instantané data/series/impots-rapport-mensuel.csv ; series_eg.raccord_mensuel / impots_2009_10).
      Lignes gardées parce qu'elles égalent le البيان en 2008/09 et 2010/11 (écart ≤ 1 M, assertion) :
      TGV biens locaux/importés, services, tableau (accises locales + importées), douanes (total, ad
      valorem), IS et ses trois composantes, bons du Trésor (ces deux-là raccordés sur 2010/11 seul :
      en 2008/09 le 12-a range les bons dans « autres sociétés »), total des impôts. tva.qmd :
      colonne « 2009/10 (a) » de tbl-vat-revenue, barre de fig-vat-revenue, puces (parts, tableau
      14,5 → 15,6 → 23,2 Md : la hausse du tabac tombe en 2010/11) ; impot-revenu.qmd : IS et bons
      du Trésor seuls (graphique vide en 2009/10).
- [x] 2026-12-11 (48e session) : 2009/10 complet : البيان المالي 2011/12 complet trouvé (copie
      manshurat.org, réf. bayan2011 ; sources-mena : egypte_impots.py et egypte_budget_bayan.py,
      édition 2011/12) → impots-realise.csv (64 obs. 2009/10) et budget-realise.csv (mêmes valeurs,
      source changée) ; tva.qmd, impot-revenu.qmd, budget.qmd : 2009/10 tiré du البيان, marques (a)
      retirées ; ir_capitaux_mobiliers (35 M) rangé dans « autres impôts sur le revenu ». Le raccord
      au rapport mensuel (series_eg.raccord_mensuel, impots_2009_10, instantané
      impots-rapport-mensuel.csv) est supprimé. Reste : IS 2009/10 60 200 (البيان) contre 60 215 (12-a),
      non expliqué ; police non embarquée, pas de sondage image possible.
- [x] 2026-12-11 (48e session) : « autres recettes » 2008/09 : البيان 2010/11, tableau 32 (p.146),
      ligne ponctuelle « فوائض أكتوارية لصناديق التأمينات » 24 344 M en 2008/09, nulle ensuite ; 12-b du
      rapport mensuel : part courante des recettes diverses 31 055 → 3 373 M ; note 5 : baisse du capital
      en 2010/11 (remboursement de prêts aux communautés urbaines nouvelles, fin des 8 Md exceptionnels
      de 2009/10) → budget.qmd (mise en garde). Nature de l'opération actuarielle non documentée.
- [x] 2026-12-11 (52e session) : dons 2013/14 : aides du Golfe en espèces et en pétrole (بيان
      2014/15 p. 136 : 7,7 Md USD de dons pétroliers ; بيان 2015/16 p. 36 : 12,0 Md USD juil.-mars) ;
      FMI CR 15/33 (encadré p. 51 : dons 4,7, pétrole 7,9, dépôts CBE 6,0 Md USD ; tableau 4 p. 28 :
      75,4 Md EGP ; p. 11 note 1 : transfert des dépôts spéciaux de 1991 compté en dons par les
      autorités, ≈ 1 % du PIB) → budget.qmd, réf. imf-cr15-33. Écart 20,5 Md EGP présenté comme calcul.
      Excédents actuariels 2008/09 : règlement ponctuel avec les caisses de pension, sans effet sur le
      déficit (بيان 2011/12, p. PDF 107 et 110 ; FMI CR 10/94 p. 9 note 3) → budget.qmd, réf.
      imf-cr10-94. IS 2009/10 : 60 215 du 12-a = composantes + résidu « of which » non ventilé (15 M ;
      155 M en 2006/07, 29 M en 2008/09) → impot-revenu.qmd. Détail :
      sources-mena/docs/notes/chantiers-egypte-52e.md.
- [x] 2026-12-11 (54e session) : compte définitif 2013/14 (JO n° 47 مكرر (أ) du 23/11/2014,
      manshurat node 11058) : dons 95 856 281 487 EGP, dont gouvernements étrangers 95 497 M, sans
      ventilation par pays ; Ahram (d'après le compte) : ≈ 21 Md espèces (Émirats + Arabie saoudite),
      ≈ 53 Md pétrole, ≈ 20 Md dépôt des années 1990 (décret-loi 105/2013) → budget.qmd, réf.
      mof-hisab-2013-14, ahram-2013-14. Contrepartie des excédents actuariels 2008/09 : contribution du
      Trésor aux caisses de pension 26 805 M (بيان 2011/12 tab. 25 p. PDF 113) → budget.qmd. IS 2009/10 :
      résidu 15 M = رسم تنمية (art. 111 loi 157/1981), compte définitif 2010/11 colonne 2009/10 p. PDF 55
      → impot-revenu.qmd, réf. mof-hisab-2010-11. Détail : sources-mena/docs/notes/chantiers-egypte-54e.md.
- [x] 2026-12-11 (55e session) : réalisé 2009/10, 2011/12 et 2012/13 recoupé aux décrets-lois de
      compte définitif 137/2011 (JO n° 49 تابع du 8/12/2011, manshurat node 10874), 99/2012 (node
      11056) et 108/2013 (node 11057, numéro manuscrit) : identiques au million, chapitre par chapitre
      (art. 2-4, EGP) → phrase dans budget.qmd, réf. loi137-2011, mof-hisab-2011-12, mof-hisab-2012-13.
      Chiffres au registre sources-mena.
- [x] 2026-12-12 (56e session) : part carburants du règlement 2008/09, ordre de grandeur : FMI CR
      10/94 encadré III (p. PDF 23, note 1 : la dépense 2008/09 inclut le remboursement des déficits
      antérieurs de la EGPC) ; subvention pétrolière 62 703 M = lignes par produit 52 460 + reste 10 243
      (3 703 en 2009/10) (بيان 2011/12 tab. 10, p. PDF 65) ; coût EGPC 50 646 M (71 183 en 2007/08)
      (Monitor juin 2010, p. PDF 48) → écart 12 057 (calculé) → budget.qmd, réf. mof-monitor-2010-06.
      Aucune recette EGPC ponctuelle identifiée. Montant exact non publié dans les documents lus.
- [x] 2026-12-12 (56e session) : dons 2013/14 par pays en EGP : acté non publié (ni البيان, ni compte
      définitif, presse : Ahram seul lu ; le FMI ventile en USD). Lacune close.
- [x] 2026-12-12 (57e session) : subvention pétrolière 2007/08 en chiffres MoF : subvention à la
      EGPC 60 249 M (40 130 en 2006/07, 62 703 en 2008/09) (rapport mensuel févr. 2012, tab. 14, p. PDF
      38) contre coût EGPC 71 183 → versement inférieur de 10 934 (calculé), même ordre que l'excédent
      2008/09 ; Monitor sept. 2009 (tab. I.4.1, p. PDF 48, mêmes chiffres EGPC) et Monthly déc. 2009 t11
      capturés (sources-mena) → budget.qmd, réf. mof-monitor-2009-09.
- [ ] Reste : part carburants exacte 2008/09 (compte définitif 2008/09 = loi 8/2010, `annonce`,
      introuvable ; 2026-12-11, 59e session : JO n° 15 (تابع) de 2010, seule copie lawyers-blog.online
      injoignable et non archivée ; extraits du moteur : dépenses 351 499 844 659, recettes
      282 504 448 544 EGP, identiques au million à la série (registre sources-mena) ; la loi ne
      donne que les chapitres, pas la part carburants → reste à ouvrir à la main) ; tableaux détaillés
      du compte 2009/10 (le JO donne les totaux par chapitre ; IS 2009/10 reste lu dans la colonne
      retraitée du compte 2010/11).
- [x] 2026-12-11 : impot-revenu.qmd (fig/tbl-it-revenue) et tva.qmd (fig/tbl-vat-revenue)
      prolongés à 2008/09 (بيان 2010/11, p. 139-146) et 2010/11 (بيان 2014/15, p. 130-142) ;
      2009/10 laissé vide (place vide dans les graphiques). Codes et libellés identiques à 2011/12
      (tableau TVA = « ضرائب المبيعات », mêmes lignes) ; seule différence : ligne « الضريبة العامة
      على الدخل » (2 M en 2008/09) dans le total personnes physiques, hors des trois rubriques
      (signalé). Texte relu : TGV (loi 11/1991) jusqu'en 2015/16 ; « VAT is the largest tax »
      corrigé (l'IS la dépasse en 2008/09, 2010/11, 2012/13, 2013/14). Ratios au PIB inchangés
      (aucun PIB lu avant 2011/12).
- [x] 2026-12-11 : tabac 6,7 → 14,1 Md : loi 73/2010 (budget 2010/11), art. 11, barème des
      cigarettes 40 % du prix + 1,25 EGP/paquet (lu à l'image) → tva.qmd, réf. loi73-2010 ; la
      part taux / prix / volumes n'est pas ventilée.
- [x] 2026-12-11 (48e session) : loi 73/2010 : JO n° 21 (تابع) du 27/5/2010, p.23-63, promulguée
      le 24/5/2010, en vigueur le 1/7/2010 ; décret-loi 49/2011 (JO n° 24 مكرر (ب) du 21/6/2011) :
      cigarettes 50 % + 125 piastres dès le 22/6/2011 (fac-similés manshurat lus à l'image) → tva.qmd,
      réf. loi73-2010 (complétée) et decret-loi49-2011.
- [x] 2026-12-11 (52e session) : loi 114/2008 lue sur fac-similé (JO n° 18 مكرر du 5/5/2008,
      p. 2-12, manshurat.org/node/28786) : art. 8, cigarettes 108-325 piastres par paquet selon le
      prix d'usine, local = importé ; montants par litre sur les carburants → tva.qmd, réf. loi114-2008.
- [x] 2026-12-11 : PIB 2008/09 (1 042,2) et 2009/10 (1 206,6) de l'annuaire CAPMAS 2012, tableau
      19-1 (scan, base 2006/07), 2010/11 (1 371,1) de l'annuaire 2021 → pib-prix-marche.csv,
      series_eg.pib() ; tbl-budget-pib et tbl-taxes-pib dès 2008/09 ; textes de budget.qmd,
      impot-revenu.qmd et tva.qmd ; réf. capmas-annuaire-2012. Ratios recettes/dépenses au PIB
      identiques à ceux imprimés par le rapport mensuel.
- [x] 2026-12-11 (48e session) : monnaie constante dès 2008/09 : taux d'inflation urbaine
      d'exercice 2008/09-2010/11 (16,2 ; 11,7 ; 11,0) du rapport mensuel de février 2012, p.14
      (MoF d'après CAPMAS) → ipc-urbain-exercice.csv, tbl-budget-constants et tbl-taxes-constants
      dès 2008/09 (indice chaîné (a)). Raccord en 2011/12 sans exercice commun entre les deux sources.
- [x] 2026-12-11 (52e session) : indice des prix recoupé : annuaire CAPMAS 2012, tableau 9-5
      (p. PDF 231, IPC urbain mensuel, base janv. 2010) → moyennes d'exercice calculées 11,6 % et
      11,1 % (MoF : 11,7 et 11,0) ; 2011/12 : moyenne des glissements du bulletin CBE de juillet 2012
      (tab. 41) 8,7 % contre 8,6 % CAPMAS → note de tbl-budget-constants, réf. cbe-msb-2012-07 et
      capmas-annuaire-2012 (note complétée).
- [x] 2026-12-11 (54e session) : indices publiés janv.-mai 2012 lus (bulletins mensuels CAPMAS, p. PDF 7) :
      120,3 121,1 122,6 123,8 123,5 ; moyenne 2011/12 calculée 8,65 % → note de tbl-budget-constants,
      réf. capmas-ipc-2012. Bulletin de juin 2012 capturé et lu (55e session) : 122,8, confirme le CBE.
- [ ] Loi de règlement 2022/23 (introuvable ; 2026-12-11 : manshurat répond mais n'indexe aucune loi
      de 2023-2024, recherche par numéro vide même pour 32/2023). 2026-12-12 : rapport de la commission
      adopté le 8/5/2024, vote des projets de loi reporté (elwatannews 7315840) ; les lois des comptes
      des organismes 2022/23 sont au JO n° 23 مكرر (ز à ل) du 10/6/2024, n° 26-84/2024 (almasdar.com).
      Hypothèse non vérifiée : la loi du budget de l'État est au même JO (مكرر antérieur, n° < 26).
      2026-12-11 (59e session) : JO 23 مكرر (هـ) = loi 24/2024, crédit supplémentaire 2023/24 (dépôt SIS
      63327, lu) ; (ز) = lois 26-36 (SIS 63282, lu) ; n° 25/2024 et JO (و) absents du dépôt SIS et de
      la base du MoF (mof.gov.eg/ar/legislation/laws?q=, comptes de l'État 2004/05, 2014/15, 2020/21
      seulement). Hypothèse : loi 25/2024 au JO 23 مكرر (و), non lue. Pistes : al-Araby (vote du
      8/5/2024, montants), almasdar juin 2024 sur le JO (و), Internet Archive youm7/Ahram juin 2024.
      60e session : recherche web « القانون رقم 25 لسنة 2024 » et « ربط الحساب الختامي للموازنة العامة
      للدولة 2022-2023 » : vide (almasdar ne relaie que les lois des organismes, n° 46-84/2024).

## Subventions (subventions.qmd)
- [x] 2026-12-08 : ruptures datées dans la page : mécanisme d'indexation des carburants (avril 2019,
      البيان المالي 2019/20 p. 29) ; loi 148/2019 art. 111 lu sur fac-similé (JO n° 33 مكرر (أ) du
      19/8/2019, p. 66) : 160,5 Md EGP par an, +5,7 % composé, 50 ans (la traduction Andersen dit
      6 % : erreur). Section « En part du PIB » ajoutée.
- [x] 2026-12-08 : prix des carburants lus sur fac-similé du JO : décisions 1160/2014, 1435/2017,
      1130/2018 → tableau `tbl-carburants` (subventions.qmd) ; 2764/2018 (n° 52 مكرر (أ) du
      30/12/2018) : mécanisme pour l'essence 95 « à partir de la fin de décembre 2018 » (l'exposé
      financier dit avril 2019 = première révision) ; références `dec1160-2014`, `dec1435-2017`,
      `dec1130-2018`, `dec2764-2018` ; registre sources-mena, entrée « Carburants — décisions de
      prix du Premier ministre ».
- [ ] Fac-similés de 2807/2016 (n° 44 مكرر du 4/11/2016) et 1552/2019 (prix du 5/7/2019, n° 27
      تابع du 4/7/2019), 1553/2019 (butane) : lus en transcription laweg.net seulement (prix au
      registre, non publiés) ; 1558/2019 (extension du mécanisme) : reproduction mohamah.net
      douteuse ; hausses postérieures à 2019 (comité de tarification) non relevées.
      **Lacune (2026-12-11)** : navigateur de l'humain indisponible ; fac-similés hors de portée.
      Garder les transcriptions laweg.net, signalées comme telles.
- [x] 2026-12-08 : `tbl-carburants` prolongé à 2026 : décisions du ministre du Pétrole lues sur
      fac-similé des Waqa'i (dépôt SIS) 315/2023, 282/2024, 1595/2024, 1760/2024, 244/2026 ;
      communiqués du comité du 13/7/2022 et du 1/3/2023 ; 7 références (`decp*`, `mop-comite-*`) ;
      texte « Carburants, 2014-2026 » ; registre sources-mena.
- [x] 2026-12-09 : `tbl-carburants` complété d'après les communiqués du ministère du Pétrole
      (5/7/2019, 10/4/2020, 23/7/2021, 8/10/2021, 4/2/2022, 15/4/2022, 3/11/2023, 11/4/2025,
      17/10/2025) et la chronologie « ذاكرة البترول » (baisse d'octobre 2019) ; 10 références
      `mop-*` ; texte « Fuels, 2014-2026 » ; registre sources-mena.
- [x] 2026-12-10 : 2047/2025 lue en texte officiel sur alamiria.com (Imprimerie nationale, page
      TashTxt publique) : essence 80 = 1775 → ligne d'octobre 2025 de `tbl-carburants` passée au
      numéro de décision, note (f) réécrite, référence `decp2047-2025`.
- [x] 2026-12-11 : 139, 339, 581/2022, 140, 1269/2023, 166/2025 trouvées en reproduction de presse
      (texte officiel non ouvert ; pages alamiria non trouvées par moteur) : prix identiques à
      `tbl-carburants` ; note (g) et 6 références de presse (`youm7-decp*`, `amay-decp*`,
      `almasdar-decp*`). 505/2019 = membres du comité (pas de prix ; texte non trouvé).
- [ ] Carburants, reste : textes officiels (pages alamiria TashTxt) de 139, 339, 581/2022, 140/2023
      (dates des Waqa'i 2022 : presse 4/2 et 15/4, DSpace 3/2 et 14/4) — Wayback épuisé le
      2026-12-11 (pas d'instantané de l'accueil le jour de parution) ; reste : recherche dans le
      navigateur de l'humain (alamiria, manshurat), liste dans en-attente « 34e session, suite ».
      **Lacune (2026-12-11)** : l'humain ne peut pas faire cette recherche ; piste navigateur close.
      139, 339, 581/2022 et 140/2023 restent sourcées par la presse seulement (note (g)).
      Fait le 2026-12-11 : 1269/2023 et 166/2025 lues sur alamiria (Wayback), prix identiques ;
      note (g) et texte « Fuels » citent désormais le texte officiel (`decp1269-2023`,
      `decp166-2025`, URL Wayback), références de presse `amay-decp1269-2023` et
      `almasdar-decp166-2025` retirées ; 1483 et 1680/2021 : articles manshurat capturés
      (presse, 675/800/900 et 700/825/925). 2807/2016, 1552/2019, 1558/2019 (transcriptions laweg
      seulement ; 1558 : « annuelle » contre trimestrielle ; hors de portée de Wayback) ; décision de la baisse d'octobre 2019 (absente
      du tableau) ; 1595/2024 : le JO imprime « صدر فى 2023/7/24 » (coquille).
- [x] 2026-12-11 : recettes : instantané `data/series/impots-realise.csv` régénéré depuis
      sources-mena (+93 lignes de l'édition 2025/26 pour 2021/22, aucune valeur existante
      modifiée ; contrôles d'`impots_postes`, `impots_grands`, `impots_autres` passés) ; docstring
      d'`impots_long` corrigée ; budget, impot-revenu, tva recalculés (chiffres inchangés).
- [x] 2026-12-08 : électricité : rupture « Électricité, 2014-2024 » et tableau `tbl-electricite`
      (grilles domestiques 2014/15-2021/22 lues sur fac-similés diffusés par EgyptERA : décret PM
      1257/2014 « graduelle sur cinq ans », 2259/2015, décision du 8/8/2016, 312/2017, 157/2018,
      111/2019, 100/2020 ; report 207/2023 ; grilles de janvier et août 2024 d'après les pages
      EgyptERA) ; loi 87/2015 (n° 27 مكرر (ج) du 8/7/2015) ; 10 références ; registre
      sources-mena, entrée « Électricité — tarifs de vente résidentiels ».
- [x] 2026-12-09 : décision du 8/8/2016 = n° 436/2016 (catalogue DSpace de la Middle East
      Library for Economic Services, item d4338944… ; métadonnées, fichier réservé aux abonnés) ;
      table `tbl-electricite` et référence `decelec-2016` complétées. Grille d'août 2024 : sans
      doute la décision 217/2024 (sommaire des Waqa'i n° 194 du 4/9/2024, catalogue MELES ; texte
      non lu, à confirmer). Janvier 2024 et 2026 : rien d'électrique au sommaire des Waqa'i
      correspondantes (n° 17 du 21/1/2024, n° 168 du 4/8/2026) — non trouvé, pas « absent ».
- [x] 2026-12-10 : piste 217/2024 réfutée (texte lu sur alamiria.com, Wayback du 4/9/2024 :
      nomination à la Société holding d'électricité, pas une grille). EgyptERA, au 10/12/2026,
      présente encore la grille d'avril 2026 comme en vigueur, sans page pour août 2026.
- [ ] Électricité, suite : numéros des décisions de janvier 2024, août 2024, avril et août 2026
      (introuvables sur EgyptERA le 2026-12-08 ; absentes aussi des Waqa'i de 2024 indexées par le
      dépôt SIS mediadr.sis.gov.eg, fouillé le 2026-12-08 ; communiqués officiels du 17/8/2023, du
      4/4/2026 et du 2/8/2026 capturés et cités dans la page le 2026-12-08 : `cm-electricite-2023-08`,
      `moere-2026-04`, `moere-2026-08`) ; fac-similés de 160/2022 (Waqa'i n° 168 du 4/8/2022) et 8/2023 (Waqa'i du
      24/1/2023), connus par la presse seulement ; grilles 2026 (presse) non publiées ; dates d'effet
      2017/18-2019/20 (articles à relire) ; art. 4 de la loi 87/2015 (lu par OCR) ; grilles
      commerciales et industrielles non reprises.
      2026-12-10 : dépôt SIS relevé en entier (Waqa'i de 2022 à mai 2026) : aucune décision tarifaire
      ministérielle en janvier 2024, août 2024 ni avril 2026 ; août 2026 hors couverture. Suite :
      navigateur de l'humain (laalaws/eastlaws, MELES) ou Brave rechargé (voir sources-mena,
      registre « Second constat du 2026-12-10 »).
      2026-12-10 (29e session) : page EgyptERA d'avril 2026 relue (Wayback 31/5/2026) ; ligne « from
      April 2026 » ajoutée à `tbl-electricite` (réf. `egyptera-tarif-2026-04`). Écart à lever : la
      page applique 258 pt au-delà de 1000 kWh, le communiqué du 4/4/2026 dit « inchangé jusqu'à
      2000 kWh » (note (f) du tableau).
      2026-12-11 (30e session, suite) : [x] numéros 2024 trouvés : 342/2023 (31/12/2023, grille
      du 1/1/2024 au 30/6/2024, prolongée en juillet) et 146/2024 (18/8/2024, à partir d'août 2024),
      d'après le rapport annuel 2023/24 de l'EEHC (réf. `eehc-ra-2024`, p. 93) ; reportés dans
      `tbl-electricite` (note (g)), rendu OK. Restent : textes de 342/2023 et 146/2024 (numéro de
      Waqa'i inconnu), numéros d'avril et d'août 2026, écart de seuil 1000/2000 kWh.
      2026-12-11 (38e session, recherche déléguée) : aucun numéro trouvé pour avril et août 2026
      (presse : « قرار الوزارة » sans numéro). Fausses pistes écartées : décision 142/2024
      (11/8/2024, Waqa'i n° 185 تابع du 25/8/2024) = compteurs codés, pas la grille ; 66/2026
      (Waqa'i du 24/8/2026) = règles d'approvisionnement. Youm7 du 4/4/2026 (non ouvert) dit aussi
      « تثبيت … حتى شريحة 2000 ». Août 2026 : +12 % hors tranche 1, tranche 2 de 78 à 87 pt
      (youm7 1/8/2026, lu). Pistes non suivies : asa.gov.eg (Page.aspx?id=5_534), eastlaws,
      alamiria, archive d'egyptera.org/ar/Tarrif2024N.aspx.
      2026-12-11 (31e session) : seuil — Youm7 (4/4/2026) décrit 8 tranches (223 jusqu'à 2000 kWh,
      258 au-delà) mais Youm7 et Al-Masry Al-Youm d'août 2026 donnent « plus de 1000 kWh : 289 au lieu
      de 258 » : la grille appliquée suit EgyptERA (1000 kWh) ; à dire dans la note (f) si l'humain
      l'accepte (presse, source secondaire). Grille d'août 2026 (presse concordante, captures dans
      sources-mena/corpus/egypte) : 68 / 87 / 100 / 173 / 218 / 235 / 289. [x] Sur accord de l'humain :
      ligne « from August 2026 » (note (h), réf. `youm7-elec-2026-08`, `amay-elec-2026-08`), note (f)
      précisée (la presse d'août confirme 1000 kWh), paragraphe ajusté ; rendu OK. Pas d'accès MELES
      (humain, 2026-12-11) : piste close. Numéros de 2026 toujours introuvables.
      2026-12-11 (30e session) : titres des textes alamiria.com archivés par Wayback (accueils de
      déc. 2023-fév. 2024, juil.-sept. 2024, fin mars 2026 ; 371 pages TashTxt de mars-mai et
      juil.-sept. 2026) : aucune décision tarifaire du ministre (registre sources-mena, « Constat du
      2026-12-11 »). Pistes automatiques épuisées : il faut le navigateur de l'humain ou Brave.
      **Lacune (2026-12-11)** : navigateur de l'humain indisponible ; 342/2023 et 146/2024 et les
      grilles 2026 restent non lues en texte officiel.
- [ ] Décomposition de la ligne « contributions aux caisses de retraite » vs versement de
      l'art. 111.
- [x] 2026-12-08 : EGP constants (voir Budget).

## Takāful et Karāma (takaful-karama.qmd)
- [x] 2026-12-08 : décision 540/2015 lue sur fac-similé (الجريدة الرسمية n° 10 مكرر (د) du
      11/3/2015, et non الوقائع المصرية) : montants 2015 confirmés, page et référence corrigées.
- [x] 2026-12-11 : revalorisations 2023-2025 décrites dans takaful-karama.qmd (après tbl-montants) :
      décision PM publiée au JO du 3/8/2023 (406,25 / 562,50 / 437,50 ; suppléments 75, 100, 125,
      175, 200), lue sur alsolta.net/261782, et confirmée par l'ICR BM (p. 84 imprimée = p. 88 du PDF, tableau 2 :
      325→406→450 ; 450→562→615) ; +15 % oct. 2023 (youm7 6350913), +15 % mars 2024 (dostor
      4645428), +25 % avril 2025 (almasryalyoum 3424336). Références ajoutées à references.py.
- [x] 2026-12-12 : décision du 3/8/2023 = **décision PM 2703/2023** (signée 13/7/2023, JO n° 28 تابع),
      texte intégral lu sur mksegypt.org/ar/decisions/2657 (capturé dans sources-mena) ; page et
      references.py (`dec2703-2023`) mis à jour ; plafond de deux enfants sous Takāful ajouté.
- [ ] Revalorisations, reste : PDF du JO n° 28 (تابع) 2023 (dspace, authentification) ; hausse de 2016 (conseil des ministres n° 75,
      cabinet.gov.eg/News/Details/5961, annoncée, inaccessible par curl) ; origine de la base 425 du
      بيان (530, 736 incohérents avec 406,25/450) ; écart ICR 615 / presse 646,88 ; actes
      d'oct. 2023, mars 2024, avril 2025 et hausse de 2022 introuvables ; pension ضمان sans acte.
      (Lacune du 2026-12-11 sur le numéro : levée le 2026-12-12.)
- [x] 2026-12-11 : règlement 522/2026 décrit (abroge 451/2010, en vigueur le lendemain de la
      publication, formule d'éligibilité sans seuil chiffré) d'après almasryalyoum 4303568 et
      vetogate 5683238 (ouverts).
- [ ] Règlement 522/2026, reste : texte intégral (fac-similé ; vetogate 5685189 « النص الكامل »
      non ouvert) ; sens de « أيهما أصغر » et barème 584/648 ; décret PM des montants (art. 14),
      introuvable ; base juridique de la hausse d'avril 2025 (annonce seule) ; décision ministérielle
      de la formule d'éligibilité ; numérotation de la loi 12/2025 (art. 8-9 au JO n° 14, 9-10
      dans vetogate 5685707 de 2026 : loi modificative ?).
- [ ] Ligne Takāful-Karāma propre dans le budget (compte définitif détaillé, budget-programme) ;
      écarts versements CAPMAS / transferts audités (0,5 à 2,6 Md).
- [ ] Colonnes CAPMAS 2016/17-2018/19 : exercice présumé (bulletins 2017-2019 à relire).
      2026-12-11 (38e session) : bulletins 2017 (p. 28), 2018 (p. 40), 2019 (p. 38) relus à
      l'image : le tableau T&K est titré « عن عام 2017/2018/2019 », alors que les pensions du
      même bulletin sont en exercice (2017/2018) ; aucune définition. Ne tranche pas. Pistes :
      rapport du ministère de la Solidarité cité en note (1) ; méthodologie CAPMAS ; demande à
      CAPMAS.

## Impôts et cotisations (impot-revenu.qmd, tva.qmd, cotisations.qmd)
- [x] 2026-12-09 : textes réunis et reportés au registre sources-mena (entrées « Impôt sur le
      revenu » avec `lignee_bareme` 2005-2024, « TVA » avec `lignee` 1991-2026, « Assurance
      sociale » avec `bornes_salaire_cotisation` 2020-2026, nouvelle « Assurance santé universelle
      — loi 2/2018 »).
- [x] 2026-12-10 : plan `docs/notes/impots-cotisations-plan.md` ; `textes.qmd` remplacé par trois
      chapitres anglais (*Personal income tax*, *Value added tax*, *Social contributions*) ;
      `scripts/references.py` : 21 références ajoutées (lois modificatives, règlement 2437/2021,
      loi 2/2018, communiqués NOSI) ; `socle-rendre` sans référence ni renvoi manquant ;
      `socle-check-jargon` et `socle-check-modele` propres. Index mis à jour.
- [x] 2026-12-10 : loi IR 30/2023 lue sur la version électronique officielle du JO (ETA,
      `jo-loi-30-2023-ir-ar.pdf`, filigrane « صورة إلكترونية ») : barème, classes, art. 13/1
      (15 000) confirmés p. 6-7 ; registre passé à `verifie` ; barème publié.
- [x] 2026-12-10 : **décision humaine** sur IR 7/2024, loi 8/2024, loi 151/2026 et barème
      d'origine de 91/2005 : **pas de publication sur reproduction**, on attend le fac-similé. Pages :
      existence et objet des lois seulement, sans valeur (taux de 151/2026 retirés).
- [x] 2026-12-10 : loi 151/2026 lue sur le PDF ETA (`jo-loi-151-2026-ir-ar.pdf`, JO n° 30 مكرر
      (أ) du 28/7/2026, p. 10-19, impression doPDF comme 149/2026 déjà `verifie`) et le rectificatif
      du 8/8/2026 (art. 42 et non 43 ; exercices 2023 et non 2022 ; art. 29 bis et non 39 bis) ;
      registre `verifie` ; § `sec-it-2026` publié (taux, forfaits, incitation de cotation) ;
      référence `loi151-2026` → JO.
- [x] 2026-12-10 : **décision humaine** (réponse à la question ci-dessous) : « le mieux est
      d'avoir une source officielle, mais on fait avec ce que l'on a et on le note ». Loi 7/2024
      publiée (`tbl-it-2024` : 0 % jusqu'à 40 000, 10 % -55 000, 15 % -70 000 ; classes inchangées ;
      exonération 20 000 au 1/3/2024), relue sur la couche texte ; loi 8/2024 : art. 112 publié —
      réexamen du versement du Trésor **tous les quinze ans au lieu de vingt** (le registre disait
      l'inverse ; texte de 2019 : « après trente ans », amendement intermédiaire non identifié).
      Mentions « copie ETA, pas d'image du JO » dans les pages et `references.json`. Liste des
      sources introuvables : `docs/notes/introuvables.md` (à tenir à jour).
- [x] ~~**Question humaine**~~ (tranchée le 2026-12-10, voir ci-dessus) : le PDF d'ETA pour 7/2024 est le même fichier que la copie manshurat
      (Wondershare, sans image ; idem investinegypt.gov.eg). 149/2026 et 151/2026 (doPDF, sans
      image, publiés par ETA) sont acceptés comme `verifie`. Accepter aussi la copie ETA de 7/2024
      (et la copie manshurat de 8/2024, même numéro 7 مكرر (أ)), ou exiger une image du JO ? Image
      du numéro complet : dspace.id.com.eg, handle 123456789/3772 (Amiriya), téléchargement soumis
      à compte (401) — à ouvrir à la main si l'humain a un accès.
- [ ] Fac-similés à trouver (publiés sur copie, voir `introuvables.md`) : IR 7/2024,
      8/2024 (barème d'origine de 91/2005 : trouvé le 2026-12-10, voir ci-dessous). Pistes : pages 20+
      de la liste des lois du MF, cc.gov.eg, laweg.net, numéro 7 مكرر (أ) de 2024 auprès d'Amiriya.
- [x] 2026-12-10 : rendement par impôt — série `data/series/impots-realise.csv` (instantané de
      sources-mena `egypte-impots-realise.csv`, script `egypte_impots.py`, registre « Égypte —
      recettes fiscales réalisées par impôt », `verifie`) : tableaux d'impôts du البيان المالي,
      éditions 2018/19-2026/27, réalisé 2014/15-2024/25 ; total = lois de règlement au million.
      Sections « Revenue » dans `impot-revenu.qmd` (fig. et tableau des impôts sur le revenu) et
      `tva.qmd` (TVA, tableau, douanes) ; `series_eg.impots_postes()` contrôle le total.
      `cotisations.qmd` : contribution du Trésor au chapitre 4 (réalisé) et décomposition de
      l'annuité de l'art. 111 publiée pour le projet 2026/27 (169 211 M au ch. 4 sur 254 232 M).
- [ ] Recettes de cotisations de la NOSI (comptes de l'Autorité, hors budget) et de l'assurance
      santé universelle : aucune source au corpus ; recherche web impossible le 2026-12-10
      (crédit Brave épuisé). Part de l'annuité art. 111 réglée en obligations, par exercice.
      2026-12-10 (DuckDuckGo) : comptes de la NOSI non publiés, seulement la presse (voir
      `introuvables.md`) ; rien de publiable.
- [x] Impôts : réalisé 2011/12-2013/14 (éditions 2015/16 et 2017/18 du البيان المالي) : fait le
      2026-12-10 (série sources-mena 1 539 obs., registre verifie) ; figures, tableaux et prose de
      impot-revenu.qmd et tva.qmd étendus à 2011/12-2024/25.
- [x] Impôts : tableau « الضرائب الأخرى » au détail, % du PIB et monnaie constante : fait le
      2026-12-10 — budget.qmd § sec-budget-taxes (tbl-taxes, tbl-taxes-constants, tbl-taxes-pib,
      tbl-other-taxes), series_eg.impots_grands / impots_autres.
- [ ] Impôts : (TVA, douanes et autres impôts de l'édition 2025/26 : transcrits depuis l'image
      dans sources-mena, versés le 2026-12-11) ; lois de règlement 2011/12-2014/15 pour recouper
      les totaux (aujourd'hui recoupés par le tableau d'évolution de l'édition 2017/18).
- [ ] Socle : `socle-check-jargon` sans argument contrôle 0 fichier dans ce dépôt (passer
      `site/*.qmd`) — à corriger dans le socle.
- [ ] Monnaie constante (r. 8-9) : bornes de cotisation et montants fixes du tabac — il faut un
      indice des prix calendaire (l'instantané n'a que des moyennes d'exercice, jusqu'à 2024/25).
- [x] 2026-12-10 : IR — classes de la loi 175/2023 relevées sur l'image du JO (n° 43 مكرر (ج),
      p. 2-3, filigrane « صورة إلكترونية ») : 600-700 000 dès 10 % (-45 000), 700-800 000 dès 15 %,
      800-900 000 dès 20 %, 900 000-1 200 000 dès 22,5 % (en-tête imprimé « 1 000 000 », lu comme
      1 200 000 et signalé), > 1 200 000 : 25 % puis 27,5 % ; publié `tbl-it-2023-classes`.
      Loi 91/2005 lue en image (p. 10-13) : art. 6 (4 catégories), 9 (salaires), 11 (10 % hors
      employeur principal), 12 (pensions), 13/2-7 (cotisations, primes, avantages collectifs ;
      plafond 15 % ou 3 000 « أيهما أكبر ») ; publié dans § sec-it-calculation ; registre mis à jour.
- [x] 2026-12-13 : IR — art. 22-26 de 91/2005 lus en image (JO p. 17-19 = PDF p. 16-18) :
      conditions, charges déductibles et non déductibles, amortissement ; art. 22 point 2 réécrit
      par 30/2023 (JO p. 7 : factures électroniques 7/2023, reçus 1/2025). Publié dans
      impot-revenu.qmd § sec-it-calculation. Piège noté : 30/2023 p. 8 « مادة (33/ فقرة رابعة) »
      est l'art. 33 (professions, 15 % ou 10 000 EGP, le moindre), pas l'art. 13.
- [x] 2026-12-14 : IR — art. 27-46 et 49 de 91/2005 lus en image (JO p. 20-30) ; état 2019 lu
      dans la consolidation WIPO (texte recomposé, p. 19-26) ; 30/2023 p. 8 relue (art. 33 al. 4 :
      15 % ou 10 000 EGP, le moindre). Publié dans impot-revenu.qmd § sec-it-calculation
      (amortissement accéléré, créances, pertes, prix de pleine concurrence, exonérations art. 31,
      professions art. 32-36, foncier art. 37-45). Registre mis à jour.
- [ ] IR, reste : dernier alinéa de l'art. 13 après le décret-loi 53/2014 (texte à trouver) ;
      art. 24 point 6 (coûts de financement des revenus exonérés : version anglaise Andersen 2025,
      texte modificatif introuvable au corpus) ; texte de 2005 de l'art. 33 (JO p. 23 absente du
      scan ETA : essayer le scan nib.gov.eg ou le recueil ETA 2018) ; JO des lois 17/2015
      (art. 27), 53/2014 (art. 31, 33), 11/2013 (art. 36), 196/2008 et 158/2018 (art. 37-42), lues
      seulement dans la consolidation WIPO ; autres modifications des art. 23-30 ; art. 29 bis
      (pertes sur titres, abrogé en 2026) ; impôt des sociétés (art. 49 : 20 % en 2005 ; 40 % et
      40,55 % pour Canal, EGPC, BCE, pétrole) : page à créer ? ; population couverte.
- [x] TVA (2026-12-10) : art. 2, 22, 30, 36, 38 de 67/2016 lus sur image ; art. 22/30 modifiés par
      3/2022 et 149/2026 (crédit remboursé après quatre périodes) ; sections I (tableau seul) et II
      (tableau + TVA) du tableau ; note 3 des cigarettes de 157/2025 (12 %/an pendant trois ans dès
      le 5/11/2025) ; exonérations abrogées (52 en 2022, 18 et 48 en 2025), 58 ajoutée. Publié dans
      tva.qmd (§ calculation, table, state of law, chronologie).
- [x] 2026-12-12 : TVA — lois 208/2017 (JO n° 47 تابع du 23/11/2017) et 13/2020 (JO n° 8 مكرر (ب)
      du 24/2/2020) lues sur les fac-similés ETA (session) : cigarettes 350/550/650 piastres (bornes
      18 et 30 EGP) puis 400/650/700 (24 et 35) ; mu'assel 150 % (2016) → 175/150 → 200/165 ;
      tabac chauffé 1 400 EGP/kg et liquides 2 EGP/ml dès 2020 ; tabac brut minimum 16 → 20 → 30
      EGP/kg. Publié dans tva.qmd (étapes, `tbl-vat-cigarettes` à cinq colonnes, prose, chronologie).
- [x] 2026-12-15 : TVA — arrêté 417/2025 (scan signé ETA ; الوقائع المصرية n° 237 تابع (ج) du
      23/10/2025 d'après la notice dspace, fichier en 401) lu sur image : art. 1 (intrants
      indirects), 29 (taxe sur le stock à l'enregistrement), 34 bis/4 (lignes de production en
      envois partiels), 43 (services à caractère continu), 45 bis (alcools +15 %/an dès le
      1/1/2026, 12 % dès le 1/1/2029) ; loi 157/2025 art. 3 al. 2 (JO p. 5) relue. Publié dans
      tva.qmd (§ calculation, table, chronologie, état du droit : 3 220 / 4 140 / 5 520 EGP/hl
      calculés). Statut « verifie » de 417/2025 décidé par la session : **à confirmer par l'humain**.
      Rectificatif des lois 149-151/2026 relu : déjà intégré. Capturés au corpus : règlement
      66/2017 (ETA, 120 p., non lu), arrêté 450/2026 (fin des litiges fiscaux, loi 152/2026, hors
      champ pour l'instant).
- [x] 2026-12-11 (38e session) : bornes des cigarettes au 5/11/2025 = 53,76 / 77,28 EGP (loi
      157/2025, hausse de 12 % dès le 5/11/2025 ; circulaire des douanes 58/2025 d'après Al-Mal
      du 22/11/2025, lu ; réf. `almal-cigarettes-2025-11`) : phrase ajoutée dans tva.qmd. Restent :
      originaux de la circulaire et de la lettre de l'ETA ; bornes au 5/11/2026 (presse
      contradictoire : Al-Mal 5/11/2026, Al-Borsa 22/11/2026) ; effet de la loi 149/2026 sur le
      poste (1/ب/3).
- [ ] TVA, reste : texte des postes d'exonération réécrits (2022, 2025,
      2026) ; loi 3/2017 (art. 2 al. 2, JO n° 2 مكرر (ب) du 15/1/2017 ; absente de la page ETA,
      manshurat injoignable le 2026-12-12) ; prélèvement de la loi 2/2018 sur les cigarettes
      (75 piastres + 25 tous les trois ans jusqu'à 150, art. 40, cité en note par la version
      anglaise ETA) ; art. 37 (imputation sur l'impôt du tableau) ; arrêtés sur le seuil de
      500 000 ; règlement 66/2017 (capturé le 2026-12-15, non lu : déduction, remboursement) et ses
      modifications : arrêtés 329/2017 (délais de déclaration, capturé), 24/2023, 417/2025 (lu le
      2026-12-15) ; arrêtés 418 et 420/2025 (contrats de construction, procédures).
- [x] 2026-12-10 (point 5) : règlement 2437/2021 art. 57, 59-60, 132-133 lus (couche texte) :
      accidents du travail 0,5-1 % selon le risque **sans barème publié**, taux réduit de moitié
      (secteur public, employeurs autorisés) ; hausse d'un point « tous les sept ans à compter du
      1/1/2020 » ; pension complémentaire facultative 10 %. Loi 2/2018 : loi d'émission art. 1, 3, 5
      (en vigueur juillet 2018 ; chronologie corrigée : était « janvier 2018 »), tableaux 3 (ticket
      modérateur), 4 (+7 %/an), 5 (six phases, `tbl-sc-uhi-phases`) lus sur fac-similé ; décret
      909/2018 capturé (manshurat, fac-similé JO n° 18 مكرر (أ)) et lu (art. 4-7 du décret, art. 38,
      46 du règlement) ; gouvernorats en service et cotisations des démunis (البيان المالي 2026/27 p. 127,
      133). Référence `dec909-2018` ajoutée. Registre sources-mena mis à jour.
- [ ] 2026-12-11 (38e session, recherche déléguée) : rien de neuf pour la page (bornes
      2020-2026 et règle des sept ans déjà écrites) ; aucun arrêté des classes de risque ni texte
      disant « 1/1/2027 » trouvés. Pistes : décisions du président de l'Autorité sur les « فئات
      المخاطر », bibliothèque NOSI, fac-similé JO de 2437/2021 (annexe ?).
- [ ] Cotisations, reste : barème des classes de risque (arrêté de l'Autorité ?) ; date effective
      de la première hausse d'un point (1/1/2027 ?) ; bornes 2021-2026 dans un texte publié ; dates
      de démarrage par gouvernorat (décisions) ; modifications de la loi 2/2018 ; prélèvements
      affectés (tabac, péages, licences : montants de l'art. 40 non reportés dans la page).
- [ ] Ancres de registre `#r-…` posées à la main dans les blocs repliés (pas par `socle-engendrer`).
- [ ] Lacunes documentaires inchangées : décret-loi 96/2015 introuvable (grille 2015-2017) ; JO
      d'origine de la loi 11/1991 (celui de 91/2005 trouvé le 2026-12-10) ; fin de l'impôt temporaire de 44/2014.
- [x] Glossaire : termes des trois chapitres (contribution wage, table tax, classes) — faits le
      2026-12-10 (salaire-cotisation, tableau-tva, classes-revenu).

## Corrections faites en route
- 2026-12-08 : registre sources-mena, loi 12/2021 (2019/20) — l'« écart de 10 000 EGP » entre
  la somme des chapitres et le total des dépenses était une erreur d'addition (somme exacte).

- [x] 2026-12-10 : barème d'origine de la loi 91/2005 lu sur le scan du JO n° 23 تابع du 9/6/2005
      (ETA, `law_no.91-2005.pdf`, 71 images de page avec l'en-tête du JO ; capturé dans sources-mena
      `jo-loi-91-2005-ir-ar.pdf`) : art. 7 (au-delà de 5 000), art. 8 (10 / 15 / 20 %, seuils
      20 000 et 40 000, arrondi à la dizaine inférieure), p. 11 ; art. 13/1 (4 000), p. 13 ;
      promulgation art. 9 (salaires au 1er du mois suivant la publication, autres revenus dès
      l'exercice 2005), p. 5. Registre `verifie` ; publié dans `impot-revenu.qmd` (tableau des
      ruptures, étape 2, colonne 2005 de `tbl-it-2011-2013`, ligne `r-ir-2005`, § renommé
      « 2005-2016 ») ; référence `loi91-2005` → JO (ETA). Autre scan du même numéro :
      nib.gov.eg (36 images, 300 dpi, deux pages par image), non capturé.
