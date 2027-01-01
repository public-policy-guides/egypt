# Backlog — repères socio-fiscaux de l'Égypte

Ébauche créée le 2026-12-08 (session sources-mena, 18e). Les TODO de chaque page
(`<!-- TODO … -->`) sont repris ici.

## Noyau et niveau 2 (GUI-69, consigne core du 31/12/2026)

- [x] Plans `docs/notes/<volume>-plan.yml` des 5 chapitres du noyau ; dispositifs `vat.yml` (7 étapes, 2016-2026) et
      `subsidies.yml` (prix administrés : pain 2024, butane 2019-2026 ; 7 étapes, une seule `verifie`, 715/2026).
      ppg-verification : 42 dispositions datées, 0 prouvée.
- [x] Preuve des dispositions (2026-12-31) : `sources/citations-jo.yml`, pont de 28 clés depuis le registre des
      sources (entrées verifie, copie officielle au corpus, sha256). Prouvées : IR 15/17, TVA 7/7 (niveau 2),
      transferts 3/8, subventions 1/2, cotisations 0/3. Restes : clés « reproduction » (loi114-2008, dl51-2011,
      loi2-2018, loi148-2019, dec2703-2023) ; dec2437-2021 sans copie au corpus.
- [x] Q438 a : `before_series` sur les 5 étapes de subventions antérieures à 715/2026 (seul dispositif concerné).
- [x] Q435 b : un `source_checks` par chapitre du noyau (Banque mondiale ×4, FMI ×1) → niveau 3 « chiffre concordant ».
- [x] Q417 a, premier lot (2026-12-31) : 114/2008 (art. 12, Cour de cassation) et 51/2011 (ministère des Finances)
      verifie (policy-guides-sources-egypt#39, egypt#153) ; IR au niveau 3 (17/17).
- [x] Q442 b : `gap` sur 8 étapes (Takāful 2017, 2023, 10/2023, 2024, 2025 ; cotisations 2020, 2021 ; butane 12/2026),
      egypt#154. Noyau au niveau 3 : IR, TVA, transferts, subventions. Cotisations au niveau 1 : première étape
      (loi 2/2018) sans copie officielle.
- [x] Q417 a, 2e lot (31/12) : lois 2/2018 et 148/2019 verifie (éditions du ministère des Finances, même scan que
      manshurat ; 148/2019 suivie de l'erratum du JO n° 48 du 28/11/2019, formulations seulement) ;
      policy-guides-sources-egypt#40, egypt#157. Lacune loi-2020 levée ; cotisations 2/2 prouvées, 1 lacune sur 3
      (2437/2021) : niveau 1 maintenu (Q444 b).
- [ ] Lacunes restantes, sans copie officielle hors IDSC : 2437/2021 (API SharePoint de nosi.gov.eg ouverte le
      01/01/2027, liste « NOSI مكتبة » : 168 pièces, aucune après 2018 hors une circulaire de 2022, pas de 2437 ; reste
      mof.gov.eg posts/regulations), 3945/2026, 2703/2023 ; hausses Takāful 2017, 10/2023, 2024,
      2025 : seuls des communiqués du Conseil des ministres (séances 75 et 276, Wayback), pas les actes. Lever 2437/2021
      remonterait les cotisations (0/3) ; 3945/2026, les subventions (0/2) ; les transferts exigent 3 lacunes de moins.
      Hausses Takāful : FAIT le 01/01/2027 (Q446 b, Q447 a) : 2017, 10/2023, 3/2024, 4/2025 prouvées par les bayan
      maly 2018/19 (p. 34), 2024/25 (p. 26-27), 2025/26 (p. 107) ; citations-jo.yml +3, registre (sources-egypt#41).
      Transferts 7/7, 1 lacune (2703/2023) : niveau 3. Écart à suivre : octobre 2023 donné à 25 % par le bayan 2024/25
      (15 % presse et Conseil des ministres ; environ 40 % depuis avril 2023 dans les deux).
      egypt#160 : golden à recapturer APRÈS core#508 (faux « (modified since) » en CI sur les chapitres au niveau 3 ;
      consigne roadmap 01/01) : monter ppg-core, rerun, vérifier l'artefact sans « modified since », ppg-golden capture.
- [x] Q445 b (auteur, 31/12) : pas de compte IDSC ; 2437/2021, 2703/2023, 3945/2026 restent en lacune, signalés au
      bandeau (copie ailleurs : Wayback, ministères, à chaque passe Q417 a).
- [x] Q444 b (egypt#156, ppg-core 4df77fc) : transferts 5/8, cotisations 2/3, subventions 1/2 → niveau 1 « trop de
      lacunes » ; IR et TVA au niveau 3.
- [ ] Écart à trancher (juriste) : Banque mondiale, ICR SSSNP 2024, PDF p. 88 donne pour 2015 les compléments
      Takāful 60 (0-6 ans) / 80 / 100 / 140 et Karāma 450 ; la page (décision 540, art. 1) donne 60 / 80 / 100 et
      Karāma 350. Relire l'art. 1 de 540/2015 et l'éventuelle révision avant 2023.
- [ ] Dispositifs : étapes `verifie` dont le seul texte cité est en « reproduction » (IR 2008, 2011 : levé ; cotisations
      2018, 2020 ; Takāful 2023) : statut à revoir selon Q412 c.

## Journal officiel en MCP (TXT-10 lot 5, 2026-12-28)

- [x] 128/2008 (2026-12-28) : loi de budget 2008/09, art. 9 (et non art. 2) p. 8 du JO n° 25 تابع (أ) du 19/6/2008 ;
      ligne du registre rattachée à la pièce (policy-guides-sources-egypt#32). Déjà lue et citée le 24/12 (impôt sur les sociétés).
- [x] Registre, 15/2023 (2026-12-30, consigne roadmap) : fac-similé du JO n° 10 تابع du 9/3/2023, p. 6, trouvé sur
      manshurat.org (notice par titre), lu à l'image (policy-guides-sources-egypt#35) ; page Other taxes et
      référence `loi15-2023` mises à jour (« reproduction »). Statut `reproduction` et non `verifie` (Q389 b, consigne
      roadmap 30/12, policy-guides-sources-egypt#36) jusqu'à la réponse à Q404. 182/2020 complétée (policy-guides-sources-egypt#31).
- [ ] Registre, 90/2004 : `a_verifier` motivé (2026-12-30) ; transcription cc.gov.eg seulement ; aucune image du JO
      n° 21 مكرر du 22/5/2004 ni copie ministérielle (manshurat, cc.gov.eg, IDSC, ETA, ministère des Finances
      essayés). Piste : Library of Congress (journaux officiels égyptiens numérisés, 403 hors navigateur), Dar al-Kutub.
- [x] Q404 c appliquée (2026-12-30, policy-guides-sources-egypt#37) : sur 101 entrées `verifie` adossées à un
      fac-similé manshurat, 17 gardées (source officielle concordante : éditions ETA, dont 4 fichiers identiques ;
      ministère des Finances ; transcription de la Cour de cassation) et 84 passées en `reproduction` (liste :
      `docs/notes/q404c-reproductions-2026-12-30.txt` du dépôt de sources) ; 15/2023 `verifie` (concordance cc.gov.eg).
      Registre : 202/14/63/21/1 → 119/14/63/104/1 (verifie/a_verifier/annonce/reproduction/bloque).
- [ ] Q404 c, suite : rendre `verifie` les 84 reproductions par une source officielle concordante. Pistes : transcriptions
      de la Cour de cassation (cc.gov.eg, via Wayback ; identifiants à trouver texte par texte), SIS (JO depuis mai 2024,
      Waqa'i), ETA (pages « lois » IR et TVA déjà dépouillées). L'ETA ne publie que des versions consolidées de 79/1975
      (tableau 4 aux valeurs modifiées depuis 1975, à dater) et de 8/1997 (art. 16-19 abrogés) : non concordantes.
- [x] Pages, Q412 c (2026-12-31, tranchée par l'auteur) : mention « read on a reproduction » ajoutée à 286 citations
      (8 chapitres) des textes dont toutes les entrées du registre sont en `reproduction` ; citations déjà assorties
      d'une mention laissées telles quelles ; glossaire (définitions, sans valeurs) non touché. Clés visées :
      `docs/notes/q412c-cles-reproduction.txt`. Quand une entrée passe `verifie`, retirer la mention de ses citations.
- [ ] Rattrapage Q412 c / Q404 c : passer en `verifie` les reproductions par une transcription de la Cour de cassation
      (cc.gov.eg) ou une autre source officielle concordante, nommée dans la note ; puis retirer les mentions.
      Constat du 2026-12-31 : anciennes adresses cc.gov.eg (legislation_single?id=N) en 404 ; nouveau site
      (cc.gov.eg/legislation/<id>/<titre>, plan sitemap-legislations-N.xml) : numéro, date et JO en clair, texte
      derrière abonnement ; Wayback en 429 ce matin-là. Q417 a tranchée (auteur, 2026-12-31) : Wayback au fil de l'eau,
      pauses longues contre les 429, et sites des ministères ; pas d'abonnement.
- [x] Autres hébergeurs tiers (Q389 b / Q404 c, 2026-12-31, consigne roadmap, policy-guides-sources-egypt#38 ; note
      `docs/notes/q389b-autres-hebergeurs-2026-12-31.md` du dépôt de sources) : 8 entrées `verifie` sur copie de tiers
      revues ; gardées : arrêtés MF 125/2021 et 190/2025 (copies du ministère des Finances ajoutées au corpus), décret-loi
      117/2014 (concordance rta.gov.eg), décision PR 271/2026 (concordance NOSI), loi 91/2005 (preuve : fac-similé ETA,
      WIPO Lex écarté) ; en `reproduction` : arrêtés MF 93/2025 et 639/2026, actes Takaful et Karama 2015-2025.
      Registre 119/14/63/104/1 → 116/14/63/107/1. Pages inchangées (Q412) : TVA (93/2025, 639/2026) et Takaful et
      Karama publient des valeurs désormais en `reproduction`.
- [ ] Suite Q389 b : entrées composites `verifie` du pilier finances (« détail réalisé du chapitre 4 », budgets) dont
      certaines années reposent sur un JO reproduit par la presse (comptes définitifs 2020/21 elwatannews, 2023/24 et
      2024/25 almasdar) ou une transcription (loi de budget 91/2023, mksegypt) : scinder par année puis chercher la
      concordance (rapport financier mensuel du ministère des Finances), sinon `reproduction`.
- [ ] Suite Q389 b : 23 entrées déjà en `reproduction` hors manshurat (lois 12/2025, 172/2023 sur alamiria.com — site
      de l'Imprimerie nationale, à qualifier —, 10/2018, 93/2018, 155/2002 ; décisions Électricité, Logement, MF
      126/2006 et 137/2016…) : rattrapage par une source officielle (liste dans la note du dépôt de sources).

## Lisibilité (GUI-30, 2026-12-28)

Constats `ppg-check-layout` : 103 → 33 (127 au relevé du 26/12, avant le relèvement des seuils D1/D2) ; cliquet
`lisibilite.lock.yml` amorcé. Fait : `volume_mono_chapitre: entree` et `parties_mono_volume: aplatir` (A1, A2, B1/B2
présentation-ouverture, C4 « Overview » levés ; les huit `index.qmd` manuscrits supprimés, `index.qmd` engendré) ;
38 paragraphes D1 coupés aux frontières de phrase (texte inchangé, trois reprises de sujet explicitées) ; sous-sections
dans « How the tax is computed » (impôt sur le revenu, TVA) et « The law on 29 July 2026 » (TVA) : C5 3 → 0.

- [x] D2 (13 → 0, 29/12) : 23 énumérations déjà écrites mises en listes (texte inchangé, à la ponctuation près),
      deux à trois par tronçon ; aucun tableau ajouté. Cliquet 21 → 8. Depuis core#413, un intertitre coupe aussi
      un tronçon ; les commentaires `<!-- … -->` étaient déjà ignorés (constat inverse de ma part, corrigé par core).
- [ ] B3 (4 ; 11 → 6 → 4 le 29/12). Faits : impôt sur le revenu 6 → 1 (barèmes 2020-2024 fondus en deux tableaux) ;
      transferts (montants de mars 2023 renvoyés à la chronologie) ; autres impôts (seuils de 2014 renvoyés au
      tableau de l'impôt foncier). Chronologie des cotisations allégée des bornes de hausse (renvoi au tableau). Restent,
      acceptés avec raison : impôt sur le revenu (tranches 2020-2024 contre 2005-2015, seuils réellement communs) ;
      subventions (ligne 2021 de la série des plafonds = base de comparaison voulue) ; cotisations et TVA (numéros
      d'actes « No. 371 of 2020 », « Law No. 208 of 2017 » lus comme chiffres : faux positif signalé à core).
- [x] C1 (4 → 0, 29/12) : « Piped natural gas » fondu dans l'ouverture de « Bottled gas, natural gas and water » ;
      les trois autres levés par le socle (core#383 et suivants).
- [ ] C4 « The law in force » (impôt sur les sociétés) : un seul enfant (Investment Law of 2017) ; un intertitre
      d'ouverture lèverait C4 mais ferait naître C3.
- [x] C6 (2) et B1 (impôt sur les sociétés), 29/12 : « Collection and disputes » sorti de « How the tax is
      computed » ; prestations d'accident du travail, de maladie et de chômage sorties de « The benefits of Law
      No. 148 of 2019 » en section propre, à quatre intertitres ; historique 1939-1993 de l'impôt sur les sociétés
      passé de l'ouverture du chapitre à « Before 2005 » (rates) : recoupement 0,42 → 0,38. Cliquet 29 → 21.
- [ ] Les huit pages de présentation portaient le TODO « figure “What … weighs” » : à reprendre dans la vue
      d'ensemble de chaque chapitre quand une série existe.

## Publication

- [x] 2026-12-29 (adopté sur consigne de roadmap, application de Q308 a : `site/en/a-propos.qmd`, `about.html` redirigée ; golden à recapturer) : gabarit « À propos » du socle (core#411, `ppg-structure --page a-propos --lang en`)
      non adopté : `site/en/about.qmd` reste rédigé à la main (phrase IA de Q308 a ajoutée par egypt#121).
      Adopter le gabarit est un choix de fond, laissé à roadmap ; à reprendre sur sa consigne.
- [x] (réglé au socle, constaté le 2026-12-22 : sans argument, 14 pages contrôlées) Socle (2026-12-16) : `ppg-check-jargon` sans argument contrôle 0 fichier ; passer `site/*.qmd` en attendant. À signaler au développeur du socle.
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
      rendu `ppg-render --lang en` (AGENTS, README, `.github/workflows/pages.yml`). Contrôle :
      cellules des tableaux et nombres du texte identiques avant/après (normalisation des formats).
- [x] 2026-12-09 : langue de rendu au socle (choix : la langue décide, pas de couche régionale
      MENA, trop peu de fiscalité commune) : `precis-en.csl` empaquetée et `en` dans
      `CSL_PAR_LANGUE` ; `[rendu] langue = "en"` dans `socle.toml`, lu par `ppg-render` ;
      `site/precis.csl` retiré ; `socle.chiffres_arabes` (٠-٩ → 0-9). Socle non commité : le
      `pyproject.toml` pointe vers `../../socle-socio-fiscal` (path) — revenir au git après push.
- [x] (réglé au socle, constaté le 2026-12-22 : « Glossary », « See also ») À remonter au socle (traduction anglaise) : `glossaire.rendre_qmd` écrit en dur « Glossaire »,
      « Synonymes : », « Voir aussi : » (restent en français dans l'annexe ; glossaire.py en cours
      de modification par une autre session le 2026-12-09) ;
      `ppg-check-jargon` n'a aucun motif anglais (contrôle vide en `--langue en`) ;
      `ppg-check-links` plante sur un `references.json` en liste (`'list' object has no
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
- [x] Ancres de registre `#r-…` pour les dates de réforme (règle 18a), Takāful et Karāma : FAIT le 2026-12-25
      (registre replié « texts and amounts, 2015-2026 », 8 lignes `#r-tk-*`, liens depuis le tableau des étapes et la
      prose ; faits repris de la page seule ; golden recapturé).
- [x] Lignée `dispositifs/` (GUI-60, 2026-12-27) : `takaful-karama.yml` (8 étapes, ruptures 2015 et 2025, 4 étapes
      « annonce » sans acte lu) et `income-tax.yml` (18 étapes, ruptures 2005/2017/2020 ; paramètres tranche à taux
      zéro, exonération personnelle, taux marginal supérieur), faits repris des registres repliés des pages. Effet
      visible : la page Contribute liste les 4 textes cherchés (Takāful 2017, 10/2023, 3/2024, 4/2025).
- [ ] Suites de GUI-60 (non faites, à décider page par page) : (a) remplacer les registres repliés écrits à la main
      par les blocs engendrés (`registre`, `reformes`, `etat_du_droit`) — changerait le rendu, golden à recapturer ;
      (b) marquer les ruptures sur @fig-it-revenue : `frise.marque_rupture` suppose un axe en années, la figure a des
      exercices en catégories (« 2008/09 ») ; (c) figure en escalier de la tranche à taux zéro et de l'exonération
      (`frise.fig_escalier`) ; (d) Takāful : pas de paramètres chiffrés tant que les montants d'octobre 2023 et mars
      2024 ne sont pas établis.

## Plan d'extension (2026-12-22, décidé par l'humain : suivre les recommandations)

Ordre : (1) pain et rationnement, section du volume subsidies [O+J+K] ; (2) prestations de la loi
148/2019 dans social-contributions [A] ; (3) impôt sur les sociétés (volume propre) + retenue sur les
intérêts des bons du Trésor + ventilation de la recette d'IR [E+F+I] ; (4) « Other taxes » (timbre 111/1980,
foncier bâti 196/2008, douane) [G+H] ; (5) gaz/butane/eau [P], engrais, export, transport [Q] ;
(6) handicap 10/2018 [L], aides exceptionnelles 2020-2024 [M], logement social [N] ; (7) comptes de la NOSI
[C], incidence HIECS [S]. Monnaie constante [U] : FAIT 2026-12-22 (voir « Monnaie constante (r. 8-9) »). RETIRÉ du guide (décision humaine 2026-12-22) :
cas types [T] — un cas type est une simulation, pas la loi ; renvoi au simulateur individuel (gabarit
`openfisca-policy-app`, chantier du socle) et lien depuis le guide quand il existera. Dans le guide, seulement les
exemples chiffrés publiés par un texte ou par l'ETA, cités dans la section concernée.
- [x] (1) Pain et rationnement — 2026-12-22 : section « Bread and ration cards » {#sec-sub-bread}
      (tbl-pain) dans subsidies ; (5) en partie : « Bottled gas, natural gas and water »
      {#sec-sub-gas-water} (tbl-butane, tbl-eau). Valeurs de presse publiées et marquées (notes des
      tableaux) ; restent en TODO : allocation 2014 (14/15), points 2014 et 2016 (clés), 50 EGP de
      2017 (clé Reuters/Youm7 à verser), critères électricité/revenu, montant du pilote en espèces,
      gaz naturel ménager (presse seule), urée 269/290, eau après 2018 et tranche 4 de 1012/2018.
      Glossaire proposé : galette subventionnée (رغيف الخبز البلدي المدعم), carte de rationnement
      (بطاقة التموين), points du pain (حافز توفير الخبز), farine de dépôt (دقيق المستودعات),
      bouteille de butane (prix « au dépôt »), redevance d'assainissement.
- [x] (2) Prestations 148/2019 — RÉDIGÉ 2026-12-22 (#sec-sc-benefits, social-contributions ; note docs/notes/doc-prestations-148-2019.md)
- [ ] (3) Impôt sur les sociétés, bons du Trésor — rédigé le 2026-12-22 : volume corporate-tax
      (`_corporate_tax.qmd` : revenue par composante fig/tbl, taux art. 49 tbl-ct-rates, art. 58
      tbl-ct-bills, état du droit juillet 2026 ; `index.qmd` : objet et plan). Reports (TODO en page) :
      fin de la majoration de 5 % de 44/2014 (« année fiscale en cours » de 96/2015 art. 3) et son
      application aux entités de l'art. 49 al. 2 ; zéro puis disparition de la ligne Banque centrale
      (2017/18-2019/20, puis absente) ; saut Suez 2021/22→2022/23 et bons 2023/24→2024/25 ; zones
      franches, ZES et loi 72/2017 (antécédent 8/1997) ; loi 157/1981 et régime antérieur (14/1939) ;
      JO de 128/2008 (art. 58 al. 2 lu sur le recueil ETA 2018) et de 182/2020 (+ clé) ; date d'effet
      du nouvel art. 58 (19/5/2013) sur le JO de 11/2013 ; texte arabe consolidé de l'art. 58 ;
      art. 51-55 (bénéfice net des personnes morales) ; exposés des motifs (101/2012, 44/2014,
      96/2015, 10/2019) ; nombre de sociétés imposées ; figure « What … weighs » de l'index.
      Glossaire proposé : corporate income tax (الضريبة على أرباح الأشخاص الاعتبارية), tax withheld at
      source (الضريبة المستقطعة من المنبع), Treasury bills (أذون الخزانة), Treasury bonds (سندات
      الخزانة), Treasury Single Account (حساب الخزانة الموحد), separate tax base (وعاء مستقل),
      temporary additional tax (الضريبة المؤقتة). Glossaire du volume engendré par
      `socle.glossaire.synchroniser_volume` (ppg-structure non relancé).
- [x] (4) « Other taxes » — 2026-12-22 : volume rédigé (`site/en/other-taxes/_other_taxes.qmd`, index) :
      recettes 2008/09-2024/25 (fig-other-taxes-shares, tbl-other-taxes-revenue, -shares), timbre (taux
      d'origine 1980, publicité → TVA 3/2022), foncier bâti (196/2008, 117/2014 ; 3/2026 : presse, marquée),
      droit de développement (147/1984 d'origine), douane (bref). `_glossaire.qmd` du volume engendré par
      `synchroniser_volume`.
- [ ] (4) suite « Other taxes » — reports : modifications de 111/1980 (taux actuels : crédit 0,4 %,
      assurances, salaires, publicité 20 % avant 2022 ; DL 53/2014) et de 147/1984 (billets d'avion, duty
      free, départ 100 EGP, carrières) ; JO de la loi 31/2023 ; JO de la loi 3/2026 (seuil art. 18) ;
      antécédents (224/1951 et avant, régime foncier avant 2008, douane avant 207/2020) ; tarif douanier
      (décrets présidentiels) ; causes des ruptures 2018/19 (timbre salaires) et 2020/21 (droit de
      développement) ; 3 ‰ de l'art. 79 au-delà de 10 000 £ ; ancres de registre `#r-…` (dispositifs) ;
      figure « What … weighs » de l'index. Glossaire proposé : stamp duty, specific/proportional stamp duty,
      State resources development duty, tax on built real estate, annual rental value, customs tariff,
      ad valorem customs duties.
- [x] (5) fin : engrais, export, transport [Q] (rédigé 2026-12-22, reports ci-dessous ouverts) — note docs/notes/doc-export-transport.md (2026-12-22),
      registre +2 (loi 155/2002 en reproduction ; presse transport/CTA), 8 références
      (scripts/references/export-transport.json). Section #sec-sub-export-transport en rédaction. Reports :
      fac-similé JO n° 24 مكرر/2002 et lois modificatrices de 155/2002 ; communiqués cabinet.gov.eg
      (75377, 75597, 75936, 76109, 77370, 77480, 78123, par Wayback) et règlements des programmes d'export
      2016/2019/2024 (taux 70/60/50/40 % : Youm7 seul) ; ~~montants altérés des البيان 2020/21 et 2021/22~~
      (FAIT 2026-12-22 : lus sur image — 7 000/6 000 M p. 87, 4 200 M et arriérés 21-25 Md p. 111 ; les
      « 5 000 » et « 12,5-14,5 » étaient faux ; publiés dans #sec-sub-export-transport) ; décisions de tarif métro/rail/CTA (JO n° 70 تابع du 30/3/2026, décision 4691/2026) ;
      protocole « coût standard » des lignes non économiques ; 68,5 Md (officiel) / 70 Md (CNBC) ; pic
      2024/25 de دعم المزارعين (3 198 M) ; ~~provenance de la copie lawyeregypt de 155/2002~~ (FAIT
      2026-12-22 : fac-similé manshurat JO 24 مكرر p. 5-9 au corpus et au registre, art. 1-4 et 7-10 lus
      sur image, concorde ; page passe « read on the facsimile »). Reste 155/2002 : art. 5-6, lois
      modificatrices, règlement (art. 9), décret portant statut du fonds (provenance
      consignée dans l'entrée du registre ; aucun manshurat-provenance.csv n'existe dans sources-mena).
- [x] (6) fin : logement social [N] — RÉDIGÉ 2026-12-22 (reports ci-dessous restent ouverts) — note docs/notes/doc-logement-social.md (2026-12-22), registre +2
      (fac-similé 93/2018 manshurat, circulaire BCE 13/7/2021 via Wayback), 4 références + clé
      egypte-loi-93-2018-logement-social remplacée (fac-similé, JO 23 مكرر (أ)). À rédiger : section dans
      subsidies (ligne logement_social du ch. 4) + renvoi depuis cash-transfers (§ « Quotas in employment, housing and transport »).
      RÉDIGÉ le 2026-12-22 : #sec-sub-housing (tbl-housing-cbe-2021 vérifié à l'image p. 1-2 ;
      tbl-housing-ceilings : 2025 presse (a), 2026 vide ; tbl-housing-serie) ; JO 23 مكرر (أ), art. 4 promulg.,
      13-ج, 15 (3,67 Md) lus sur fac-similé ; 8-ز sur reproduction ; renvoi depuis cash-transfers fait.
      Reste : libellé du groupe « Other social services (… housing …) » trompeur (la ligne logement est
      comptée dans « Development ») ; ventilation دعم نقدي / دعم مرافق ; dépenses propres du Fonds ; coût
      pour la Banque centrale ; plafonds 2024 et 2026 (clés). Glossaire proposé : Social Housing and
      Mortgage Finance Fund (صندوق الإسكان الاجتماعي ودعم التمويل العقاري), cash support (الدعم النقدي),
      declining-balance rate (سعر عائد متناقص), net monthly income (صافي الدخل الشهري), Housing for All
      Egyptians (سكن لكل المصريين).
      Reports : numéro du JO, art. 4 et 15 à relire sur le scan (pas de couche texte) ; cahiers des
      charges (shmff.gov.eg inaccessible) et décision du Fonds 4/35/2026 ; règlement d'exécution
      (décisions 575 et 576/2021 signalées par lawhub) ; DL 33/2014 ; circulaires BCE 2019 et oct. 2025 ;
      programme « un million de logements » ; saut de la ligne budgétaire en 2022/23 (2 048 → 7 608 M) ;
      البيان المالي non rouvert.
      Décision 4/35/2026 — recherche du 2026-12-22 : INDÉCIDABLE en ligne (aucun document émetteur lisible).
      Essayés : shmff.gov.eg (inaccessible ; Wayback 12/4/2026 = accueil seul, puis Wayback hors ligne) ;
      cservices.shmff.gov.eg/shmff-reg et assign.newcities.gov.eg/housing-program/details/1 (applis
      JavaScript, API non trouvée) ; cabinet.gov.eg, sis.gov.eg inaccessibles ; communiqué du 11/3/2026 sans
      valeurs. Presse seule : 15 000 / 19 000 (almawq3, cairomubasher 256128, elaosboa 3058092) ; soutien
      « jusqu'à 180 000 EGP » (youm7 27/10/2026, propos de la directrice du Fonds) ; les « 16 000 » (matnnews,
      dostor 5723348) = appel 9 à la LOCATION, autre régime. Pistes : navigateur humain sur les deux portails
      (PDF du cahier des charges 2026), Wayback rétabli, mhuc.gov.eg, nuca.gov.eg, Facebook du Fonds,
      الوقائع المصرية, demande au Fonds. Plafonds 2024 : source émettrice non cherchée.
- [x] Contrôle « tableaux » de ppg-verify-all en échec (2026-12-22) — RÉGLÉ le même jour : tbl-sc-annuity,
      tbl-sc-nosi-pensions, tbl-transport-detail en séries (data/series/nosi-annuite-art111.csv,
      nosi-pensions-versees.csv, chapitre4-transport-2026-27.csv ← sources-mena/sources/series/egypte-*) ;
      .tableau-prose sur tbl-ct-rates, tbl-ct-bills, tbl-stamp-wages-1980, tbl-eau, tbl-sc-pension-bounds,
      tbl-metro (à relire). Glossaire : 11 entrées provisoires ancrées (export, transport, logement, NOSI,
      annuité, HIECS, seuil de pauvreté) ; annexes resynchronisées. Ancien libellé : : 6 tableaux bruts au-delà du cliquet
      (corporate-tax 2 « serie » ; other-taxes 1 « bareme » ; social-contributions 4 « serie »
      dont tbl-sc-annuity, tbl-sc-nosi-pensions ; subsidies « bareme », « parametre_date », 2 « serie ») :
      passer les séries en data/series (via sources-mena/sources/series) + series_eg.py. « golden » : à
      recapturer (décision 3).
- [x] (7) comptes NOSI [C] et incidence HIECS [S] — RÉDIGÉ 2026-12-22 ; glossaire +11 entrées (provisoire) toutes ancrées ; rendu rc=0, verify-all vert sauf golden (décision 3) ; reports ci-dessous restent ouverts — note docs/notes/doc-nosi-hiecs.md (2026-12-22),
      registre +2, 9 références (scripts/references/nosi-hiecs.json) ; rédaction en cours
      (#sec-sc-treasury complétée, #sec-sc-nosi-accounts, #sec-ct-incidence). Reports : rapport annuel et
      compte définitif NOSI introuvables (nosi.gov.eg et Wayback non tentés) ; réalisé de la part en
      obligations (comptes définitifs 2023/24-2024/25 scannés non OCRisés) ; annuité 2021/22 non
      décomposée ; taux de pauvreté à lire sur CAPMAS (2021/22 et 2023/24 : un seul article de presse) ;
      déciles des figures Banque mondiale à lire sur image ; catalogue HIECS CAPMAS 747 fermé ; FMI
      Article IV/revues, Central Auditing Organization, IFPRI (Breisinger et al.) non traités ; bond de
      +34 % des pensions NOSI en 2023/24 inexpliqué ; total 2026/27 de l'annuité (254,2 Md) au-dessus de la
      formule +5,7 % ; provenance des 3 PDF Banque mondiale à verser.
      RÉDIGÉ le 2026-12-22 : tbl-sc-annuity (#sec-sc-treasury), #sec-sc-nosi-accounts (tbl-sc-nosi-pensions,
      tbl-sc-nosi-finances « World Bank study »), #sec-ct-incidence ; chiffres vérifiés à l'image (البيان
      2022/23 p. 108, 2023/24 p. 116, 2024/25 p. 118, 2025/26 p. 108, 2026/27 p. 139 ; CAPMAS 2022 et 2024
      p. 20) ; Banque mondiale sur couche texte seulement. ~~Reste : taux de pauvreté 2021/22-2023/24 et 84 %
      des cartes~~ (FAIT 2026-12-22, docs/notes/doc-reports-nosi-pauvrete-2026-12-22.md : documents CAPMAS
      via l'API capmas.gov.eg:8080 ; 29,7/33,5/36,6 %, 46,9 % sans subventions, lignes 2019/20 et 2023/24,
      cartes 84 % (91,1/74,9 ; 90,6 → 72,7 par dixième) publiés dans #sec-ct-incidence ; 33,5/36,6 et 84 %
      revus sur image ; glossaire hiecs et ligne-pauvrete sourcés CAPMAS). Restent : cartes 2021/22 et
      2023/24 (volumes I-V HIECS) ; pauvreté multidimensionnelle 2021/22 (PDF au corpus, non lu) ;
      NOSI : rapport annuel toujours introuvable (nosi.gov.eg 404, Wayback CDX : rapport 2009 seul) ;
      ESCWA 2025 (tableaux 22 et 24, « données fournies par la NOSI ») donne recettes/dépenses
      2020/21-2022/23 — (TRANCHÉ ET FAIT 2026-12-22 : tbl-sc-nosi-finances-escwa) QUESTION : l'ajouter à tbl-sc-nosi-finances comme source distincte de la Banque
      mondiale (dépenses 2020/21 : 255,0 contre 259,2 Md) ? reco : oui, colonne/source séparée, sans
      chaîner les deux ; pensions 2024/25 : bulletin CAPMAS 2025 (scripts/capmas.py lister 59) ;
      Banque mondiale P507129 (2025) non ouverte ; figures 2.12 et 3.6 Banque mondiale sur image ; OCR du
      chapitre 8 du compte définitif ; pensions NOSI 2024/25 ; +33,9 % en 2023/24. Glossaire proposé :
      NOSI, Treasury annuity (القسط السنوي المستحق للهيئة), loan repayment (سداد القروض), HIECS, poverty line
      (خط الفقر). Export/transport : export development fund, export promotion subsidy, export arrears,
      immediate cash payment, passenger transport subsidy, uneconomic railway lines, concessions, student
      passes, farmers' subsidy, interest differential (arabe dans le compte rendu du rédacteur, repris
      dans docs/notes/doc-export-transport.md § glossaire).
- [x] (6) Handicap [L] et aides exceptionnelles [M] — 2026-12-22 : sections « Persons with disabilities:
      Law No. 10 of 2018 » {#sec-ct-disability} et « Exceptional support, 2020-2026 »
      {#sec-ct-exceptional} (tbl-ct-packages) dans cash-transfers ; plan de l'index complété. Loi
      10/2018 lue sur image : JO n° 7 مكرر (ج) du 19/2/2018, promulgation p. 2, art. 4 p. 8, art. 5
      p. 10, art. 9 p. 12, art. 12 p. 13, art. 22-23 p. 18, art. 24-25 p. 19, art. 26 p. 20, art. 30-31
      p. 21-22 (fac-similé = PDF p. n → JO p. n+1).
- [ ] (6) suite — reports : clé `egypte-loi-10-2018-droits-handicapes` à corriger (note « numéro du JO
      d'après reproductions » → « lu sur fac-similé, JO n° 7 مكرر (ج), p. 2-30 ») ; date de
      `egypte-conseil-ministres-hazma-himaya-2025-02` : 27/2/2025 (lue sur la capture) ; clés de presse
      à verser pour l'allocation 2020 (almasryalyoum 1937386, youm7 2020/4/7 et 4/27, 2020/12/4,
      elwatannews 4997962 et 6846541, maspero/amwalalghad 17/4/2025) et pour les paquets 2022, 2024,
      2026 et leurs coûts (youm7 2022/10/26, 2023/3/10, 2026/2/16 ; CNN Arabic 2024/02/07 ; aljarida
      53246 ; dostor 4981568) ; loi 99/2018 (art. 25 al. 2) ; loi 39/1975 (antécédent) ; règlement
      2733/2018 (66 p., non lu) ; décision PM 2183/2020 ; logement social 93/2018 [N] (JO et montants)
      non rédigé (TODO en page) ; séries : cartes délivrées, coût fiscal des exonérations.
      Glossaire proposé : carte de preuve du handicap et des services intégrés (بطاقة إثبات الإعاقة
      والخدمات المتكاملة), quota d'emploi des personnes handicapées (5 %), travailleurs irréguliers
      (العمالة غير المنتظمة), paquet de protection sociale (حزمة الحماية الاجتماعية), directive
      présidentielle (توجيهات رئاسية).
- [x] (2026-12-25 : vérifié — socle PR #7 fusionnée le 23/12, `--update/--force` disponibles) (2026-12-23 : FAIT sur la branche benjello/egypte-outils, commit 6b762cf, NON POUSSÉ — `--update`, appariement url puis fichier dans la section pays, jamais de baisse de statut sans `--force` ; limite : l'outil ne voit que les entrées de premier niveau `nom:`, pas les sous-listes `textes:` ; push et PR en attente d'accord) Socle (worktree benjello/egypte-outils) : `ppg-registry-merge` n'ajoute que des entrées ; il ne sait
      pas MONTER le statut d'une entrée existante (a_verifier → verifie après lecture sur image). Fait à la
      main le 2026-12-22 pour 111/1980, 147/1984, 3/2022 (champ `lecture_2026_12_22`). Option `--update`
      (appariement par url/fichier) à ajouter.
- [ ] Reports traités le 2026-12-22 (3e passe, 3 sous-agents ; notes doc-reports-{p507129,capmas,butane-wayback}-2026-12-22.md) :
      FAIT — Banque mondiale P507129 (note FY25-01, fév. 2025, corpus worldbank-p507129-…-2025-en.pdf) : pas de
      série NOSI ; annuité 160,5/170 concordante ; tableau 1 (assurés et pensionnés au 30/6/2023 et 2024, vérifié
      sur image) publié dans social-contributions après tbl-sc-nosi-finances (clé
      worldbank-reform-national-pension-system-egypt-2025) ; pensions moyennes et tableau 2 NON repris
      (incohérences internes, TODO en page). FAIT — CAPMAS : bulletin « 2025 » inexistant (API pdfUrl null 2025-2026 ;
      dernier = 2024, p. 20 relue sur image, identique au CSV) → pensions 2024/25 indécidables par ce moyen ; piste :
      annuaire statistique 2025 (publication 166). HIECS 2023/24 vol. I-II téléchargés : ni carte ni Takaful par
      décile ; vol. III-V (48-80 Mo) non examinés (absence non prouvée). Déciles 2019/20 reconfirmés sur image
      (90,6…72,7 ; 6e > 5e). Hausse +34 % 2023/24 : non expliquée (Takaful +34,7 %, Karama +39,3 % à effectifs
      stables, calcul non publié). Références +2 (volumes I-II HIECS 2023/24) ; 252 au total.
      INDÉCIDABLE — butane par Wayback TashTxt (fenêtres 9/2024, 10/2025, 3/2026, 12/2026) : 95 % des captures
      sont des 302 non archivées ; abandon de la piste ; reste : « بوابة التشريعات » alamiria par navigateur humain.
      Presse : 25 kg sept. 2024 = 200 (almasdar 146645, vetogate 5240939) contre 300 — déjà couvert par la note (h)
      de tbl-butane ; 3945/2026 décision du PM (cairo24 2544371), conforme à la page.
      Provenance des PDF capturés : consignée dans les notes, à verser à capture.txt de sources-mena (fait pour
      P507129, à vérifier pour CAPMAS).
- [x] Décisions 1-8 tranchées le 2026-12-22 (humain : « je suis tes recos ») : 1 valeurs presse/reproduction
      marquées gardées ; 2 bornes 65/80 % gardées ; 3 commit unique gardé, rebase sur origin (PR #4, #5) et golden
      recapturé (36 pages) ; 4 push socle + PR ; 5 glossaire provisoire gardé ; 6 .tableau-prose gardé ; 7 parts
      d'annuité gardées ; 8 FAIT : tbl-sc-nosi-finances-escwa (série data/series/nosi-comptes-escwa.csv ←
      sources-mena egypte-nosi-comptes-escwa.csv ; tableaux 22 p. 95 et 24 p. 101 relus sur image), source séparée
      de la Banque mondiale, non chaînée ; registre ESCWA passé « verifie ». .gitignore : contribute.html.
- [ ] Reports traités le 2026-12-22 (4e passe, 3 sous-agents ; notes doc-reports-{annuaire-2025,hiecs-3-5,
      pauvrete-multidim}-2026-12-22.md ; références scripts/references/reports-annuaire-hiecs-mpi-2026-12-22.json, 254) :
      INDÉCIDABLE — pensions NOSI 2024/25 : annuaire statistique 2025 (pub. 166, tableau 15-10 p. 459, s'arrête
      à 2022/23 ; corpus capmas-kitab-ihsai-2025-ar.pdf) ; « Misr fi arqam » 2026 p. 154 s'arrête à 2023/24
      (212 205, « * » non expliqué) ; TODO de social-contributions mis à jour. Reste : annuaire 2026, source NOSI,
      note « * » p. 154. FAIT 2026-12-22 (sources-mena, non commité) : `capmas.py` lit les fichiers joints
      (`publicationDetailsFiles`, via SearchPublicationDetail) ; `lister 166` montre l'annuaire 2025.
      FAIT — HIECS 2023/24 vol. III-V (corpus, capture.txt et SHA256SUMS consignés) : ni détention de carte ni
      Takaful/Karama par décile (microdonnées seules ; questions au vol. I section 9). Publié dans
      #sec-ct-incidence : transfert « carte de rationnement » imputé, 430 EGP/personne/an, 988,5 → 224,2 par
      tranche de dépense (vol. IV tableau 2-10 p. 199, revu sur image). Restent : vol. V p. 133 et vol. III non
      revus sur image. Brochure « subventions » 2023/24 : ABSENTE (2026-12-22, API CAPMAS : id 111 s'arrête en
      2020 ; bulletin, note, vol. I-II sans tableau par décile) ; publié à la place le « ~70 % des bénéficiaires
      Takaful/Karama parmi les plus pauvres » et « ~10 points » (note explicative p. 3). Reste : microdonnées.
      FAIT — pauvreté multidimensionnelle : le PDF est une note ESCWA (E/ESCWA/CL2.GPID/2023/TP.8/Rev.1), pas
      CAPMAS ; 2022 : H 21,2 %, A 36,5 %, M0 0,077, rural 28,0 / urbain 11,9 (p. 4-5, revu sur image) publié dans
      #sec-ct-incidence ; glossaire pauvrete-multidimensionnelle (provisoire). FAIT 2026-12-22 : rapport complet
      ESCWA/OPHI 2024 capturé (corpus escwa-ophi-egypt-mpi-rapport-2024-en.pdf, registre verifie, clé
      escwa-egypt-mpi-report-2024) : enquête HIECS, datée 2021/22 (p. 46) et 2020/21 (p. 41) ; CAPMAS 21,3 %
      (p. 22, revu sur image : texte 2020/21, graphique 2021/22) publié avec 23,8 % en 2023/24. Restent : écart
      21,2/21,3 non expliqué (publié : dans l'IC à 95 % 20,2-22,3 du rapport, p. 22) ; nom de fichier
      trompeur de la note (inchangé). FAIT 2026-12-22 : p. 41/46 relues sur image (p. imprimées 31/36 :
      annexe « 2020/2021 » ; sources « 2021/2022 » puis « The 2020/2021 survey… 26,000 households »).
      Note méthodologique CAPMAS : NON TROUVÉE (recherche web courte 2026-12-22 ; OPHI egypt-mpi dit
      « 2021/2022 », résumé du rapport ; Ahram Online 586491 : 21,3 % = 2021/22, extrait seul). Pistes non
      suivies : capmas.gov.eg en direct, mpi.unescwa.org, unescwa.org/publications/multidimensional-poverty-egypt,
      version arabe du rapport, censusinfo.capmas.gov.eg catalog/747, Wayback ; en dernier recours, CAPMAS.
- [ ] Reports des notes du 2026-12-22 (détail dans docs/notes/doc-*.md) :
      pain/rationnement — aucune décision numérotée aux Waqai' (prix 2024, points 2014, 50 EGP 2017,
      directives 24/2017, 28 et 36/2020) ; allocation 2014 (14 ou 15 EGP) ; série du nombre de cartes
      (piste : البيان المالي) ; sites bloqués (almasryalyoum, alwafd, masrawy, cabinet.gov.eg) ;
      provenance des 5 HTML capturés par curl à consigner.
      gaz/eau — fac-similés butane 2016-2018, 2021, 1056/2022, 3001/2024 (et non 300), 3752/2025,
      3945/2026 (2026-12-22 : numéros/JO de 1056, 3001, 3945 relevés par presse et publiés marqués dans
      tbl-butane ; 25 kg sept. 2024 = 300 ; piste : Wayback TashTxt alamiria 10-15/3/2026, voir
      docs/notes/doc-reports-facsimiles-2026-12-22.md) ; eau
      après 2018 (EWRA en 502), loi 172/2025 ; gaz ménager sans texte (EGAS) ; urée 269/290 ;
      provenance des 2 PDF manshurat à verser à manshurat-provenance.csv.
      prestations 148/2019 — chômage, maladie, AT, rachat, art. 22 et 163 lus sur traduction seule
      (relire sur fac-similé) ; calendrier 60→65 ans (décision du PM) ; coefficient du tableau 5
      (règlement non OCRisé) ; JO des décisions de revalorisation 2020, 2021, 2025, 2026 ; capture
      NOSI 2022 vide.

## Passe du 2026-12-23 (autonomie, 6 sous-agents ; notes doc-ct-surcharge, doc-timbre, doc-prestations-facsimile-2026-12-23.md)

- [x] Impôt sur les sociétés : impôt additionnel de 5 % — 44/2014 art. 1 (JO 22 مكرر (ج), 4/6/2014) et 96/2015
      art. 3 (JO 34 تابع, p. 6) lus sur image et publiés ; lois 182/2020 (reproduction, a_verifier) et 3/2021
      (fac-similé, JO 8 مكرر (هـ), 3/3/2021) publiées. Registre : compléments `lecture_2026_12_23` et 3 textes
      dans la sous-liste IR ; références +2.
- [ ] Impôt sur les sociétés, reste : FIN de l'impôt additionnel INDÉCIDABLE sur le texte (« année fiscale en
      cours » non définie : 2014, 2015 ou exercice de chaque société) → doctrine/instructions de l'ETA ;
      application réelle aux entités de l'art. 49 al. 2 ; image du JO de 182/2020 (manshurat) ; image du JO
      de 128/2008 (recueils ETA non rouverts).
- [x] Timbre 111/1980 : section « Rates after 1980 » (tbl-stamp-amendments, tbl-stamp-current) : 104/1987,
      224/1989, 2/1993, 143/2006, 115/2008, DL 104/2012, 9/2013, DL 53/2014 art. 6, 31/2023 lus sur images du
      JO republiées (manshurat), dits tels. Registre : sous-liste `textes:` de l'entrée 111/1980 (9 textes) +
      entrée lawhub (annonce). Références : `eg-loi-31-2023` remplacée (doublon d'autres-impots.json retiré).
- [ ] Timbre, reste : aucun texte consolidé officiel à jour ; « en vigueur » = aucun texte postérieur dans la
      liste secondaire elmohasb (46 textes) ; non lus : 138/2019, 10/2000, 156/2004, arrêts de la Cour
      constitutionnelle ; effet article par article du doublement de 1989 sur 1989-2006 non tracé.
- [x] Prestations 148/2019 : relues sur fac-similé (art. 2, 19-22, 26, 31 + tableau 6, 44-60, 73-77, 85-99,
      102-107, 156-157, 163) ; écarts corrigés en page (art. 51 : +1 % jusqu'à 60 ans ; art. 163 : ni plancher
      de 900 EGP ni « une seule fois » ; art. 76 ; art. 87 ; art. 21 fin : Premier ministre ; art. 85 : champ =
      points 2 et 3 de l'art. 2, exclusion « ports » retirée ; art. 106 et non 98) ; erratum versé à
      doc-prestations-148-2019.md ; registre : `lecture_2026_12_23`.
- [x] TXT-25, tableaux 3 et 4 de 148/2019 : FAIT 2026-12-27 — transcrits en entier (deux lectures indépendantes
      identiques, 135 + 405 cellules), séries au dépôt de sources (PR #24), extraits publiés dans social-contributions
      (@tbl-sc-purchase-cost, @tbl-sc-purchase-instalments), TODO juriste levé. Base du % du tableau 4 non dite par la loi.
      Reste TXT-25 : tableau 1 (maladies professionnelles, liste) et tableau 4 de la loi 79/1975 (hors corpus).
- [x] TXT-25, tableaux 1 et 2 de 148/2019 : FAIT 2026-12-27 — tableau 1 (65 codes, intitulés ; colonne des métiers non
      transcrite) et tableau 2 (336 lignes chiffrées + vue 12 lignes) par deux lectures, écarts tranchés sur l'image ;
      séries egypte-loi-148-2019-tableau1.csv, -tableau2.csv, -tableau2-vue.csv (sources PR #26) ; publiés
      @tbl-sc-occupational-diseases (résumé par groupe), @tbl-sc-sight, règles des notes et partie 3 (ouïe). Reste :
      libellés du tableau 2 non collationnés mot à mot (valeurs seules doublement lues) ; partie 3 lue une fois ;
      fréquences « 125 à 100 » (coquille probable) ; décision du président de l'Autorité (art. 55) toujours à chercher.
- [x] TXT-25, tableau 4 de la loi 79/1975 : FAIT 2026-12-27 — fac-similé du JO de 1975 capturé (manshurat, n° 35
      تابع du 28/8/1975, p. 846), 23 valeurs lues deux fois identiques, série egypte-loi-79-1975-tableau4.csv (sources
      PR #25), publié @tbl-sc-1975-table4. Reste : notes 2-4 remplacées et note 5 ajoutée par la loi 107/1987 (art. 8,
      lu sur reproduction ; texte nouveau introuvable) ; modification ultérieure des valeurs non vérifiée (juriste).
- [x] SOC-26 FAIT 2026-12-27 (roadmap#59 : en-tête 1.1, loi_statistique.etat_vigueur/vigueur ; les `propre:` restants
      — taux de pauvreté, effectifs annoncés — n'ont pas de champ en v1.1, laissés ; check --strict 0/0 avec core 947e6fe).
      Consigne d'origine — SOC-26 / core#307 (reçu de roadmap le 27/12, sans urgence) : fiche données de l'Égypte au schéma
      fiche-donnees/1.1 — reprendre dans les champs facultatifs ce qui était rangé sous `propre` (état de vigueur et
      textes antérieurs, édition sans lignée, clé régionale locale, origine d'un lot, choix indécidable, séries
      liées…), en-tête `schema: fiche-donnees/1.1`, check --strict 0/0 ; petite PR roadmap par worktree
      (roadmap/docs/notes/donnees/egypt/ ; core docs/conventions/fiche-donnees-pays.md).
- [ ] Prestations, reste : décision du calendrier 60→65 ans (art. 41) introuvable ; base des
      pourcentages du tableau 3 ; note 2 du tableau 4 (« 60 ans » pour les sous-tableaux 61-65) ; règlement
      2437/2021 ; origine du plancher de 900 EGP de la traduction.
- [x] Glossaire : +3 entrées provisoires (compte-unique-tresor, impot-additionnel-temporaire,
      droits-douane-ad-valorem), liées ; annexes resynchronisées. Reste : « customs tariff » (pas d'usage en page).
- [x] Rendu rc=0 ; verify-all OK après recapture du golden (4 pages : renumérotation et contenu nouveau).
- [x] Vague 2 (3 sous-agents ; notes doc-developpement, doc-handicap, doc-zones-franches-2026-12-23.md) :
      droit de développement 147/1984 — tbl-development-amendments (12 textes 1986-2026 : 5/1986, 231/1989,
      25/1994, 4/1997, 161/2004, 146/2006, 114/2008 art. 7, 83/2020, 31/2023, 148/2026…) et tbl-development-current,
      lus sur images du JO (manshurat ; 148/2026 sur page du JO publiée par l'ETA) ; loi 148/2026 (JO 30 مكرر (أ),
      28/7/2026) : départ 100 EGP uniforme, point 19 carrières → ciment 35 EGP/t. Handicap — lois 39/1975
      (JO n° 27, 3/7/1975) et 99/2018 (JO 25 مكرر, 23/6/2018) ; règlement 2733/2018 (JO 51 مكرر, 23/12/2018 :
      art. 1-3, 10-13, 54-56, 62-64, 75-76) publiés dans #sec-ct-disability ; clés handicap-aides.json corrigées
      (10/2018 lu sur fac-similé ; hazma-himaya 27/2/2025). Zones franches — #sec-ct-investment, tbl-ct-free-zones :
      72/2017 (JO 21 مكرر (ج), 31/5/2017 : art. 8-12, 41) et 83/2002 (JO 22 مكرر (أ), 5/6/2002 : art. 37-41),
      rédigés « as published ». Registre : sous-liste `textes:` de 147/1984 (10 textes), 5 entrées racine ;
      ancienne entrée « annonce » de 2733/2018 fondue dans la nouvelle ; piliers ramenés au vocabulaire du
      registre (impots → finances, protection_sociale → securite_sociale). Références 277. Rendu rc=0 ;
      verify-all OK (golden recapturé : 3 pages).
- [ ] Vague 2, reste : développement — loi 90/2004 non lue (nœud manshurat 2004 = doublon de 4/1997) ; billets
      d'avion : dernier texte lu 25/1994 (plafonds 150/100), consolidation secondaire 300/150 sans texte trouvé ;
      date d'effet de 83/2020 (points 8 et 17) ; loi 15/2023 (copie secondaire) ; saut de recette 2020/21
      (9,6 → 19,9 Md) NON attribué à 83/2020 (question 7). Handicap — reste du règlement 2733/2018 ; date
      d'effet de la carte (24/3/2019 calculée, non sourcée) ; texte d'origine de l'art. 25 al. 2 de 10/2018 ;
      art. 2-3 de 99/2018. Zones franches — lois modificatives de 72/2017 et 83/2002 (état actuel non établi,
      page « as published ») ; 8/1997 non lue ; règlement d'exécution de 72/2017 ; décision des secteurs A/B ;
      art. 51-55 de 91/2005 ; art. 9 et 12 de 72/2017 lus par OCR seulement.
- [ ] (2026-12-24 : nos lots commités seuls, sources-mena ef244d3, poussé ; entrée Jordanie TOUJOURS invalide, commitée par sa session en 5b9b5f3 : à elle de la corriger) sources-mena : `registre.yml` ne se charge plus par `socle.registre.charger` à cause d'une entrée
      JORDANIE en cours d'édition par une autre session (« Public Expenditure Review and Rationalization » :
      `verifie` sans `verifie_le`) — non touchée ici ; à signaler à la session Jordanie. Registre édité en
      parallèle : vérifier avant tout commit que les deux lots sont présents.

## Passe du 2026-12-24 (vague 3, 3 sous-agents ; notes doc-zones-2, doc-developpement-2-2026-12-24.md, doc-prestations-facsimile-2026-12-23.md § 3e passe)

- [x] PR #8 (guide, passe du 23/12) et socle PR #7 (`ppg-registry-merge --update`) fusionnées le 2026-12-24 ; aucune
      CI sur les PR de ces dépôts (seul le déploiement Pages sur main) : fusion sur contrôles locaux (verify-all ;
      14 tests du socle). sources-mena : lots égyptiens commités seuls (ef244d3, puis passe du 24/12), Maroc et
      Jordanie laissés à leurs sessions.
- [x] Investissement : tableau daté de 7 textes (8/1997 art. 16-17 ; 72/2017 ; 141/2019, JO 30 مكرر (د), 1/8/2019 ;
      160/2023, JO 29 مكرر, 26/7/2023, art. 11 bis 35-55 % de l'impôt payé ; DL 27/2015, art. 38 bis de 83/2002 ;
      règlement 2310/2017) lus sur images ; art. 41 inchangé.
- [x] Droit de développement : billets d'avion 300/150 EGP depuis le 23/5/2004 (loi 90/2004, sur transcription
      de la base de la Cour de cassation, dite telle) ; 83/2020 en vigueur le 22/6/2020 (pts 21-28) ; 153/2018
      (JO 25 مكرر (ي), 28/6/2018) ajoutée ; 15/2023 (transcription) ; 148/2026 ne touche pas le pt 14.
- [x] 148/2019 : tableaux 1 (maladies professionnelles, non transcrit) et 2 (taux d'incapacité, 6 lignes
      publiées) lus ; art. 41 : décision du PM unifiant progressivement l'âge à 65 ans « à compter du 1/7/2040 »,
      aucun calendrier dans la loi (phrase du site corrigée).
- [ ] Vague 3, reste : ZES après l'art. 38 bis (règlement de 83/2002, décisions du PM) ; JO 2024-2026 pour
      d'éventuelles lois modificatives de 72/2017 et 83/2002 ; décisions du Conseil des ministres (art. 12,
      art. 11 bis) ; corps du règlement 2310/2017 ; chapitre zones franches de 8/1997 et sa date d'effet ;
      lois 90/2004 et 15/2023 sur image (statut annonce gardé, décision 2026-12-24) ; phrase « 25 % au tourisme »
      d'origine inconnue ; pt 17 taux actuels, reste du barème pt 8 ; lois 16/1991, 231/1996, 169/1998 ; pts 13,
      16, 29-31 ; 148/2019 : base du tableau 3 (règlement 2437/2021 d'abord ; demande à l'Autorité = envoi à un
      tiers, soumis à accord), note 2 du tableau 4 (« soixante ans » littéral ou coquille), décision d'application
      de l'art. 41 introuvable (Al-Watan 26/4/2026 : 61 ans en 2032 … 65 en 2040, sources anonymes) ; art. 52 et
      suivants (renvois aux tableaux 1-2).
- [ ] Art. 51-55 de 91/2005 : note d'une session parallèle (doc-art51-55-91-2005-vague3-2026-12-23.md : art. 51-55
      lus sur image ; plafond d'intérêts 4× → 2× (30/2023) → exception 4× infrastructures (151/2026), couche texte ;
      art. 56 bis de 151/2026 vise les ZES) : à publier dans corporate-tax après relecture sur image de 30/2023 et
      151/2026, et compléments au registre (entrée 91/2005, 30/2023, 151/2026).

## Décisions de l'utilisateur du 2026-12-24

- [ ] (piste humaine, NON poursuivie : décision de l'utilisateur du 24/12 — « ils ne répondront pas, ou trop
      tard ; à garder si un jour j'ai le courage ») Écrire à la NOSI pour connaître la base des pourcentages du
      tableau 3 de la loi 148/2019. Pistes documentaires restantes : règlement 2437/2021.
- [x] Tableau 4 de la loi 148/2019, note 2 : VÉRIFIÉ sur image le 2026-12-24 (JO n° 33 مكرر (أ), p. 151 = PDF
      p. 150) : « لحساب القسط الشهرى تقسم مجموع الأقساط المفروض أداؤها على عدد الأشهر الكاملة بين تاريخ بدء
      السداد وتاريخ بلوغ سن الستين » — le versement mensuel = total des versements dus ÷ nombre de mois complets
      entre le début du paiement et l'âge de SOIXANTE ans. Le texte est littéral et sans réserve pour les
      sous-tableaux 61-65 ; note 1 : fractions d'année comptées pour une année ; note 3 : arrondi à la livre
      supérieure (« إلى أقرب جنيه »). À l'inverse, le tableau 5 (p. 152 : coefficients de calcul de la pension, âges
      légaux 60-65) dit en note 1 que les fractions d'année sont négligées. Publication possible comme lecture du
      texte (« the law says sixty »), sans juger d'une coquille ; reste la base du tableau 3.

## Passe du 2026-12-24, vague 4 (3 sous-agents ; notes doc-ct-51-55, doc-developpement-3-2026-12-24.md, doc-prestations-facsimile § 4e passe)

- [x] Corporate tax : section #sec-ct-base « How taxable profit is set » (art. 51-55 de 91/2005 ; plafond d'intérêts
      tbl-ct-interest-cap : 4× 2005, 2× loi 30/2023, exception 4× infrastructures loi 151/2026, relus sur image ; art. 53
      réécrit par 76/2017 ; art. 56 bis : ZES déjà visées en 2015 et 2023).
- [x] Droit de développement : barème complet du pt 8 (153/2018, JO 25 مكرر (ع), p. 4-6) ; 114/2008 art. 7 remplace
      le pt 8/a (et non le pt 17, dont le barème reste celui de 90/2004) ; pts 13 et 16 inchangés depuis 1986 ; pt 29
      (31/2023) ; aucun texte ne crée de pts 30-31.
- [x] 148/2019 : note 2 du tableau 4 publiée (âge de soixante ans, lecture du texte) ; base du tableau 3 établie par
      le formulaire n° 8 du règlement 2437/2021 (salaire d'achat × années × coefficient ; p. 216-217), une cellule
      publiée (40 ans / âge légal 60 : 671 %) ; exemple chiffré calculé retiré (règle des cas types) ; art. 52-55 publiés.
- [ ] Vague 4, reste : régime des ZES après l'art. 38 bis (règlement de 83/2002, décisions du PM) puis JO 2024-2026
      (lois modificatives de 72/2017 et 83/2002) [ordre recommandé par l'agent : ZES puis balayage] ; début
      d'application du plafond 2× par exercice ; décision du PM sur les projets d'infrastructure ; liste des sociétés
      de financement exclues ; art. 50 pts 8-9 et fin de l'art. 56 bis de 151/2026 ; texte consolidé de l'art. 53 ;
      90/2004 et 15/2023 sur image (introuvables sur manshurat et cc.gov.eg) ; grilles complètes des tableaux 3-4 ;
      décision du président de l'Autorité (art. 55 dernier al.).

## Passe du 2026-12-24, vague 5 (2 sous-agents ; notes doc-zes, doc-timbre-2-2026-12-24.md)

- [x] ZES : règlement de la loi 83/2002 = décision du PM 1625/2002 (JO 38 مكرر, 21/9/2002 ; art. 8, 18-19, aucun taux) ;
      art. 38 bis (DL 27/2015) relu : depuis le 24/6/2015, taux général 22,5 % pour les entités constituées ou
      renouvelées sous le régime ; FAQ SCZONE et guide GAFI (secteur A, 50 % sur 7 ans) cités comme déclarations des
      autorités (annonce). Sociétés agréées avant 2015 : deux lectures exposées, aucune tranchée (la session a retiré
      la préférence de l'agent pour « 10 % jusqu'au renouvellement », faute de texte ou de doctrine).
- [x] Timbre : 9 lois modificatives (115/1980, 95/1986, 11/1995, 92/1996, 2/1998, 169/1998, 10/2000, 156/2004,
      138/2019) lues sur images : aucune ne touche les art. 50, 57, 60, 79 (tbl-stamp-other).
- [ ] Vague 5, reste : doctrine de l'Autorité fiscale ou jurisprudence sur l'art. 38 bis pour les sociétés antérieures
      à 2015 ; « système fiscal spécial » des art. 18-19 du règlement 1625/2002 et décisions fiscales de la zone du canal
      de Suez ; modifications du règlement 1625/2002 ; lois 2024-2026 modifiant 72/2017 ou 83/2002 : aucune trouvée
      au 23/12/2026, mais aucun JO de ces années parcouru (manshurat ne répond pas par année) ; listes de secteur A.
- [ ] Pi (outil, hors guide) : une notification « Agent is already processing » au lancement d'un sous-agent est
      FAUSSE : l'agent tourne. Avant de relancer, lire get_subagent_result (deux doublons les 23 et 24/12).

## Passe du 2026-12-24, vague 6 (3 sous-agents + session ; notes doc-energie, doc-transferts, doc-ct-2-2026-12-24.md)

- [x] Subventions, électricité : 160/2022 (report de la grille de 100/2020 au 31/12/2022) et 8/2023 (au 30/6/2023)
      publiées en note (e), d'après des reproductions de presse du texte (statut « reproduction »).
- [x] Logement social : plafonds de revenu de décembre 2026 lus sur deux cahiers des charges du Fonds (portail
      cservices.shmff.gov.eg/shmff-reg rendu par chromium sans tête) : revenus faibles 15 000 / 19 000 EGP par mois
      (minimum 7 000), revenus moyens 25 000 / 30 000 (minimum 15 000) ; ligne « Dec. 2026 » de tbl-housing-ceilings.
- [x] Transferts : date d'application du règlement 2733/2018 (trois mois après le 23/12/2018) ; majoration de 50 %
      de l'exonération personnelle (art. 23 de 10/2018), montants d'exonération en prose (tableau calculé retiré,
      règle des cas types et cliquet « tableaux ») ; 7 clés de presse des paquets 2020-2026.
- [x] IS : calendrier de l'art. 5 de 30/2023 (4× en 2023, 3× en 2024-2027, 2× en 2028) ; art. 50 pts 7 et 10 et
      art. 56 al. 4 de 151/2026 ; filiation de l'art. 53 jusqu'en 2018 ; art. 55 de 2005 sans décision du président.
- [ ] Vague 6, reste — IS : circulaire de l'Autorité sur le calendrier 4/3/2 et sur l'année 2022 ; décision du PM
      sur les projets d'infrastructure (art. 52 al. 2, art. 56 al. 4 de 151/2026 ; JO 2026-2027) ; décision du ministre
      sur les sociétés de financement (presse : 6/6/2020) ; effet de l'art. 56 al. 4 pour les prêts antérieurs ; lois
      modifiant les art. 53 et 55 après 2018 (aucune consolidation officielle).
- [ ] Vague 6, reste — transferts : départ de la majoration (20/2/2018 ou 24/3/2019) ; majoration employeur de 5 %
      non chiffrée ; décision du PM fixant les formulaires (art. 3 de 2733/2018) ; date de délivrance des cartes ;
      décision PM 2183/2020 non lue ; articles bloqués par Cloudflare (almasryalyoum 1937386, elwatannews 4997962 et
      6846541, aljarida 53246) et non cherchés (CNN Arabic 7/2/2024, maspero, amwalalghad 17/4/2025) ; valeurs
      2020-2025 qui en dépendent (1,6 M travailleurs, 5,3 Md ; 35-40 Md de février 2025) non publiées.
- [ ] Vague 6, reste — énergie : fac-similés de 160/2022 et 8/2023 (Waqa'i n° 168 ; numéro de 8/2023 inconnu) ;
      asa.gov.eg parcouru le 2026-12-24 (copie Wayback de la liste : arrêtée en 2016, rien d'utile pour 2023-2026) ;
      342/2023, 146/2024 et les décisions de 2026 toujours introuvables.

## Passe du 2026-12-24, vague 7 (3 juristes + 1 « fantôme » ; notes doc-ct-3, doc-transferts-2, doc-logement-2, doc-juriste-reprise-vague7-2026-12-24.md)

- [x] IS : sociétés hors plafond (art. 52/1 ; décision 126/2006 complétée par 137/2016, affacturage, Waqa'i 74 تابع du
      29/3/2016, lue sur reproduction) ; lois 2019-2026 modifiant 91/2005 (26/2020, 199/2020… ; aucune ne touche les art. 53
      et 55 d'après les textes lus).
- [x] Transferts : premières cartes (presse : 22/7/2019, 500 000 ; 782 211 en avril 2021) ; avis du Conseil d'État 58/1/653
      du 7/9/2021 (majoration 50 %, reproduction, ne date pas le départ) ; aide aux irréguliers 2020 (prolongation,
      1 600 216 travailleurs, 3,2 Md ; totaux 4,3 / 5,3 Md exposés sans conciliation ; PM 2183/2020 non lue) ; 2025 :
      communiqué « six fois par an » contre presse « par mois » (les deux exposés), 35-40 Md (presse) ; paquet de février
      2024 (CNN Arabic : 180 Md, 5,5 Md, 41 Md, 74 Md / 13 M de pensionnés).
- [x] Logement : aucun règlement d'exécution de 93/2018 par le PM (art. 5 de promulgation : décisions du ministre) ;
      décisions 575 et 576/2021 (finances, contrats du Fonds ; reproduction, sans critère ni montant) ; دعم نقدي : presse
      seulement (120 000 → 160 000 le 10/7/2025 ; 15 000-160 000 Skan 8 ; « jusqu'à 180 000 » en 2026) ; initiatives BCE
      2014, 19/12/2019 (8 %, 50 Md) et modification du 4/10/2021 (presse).
- [ ] Vague 7, reste — IS : décision de juin 2020 sur le financement à la consommation (numéro, Waqa'i) ; texte de la
      décision 126/2006 ; circulaire sur le calendrier 4/3/2 et 2022 ; décision du PM (151/2026) ; 10/2019 et 182/2020 sur
      image du JO.
- [ ] Vague 7, reste — transferts : décision PM sur les formulaires de la carte ; texte de 2183/2020 ; décision du Conseil
      des ministres du 17/4/2025 ; circulaire fiscale sur le départ de la majoration ; original de l'avis 58/1/653 (site
      du Conseil d'État) ; périmètres des 4,3 / 5,3 Md ; date 26 ou 27/2/2025 de la conférence ; maspero non cherché ;
      almasryalyoum 1937386 (Cloudflare) ; « حد الإعفاء » 45 000 → 60 000 (presse 2024) à rapprocher du chapitre IR.
- [ ] Vague 7, reste — logement : barème du دعم نقدي par tranche et décisions du conseil du Fonds ; cahiers 2024-2025
      (plafonds 2024 : 10 000/13 000 non confirmés, presse nov. 2024 12 000/15 000 non lue) ; circulaires BCE 19/12/2019
      et 4/10/2021 (cbe.org.eg « Request Rejected ») ; février 2014 et octobre 2025 ; numéro des Waqa'i de 575-576/2021 ;
      shmff.gov.eg (pages d'aide en erreur 500, « 5 000 à 120 000 EGP » non lu) ; clé almasryalyoum 2014 sans entrée au
      registre.
- [ ] Pi (outil, hors guide) — CORRIGE la note de la vague 5 : le 24/12, « Agent is already processing » a donné un
      statut « error » à 0,2 s ET un agent bien réel, invisible (pas de fichier de sortie, impossible à piloter), qui a
      fait la tâche avec un autre texte (le relais) et écrasé des fragments des autres agents (ct-3, logement-2, rétablis
      par la session). Règle : après ce message, NE PAS relancer ; attendre et surveiller les fichiers du dépôt
      (find -newermt) ; noms de fragments uniques par agent.

## Passe du 2026-12-24, vague 8 (2 juristes ; notes doc-ir-paquet-2024, doc-ct-4-2026-12-24.md)

- [x] IR : « limite d'exonération » 45 000 → 60 000 de la presse de 2024 = deux montants de la loi 7/2024 (tranche à taux
      zéro 40 000, art. 8 ; exonération personnelle 20 000, art. 13/1 ; exposé des motifs sur reproduction) ; somme écrite
      seulement par une association d'experts (indice) ; renvoi depuis cash-transfers.
- [x] IS : loi 182/2020 lue sur l'image du JO (clé loi182-2020-jo, « verifie ») ; 10/2019 relue (art. 58 et 148) ; décision
      126/2006 items 1-2 (titrisation, crédit-bail) sur reproduction.
- [ ] Vague 8, reste : communiqué du ministère des Finances de février 2024 (almasryalyoum 3095009, Cloudflare) ; rapport
      de la commission du Plan et du Budget sur 7/2024 ; image du JO de 7/2024 ; origine des 5 Md EGP ; décision de juin
      2020 (financement à la consommation) et base de l'exclusion du financement immobilier (absent de 126/2006) ; Waqa'i
      de 126/2006 (loi182-2020 n’est plus citée).

## Passe du 2026-12-24, vague 9 (2 juristes ; notes doc-ct-5, doc-transferts-3-2026-12-24.md)

- [x] IS : loi 128/2008 lue sur l'image du JO (n° 25 تابع (أ), p. 8 ; image contrôlée par la session) : l'art. 9 vise les
      bons ET les obligations du Trésor à 20 %, versement dans les 15 jours du mois suivant, impôt déduit de l'impôt sur
      les bénéfices (correction de la page, qui reprenait le texte de 2012 d'après le recueil ETA) ; section 2008, tableau
      de l'art. 58 et chronologie corrigés ; ancienne clé loi128-2008 (note fausse) retirée ; 11/2013 art. 1 relu (19/5/2013,
      art. 58 hors exceptions) ; 157/1981 art. 112 d'origine (32 % ; 40,55 % pétrole). Golden recapturé (titres changés).
- [x] Transferts : règlement 522/2026 lu dans le fac-similé des Waqa'i n° 138 تابع (ب) (copie « لا يعتد بها عند التداول ») :
      54 articles, aucun montant ni barème ; formule renvoyée à décision du ministre (art. 3) ; révision des montants
      (art. 11-12) ; cumul (art. 10) ; cite les art. 8-10 de la loi.
- [ ] Vague 9, reste — IS : DL 101/2012 à relire à l'image (versement « lendemain » des bons, plafond du crédit) ; art. 58
      en 2008 : obligations émises au profit des banques, al. 1 (32 %) ou al. 2 (20 %) ? (le texte ne tranche pas) ; 157/1981 :
      date d'entrée en vigueur, modifications de l'art. 112 (187/1993, 90/1996, 162/1997, 90/2000 ; manshurat 29002, 28649,
      27509), loi 14/1939.
- [ ] Vague 9, reste — transferts : « أيهما أصغر » et numérotation 8-10 / 9-10 : fac-similé du JO n° 14 تابع du 3/4/2025
      (loi 12/2025) ; origine du barème 584/648 ; décret PM de l'art. 14 ; décision ministérielle de la formule ; URL
      d'origine du PDF des Waqa'i 138 (entrée du registre sans url) ; exemplaire officiel ; CM 17/4/2025, conférence 26 ou
      27/2/2025, maspero : non traités.
- [ ] Pi (outil) : un sous-agent juriste a appelé `handoff` (outil hors de sa mission) et réécrit le relais ; si un résumé
      de handoff « Passe IS ct-5 » réapparaît à un /new, l'ignorer.

## Passe du 2026-12-24, vague 10 (2 juristes ; notes doc-ct-6, doc-transferts-4-2026-12-24.md)

- [x] IS : 157/1981 effet année fiscale 1981 (promulgation art. 5) ; art. 112 remplacé par 87/1983 (40 % ; 32 % industrie et
      export ; 40,55 % pétrole ; effet 1983 ; image contrôlée par la session) ; 20/1991 et 187/1993 lues (ne touchent pas
      l'art. 112 ; 187/1993 ajoute 111 bis) ; 90/1996, 162/1997, 90/2000 versées au corpus ; DL 101/2012 art. 58 relu à
      l'image (versements : 32 % au premier jour ouvrable, bons le lendemain, obligations au premier jour ouvrable).
- [x] Transferts : loi 12/2025 lue sur reproduction non officielle (lawyeregypt.net) : « أيهما أصغر » = art. 1 déf. 8 (sens
      non précisé) ; art. 8-10, 12, 14 confirmés ; art. 14 décret du PM, révision triennale ; art. 4 de la promulgation.
- [ ] Vague 10, reste — IS : lois modificatives de 157/1981 entre 1983 et 2005 pas toutes recensées (manshurat 1998-2004 non
      interrogé ; 90/1996, 162/1997, 90/2000 : voir doc-ct-6) : ne pas écrire que l'art. 112 de 1983 reste inchangé jusqu'en
      2005 ; loi 14/1939 non lue.
- [ ] Vague 10, reste — transferts : fac-similé du JO n° 14 تابع du 3/4/2025 (loi 12/2025) TROUVÉ le 2026-12-27 (copie
      électronique, dépôt du SIS, handle 94714) et collationné avec la copie lawhub : identique ; clé `loi12-2025`
      citée à la place de `loi12-2025-pdf-jo-repro` (sources PR #11) ; restent : décret PM de l'art. 14 ; origine de 584/648 ; presse « 9-10 » ; CM 17/4/2025 non traité.

## Passe du 2026-12-24, vague 11 (2 juristes ; notes doc-ct-7, doc-transferts-5-2026-12-24.md)

- [x] IS : recherche manshurat par année 1998-2004 (titres) : seule 90/2000 modifie 157/1981 (déjà lue, pas l'art. 112) ;
      loi 14/1939 lue à l'image (Waqa'i n° 10 غير اعتيادي du 26/1/1939, art. 7 p. 2 : 10 % ; 7 % en 1938-1939, 8 % 1940,
      9 % 1941, 10 % 1942 ; art. 37 p. 5 renvoie à l'art. 7) : consigné en TODO seulement (contrôlé par la session).
- [x] Transferts : loi 12/2025 collationnée sur un PDF des pages typographiées du JO n° 14 تابع (lawhub.info, reproduction ;
      déf. 8 contrôlée à l'image, Gazette p. 5) : aucune différence ; CM du 17/4/2025 (youm7) : rien sur Takāful/Karāma.
- [x] (traité en vague 12) Vague 11, reste — IS : lire 226/1996 (nœud 29407) et la loi de 1993 du nœud 29992 ; loi 19/1942 (nœud 70368, hausse
      du taux) et lignée 1942-1981 ; date d'effet du livre II de 14/1939 ; recherche plein texte des lois 1984-2004 (titres
      sans « impôt ») : l'absence de remplacement de l'art. 112 reste « non trouvée », pas établie. Phrase de prose sur le
      régime de 1939 possible après lecture de l'art. 37 par la session.
- [x] (traité en vague 12, sauf fac-similé, décret art. 14 et cabinet.gov.eg reportés ci-dessous) Vague 11, reste — transferts : fac-similé officiel du JO n° 14 تابع toujours introuvable ; pp. 6 et 14+ du PDF lawhub
      (art. 2, 16 et suivants) non lues ; décret du PM de l'art. 14 ; prolongation de la hausse de 400 EGP (masrawy 2955381,
      maspero 935304, 10/3/2026) à lire ; communiqué cabinet.gov.eg (TLS, tâche Humain).

## Passe du 2026-12-24, vague 12 (2 juristes ; notes doc-ct-8, doc-transferts-6-2026-12-24.md)

- [x] IS : 226/1996 (art. 22) et 1/1993 (art. 33 pt 6) lues à l'image : ne touchent pas l'art. 112 ; loi 19/1942 (Waqa'i
      n° 109 du 11/6/1942) : taux des art. 7, 15 et 37 de 14/1939 porté à 12 % dès le 1/1/1942 ; 14/1939 art. 30 (livre II
      dû dès le 1/9/1938). Paragraphe « Before 1981 » ajouté (contrôlé à l'image par la session).
- [x] Transferts : loi 12/2025, PDF lawhub (reproduction) lu pour art. 2-6 et 16-43 ; paragraphe ajouté (contrôlé sur
      la couche texte par la session : amende de l'art. 43 corrigée, 2 000 et non 1 000 EGP ; condition de non-remboursement
      après mise en demeure de 60 jours ajoutée). Prolongation de deux mois de la hausse de 400 EGP (Masrawy 10/3/2026,
      annonce) : phrase ajoutée.
- [ ] Vague 12, reste — IS : lignée des taux 1942-1981 (lois postérieures à 19/1942) ; art. 15 de 14/1939 ; lois modifiant
      l'art. 112 en 1984-2005 (plein texte ; « non trouvé ») ; meilleure image du JO n° 109 de 1942 (n° de page illisible).
- [ ] Vague 12, reste — transferts : communiqué du Conseil des ministres sur la hausse de 400 EGP (instrument, dates, coût ;
      cabinet.gov.eg = tâche Humain) ; cairo24 2385815/2390135 à lire ; maspero 935304 (404) ; fac-similé officiel du JO
      n° 14 تابع ; décret du PM de l'art. 14 ; sens de « أيهما أصغر » ; décisions 584/648.

## Passe du 2026-12-24, vague 13 (2 juristes ; notes doc-ct-9, doc-transferts-7-2026-12-24.md)

- [x] Vague 13 contrôlée et livrée (2026-12-24 ; sources-mena 2a718b5). IS : 174/1951 art. 1 relu à l'image à 300 dpi
      (« ١٦ ٪ », signe % abîmé ; JO n° 96 du 20/10/1951, p. 2) ; 155/1950 relue (surtaxe 10 % pour les conseils municipaux
      et ruraux, art. 1 ; exception d'Alexandrie, art. 3, ajoutée à la page). Transferts : 2e versement « commencé » le
      18/3/2026 (cairo24), 3e attendu fin avril (Al-Watan), relus dans le HTML ; coût 4 + 8 Md EGP et « avril-mai »
      RETIRÉS de la page (Al-Qaheratimes seul, site faible ; entrée gardée au registre, non citée) ; instrument indécidable.
- [ ] Vague 13, reste — IS : 146/1950 (nœud manshurat 34506, sans PDF), 102/1958, 78/1973, 46/1978 ; taux à la veille de
      157/1981 ; art. 15 de 14/1939. Transferts : (communiqué du CM fév.-mars 2026 : FAIT, voir ci-dessous) ; dates des 1er et 4e versements.
- [x] Communiqués du Conseil des ministres sur Takāful et Karāma (2026-12-24 ; sources-mena 615fb53) : 8 pages cabinet.gov.eg
      lues par le Firefox dédié (copie du profil, le profil étant resté ouvert) : News 68685 (20/9/2023, +15 %, budget ~36 Md),
      Meeting 11772 (séance n° 276 du 8/2/2024 : +15 %, 5,5 Md, 41 Md en 2024/25), 78727 (27/2/2025, page directe), 80868
      (19/3/2025 : +25 %, ~16 Md jusqu'à juin 2026), 84966 et 84967 (15/2/2026 : 400 EGP × 2 pour 5,2 M de ménages, 4 Md ;
      cartes 8 Md ; total 40,3 Md), 85066 et 85071 (10/3/2026 : prolongation de deux mois jusqu'à l'Aïd al-Adha). Page
      cash-transfers (liste des hausses, tableau des paquets + ligne fév. 2026, paragraphe 2026) ; golden recapturé (ligne de
      tableau). Reste : aucun numéro d'acte dans ces communiqués (instrument indécidable sans les Waqā'i‘) ; communiqué
      d'octobre 2023 non trouvé au-delà de celui du 20/9 ; Meeting 10725 (8/3/2023, séance n° 232) lu, non cité (pas de taux).
      Méthode de recherche par numéro : sonde des News/Details par date (≈ 300 numéros par mois en 2025-2026).
- [ ] IS, lignée des taux 1950-1981 (2026-12-24, suite de « vague 13, reste ») : 102/1958 LU sur reproduction (laweg.net,
      JO n° 21 du 31/7/1958) : règle de l'année de base pour les petits contribuables (art. 55 à 55 مكررا (2) de 14/1939), pas de
      taux → hors lignée. 78/1973 : modifie l'art. 32 (opérations immobilières), d'après un arrêt cité par laweg → hors
      lignée. 46/1978 (« تحقيق العدالة الضريبية », 57 art.) : texte sur eastlaws (articlesT/349, injoignable d'ici) et laweg
      (non localisé) ; à lire pour le taux à la veille de 157/1981. 146/1950 : nœud manshurat 34506 toujours sans PDF.
      Firefox dédié : profil resté ouvert (fenêtre de l'essai laalaws) → travailler sur une copie (PROFIL=… firefox_vpn.py).
      2026-12-23 (relance) : 46/1978 retentée — eastlaws : DNS non résolu (curl_cffi) ; Wayback : aucune copie ; archive.ph :
      CAPTCHA. Seules sources trouvées : arrêts (laweg, aldhshan) et un manuel universitaire (du.edu.eg) → secondaires, non
      citables pour un taux. Indécidable d'ici sans le JO de 1978.

## Tâches qui demandent un navigateur (essayées le 2026-12-24 ; reste pour l'humain)

Essayé d'ici : chromium sans tête (`chromium-browser --headless=new --dump-dom`), curl sans vérification TLS.
**Carte des accès et démarches classées par coût/bénéfice : `docs/notes/acces-sources.md`** (2026-12-24 : curl_cffi
`impersonate=chrome` passe le Cloudflare d'almasryalyoum et d'elwatannews ; Wayback a des copies d'almasryalyoum
1937386, 3261255 et d'elwatannews 6846541 ; laalaws (désormais alamiria-ai.laalaws.com) et eastlaws : Turnstile ;
cabinet.gov.eg : connexion coupée même avec curl_cffi, filtrage d'IP probable — la tâche Humain risque d'échouer
aussi depuis la même connexion).
- [x] FAIT 2026-12-24 (sources-mena 5f3957f : recuperer.py + CAPTURER_REPLI ; socle PR #44 : ppg-recover ; presse capturée)
      Rang 1-2 de acces-sources.md : curl_cffi et chaîne de repli (direct → curl_cffi → Wayback → archive.today)
      dans la capture (sources-mena, ou socle si générique), puis capturer les 5 articles de presse ci-dessous.

- [x] Portails du logement social (cservices.shmff.gov.eg/shmff-reg, assign.newcities.gov.eg) : rendus sans tête ;
      deux cahiers des charges de décembre 2026 récupérés et publiés (voir vague 6). Le texte de la décision 4/35/2026
      et les montants du دعم نقدي n'y figurent pas.
- [x] alamiria.com : joignable avec `curl -k` (certificat auto-signé : c'était la cause de « injoignable ») ; les
      pages TashTxt donnent le texte intégral, mais l'accueil ne liste que les dernières décisions et les archives
      (Sec/Archive.aspx) exigent un compte.
- [x] Essai laalaws (2026-12-24) : Turnstile franchi, puis page de connexion ; les conditions d'utilisation (clause 15)
      interdisent l'extraction par outils automatiques ou IA → pilotage exclu. DÉCISION de l'humain (2026-12-24) : on abandonne
      ce portail (option B). Les barèmes de l'énergie restent sourcés par la presse ou marqués « annonce ».
- [x] ABANDONNÉ (décision de l'humain, 2026-12-24) — « بوابة التشريعات » (alamiria.laalaws.com/ETash/TashSrch.aspx) : défi Cloudflare, peut-être un
      compte. À chercher, dans un navigateur ordinaire : décisions du ministre du Pétrole 139, 339, 581/2022 et
      140/2023 ; butane 3001/2024, 3752/2025 et 3945/2026 ; électricité 342/2023, 146/2024, 160/2022, 8/2023 et les
      décisions tarifaires d'avril et d'août 2026 ; décision du PM sur les projets d'infrastructure (151/2026) ;
      décision 4/35/2026 du Fonds du logement social (si publiée). Rapporter l'URL TashTxt de chaque texte : la
      session le capture ensuite avec `curl -k`.
- [x] FAIT 2026-12-24 (pages enregistrées par l'humain, VPN Firefox sortie États-Unis ; corpus + registre + réf.
      cabinet-paquet-social-2017-05, cabinet-uhi-bilan-2022-10 ; 5961 = réunion n° 75 du 29/5/2017, non 2016 : hausse
      Takāful/Karāma ≤ 100 EGP ≈ 30 %, 1,7 M de cas → cash-transfers ; coût loi IR 2017 ≈ 7 Md → income-tax ; 36370 =
      bilan UHI 31/10/2022, 5 M d'inscrits → social-contributions). asa.gov.eg : FAIT le 2026-12-24 — la page Page.aspx?id=5_534 n'existe
      plus sur le site refondu ; sa copie Wayback (6/5/2026) s'arrête en 2016 : ni 342/2023, ni 146/2024, ni 2026 (voir « vague 6, reste »). Ancien libellé : cabinet.gov.eg (News/Details/5961, hausse Takāful 2016 ; 36370, assurance santé) et asa.gov.eg :
      la connexion TLS échoue d'ici (SSL_ERROR_SYSCALL, sans doute un filtrage géographique) ; Wayback hors ligne le
      24/12. Ouvrir les pages et enregistrer le HTML ou un PDF.
- [x] ~~**Humain** — articles de presse derrière Cloudflare~~ : fait sans l'humain le 2026-12-24 par la chaîne de repli
      (`CAPTURER_REPLI=oui scripts/capturer.sh …`, sources-mena e93320f) : almasryalyoum 1937386 (cash-transfers, début des
      versements le 13/4/2020, 1,5 M) et 3261255 (subsidies, TODO 2024 : annonce prospective, rien publié), aljarida 53246
      (cash-transfers, paquet de février 2024) ; elwatannews 4997962 et 6846541 étaient déjà au corpus (23/12).
- [ ] Clos (accès refusé, décision de l'humain du 2026-12-11) : dépôt DSpace de la Middle East Library for Economic
      Services (Waqa'i 2021-2022, JO 2024, JO 28 تابع 2023, 52 تابع (ب) 2025) — abonnement requis.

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
      **2026-12-16 : piste close (indécidable en ligne).** (1) Page « قوانين تسعير منتجات البترول »
      du ministère du Pétrole (petroleum.gov.eg/ar-eg/investment/rules-decisions/Pages/pricing-rules.aspx) :
      14 PDF, de 1795/2008 à 1435/2017, rien après 2017. (2) Wayback, CDX de
      alamiria.com/Sec/TashTxt (préfixe, 2021-2024) : 3 456 pages, dont 61 capturées de 2022 à juin 2023,
      toutes relevées : aucune décision pétrolière (échantillon d'autres décisions). Captures de
      juillet-décembre 2023 (703) et 2024 non relevées (postérieures aux décisions visées ; débit
      Wayback ~8 pages/min, blocage au-delà). (3) alamiria.com injoignable d'ici ; manshurat : recherche
      interne 403 ; DuckDuckGo : rien, puis captcha. Les quatre décisions restent sourcées par la presse.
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
- [x] 2026-12-16 : grille d'août 2026 sur source officielle : communiqué d'EgyptERA (TN2026.pdf, 1/8/2026,
      capté au corpus, lu sur image) : hausses par tranche (0, 20, 20, 18, 19, 31, 16 pt/kWh) ; ligne
      « from August 2026 » de `tbl-electricite` = 68, 98, 115, 173, 214, 241, 274 (avril + hausses,
      contrôlé sur les factures du communiqué) au lieu des prix de presse (87, 100, 218, 235, 289 :
      contredits) ; notes (a), (f), (h), texte et TODO ; réf. `egyptera-tn-2026-08` ; registre.
      Numéros de 2024 déjà connus (342/2023, 146/2024, rapport EEHC) : la ligne ci-dessous date d'avant.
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
      2026-12-16 : circulaires d'EgyptERA (كتب دورية) 2024 et 2026 relevées par `web.py liens` : titres
      (raccordement, licences, incitations, comptage net), aucune grille ni décision tarifaire ;
      fichiers scannés sans couche texte. Menu « القرار الوزاري للتعريفة » : 207/2023 et 100/2020 seulement
      (déjà publiés). Piste close.
      **Lacune (2026-12-11)** : navigateur de l'humain indisponible ; 342/2023 et 146/2024 et les
      grilles 2026 restent non lues en texte officiel.
- [ ] Décomposition de la ligne « contributions aux caisses de retraite » vs versement de
      l'art. 111.
- [x] 2026-12-08 : EGP constants (voir Budget).
- [ ] 2026-12-22, section « Export support, passenger transport and fertilisers »
      (`#sec-sub-export-transport`, note `doc-export-transport.md`) — reports :
      (1) loi 155/2002 : fac-similé du JO n° 24 مكرر (18/6/2002), lois modificatrices, règlement
      d'exécution, statut du fonds ; (2) règlements des programmes de soutien 2016/2019/2024 et taux par
      secteur (Youm7 : 40-70 %, assiette inconnue ; seule la fourchette est publiée) ; (3) budgets
      export 2019/20, 2020/21 (couche texte altérée) et 2023/24 (≈ 28 125 M, تحليلي) à confirmer à
      l'image ; (4) protocole Finances–Transports–Développement local (coût standard) et décision du
      Conseil des ministres « 1/20/12/13 » ; ouvrir une fiche RECHERCHE ; (5) décisions officielles des
      tarifs du métro, du rail et du CTA (JO n° 70 تابع du 30/3/2026, décision 4691/2026, tarifs non
      publiés) ; (6) pic de دعم المزارعين en 2024/25 (3 198 M) par le compte définitif ; (7) prix
      officiel des engrais (269/290 EGP, presse) ; (8) parts de la dépense de l'État et du PIB des
      lignes export/transport ; série catalog `eg_ch4_passenger_transport_detail` ; (9) glossaire :
      export development fund, export promotion subsidy, export arrears, immediate cash payment
      initiative, passenger transport subsidy, uneconomic railway lines, concessions, student passes,
      farmers' subsidy (ancres `#g-…` non créées). Montants vérifiés à l'image : بيان 2026/27 pp. 127,
      129, 131, 132, 139 ; بيان 2025/26 p. 25 ; بيان 2024/25 p. 37 ; بيان 2022/23 p. 105.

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
      2026-12-27 (note tk-budget-ligne-2026-12-27.md) : INDÉCIDABLE sur le corpus (comptes définitifs, البيان التحليلي, lois
      de budget : 0 occurrence) ; seul indice : ختامى موازنة البرامج والأداء 2023/24 (Wayback 20250725150845 de
      assets.mof.gov.eg/files/8704b4b0-…pdf), p. 35, matrice « genre » : 12 125,7 M (part femmes, pas le total). Reste :
      budget-programme ختامى des autres exercices ; comptes définitifs détaillés 2022/23-2024/25 ; rapports de l'ASA.
      2026-12-27 (note tk-budget-programme-2026-12-27.md) : DÉCIDÉ pour 2023/24 — budget citoyen 2024/25 (MF), p. 31 :
      T&K réalisé 32 499,0 M (somme des 12 mois refaite), ضمان 1 574,9 M ; capturé (sources PR #20), registre verifie, publié
      (cash-transfers). Reste : budgets citoyens 2022/23, 2023/24 (ar), 2025/26 (réalisé de l'exercice précédent) ;
      2026/27 prévu 55,2 Md inclut تكافؤ الفرص ; écart 34 073,9 vs 35 337 (البيان المالي, tableau 7) non expliqué.
      2026-12-27 (note tk-budgets-citoyens-2026-12-27.md) : éditions 2018/19-2022/23 (Wayback) = prévu, aucune ligne T&K
      réalisée en couche texte (tableaux non tous lus sur l'image) ; 2018/19 PDF tronqué ; 2023/24 arabe introuvable ;
      2025/26 non repérée (CDX en panne). Reste : relire sur l'image 2019/20-2022/23 ; trouver l'édition 2025/26 (réalisé 2024/25).
      2026-12-27 (suite) : édition 2025/26 COURTE trouvée (assets.mof.gov.eg, capturée : sources PR #21, registre verifie) :
      prévu 2025/26 seulement (54 Md T&K, p. 15), pas de réalisé 2024/25 ; CDX 2023 : pas d'édition arabe 2023/24 (indécidable).
      Reste : édition LONGUE 2025/26 (page MF citizen-budget-6aaac5d56440ca00082da26c, ?page=2) ; réalisé 2024/25 par le
      الحساب الختامي 2024/25 à sa parution ; relecture sur image 2019/20-2022/23 (faible valeur : budgets votés).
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
      loi 2/2018, communiqués NOSI) ; `ppg-render` sans référence ni renvoi manquant ;
      `ppg-check-jargon` et `ppg-check-model` propres. Index mis à jour.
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
- [x] (réglé au socle, constaté le 2026-12-22 : sans argument, 14 pages contrôlées) Socle : `ppg-check-jargon` sans argument contrôle 0 fichier dans ce dépôt (passer
      `site/*.qmd`) — à corriger dans le socle.
- [x] Monnaie constante (r. 8-9) : FAIT 2026-12-22 [U]. Indice calendaire : IPC urbain CAPMAS en
      année civile, indices publiés 2016-2025 (base 2018/19, ann. 3/1 : bulletins 2019-12 p. 69, 2022 p. 70
      — capturé, capmas-ipc-bulletin-2022-ar.pdf, mois non lu —, 2025-12 p. 81) et taux 2011-2025 (p. 95) →
      data/series/ipc-urbain-annee-civile.csv (`series_eg.ipc_civil`, base 2025). Bornes de cotisation →
      data/series/nosi-bornes-salaire-cotisation.csv ; tbl-sc-limits et tbl-sc-pension-bounds passés en
      cellules avec EGP de 2025 (2026 en attente de la moyenne annuelle 2026) ; tabac : paragraphe en page
      TVA (5,25 EGP de 2016 ≈ 20,90 EGP de 2025). Reste : 2026 dès le bulletin de décembre 2026 ;
      indices 2011-2015 en base 2018/19 non publiés (chaîner les taux si besoin, en le signalant).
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
- [x] 2026-12-16 : IR — art. 33 de 91/2005 lu en image (JO p. 23) sur un second fac-similé du
      n° 23 تابع (manshurat.org fichier 21947, 71 images, PDF p. 22 = JO 23 ; capturé :
      corpus/egypte/manshurat-jo-loi-91-2005-ir-ar.pdf). Publié : impot-revenu.qmd § sec-it-calculation
      (puce « Net income » sur le texte de 2005) ; réf. loi91-2005 : numéro du JO ajouté. Registre mis à jour.
- [x] 2026-12-16 : IR — décret-loi 53/2014 lu en image (JO n° 26 مكرر (أ) du 30/6/2014, p. 2-15 ;
      scan ETA law_no.53-2014.pdf capturé : corpus/egypte/eta-dl-53-2014-ir-ar.pdf). Publié :
      impot-revenu.qmd (art. 13 dernier alinéa : 15 % ou 10 000 EGP « le moindre » ; art. 31/3-4
      abrogés ; dividendes 10 %/5 % et plus-values 10 % (art. 29 bis, 46 bis à 46 bis 5) ; ligne
      de chronologie r-ir-2014b) ; réf. dl53-2014. Constat : 53/2014 ne touche ni l'art. 33 ni
      l'art. 31/6 (contrairement à la consolidation WIPO) ; registre corrigé.
- [x] 2026-12-16 : IR — décret-loi 96/2015 lu en image (JO n° 34 (تابع) du 20/8/2015, p. 3-6 ;
      PDF de composition ETA à filigrane, capturé corpus/egypte/eta-dl-96-2015-ir-ar.pdf ; même
      nature que 66/2017 → statut à confirmer avec les autres). Publié : barème 2015 (colonne ajoutée
      à tbl-it-2011-2013), sociétés 22,5 %, impôt temporaire ramené à un an, suspension des
      plus-values cotées ; chronologie r-ir-2015 renseignée ; description de 2017 CORRIGÉE (82/2017
      garde les taux de 2015, seule la tranche exonérée passe de 6 500 à 7 200) ; réf. dl96-2015.
- [x] 2026-12-16 : IR — loi 6/2025 (régime des entreprises ≤ 20 M EGP) lue en couche texte NFKC
      (JO n° 6 مكرر (و) du 12/2/2025, p. 8-12 ; PDF ETA doPDF comme 149/151/2026, capturé
      corpus/egypte/eta-loi-6-2025-regime-simplifie-ar.pdf ; en vigueur le 1/3/2025). Publié :
      impot-revenu.qmd § sec-it-small-firms (conditions, exclusions, tbl-it-small-firms 0,4-1,5 %,
      dépassement de 20 %, exonérations art. 7-9, facilités art. 11-13, abrogation d'art. de
      152/2020) ; réf. loi6-2025. TVA (art. 12 : déclaration trimestrielle) reliée dans tva.qmd (après art. 30). Reste : contenu des art.
      abrogés de 152/2020 non lu ; arrêté 420/2025 (formulaires) non cité.
- [x] 2026-12-16 : IR — loi 11/2013, art. 2-6, lus en image (JO n° 20 مكرر du 18/5/2013, p. 3, 4,
      7, 8 ; PDF de composition ETA, capturé corpus/egypte/eta-loi-11-2013-ir-ar.pdf ; statut à
      confirmer avec 66/2017 et 96/2015). Publié impot-revenu.qmd : art. 24/6 ajouté (coûts de
      financement des revenus exonérés), art. 31/6 plafonné (50 %, 50 000 EGP), art. 36/5 réécrit
      (50 000 EGP, plus de condition d'exercice seul), art. 42 réécrit en 2013 (hors villages,
      trente jours) — CORRECTION : la page attribuait ces deux points de l'art. 42 à 158/2018.
      Reste : 11/2013 réécrit aussi les art. 11 (FAIT 2026-12-16, publié : 10 % sur les sommes reçues
      par les RÉSIDENTS hors employeur principal, retenue versée dans les 15 premiers jours du mois ;
      les non-résidents n'y figurent plus — la note « non-résidents » était erronée),
      72, 73, 86 (FAIT 2026-12-16 : JO p. 6 lue sur image, non touchés par 30/2023 ; publiés,
      paragraphe « Withholding and collection on account » ; vérifier leur maintien au JO de
      206/2020 : FAIT, art. 4 lu au JO n° 42 مكرر (ج) du 19/10/2020 p. 3, PDF de composition ETA
      capturé corpus/egypte/eta-loi-206-2020-procedures-ar.pdf : 72, 73, 86 maintenus ; 82 abrogé ;
      135 abrogé sauf al. 3 ; publié, réf. loi206-2020) ; 82/2-3, 87 bis, 133/4, 135 lus (JO p. 6-7)
      non publiés — al. 3 de 135 : FAIT le 2026-12-16 (amende de 25 % ; alinéas comptés hors points de
      la liste ; consolidation Andersen concordante ; publié) ; art. 135 bis et 92 bis : ajoutés par le décret-loi 53/2014, art. 3 (JO p. 13-14, lus sur image), non abrogés par 206/2020 (art. 4, JO p. 3 relue ; 92 bis est dans la partie 3 du livre 6, pas dans le chapitre 6 abrogé), publiés le 2026-12-16 ; origine des art. 59 bis à 59 bis (3) : FAIT 2026-12-16 — ajoutés par le décret-loi 101/2012, art. 3 (JO n° 49 تابع (أ) du 6/12/2012, p. 10-11, système d'ajout ≤ 5 %), en vigueur le 1/6/2013 (loi 11/2013, art. 1, JO p. 2), réécrits en obligation de notification par 53/2014, art. 1 (JO p. 5), 59 bis (3) abrogé (art. 4) ; 53/2014, art. 1 réécrit aussi 72, 73, 86, 135 et 138/1/a (JO p. 5-7, lus sur image) : le paragraphe « Withholding » cite désormais les versions 2014 (les versions 2013 citées auparavant étaient périmées) ; 87 bis ajouté par 101/2012, art. 3 (JO p. 12 : 10/20/30 %), remplacé par 11/2013 dès l'entrée en vigueur du décret-loi ; publiés ; art. 87 bis : versions 11/2013 (5/15/40 %) et 26/2020 (20/40 %, JO p. 11-12 lue) publiées le 2026-12-16 ; 87 bis existait-il avant 2013 (11/2013 « remplace ») — décret-loi 101/2012 ? ; 87 bis non cité par 206/2020 ; 53 (fusions,
      hors champ de la page) et 94 al. 2 non publiés ; texte abrogeant
      l'art. 36/1 inconnu (11/2013 ne le touche pas).
- [x] 2026-12-16 : IR décret-loi 17/2015 (JO n° 11 (تابع) du 12/3/2015, p. 6-33, scan ETA
      https://eta.gov.eg/sites/default/files/2026-03/law.no_.17.of_.2015.pdf trouvé via drhisham.org,
      capturé corpus/egypte/eta-loi-17-2015-ir-ar.pdf, sha 4e7f94db) : art. 6 (art. 27, 30 % sur
      demande, livres réguliers) lu sur image JO p. 32-33 et publié (impot-revenu.qmd, réf. dl17-2015) ;
      en vigueur 13/3/2015. Non publié : art. 7 (art. 53 al. 2 points 4-5, restructurations par
      acquisition ≥ 33 % contre actions ; points abrogés par 53/2014 puis réintroduits), art. 8
      (abrogations dans la loi 8/1997 sur l'investissement).
- [x] 2026-12-16 : IR loi 158/2018 (JO n° 29 مكرر (هـ) du 25/7/2018, p. 3-4, scan ETA
      https://www.eta.gov.eg/sites/default/files/2024-03/law_no.158-2018.pdf trouvé via drhisham.org,
      capturé corpus/egypte/eta-loi-158-2018-ir-ar.pdf, sha f83460f3) : art. 42 réécrit en entier,
      lu sur image et publié (impot-revenu.qmd, revenus fonciers ; réf. loi158-2018) ; comparé au
      texte de 11/2013 (JO p. 4-5 relue) : trois changements seulement (exclusion de l'héritier
      supprimée, refus d'enregistrement et de raccordement au lieu de la perception par la
      publicité foncière, action en enregistrement irrecevable) ; en vigueur 26/7/2018.
      Registre : entrée loi 158/2018 ajoutée ; note WIPO de 91/2005 corrigée (art. 42 « hors villages,
      30 jours » dès 11/2013).
- [x] 2026-12-16 : IR loi 196/2008 (JO n° 25 مكرر (ج) du 23/6/2008, scan ETA
      https://www.eta.gov.eg/sites/default/files/2026-03/law.no_.196.of_.2008.pdf, capturé
      corpus/egypte/eta-loi-196-2008-impot-foncier-ar.pdf) : art. 2 (abroge art. 38, 40, 43, 44 de
      91/2005), art. 3 (réécrit 37, 39, 45, 46), art. 9 (applicables dès l'exigibilité du nouvel impôt)
      lus sur image et publiés (impot-revenu.qmd, réf. loi196-2008).
- [x] 2026-12-16 : décret-loi 117/2014 (JO n° 33 مكرر (أ) du 17/8/2014, p. 3-7, PDF de composition
      https://michaelnabil.com/wp-content/uploads/2026/09/law117-2014.pdf, capturé
      corpus/egypte/jo-dl-117-2014-impot-foncier-ar.pdf, sha c97cb4bc) : art. 1 (art. 9/1 de 196/2008 :
      impôt exigible dès le 1/7/2013, puis chaque 1er janvier ; première évaluation jusqu'à fin 2018),
      art. 5 (en vigueur le 18/8/2014) lus sur image ; publié (impot-revenu.qmd, réf. dl117-2014, 156 réf.) ;
      registre : entrée après 196/2008. Statut « verifie » sur PDF de composition : même question que 66/2017.
      Non lus/publiés : art. 2 (art. 5, 13, 15/2, 17, 18/1 de la loi sur les immeubles bâtis), hors IR.
- [ ] IR, reste : JO p. 4-5 de 96/2015 (art. 56 bis : non-résidents et personnes morales) : FAIT le 2026-12-16, publié ; 96/2015 art. 1 ne touche pas l'art. 36/1 ; fin de la suspension des
      plus-values (après mai 2017 ?) : loi 76/2017 FAITE le 2026-12-16 (JO n° 24 مكرر (ب) du 19/6/2017, p. 2-5, PDF de composition ETA capturé corpus/egypte/eta-loi-76-2017-ir-ar.pdf, lu sur image : suspension prolongée de trois ans, pas de perception avant le 17/5/2020 ; droit de timbre des art. 83 bis et 83 bis (1) ; publié, réf. loi76-2017, ligne r-ir-2017cg) ; loi 199/2020 FAITE le 2026-12-16 (JO n° 39 مكرر (ز) du 30/9/2020, p. 5-11, PDF de composition ETA capturé corpus/egypte/eta-loi-199-2020-ir-timbre-ar.pdf, lu sur image : dividendes 10 %/5 % cotés, plus-values des résidents 10 % reportées à fin 2021, non-résidents exonérés, remise 17/5-30/9/2020, timbre 1,25 ‰/0,5 ‰ ; publié, réf. loi199-2020, ligne r-ir-2020cg) ; sort de l'impôt sur les plus-values des résidents après fin 2021 FAIT le 2026-12-16 (loi 30/2023, JO p. 9-10, 19-20 lues sur image : aucun report légal trouvé, remise de l'impôt dû de janvier 2022 au 16/6/2023 (art. 4), art. 46 bis 3 al. 1, 46 bis 4, 46 bis 5, 46 bis 7 réécrits, 50 % en introduction pendant deux ans (art. 7) ; publié, ligne r-ir-2023cg ; renvoi à 151/2026 ; RESTE : art. 5 de 30/2023 (intérêts, art. 52/1, ratios 4:1 à 2:1) non publié ; timbre des résidents après 2022 non vérifié) ; RESTE : art. 50/13 de 199/2020 non publié ; doublons de références.py corrigés le 2026-12-16 (loi206-2020 et loi114-2008 en double : entrée réduite et entrée TVA fusionnées) ; art. 53 réécrit par 76/2017 non publié ; statut verifie de 76/2017 (PDF de composition) à trancher avec 66/2017 ; art. 33 : FAIT (version WIPO 2019 = JO de 2005, aucun texte
      modificatif ; art. 31/6 : 11/2013 ; art. 17/1 et 32 réécrits par 53/2014, publiés le 2026-12-16) ; suspension ultérieure des plus-values de 2014 (96/2015 ?,
      non lu) ; art. 24 point 6 : FAIT (11/2013, art. 3) ; art. 36/1 (exonération des établissements d'enseignement publics) : texte abrogatif inconnu — ni
      101/2012 (art. 4 : abroge 136, 50/3-4, 138/ب), ni 11/2013 (art. 1-6), ni 53/2014, relus au JO le 2026-12-16 ;
      26/2020 (art. 8, 13/1 seuls) et 30/2023 (art. 8 lu le 2026-12-16 : abroge 11 et 140-146) non plus ;
      consolidation kanonmisr « 19/10/2020 » garde l'art. 36/1 mais n'intègre pas 11/2013 au point 5
      (peu fiable) ; WIPO 2019 le dit abrogé : INDÉCIDABLE en l'état (prose : « no repealing text
      has been found ») ; 17/2015 relu au JO le 2026-12-16 (art. 1-5 : sociétés, ventes, investissement ; art. 8 n'abroge nommément que des articles de 8/1997) : ne le touche pas ; 82/2017 et 97/2018 : art. 8 seul ; FAIT le 2026-12-16 : abrogé par la loi 114/2008, art. 12 (JO n° 18 مكرر du 5/5/2008, p. 12, scan manshurat lu sur image ; abroge aussi 50/2, même exonération pour les personnes morales ; alinéa ajouté à l'art. 50 : pas de perte reportable née d'une exonération), en vigueur le 5/5/2008 ; publié (puce Exemptions, chronologie r-ir-2008), réf. loi114-2008 ;
      FAIT le 2026-12-16 : 30/2023 art. 8 (abrogation de l'art. 11 au 1/1/2024), art. 72 bis
      (retenue de 10 % à titre d'acompte) et 149 (incitation ≤ 5 %, factures électroniques),
      JO p. 19 et 21 lues sur image, publiés (puce Wages) ; art. 140-146 abrogés : FAIT le 2026-12-16 (Conseil supérieur des impôts, livre 8 ; JO 2005 p. 68-69 ; art. 139 réécrit par 30/2023 art. 1, JO p. 16-17 ; publié, paragraphe « Higher Council of Taxes ») ; autres modifications des art. 23-30 ; art. 29 bis
      (pertes sur titres, abrogé en 2026) ; impôt des sociétés (art. 49 : 20 % en 2005 ; 40 % et
      40,55 % pour Canal, EGPC, BCE, pétrole) : page à créer ? ; population couverte.
- [x] Timbre sur les opérations de bourse après 2021 (2026-12-16) : ni 30/2023 ni 151/2026 ne touchent
      la loi 111/1980 (couche texte relue) ; résidents exonérés dès le 1/1/2022 (art. 5 de 199/2020 ;
      presse CNN arabe du 4/1/2022 concordante) ; loi 153/2026 (JO n° 30 مكرر (أ) du 28/7/2026, p. 21-22,
      PDF ETA doPDF capturé corpus/egypte/eta-loi-153-2026-timbre-ar.pdf, couche texte NFKC) : art. 83 bis
      réécrit (0,5 ‰ acheteur et vendeur, résidents ou non ; 0,25 ‰ le même jour ; teneurs de marché
      exclus), art. 5 de 199/2020 abrogé ; en vigueur le 29/7/2026. Publié (impot-revenu.qmd § sec-it-2026,
      renvoi depuis 199/2020) ; réf. loi153-2026 (159 réf.) ; registre : entrée après 7/2024.
      Reste : art. 83 bis (1) (exonérations ?) après 2020 ; recettes du droit de timbre (845 M EGP
      visés, presse decypha) non sourcées.
- [x] Sous-capitalisation, art. 52/1 (2026-12-16) : 2005 quatre fois les fonds propres (JO 2005 p. 32,
      image) ; 30/2023 art. 1 deux fois (JO p. 14, image) et art. 5 transition 4:1 (2023), 3:1 (2024-2027),
      2:1 (2028) (JO p. 20, image) ; 151/2026 : deux fois, quatre fois pour les projets nationaux
      d'infrastructure (JO p. 13-14, p. 14 sur image). Publié (§ sec-it-2026, puce « Interest paid by
      legal persons »). Reste : 52/1 de 151/2026 — exercice d'application non précisé dans le texte lu.
- [x] 151/2026 art. 6 (2026-12-16, JO p. 18 et rectificatif p. 8 sur image) : abroge 29 bis (le JO
      imprime 39 bis), 46 bis 5, 46 bis 7, 49 bis et l'art. 7 de 30/2023 ; publié. Objets décrits
      (2026-12-16) : 29 bis = imputation des pertes sur titres (déjà publié, 53/2014) ; 49 bis =
      sociétés, 10 % du gain net sur titres cotés (53/2014 JO p. 12 lu sur image ; puce « Legal
      persons » ajoutée) ; objets rappelés dans la phrase d'abrogation de § sec-it-2026.
- [x] 199/2020 art. 3 (art. 50/13) et art. 6 (2026-12-16, JO p. 9-10, relu sur image) : exonération
      des plus-values des règlements de dettes des sociétés du secteur des affaires publiques ou
      détenues à ≥ 51 % par l'État, contre cession de terrains, à proportion de la part de l'État ;
      remise antérieure sans restitution ; publié (fin du paragraphe 199/2020). Art. 53 (76/2017 art. 2, JO
      p. 2-3 relu sur image) : report de l'impôt sur les plus-values de réévaluation en cas de
      changement de forme juridique (fusion, scission, transformation), conditions, publié après
      le paragraphe 76/2017 ; non touché par 30/2023 ni 151/2026 (couche texte).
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
- [x] 2026-12-16 : TVA — règlement 66/2017 (الوقائع المصرية n° 55 تابع (أ) du 7/3/2017, PDF de
      composition publié par ETA, couche texte non décodable, lu sur image JO p. 29-33, 36-41) et
      arrêté 24/2023 (n° 9 تابع (ب) du 11/1/2023, en vigueur le 12/1/2023, lu sur image p. 2, 6-13,
      19) : déduction (art. 26-28, 30), remboursements (art. 35-38 dans leur version 2023 : export,
      crédit, visiteurs étrangers 1 500 EGP, certificat du comptable levé si paiement au système
      électronique). Publié dans tva.qmd (§ calculation, chronologie) ; références arr66-2017,
      arr24-2023 ; registre sources-mena (lignée TVA). NB : rendu = `uv sync --extra site` requis
      (jupyter absent du venv le 2026-12-16).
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
- [x] Loi 3/2017 FAIT le 2026-12-16 : scan du JO (n° 2 مكرر (ب) du 15/1/2017, p. 4-5) publié par le MoF
      (media.mof.gov.eg, capturé corpus/egypte/mof-jo-loi-3-2017-tva-ar.pdf) ; art. 2/2 (40 piastres de
      l'impôt sur les cigarettes affectées à la HIO) publié tva.qmd + ligne r-vat-2017-hi ; réf. loi3-2017.
      Sort après 2/2018 FAIT le 2026-12-16 : loi d'émission de 2/2018 art. 3 (JO p. 5, image) suspend
      3/2017 (et 10/1967, 126/1981, 99/1992, 23/2012, 86/2012, 127/2014, décret 1209/1964) pour les
      assurés à mesure que le nouveau régime s'applique ; publié tva.qmd et cotisations.qmd.
      Reste : portée de cette suspension sur l'affectation des 40 piastres ; unité des 40 piastres ; arrêté du ministre ; art. 1
      (cotisations d'assurance maladie des élèves et enfants : 12 EGP + 15 EGP Trésor) non publié —
      cotisations.qmd ne traite pas l'assurance des élèves (lois 99/1992, 86/2012) : section à créer
      (décision humaine du 2026-12-16 : oui, dans le périmètre ; voir « Décisions du 2026-12-16 »).
- [x] Loi 149/2026 relue le 2026-12-16 (couche texte ; rectificatif sur image) : art. 28 bis (appareils
      médicaux, prorogation ≤ 3 ans ; version 2022 relue JO p. 12-13 : ≤ 1 an, cession interdite 5 ans,
      impôt dû si non utilisé), art. 22 al. 2 point 3 (déduction sur ventes de ces machines ; al. 2 de
      2016 relu JO p. 18), textes des postes 19, 20, 28, 32, 35, 36 : publiés tva.qmd.
      Textes des postes réécrits en 2022 (3/2022 art. 3, JO p. 14-16) et 2025 (157/2025 art. 4, JO p. 5),
      relus sur image le 2026-12-16 : publiés tva.qmd (postes non retouchés depuis ; 57 version 2022
      puis 2025 ; 20 version 2025). Texte de 2016 de ces postes (67/2016 JO p. 47-50, image) : FAIT le 2026-12-16, comparaison publiée tva.qmd (poste 41 : « الداخلى » retiré par 3/2022, JO p. 16 relue sur image, publié ; même page : sérums, vaccins, sang et planning familial du poste 32 ajoutés dès 2022 — la prose les attribuait à tort à 149/2026, corrigé : 149/2026 n'ajoute que les intrants de production des appareils et de la dialyse) ;
      tableau I postes 3, 4, 9 et II poste 7 réécrits par 3/2022 : FAIT le 2026-12-16 (JO 2022 p. 14-15
      et 2016 p. 39, 43, 45 relus sur image ; huiles mélangées et notification, « alimentaires » au
      poste 4, lieux de culte exclus du poste 9, rafraîchisseurs d'air au II-7, titre du tableau, « صنف
      مستحدث » retiré du I-13 ; publié tva.qmd § tableau). FAIT le 2026-12-16 :
      art. 5 al. 4 (transit : 2026 ajoute les services, JO 2016 p. 10) ; 3/2022 art. 1-2 (art. 6, 7, 14, 17,
      27, 31, 32, 50, 67 bis : non-résidents, autoliquidation, zones franches, 20 % versés par les
      administrations, amende) publiés tva.qmd § calcul. FAIT le 2026-12-16 : texte de 2016 des art. 7, 14,
      17, 27, 31, 32, 50 (JO p. 10-27, image) comparé et publié (représentant obligatoire des non-résidents
      en 2016 ; autoliquidation conditionnelle ; art. 14, 31 al. 1 et 50 abrogés par 206/2020 art. 4 puis
      rétablis par 3/2022). Art. 7 de 2022 (JO p. 8) comparé à 2016 (JO p. 11), images : alinéa des biens
      et services fabriqués dans les zones et renvoi au règlement (art. 6 et 7) maintenus, zones économiques
      spéciales ajoutées ; FAIT le 2026-12-16, publié tva.qmd.
- [x] Loi 177/2023 relue sur image le 2026-12-16 (PDF ETA = fichier du corpus, sha 044568b2 ; JO p. 2-5) :
      tranche basse des cigarettes réservée aux usines locales (2023 et 157/2025), importées ≤ borne
      médiane au montant médian ; tabac brut minimum 60 EGP/kg ; notes 1-2 du tabac brut. Publié
      tva.qmd ; réf. loi177-2023 → ETA, p. 2-5.
- [ ] TVA, pistes du 2026-12-16 : loi 177/2023 (tableau : postes 1/أ/2, 1/ب/4, 1/ب/7, 14)
      https://www.eta.gov.eg/sites/default/files/2024-03/vat-law_no.177-2023.pdf ; lawhub.info donne
      des PDF de composition du JO pour les lois récentes (155/2026 : utile pour d'autres textes).
- [ ] TVA, reste : texte des postes d'exonération réécrits (2022, 2025, 2026 : FAIT le
      2026-12-16) ; loi 3/2017 (art. 2 al. 2, JO n° 2 مكرر (ب) du 15/1/2017 ; absente de la page ETA,
      manshurat injoignable le 2026-12-12) ; prélèvement de la loi 2/2018 sur les cigarettes
      (75 piastres + 25 tous les trois ans jusqu'à 150, art. 40, cité en note par la version
      anglaise ETA) ; art. 37 (imputation sur l'impôt du tableau) ; arrêtés sur le seuil de
      500 000 ; règlement 66/2017, art. 26-28 : vérifier qu'aucun arrêté postérieur à 24/2023 ne
      les modifie ; arrêté 329/2017 FAIT le 2026-12-16 (Waqai' n° 255 تابع (ب) du 12/11/2017, lu sur image, art. 16 :
      délais de déclaration ; publié tva.qmd ; état postérieur de l'art. 16 non vérifié) ; arrêté 418/2025 FAIT le 2026-12-16 (Waqai' n° 237 تابع (ج) du
      23/10/2025 par almasdar et dspace ; scan signé ETA ; construction : base 36 % pour les contrats
      antérieurs à 157/2025 ; publié tva.qmd § table ; statut à trancher avec 417/2025 ; date d'effet
      non écrite, pas de ligne de chronologie) ; arrêté 420/2025 lu (formulaires de la loi 6/2025,
      Waqai' n° 237 تابع (د)), au registre, non publié (loi 6/2025 publiée le 2026-12-16, § sec-it-small-firms) ; art. 37 du règlement (six périodes) à rapprocher de 149/2026
      (quatre) : FAIT par l'arrêté 639/2026 (ci-dessous).
- [x] Arrêté 639/2026 FAIT le 2026-12-16 (Waqai' n° 246 تابع (ب) du 5/11/2026, p. 2-6, en vigueur le
      6/11/2026 ; pages recomposées par Law Hub, lien Google Drive de lawhub.info/eg/?p=20365, capturé
      corpus/egypte/lawhub-waqai-arrete-639-2026-reglement-tva-ar.pdf, pages image, lu sur image) : art. 4
      (5 %, lignes de production, pièces au taux général), 8/1 (transit), 28 point 6, 34 bis, 37/1/2 (quatre
      périodes, trois mois pour la loi 6/2025), 78/II/28 (siège de direction et d'activité exonéré, siège
      indépendant de direction taxé, assiette 90 % de la valeur locative), 59 (sachets de nicotine).
      Publié tva.qmd (calcul, taux, poste 28, ligne r-vat-2026-reg) ; réf. arr639-2026 (162 réf.) ;
      registre (entrée après 149/2026). Statut verifie : même nature que 155/2026 (Law Hub), à trancher
      avec les PDF de composition. Suite FAITE le 2026-12-16 (septvicies) : 66/2017 relu sur image (JO
      p. 10, 52-55, 66-67) : art. 4 de 2017 (sans appareils médicaux), art. 59 (رابعًا) = banderoles
      (séquences 1 tabac, 2 alcools ; pas de séquence 3 en 2017), art. 78 (II) définitions du poste 28,
      art. 78 (IV) définition du poste 36 (abrogée) ; publié tva.qmd. Reste (TODO juriste) : texte qui a
      créé la séquence 3 de l'art. 59 (رابعًا) entre 2017 et 2026 (arrêtés modificatifs du règlement non
      tous lus ; le registre ne le signale ni pour 329/2017 ni pour 417/2025 ; 24/2023 y est décrit
      « notamment », à relire). Suite FAITE le 2026-12-16 (undetricies bis) : 639/2026 art. 3 relu (JO
      p. 6, image) : « تضاف للسلع الواردة بالمسلسلين (1)، و(3) » → la séquence 3 existait avant 2026 ;
      24/2023 relu (JO p. 2, 17-18) : art. 59 non touché ; liste ETA des arrêtés modificatifs (drhisham :
      329/2017, 24/2023, 417/2025, 418/2025) : aucun ne touche l'art. 59. INDÉCIDABLE en l'état ; prose
      corrigée (tva.qmd : séquence 3 ajoutée par un texte de 2017-2026, non nommé). Piste : arrêté hors
      liste sur les banderoles (liquides, tabac chauffé, après la loi 13/2020) ; Waqai' 2020-2022.
      FAIT le 2026-12-16 (quatertricies) : arrêté 190/2025 (Waqai' n° 112 تابع du 20/5/2025, p. 2-4,
      en vigueur 21/5/2025 ; pages recomposées Law Hub, capturé corpus/egypte/lawhub-waqai-arrete-190-
      2025-reglement-tva-ar.pdf, lu sur image ; absent de la liste ETA) : crée la séquence 3 (cigarettes
      électroniques jetables, taux général), ajoute tabac chauffé et liquide électronique à la séquence 1,
      réécrit l'art. 37 al. 1 pt 2 (six périodes) et al. 2 (demande électronique). Publié tva.qmd (art. 37,
      art. 59, chronologie r-vat-2025-reg190) ; réf. arr190-2025 (164 réf.) ; registre (entrée avant
      149/2026). Statut verifie de 190/2025 : Law Hub, comme 639/2026 (question en attente).
- [x] TVA, arrêtés modificatifs du règlement hors liste ETA (2026-12-16 quinquatricies) : lus au JO
      (images des Waqai' publiées par mof.gov.eg/ar/legislation ; 125/2021 : fichier de composition
      diffusé par un cabinet ; 249/2023 : manshurat) et versés au corpus : 337/2019 (art. 78 VIII,
      poste 55), 780/2019 et 197/2020 (art. 38 bis : remboursement anticipé de 65 % contre garantie
      bancaire, 28/11/2019-12/1/2023), 125/2021 et 181/2022 (art. 38 : certificat du comptable ;
      factures papier écartées au 1/1/2022 puis 1/7/2022 ; alinéa absent de la version 24/2023, JO
      p. 13 relue), 249/2023 (art. 34 bis al. 2 : engagement certifié par la banque, 18/5/2023).
      Publiés tva.qmd (§ remboursements, § suspension, poste 55, chronologie : r-vat-2019-reg,
      r-vat-2021-reg, r-vat-2023-reg249 ; ligne du 21/5/2025 remise dans l'ordre) ; 6 réf. (170) ;
      registre (9 entrées avant 24/2023) ; patch 22 hunks (check OK) ; contrôles OK.
      Lus, non publiés : 160/2020 (art. 34 II/1 هـ), 343/2020 (art. 62, commission), 594/2020 (art. 75,
      incitations au consommateur). Statut verifie (images MoF) : garder recommandé ; 125/2021 (copie
      d'un cabinet, mais fichier de composition du JO) : question en attente.
- [x] TVA, arrêté 93/2025 (2026-12-16, livrable 55) : page des Waqai' n° 69 تابع du 24/3/2025, p. 3
      (image JPEG d'un cabinet, michaelnabil.com ; capturée corpus/egypte/michaelnabil-waqai-arrete-93-2025-
      reglement-tva-ar.pdf), lue sur image : art. 55 pts 1-2, banderoles 100 piastres (alcools) et 20 piastres
      (tabac) par timbre, en vigueur 25/3/2025 ; 2017 (66/2017 JO p. 50, image) : 50 et 10 piastres. Publié
      tva.qmd (§ banderoles, ligne r-vat-2025-reg93) ; réf. arr93-2025 (171) ; registre ; patch 22 hunks.
      Statut verifie (image d'un cabinet, comme 190/2025 Law Hub) : question en attente, garder recommandé.
- [x] TVA, arrêté 160/2020 (2026-12-16, livrable 56) : art. 28 de la loi (67/2016 JO p. 20, image ; non
      réécrit par les lois de 2017-2026, 157/2025 relue p. 2-6) et art. 34 du règlement (66/2017 JO p. 34-36,
      image ; non touché par 24/2023) lus ; publié tva.qmd (exonération défense et sécurité nationale, après
      art. 27 ; ligne r-vat-2020-reg160) ; réf. arr160-2020 (172) ; registre ; patch 22 hunks.
- [x] TVA, arrêtés 343/2020 et 594/2020 (2026-12-16, livrable 57) : art. 62 (66/2017 JO p. 57-58) et
      art. 75 (JO p. 63) de 2017, art. 56 (67/2016 JO p. 30-31 ; chapitre « إجراءات الطعن » dès l'art. 55,
      JO p. 29) et art. 74 (JO p. 38 : au plus 1 % de la taxe perçue) de la loi, lus sur image. Publié
      tva.qmd (§ calcul, deux paragraphes après l'art. 16 : commissions internes, abrogation du chapitre
      par 206/2020 sauf art. 62 ; incitations ; lignes r-vat-2020-reg343 et r-vat-2020-reg594) ; 2 réf.
      (174) ; registre ; patch 22 hunks (check OK) ; contrôles OK.
- [x] Recours en TVA depuis la loi 206/2020 (2026-12-16, livrable 59) : art. 1 de la loi d'émission (JO p. 2 ;
      IR, TVA, droit de développement, timbre) et art. 55-67 (JO p. 31-39), lus sur image ; publié tva.qmd
      (paragraphe après celui de 343/2020) ; réf. loi206-2020 complétée ; registre ; TODO supprimé.
      Non lus : art. 57 (salaires), 59-60, 62-63 en détail (publiés seulement par renvoi) ; IR : même
      procédure non encore décrite dans impot-revenu.qmd (report possible) → FAIT le 2026-12-16 : chapitre 6
      du livre 6 de 91/2005 (art. 116-126, JO 2005 p. 58-63, scan manshurat, lu sur image) décrit dans
      impot-revenu.qmd (paragraphe « Objections and appeals », avant le Conseil supérieur des impôts), avec
      renvoi à @sec-vat-calculation pour la procédure de 206/2020 ; registre (entrée 206/2020). Reste
      (TODO juriste) : modifications des art. 116-124 entre 2005 et 2020 non vérifiées.
      → FAIT le 2026-12-16 : non modifiés (recueil ETA du 15/8/2018 à jour de 158/2018, p. 211-224 vues sur
      image ; 26/2020 et 199/2020 n'y touchent pas) ; phrase publiée, réf. eta-recueil-2018 ; TODO supprimé.
- [x] Art. 78 (VIII) (337/2019) après 639/2026 (2026-12-16) : 639/2026 p. 6 relue sur image : art. 4 n'abroge que 78 (رابعًا/36) ; art. 1 ne remplace que 78 (ثانيًا/28) → point VIII maintenu ; publié tva.qmd (poste 55).
- [ ] Seuil de 500 000 EGP (2026-12-16) : aucun arrêté trouvé ; 639/2026 ne touche pas l'art. 16 ; un
      seuil de 250 000 EGP au 31/3/2026 n'est affirmé que par un éditeur de logiciel (bse.com.eg), sans
      texte ; Masrawy (21/12/2025) le dit inchangé depuis 2016. Piste : Waqai' de mars 2026.
      2026-12-15 : FAQ de l'ETA (eta.gov.eg/ar/node/1379, non datée) : 500 000, aucun seuil pour tableau,
      distributeurs, importateurs, exportateurs ; nouvelle recherche DuckDuckGo : rien d'autre → tenu pour
      inchangé (indécidable au JO). Art. 16 de 67/2016 relu sur image (JO p. 16) : ventes taxables et
      exonérées, 30 jours, personnes physiques sans activité, importateurs/exportateurs/agents sans seuil,
      al. 3-4 abrogés par 206/2020 → PUBLIÉ tva.qmd (§ calcul) ; registre (entrée 67/2016).
      2026-12-16 (dernière passe, bornée) : DuckDuckGo (ar) : aucune décision du ministre ; communiqué ETA
      du 13/4/2022 (eta.gov.eg/ar/news/altsjyl-aldryby-lmn-lm-tblgh-…) : 500 000 ; le « 250 000 » de 2026 est
      rapporté par felukaa.com et lexcouncil.com au seuil de la FACTURE ÉLECTRONIQUE, pas à la TVA (aucun
      texte vu). Piste close : indécidable sans le Waqai' ; rien à publier. Piste annexe éventuelle : seuil
      de la facture électronique 2026 (décision de l'ETA ?) si le chapitre traite un jour la facturation.
- [ ] Bornes des cigarettes au 5/11/2026 (2026-12-16) : la loi 149/2026 ne touche pas le poste
      1/ب/3 (couche texte relue ; publié : bornes de 2025 en vigueur au 29/7/2026). Presse de novembre
      2026 (Shorouk, Muntada al-Mal, 3/11/2026) : deuxième hausse le 5/11/2026, mais chiffres faux
      (48 EGP en 2025, montants fixes 4/7/7,5) : non citable ; circulaire des douanes 2026 non trouvée.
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
      2026-12-16 (recherche déléguée, 2e passe) : INDÉCIDABLE. Loi 148/2019 art. 46 (copie retapée) renvoie
      au règlement d'exécution, non à un arrêté ; le règlement (copie retapée) répète la règle aux
      art. 60, 201 (entrepreneurs), 231 (pêcheurs), 242 (transport routier) ; tableaux annexes 1-11 sans
      classes de risque (recherche par mots, tableaux non lus un à un). Contrôlé par la session sur la
      couche texte du fac-similé corpus/egypte/manshurat-reglement-ss-148-2019-ar.pdf (286 p., NFKC) :
      « مخاطر » n'apparaît qu'aux PDF p. 49, 124, 136, 139 (règle 0,5 %-1 %), aucun barème ; la page
      (« publish no scale of risk classes ») est juste. Pistes non suivies : circulaires NOSI ; formulaires
      d'adhésion employeur ; barèmes de la loi 79/1975.
- [ ] Cotisations, reste : barème des classes de risque (arrêté de l'Autorité ?) ; date effective
      de la première hausse d'un point (1/1/2027 ?) ; bornes 2021-2026 dans un texte publié ; dates
      de démarrage par gouvernorat (décisions) — 2026-12-16 (recherche déléguée) : aucun acte publié
      fixant une date ; presse seule : Port-Saïd essai 7/2019, lancement 26/11/2019 (uhia.gov.eg,
      Ahram) ; Louxor essai 9/2020 ; Ismaïlia exercice 2022/23 ; Sinaï-Sud 1/1/2024 ; Suez 1/12/2024 ;
      Assouan 1/7/2025 (approbations du Conseil des ministres, Youm7/Almasdar) ; Minya essai 1/6/2026 ;
      Matrouh rien. Décisions du PM de transfert d'actifs (sans date de démarrage ; 4874/2025 : trois
      ans de mise à niveau « à compter de l'entrée » des gouvernorats) : 3954/2023 (JO n° 44 du
      2/11/2023), 4874/2025 (JO n° 52 تابع (ب) du 25/12/2025), 1437/2026 (JO n° 18 مكرر (د)), 1449/2026 ;
      fac-similés à chercher (manshurat). 2026-12-16 (quatertricies) : 4874/2025 : pas sur manshurat
      (DuckDuckGo) ; dspace.id.com.eg (item da44226b…) sert le fascicule n° 52 تابع (ب) mais le fichier
      exige une authentification (401) ; presse : 11 établissements dans 5 gouvernorats (Port-Saïd,
      Ismaïlia, Sinaï-Sud, Suez, Assouan) ; acte de transfert, sans date de démarrage. Pistes : eha.gov.eg, cabinet.gov.eg/News/Details/36370 ; modifications de la loi 2/2018 ; prélèvements
      affectés : art. 40 « autres sources » FAIT le 2026-12-16 (JO p. 35-36 relues sur image,
      liste publiée dans cotisations.qmd, version de 2018). Loi 155/2026 FAITE le 2026-12-16 (JO n° 31
      مكرر (أ) du 2/8/2026, p. 2-3, PDF de composition lawhub capturé) : takafulia = recette fiscale
      perçue par l'ETA, reversée par le Trésor ; non-déductibilité supprimée ; publiée (cotisations.qmd,
      ligne r-sc-2026 ; réf. loi155-2026, 160 réf.). Lois modificatives de 2/2018 (2026-12-16) : loi
      151/2019 (JO n° 34 مكرر (أ) du 25/8/2019 p. 3-5, scan EDA lu sur image : art. 23, achats par
      l'autorité unifiée, en vigueur 26/2/2020) PUBLIÉE (ligne r-sc-2020-uhi, réf. loi151-2019, 163
      réf.) ; taux imprimé « ٠,٠٠٢٥ ٪ » de l'art. 40, 9° publié (JO p. 35). Reste : fac-similé du
      استدراك (JO n° 38 تابع du 20/9/2018 ; lu seulement sur Lexporta) ; confirmer au JO qu'aucune
      autre loi ne modifie 2/2018 (seule source : consolidation alhasswalawfirm) ;
      arrêtés du ministre des Finances pris en application (art. 3, 60 jours).
- [x] Ancres de registre `#r-…` posées à la main : le socle les contrôle désormais (`ppg-check-home --root . --site-dir
      site`, 2026-12-26) ; 3 écarts : `#r-sc-inc-2020`, `-2021`, `-2025` (social-contributions) citent « (press) » sans clé.
- [x] DÉCISION (auteur) : ces 3 lignes (hausses de pensions 371/2020, 260/2021, 325/2025, registre `annonce`, articles
      jamais capturés) n'ont pas de clé. Options : (a) capturer les 3 articles (almasryalyoum 2360134, almasdar 157611,
      amwalalghad 30/6/2020) et créer les références — collecte légère, contraire à la pause ; (b) laisser l'écart
      (texte déjà dit « press ») et ne pas brancher `ppg-check-home` en CI ; (c) retirer les ancres — casse 3 liens.
      Recommandé : (b) jusqu'à la reprise de la collecte, puis (a) ; ensuite brancher `ppg-check-home` en CI.
      TRANCHÉ par l'auteur le 2026-12-26 : (b). Écart laissé ; à la reprise de la collecte, (a) puis CI.
      FAIT le 2026-12-26 (reprise de la collecte) : 371/2020 et 260/2021 LUES AU JO (fac-similés manshurat, JO n° 26 مكرر (أ)
      du 28/6/2020 et n° 24 مكرر (أ) du 22/6/2021 ; 260/2021 par Wayback, manshurat filtrant par moments) : clés
      `president-decision-371-2020`, `president-decision-260-2021`, plafonds 980 et 1 053 EGP (règle de la décision) ;
      325/2025 : article almasdar 157611 capturé (reproduit le texte), clé `almasdar-pensions-2025`, JO non trouvé en ligne.
      `ppg-check-home` branché en CI (bloquant). 139/2022 lue au JO le 2026-12-26 (n° 14 مكرر (هـ) du 11/4/2022, plancher
      120 EGP). FAIT le 2026-12-27 : 325/2025 lue au JO (n° 25 مكرر (د) du 24/6/2025, copie électronique de
      l'Imprimerie nationale déposée au dépôt numérique du SIS, mediadr.sis.gov.eg handle 101138 ; plafond calculé
      2 175 EGP) ; 271/2026 lue sur images du JO n° 25 مكرر (ب) du 24/6/2026 reproduites par al-Dostor (5612217) ;
      clés `president-decision-325-2025`, `-271-2026` ; sources PR #9. Piste : le dépôt du SIS (DSpace, collection
      69244, « دوريات وزارة الصناعة ») verse JO et Waqa'i jusqu'à mai 2026 — source de fac-similés pour d'autres textes.
- [x] 2026-12-22 : section « The benefits of Law No. 148 of 2019 » (`#sec-sc-benefits`, cotisations) :
      ouverture du droit (art. 1, 21, 25, 26), tableau 5 (extrait), bornes de pension 2020-2026
      (calculées : 65 % du plancher, 80 % du plafond), revalorisations 2020-2026 (`tbl-sc-increases`),
      tableau 7 (survivants, relu sur image), prestations au décès, gratification, pension
      complémentaire ; registre replié `r-sc-ben-*`, `r-sc-inc-*`. Source : `doc-prestations-148-2019.md`.
- [ ] Prestations 148/2019 — juriste : relire sur fac-similé les articles lus en traduction seule
      (FAIT le 2026-12-27 pour 21 fin, 22, 24-26, 31 et tableau 6, 32-33, 44, 99, 104-107, 156, 157, 163 : note
      doc-prestations-relecture-jo-2026-12-27.md, 7 corrections versées à la page ; FAIT le 2026-12-27 (2e passe, note
      doc-prestations-relecture-jo-2026-12-27-b.md) pour 35-41, 45-62, 70-93, 94-97, 100-103 : ~19 précisions versées ;
      art. 35 : la hausse est fixée par le président du conseil de l'Autorité sur rapports d'experts (JO p. 35, vérifié
      sur image) — fondement des décisions présidentielles 2020-2026 à lire dans leurs visas ; art. 39 (taux total
      vieillesse-invalidité-décès) contre règlement 2437/2021 art. 59 et 133 (10 % à la charge de l'assuré) : les deux
      dits dans la page ; « one year, renewable » = règlement art. 60 ; facteur de rente (art. 40) : décision du
      président de l'Autorité, non trouvée ; décision de l'art. 55 dernier alinéa : non trouvée ; ~~visas de 325/2025 :
      loi 172/2023~~ FAIT 2026-12-27 : 172/2023 modifie l'art. 112, non l'art. 35 ; la loi 25/2020 (JO 19 تابع du 7/5/2020,
      fac-similé manshurat lu sur image, sources PR #14) réécrit l'art. 35 al. 1-2 (décision du Président, hausse ≥ inflation,
      ≤ 15 %) : page corrigée (note doc-loi-172-2023-art35-2026-12-27.md) ; 8/2024 (et non 9/2024, loi sur les
      allocations de la fonction publique, citée aux visas de 183/2024) modifie l'art. 112 ; tableau 4 de la loi 79/1975 (art. 157 al. 2) à reconstituer ; art. 163 : FAIT 2026-12-27
      (note doc-prestations-163-tableau5-2026-12-27.md : règlement art. 105 III-4 = plancher 900 EGP, art. 106 = une seule fois,
      exclusions, arrêt au retour au travail ; lus sur image p. 76-77, publiés ; positivité = lecture, dite telle) ;
      tableau 5 : FAIT (arithmétique au règlement art. 105, non 6-7 ; triangle sans valeur manquante ; valeurs du guide conformes) ;
      facteur de rente art. 40 : décision 3227/2023, Waqa'i n° 218 du 2/10/2023 (presse ; dépôt SIS sans 2023) ; ~~autorité décisionnaire de l'art. 35~~ (loi 25/2020) ; dispositions de la loi 18/2023 modifiant 148/2019
      (art. 14 → art. 111, 6 % : FAIT 2026-12-27, lu sur l'image du JO, publié) ; règles de pension des lois 79/1975, 108/1976, 50/1978, 112/1980 (antécédent).
- [ ] Prestations 148/2019 — documentaliste/bibliographe : copie officielle de 271/2026 quand le dépôt du SIS
      l'aura versée (lue sur images de presse le 2026-12-27) ; fac-similé de 183/2024 (JO n° 21 مكرر du 25/5/2024 :
      absent de manshurat et du dépôt du SIS, qui saute du 11/5 au 27/6/2024) ; 187/2023 lue au JO le 2026-12-27
      (n° 18 مكرر (ج) du 10/5/2023, fac-similé manshurat, sources PR #10) ;
      décision du PM de l'art. 41 (calendrier 60 → 65, fiche F1-age-65 d'`introuvables.md`) ; recapture
      NOSI 21/3/2022 ; facteur de rente viagère (art. 40).
- [ ] Prestations 148/2019 — données : nombre de pensionnés et pension moyenne (série) ; coût des
      revalorisations en part des dépenses de l'État et du PIB (bornes de pension en monnaie constante : FAIT 2026-12-22).
      2026-12-27 (note pensionnes-serie-2026-12-27.md) : coûts annoncés des hausses 2022-2026 publiés (communiqués NOSI
      2022 recapturé, 2024, 2025 capturés, sources PR #19 ; 2023 = rappel du communiqué 2024). Reste : titulaires et masse
      2024/25-2025/26 (bulletin CAPMAS 2025/26) ; rupture 2018/19 → 2019/20 du tableau 16-4 de l'annuaire (unité) ;
      coûts 2020-2021 (presse seule) ; coût rapporté au PIB : FAIT 2026-12-27 pour 2022-2024 (0,38 / 0,40 / 0,36 %,
      page social-contributions ; pas rapporté aux dépenses de l'État, la hausse étant à la charge de l'Autorité) ; 2025-2026
      quand le PIB 2025/26 paraîtra.
      2026-12-27 (après-midi) : INDÉCIDABLE côté CAPMAS pour l'instant — l'API (capmas.py lister 59 / 166) ne montre ni le
      bulletin « إحصاءات الخدمات الاجتماعية » 2025 (dernière édition 2024 = 2023/24) ni l'annuaire 2026 ; à relancer à leur
      parution. Pistes MF/NOSI déléguées (note pensionnes-2024-25-2026-12-27.md).
      Résultat : INDÉCIDABLE (nosi.gov.eg derrière une connexion ; MF ne donne que la contribution du Trésor, 142 651 M en
      2024/25). Périmètre CAPMAS (5,26 M ; 212 Md) vs NOSI presse (9,5 M dossiers ; 550 Md en 2025/26) non élucidé.
- [x] Prestations 148/2019 — terminologue : glossaire proposé (statutory old age, settlement wage,
      minimum pension, pension increase, early exit, lump-sum compensation, disability allowance,
      end-of-service gratuity, survivors' pension) ; ancres à poser dans la section.
      FAIT 2026-12-27 : 4 entrées réutilisées, 5 créées (provisoire : majoration-annuelle, sortie-anticipee,
      allocation-invalidite, gratification-fin-service, pension-survivants), ancres posées. FAIT 2026-12-27 (PR #82) : termes arabes lus sur l'image du JO (148/2019 p. 24, 60,
      152 ; 25/2020 p. 8), 3 entrées en `valide` ; la sortie anticipée n'a pas de nom dans la loi (cas de l'art. 21-6).
- [ ] Lacunes documentaires : (décret-loi 96/2015 trouvé et lu le 2026-12-16) ; JO
      d'origine de la loi 11/1991 (celui de 91/2005 trouvé le 2026-12-10) ; fin de l'impôt temporaire de 44/2014.
- [x] Glossaire : termes des trois chapitres (contribution wage, table tax, classes) — faits le
      2026-12-10 (salaire-cotisation, tableau-tva, classes-revenu).

## Tableaux bruts (ppg-check-tables, 2026-12-22)

Cliquet tenu sans hausse (8 admis) : `tbl-sc-annuity`, `tbl-sc-nosi-pensions`, `tbl-transport-detail`
passés en séries (`data/series/nosi-annuite-art111.csv`, `nosi-pensions-versees.csv`,
`chapitre4-transport-2026-27.csv`, recopiées de `sources-mena`) avec % de la dépense réalisée et % du
PIB ; six tableaux marqués `.tableau-prose`. Reports :

- [x] Séries `sources-mena` créées sans entrée au registre : rattachées le 2026-12-26 dans le dépôt egypt
      (voir « Sources par pays »).
- [x] `tbl-sc-limits` et `tbl-sc-pension-bounds` : séries en monnaie constante (FAIT 2026-12-22, cliquet consigné).
- [ ] `tbl-ct-rates`, `tbl-ct-bills` (exemptés : comparaison de textes, cellules textuelles) : escalier
      riche des taux (`tableau_valeurs` + `escalier: true`) à envisager.
- [ ] `tbl-stamp-wages-1980`, `tbl-eau` (exemptés) : `figure_escalier` quand le mode d'application des
      tranches (par tranche ou sur le tout) sera établi au texte.
- [ ] `tbl-metro` (exempté : tarifs de presse seulement) : série en monnaie constante si une décision
      publiée est trouvée.
- [ ] Annuité art. 111 : dénominateur = dépense *réalisée* pour un montant *budgété* ; remplacer par
      la dépense du projet de budget ou par l'annuité réalisée (compte définitif) quand disponibles.

## Corrections faites en route

- 2026-12-16 : impot-revenu.qmd, passage des plus-values remis dans l'ordre chronologique
  (art. 56 bis de 96/2015 avant 76/2017 ; art. 53 en paragraphe propre ; « The same law » ambigu
  après 153/2026 → « Law No. 199 of 2020 »). Aucun fait ajouté.
- 2026-12-16 : cotisations.qmd, tableau d'aperçu « January 2018 » → « July 2018 » (entrée en
  vigueur de la loi 2/2018, déjà corrigée dans la chronologie).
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

## Décisions du 2026-12-16 (humain)

- [x] Statuts « verifie » sur PDF de composition, images MoF, Law Hub, image de cabinet (66/2017, 24/2023,
      96/2015, 11/2013, 76/2017, 199/2020, 206/2020, 417/2025, 418/2025, 125/2021, 190/2025, 93/2025,
      639/2026, 155/2026, 337/2019 … 249/2023) : GARDÉS.
- [x] Décision PM 2703/2023 : RÉTROGRADÉE en « reproduction » au registre (texte lu sur mksegypt, pas sur
      le fac-similé du JO). La page takaful-karama.qmd le disait déjà (« text read on a reproduction ») et
      recoupe les montants par l'ICR de la Banque mondiale : pas de changement de page.
- [x] Assurance maladie des élèves : FAIT le 2026-12-16. Loi 99/1992 (JO n° 31 تابع du 30/7/1992, p. 3-9)
      et décret-loi 86/2012 (JO n° 35 مكرر (ب) du 2/9/2012, p. 3-5), scans manshurat capturés
      (sources-mena/corpus/egypte/manshurat-jo-loi-99-1992-assurance-eleves-ar.pdf,
      manshurat-jo-dl-86-2012-assurance-enfants-ar.pdf), lus sur image ; 3/2017 art. 1 relu (JO p. 4-5).
      Publié : cotisations.qmd § sec-sc-students (tbl-sc-students ; chronologie r-sc-1992, r-sc-2012,
      r-sc-2017 ; titre 1992-2026) ; réf. loi99-1992, dl86-2012 (176) ; registre (nouvelle entrée après
      loi 2/2018). Reste (TODO juriste) : sort du droit de 10 piastres par 20 cigarettes (art. 3 و de
      99/1992) ; décisions du PM modifiant les cotisations après 2017 ; arrêtés d'étapes (art. 2).
      → 2026-12-16 (juriste + session) : art. 3 (و) relu (JO p. 5 : perception par arrêté du ministre des
      Finances « en accord avec le ministre de la Santé ») ; arrêté 125/2015 (Waqai' n° 44 تابع du
      24/2/2015, p. 2, fac-similé manshurat, image) : vise l'arrêté de perception 290/1992 et retire
      l'arrêté 120/2015 du 23/2/2015 → publié (cotisations.qmd), réf. arr125-2015 (178). Sort du droit
      après 2016-2018 : INDÉCIDABLE (aucun texte officiel). Reste : JO de 290/1992 (Lexporta seul) ;
      décision 369/2022 (40 piastres de TVA, presse seule) ; circulaire douanière 47/2024 (125 piastres,
      assurance santé universelle) non lue.
      → 2026-12-16 (dernière passe, DuckDuckGo) : 290/1992 toujours Lexporta seul (manshurat : 403 en
      recherche) ; aucune décision du PM modifiant les cotisations des élèves après 2017 (presse : seule une
      décision de l'Autorité de régulation financière, février 2026, sur le fonds d'assurance des élèves —
      autre dispositif, non suivi). Pistes CLOSES (indécidables) ; ne rouvrir que sur un fac-similé.

## Reports du socle (20/12/2026, session policy-lab-deploy ; détail : socle-socio-fiscal/docs/notes/backlog.md, D3 et D12)

- [x] (constaté le 2026-12-23 : `tests/test_comptes_nationaux_eg.py` suivi) Ajouter un `tests/` minimal (au moins un `tests/test_*.py` avec une fonction de test) : `ppg-doctor` passera ce contrôle en `fail` (D12 b).
- [x] (2026-12-23 : exception gardée — `.claude/` ne contient ici aucun agent engendré, seulement le relais `reprise.md`, un patch ancien et `settings.local.json`, tous locaux ; à revoir si `ppg-agents` écrit un jour `.claude/agents/` dans ce dépôt) `.gitignore` : la ligne `/.claude/` a été retirée du gabarit du socle (les variantes `.claude/agents/` engendrées par `ppg-agents` sont suivies dans CI, ML, SN, TN). La retirer ici aussi et commiter `.claude/agents/` (garder `.claude/settings.local.json` ignoré), ou dire pourquoi ce guide fait exception.

## Reversé du backlog du socle (D20, 20/12/2026 ; source : socle-socio-fiscal/docs/notes/a-reverser-aux-guides-2026-12-20.md)

#### 5. `series_eg` au lieu des modules du socle (reste d'un point du backlog du socle) — cible `docs/notes/backlog.md`


- [x] FAIT le 2026-12-25 : `series_eg` calcule la monnaie constante par `ppg_core.constant_currency`
  (`link_index` backward pour le raccord de l'IPC base janvier 2010 ; `to_constant_frame` pour `en_constants` et
  les bornes en EGP de 2025) ; sorties des 23 fonctions identiques avant/après. `denominateurs` du socle est un
  contrôleur de registre, pas une API de calcul : `_pct` et `en_part_du_pib` restent (simples divisions).
  Entrée d'origine : « Utiliser `socle.monnaie_constante` (ou `socle.constant_currency`) et `socle.denominateurs`
  au lieu de `series_eg` ; `series_eg` est lu par 5 qmd (A4, 20/12 ; inventaire lot C5) ». Recoupe D13 et D19
  (code mort de `series_eg.py` supprimé après passage dans les qmd).

Texte complet de l'entrée d'origine (socle, retirée car périmée pour le reste) :

> - [x] (périmée, nuit 20/12, A4) Adoptions : Maroc (tableaux riches faits le 2026-12-12, non commités, attendent le push du socle ; reste glossaire vide, `dispositifs/`, `socle.cache`) ; Égypte
>       (structure-*.yml, `ppg-assemble --optimize`, golden, recette ; `socle.monnaie_constante`
>       et `socle.denominateurs` au lieu de `series_eg` ; `ppg-bibliography`) ; Tunisie (169
>       tableaux ; 3 copies locales d'onglet itables : `entreprises_publiques/figures/carte_controle.py`,
>       `education/figures/fig_educ_scolaire.py`, `fig_educ_depense.py`) ; Jordanie (1 tableau).

## Zones franches, passe 2 (2026-12-24) : reports
- Art. 51-55 de 91/2005 (bénéfice net) et leur articulation avec l'art. 11 de 72/2017.
- Régime fiscal des ZES après l'art. 38 bis de 83/2002 (DL 27/2015) ; règlement d'exécution de 83/2002.
- Décisions du Conseil des ministres : prorogation de l'art. 12 (plafond 9 ans), art. 11 bis (secteurs, 35-55 %).
- Règlement d'exécution de 72/2017 (coûts d'investissement) ; chapitre zones franches de 8/1997.
- Lois modificatives 2024-2026 éventuelles de 72/2017 et 83/2002 (JO non parcouru).

## Chaîne de capture avec repli (2026-12-24) : reports
- [x] FAIT 2026-12-24 : socle PR #44 (fusionnée sur contrôles locaux, pas de CI ; suite complète verte) →
      commande `ppg-recover` (nom anglais imposé par la table des commandes), module `socle.recuperer`, extra
      `[capture]` (curl_cffi), doc `docs/ppg-recover.md`, 5 tests sans réseau ; essai réel elwatannews OK. Reste :
      faire appeler `ppg-recover` par capturer.sh à la place de scripts/recuperer.py quand sources-mena montera le socle.
      Ancien libellé : porter `recuperer.py` (curl_cffi → Wayback id_ → archive.today) au socle, en commande générique (`ppg-recuperer`,
      avec tests à `fetch` injectable comme `socle.wayback`) pour les autres dépôts de sources ; aujourd'hui dans
      sources-mena seulement, en option (`CAPTURER_REPLI`), sans effet pour qui ne la pose pas.
- [x] capturer.sh → socle : FAIT le 2026-12-26 dans le dépôt de sources egypt (PR #5) : capturer.sh, capturer_lot.sh et
      recuperer.py retirés (convention `capture-des-sources.md` : plus de script de capture) ; captures par
      `ppg-capture` depuis l'environnement du guide (AGENTS.md) ; capmas.py appelle ppg-capture. PR #6 :
      couche_texte.py importait `socle.couche_texte` (module disparu), passé à `ppg_core.couche_texte`.
- [ ] Scripts génériques encore locaux au dépôt de sources egypt, sans équivalent au socle (signalé à core le
      2026-12-26) : `importer_local.py` (verse au corpus des fichiers déjà téléchargés ; écrit capture.txt et SHA256SUMS
      mais PAS provenance.csv : à compléter à la main tant que le socle n'a pas d'équivalent) et `firefox_vpn.py`
      (pages par un Firefox à profil dédié et VPN). À retirer quand core les portera.
- [ ] Repli automatique (sans variable) : non fait, pour ne pas changer le comportement de la capture dans les blocs
      d'autres pays de sources-mena ; à décider avec ceux qui les tiennent.
- [ ] Affiche EgyptERA « factures domestiques à partir d'août 2015 » (registre sources-mena, statut reproduction) :
      prix 9/17/20/29/39/68/78 piastres, différents du décret 2259/2015 lu au JO (7,5/14,5/16/30,5/40,5/71/84) ; pastille
      « août 2014 ». Non publiée. Si l'on veut documenter les redevances et timbres de la facture (service clients 1-30 EGP,
      timbre de fourniture, taxe de radio de la loi 77/1968), chercher les textes eux-mêmes.
- [x] (2026-12-23) archive.today répond 200 avec une page reCAPTCHA (« One more step ») que `ppg-recover` prenait pour un succès : corrigé (socle PR #49, rejet « page CAPTCHA », test). Voie archive_today donc éprouvée : bloquée par CAPTCHA d'ici.
- [ ] voie archive_today non éprouvée (aucun cas où les deux premières voies échouent) ; web.py non modifié.

## Sources par pays (INF-22, pilote du 2026-12-26)

- [x] Dépôt `~/data/policy-guides-sources/egypt` (remote `benjello/policy-guides-sources-egypt`, commit e5566dc) :
      registre (bloc `egypte`), séries, scripts, tests, `corpus/<producteur>/` en liens physiques, `corpus/provenance.csv` ;
      guide branché dessus (PR #47). Mode opératoire et tables : `docs/notes/inf22/`.
- [x] 2026-12-26 (Q81 tranchée par l'auteur, étape 1) : PR mena #6 fusionnée (afd9127) : bloc `egypte` du registre
      remplacé par `egypte: []` et un renvoi commenté ; AGENTS.md de mena ; rien supprimé. Contrôle : 180 entrées
      identiques dans le dépôt egypt aux chemins repathés près.
- [x] 2026-12-27 (Q208 a) : `corpus/jo/` → `corpus/official-gazettes/`, `corpus/presse/` → `corpus/press/` par
      `ppg-move --apply` (liens physiques, 171 + 58 fichiers) ; chemins réécrits (`ppg-repath`) dans le dépôt de sources
      (sources PR #28 : registre, provenance.csv à octets près, AGENTS, notes) et dans le guide (notes, commentaires) ;
      table `docs/correspondance/2026-12-27-q208-noms-anglais.csv` du dépôt de sources. Le `pilier: jo` du registre est
      une valeur, pas un chemin : inchangé (piège : `ppg-repath --repo` le réécrivait, corrigé à la main).
- [x] 2026-12-29 (Q336 a, instantané restic A 038ffb38) : `corpus/jo/` supprimé (171 fichiers, tous liés à un inode hors
      du dossier). - [x] `corpus/presse/` : supprimé le 30/12 (Q359 a ; 58 fichiers, tous liés dans `corpus/press/`, aucun index à refaire).
- [x] 2026-12-29 (Q336 a) : `mena/corpus/egypte` supprimé (490 fichiers, tous liés à un inode hors du dossier ; MANIFEST
      à jour ; mena#30 : capturer.sh le refuse, agent recâblé). - [x] Scripts et tests `egypte_*`, `capmas.py`, séries,
      notes de chantier et agent `sources-egypte` : retirés de mena le 30/12 (Q361 a ; mena#32), agent versé et scripts
      rejoués à l'identique dans le dépôt de sources (sources-egypt#34 ; 5 scripts de séries sans écart, tests 20/20 ;
      egypte_idsc et capmas.py capturent sur le réseau, non rejoués).
- [x] 2026-12-26 : séries sans entrée au registre rattachées (sources-egypt PR #3, 08ffab7) : transport → entrée
      « détail réalisé du chapitre 4 » (page 127 = page imprimée, 131 du PDF, contrôlée) ; pensions NOSI → entrée
      CAPMAS « versements du ministère de la Solidarité » ; annuité art. 111 → entrée « Assurance sociale — loi 148/2019 ».
- [x] 2026-12-26 : producteurs lus (sources-egypt PR #3) : règlement 2437/2021 → JO n° 38 مكرر (ب) (jo/ juste) ;
      2047/2025 et 207/2023 = décisions ministérielles (« قرار وزارى ») → Waqa'i.
- [x] 2026-12-26 (accord de l'auteur ; sources-egypt PR #4) : déplacé `corpus/official-gazettes/alamiria-decision-2047-2025-carburants-ar.html`
      et `corpus/official-gazettes/alamiria-decision-207-2023-electricite-ar.html` vers `corpus/waqai/` (et leur ligne de provenance).

## Contrôles du 2026-12-26 (9 contrôles de cote-divoire/docs/notes/consignes-controles.md)

- [x] 1. `ppg-verify-all --no-render` : OK, 0 avertissement de bibliographie (une seule `references.json` commune,
      d'où « 1 volume ») ; 20 TODO en attente ; phrases « read on the facsimile / has not been found » signalées par
      l'éditorial : ce sont les mentions de qualité de source exigées (« lu sur reproduction est dit tel »), gardées.
- [x] 2. Catalogue ↔ caches : 116 séries, 116 caches, aucun orphelin. Les 6 familles (MPED, FMI GFS) ne sont tracées
      dans aucune page : séries de contrôle (comptes_nationaux_eg.py, 1 130 contrôles, 6 écarts classés en exceptions).
      Instantanés `data/series` contre le dépôt de sources : `ipc-urbain-exercice.csv` avait 4 colonnes (base janv.
      2010) absentes de la source et `pib-prix-marche.csv` n'existait que dans le guide → versés (sources-egypt PR #1).
      `budget-realise.csv` est dérivé par `scripts/budget_realise.py` (sources documentées).
- [x] 3. Recoupements : `tests/test_recoupements.py` (PIB annuaires/notes contre série MPED à 0,4 Md ; impôts du
      budget contre le tableau des impôts et contre le FMI GFS à 1 M EGP). Constat : la série MPED aux prix courants
      juxtapose les bases (identique aux annuaires 2006/07, 2016/17, 2021/22) : caveat du catalogue précisé.
- [x] 3 (reste). Dépenses totales et intérêts, GFS contre budget : EXPLIQUÉ le 2026-12-26 (note gfs-perimetre-2026-12-26.md).
      Le budget de l'État est le sous-secteur S1311B (administration centrale budgétaire) du FMI, non S13, qui ajoute la
      NIB et les caisses de sécurité sociale, consolidées (FMI, CR 10/94 p. 29-30 ; CR 15/33 p. 32). S1311B = budget à
      0,2 M EGP près (2012/13 : 502 M en dépenses, 132 M en intérêts, version du البيان المالي). Famille
      `eg.fmi_gfs_s1311b_tresorerie` versée au catalogue, test `test_budget_fmi_gfs_s1311b`.
- [ ] GFS, reste (mis à jour le 2026-12-27, note gfs-interets-2026-12-27.md) : MÉCANISME sourcé (GFSM 2014 § 3.152 ;
      DQAF Égypte GGO00 5.1.1 ; MoF Outlook 2024 note 7/ ; HLS 2024/005 ; tous capturés, sources PR #13) : les intérêts
      entre budget, NIB et caisses sont éliminés en consolidation. MONTANT indécidable : chercher la ventilation des
      intérêts par détenteur dans le البيان المالي ou les comptes définitifs 2008/09-2010/11 ; art. IV 2005-2008 non lus ;
      unité/année du tableau des détentions de CR 26/224 non imprimées. Formulation publiable proposée dans la note.
      2026-12-27 (suite, note gfs-interets-detenteur-2026-12-27.md) : le البيان المالي donne la ligne « فوائد صكوك صناديق
      المعاشات » (intérêts des titres des caisses de pension) : 16 179 M (budget révisé 2011/12) et 17 600 M (projet 2012/13),
      vérifiés sur image (édition 2012/13, folio 57) ; 2009/10-2010/11 ≈ 16 100 M en couche texte seule (images non rendues) ;
      AUCUNE ligne NIB. 2026-12-27 (soir) : RÉALISÉ lu sur image au compte définitif 2010/11 (p. 48, ligne 21320201
      « فوائد قروض تمويل الاستثمارات ») : 16 178,9 M (2010/11) et 16 099,8 M (2009/10) — équivalence avec la ligne des
      caisses déduite des montants ; 2008/09 : 15 823,9 M (متوقع, Bayan 2009/10 capturé, couche texte). Reste : comptes
      définitifs 2008/09-2009/10 (2026-12-27, note cd-2008-2010-interets : introuvables sur manshurat 11048-11059 ; page
      MoF finalCalculation/60db212d5ad5dc000a3ebb84 « Final Account 2009/2010 » en 404, SPA ; pistes : loi 8/2010 au JO,
      ASA), texte de l'équivalence. PUBLIÉ le 2026-12-27 (volume budget, § structure des
      dépenses : montants 2009/10-2010/11, ligne des caisses du البيان, regroupement FMI ; équivalence dite non établie).
- [x] 4. Citations : chaque volume a ses clés ; 31 paragraphes chiffrés sans clé repérés par heuristique, presque tous
      des constats résumant la figure ou le tableau sourcé qui suit ; un vrai manque corrigé (cash-transfers, octobre
      2023 : ICR p. 84 et Al-Dostor).
- [x] 5. Liens (368 URL : registre, catalogue, références) : 306 × 200 ; 22 × 403 (filtrage : almasryalyoum, masrawy,
      elwatan, imf, ahram, aljarida, hdb) ; 24 × 000 (cabinet.gov.eg et mediadr.sis.gov.eg filtrent l'IP, VPN) ;
      9 × 503 (Wayback, limite de débit) ; 7 × 404 réels : cc.gov.eg 123034 et 426862 → remplacés par leurs instantanés
      Wayback (références) ; CBE AnnualReport2011-2012 (capturé par Wayback, provenance) ; youm7 7310491 (capturé).
- [ ] 5 (reste). 404 sans copie ni archive : youm7 7630515 (`youm7-export-rates-2026`), youm7 7355148
      (`youm7-metro-tarifs-2026`), aleqaria 355263 (`aleqaria-2026-subsidy-budget`) : valeurs de presse sans trace ;
      décision de l'auteur (2026-12-26) : GARDER les trois références (la mention presse est déjà dite telle) ;
      les remplacer dès qu'une source officielle ou une archive apparaît (pas de nouvelle collecte pour l'instant).
- [x] 6. Intégrité : `ppg-catalog check` du corpus egypt propre (341 binaires, 0 sans SHA256) ; 487 SHA256 de
      `provenance.csv` recalculés, 0 écart ; aucun SHA256SUMS dans le dépôt egypt (règle Q83 : rien à supprimer).
      `ppg-doctor --data` : avertissements hors egypt (disque 94 %, tunisia, paraguay, mena non catalogué, data-guard
      différent de la référence de ppg-core).
- [x] 7. Backlog : 3 renvois par numéro de ligne remplacés par des titres ; aucune date future.
- [x] 8. Branches : 34 locales et 37 distantes fusionnées supprimées (egypt) ; branches des PR sources fusionnées
      supprimées ; restent `main` et `site` (déploiement).
- [x] 9. Statuts du registre egypt : 84 verifie, 65 annonce (surtout presse et communiqués, statut juste), 18
      reproduction, 12 a_verifier, 1 bloque. « reproduction » ajouté à l'en-tête ; 5 entrées lues sur reproduction
      sorties d'« annonce » (sources-egypt PR #2).
- [x] 9 (reste). Lois 10/2018 et 93/2018 : relues sur l'image le 2026-12-26 (note relecture-jo-10-93-2018-2026-12-26.md) ;
      40 affirmations, 2 écarts corrigés (10/2018 art. 31-4 : douane et TVA, pas « tout autre impôt » ; 93/2018 annexe
      art. 19 : peine alternative), provenance de la section logement social mise à jour (pages du JO) ; registre
      `verifie` (sources-egypt PR #8).
- [ ] 10/2018, réserve : art. 25 al. 2 du fac-similé manshurat sans renvoi à la loi 90/1975, alors que 99/2018 art. 4
      dit retirer ce renvoi : seconde copie du JO 7 مكرر (ج) du 19/2/2018 à lire (Waqa'i', portail du Conseil d'État).
- [x] 2026-12-26 : ppg-core monté (2257c27) ; `ppg-sanity --no-network` : `[sanity] country = "egypte"` ajouté ;
      les 116 séries du catalogue déclarées « série de contrôle » (générateur `comptes_nationaux_eg.py`, contrôles
      inchangés : 1 130 dont 6 écarts). Restent 3 « dates futures » du backlog : dates d'effet de lois (âge de 65 ans
      en 2040, taux de 2029, hausse présumée de 2027), faux positifs signalés à core.
- [x] 2026-12-26 : ppg-core monté (bee3336, core#221, PR #53) : les 3 faux positifs et l'avertissement de la ligne
      d'état du catalogue ont disparu ; `ppg-sanity --no-network` : 0 erreur, 0 avertissement, 7 infos.

## Dépôt numérique du SIS (2026-12-27)

- [x] `mediadr.sis.gov.eg` (DSpace du Service d'information de l'État, collection 69244 « دوريات وزارة الصناعة ») verse
      les copies électroniques de l'Imprimerie nationale du JO et des Waqa'i, de mai 2024 à mai 2026 (1 681 numéros, lacune
      du 11/5 au 27/6/2024). Certificat TLS incomplet : `ppg-capture --insecure`. Plein texte non indexé par le serveur ;
      index local en cours (script /tmp/sis_fulltext.py, textes /tmp/sis-txt/<handle>.txt, à verser au socle si utile :
      commande générique « indexer un DSpace »). Déjà tirés : 325/2025 (pensions), loi 12/2025. À chercher dans l'index :
      décret du PM de l'art. 14 de la loi 12/2025, décision de la formule, décisions tarifaires de l'électricité (août 2024,
      avril et août 2026), copie officielle de 271/2026 (après mai 2026 : absente), 183/2024 (dans la lacune).
      2026-12-27 (suite) : 2e indexeur lancé en ordre inverse (/tmp/sis_fulltext_rev.py) ; commande « ppg-dspace » proposée
      à la session core (intercom). Électricité, partie indexée (27/6-déc. 2024) : le Waqa'i ne publie que les décisions de
      licences du جهاز تنظيم مرفق الكهرباء (n° 190, 208, 238 de 2024), AUCUNE décision tarifaire (« تعريفة », « أسعار بيع
      الطاقة الكهربائية », « شرائح » : rien).
      2026-12-27 (après-midi) : index rebâti avec la commande du socle — `ppg-dspace index https://mediadr.sis.gov.eg
      123456789/69244 -o ~/.cache/ppg/sis/idx.csv --insecure` (1 681 numéros), plein texte `ppg-dspace fulltext … --reverse`
      vers ~/.cache/ppg/sis/txt (hors ~/data, persistant ; ~3 h) ; recherche : `ppg-dspace grep`. /tmp/sis-* abandonnés.
- [x] 2026-12-27 : réserve sur l'art. 25 al. 2 de la loi 10/2018 LEVÉE : la loi 99/2018 (art. 4, relu sur l'image) AJOUTE le
      renvoi à la loi 90/1975 (lecture du 23/12 inversée : « تستبدل عبارة X بعبارة Y الواردة » = Y remplacé par X) ; page
      cash-transfers corrigée (« extended to pensions under the military regime ») ; témoin indépendant : transcription du
      1/3/2018 ; note relecture-jo-10-93-2018-2026-12-26.md § 7 ; sources PR #12. Leçon pour les juristes : vérifier le sens
      de « استبدال … بـ » sur la phrase « الواردة » (celle qui figure au texte modifié).
- [ ] Procédé sources : `git stash; git pull; git stash drop` dans ~/data jette les lignes de provenance capturées entre la PR
      et la synchronisation (par un sous-agent, p. ex.). À remplacer par une commande du socle (« synchroniser un dépôt de
      sources » : pull puis réajout des lignes locales absentes de main) — proposée à core le 2026-12-27 (intercom).

- [x] 2026-12-27 (soir) : index plein texte du dépôt SIS COMPLET (1 667/1 670 numéros, 5/2024-5/2026 ; textes normalisés
      /tmp/sisn, recherche /tmp/sisgrep.py). Résultats : (1) décret du PM de l'art. 14 de la loi 12/2025 : ABSENT (seuls
      deux textes visent 12/2025 : PM 3535/2025, programme d'inclusion financière, Waqa'i 2/10/2025 ; PM 4331/2025,
      inscription automatique des « غير القادرين » des bases d'aide monétaire dans l'assurance santé universelle, JO 47
      مكرر (ب) du 26/11/2025 — à citer dans cash-transfers et health, handle 114642) ; (2) décision ministérielle de la
      formule (522/2026 art. 3) : absente ; (3) électricité : aucune décision tarifaire sur toute la période (seulement PM
      781/2020 visée, réduction industrielle ; tarif de recharge des véhicules, CM du 9/7/2025, handle 107420) ;
      (4) assurance santé : aucune décision de démarrage par gouvernorat ; (5) décisions du président de l'Autorité visant
      148/2019 : 4824/2025 (date d'entrée des marins, handle 109013), 451/2025 (modifie 3401/2021, commissions de
      constat d'absence d'autre travail pour l'incapacité partielle permanente, handle 96150 — lien avec l'art. 55 à
      vérifier) ; facteur de rente (art. 40) et décision de l'art. 55 dernier alinéa : absents de la période ;
      (6) 271/2026 : absente (hors période).
- [x] 2026-12-27 (soir) : loi 25/2020 lue au fac-similé (JO 19 تابع, sources PR #14), page « yearly increase » corrigée
      (PR #66) ; loi 172/2023 art. 6 identifiée comme le texte qui a mis « كل عشرين عامًا » à l'art. 112 (reproduction
      Imprimerie nationale, sources PR #15, clé `loi172-2023`) : TODO de la section Trésor levé. Note du juriste
      (doc-loi-172-2023-art35) : sens de 8/2024 inversé dans sa note (« quinze → vingt ») — la page (vingt → quinze,
      registre corrigé le 2026-12-10) fait foi.
- [x] 2026-12-27 : PM 4331/2025 capturé (copie électronique, lu sur image p. 8-9, sources PR #16, clé
      `pm-decree-4331-2025`) et cité (social-contributions § UHI ; cash-transfers, après la loi 12/2025).
- [x] 2026-12-27 : 451/2025 (Waqa'i 93 du 27/4/2025) lu : composition des commissions de 3401/2021 (représentant de
      l'employeur remplacé pour les journaliers du BTP, des carrières, du transport et la pêche) — procédure, sans lien
      avec les taux de l'art. 55. Décisions de NOSI sur la date d'entrée de catégories dans 148/2019 : 1576/2022
      (syndicats professionnels), 838/2025 (cinéma, Waqa'i 93), 4824/2025 (marins, Waqa'i 209) — détail non repris.
- [x] 2026-12-27 : index SIS épuisé aussi pour : loi modifiant 12/2025 (aucune ; numérotation 8-9/9-10 non tranchée),
      règlement 522/2026 (hors période : les deux « 522/2026 » du dépôt sont des décisions des ministres de l'Intérieur et
      du Logement), montants Takāful-Karāma, carburants (aucune décision de prix). Index local à verser au socle
      (commande « ppg-dspace » proposée à core) ; /tmp/sis-txt et /tmp/sisn sont volatils.
- [x] 2026-12-27 : plein texte SIS refait avec `ppg-dspace fulltext` (~/.cache/ppg/sis/txt ; 2024 : 343/346, 3 échecs
      réseau : handles 70194, 75170, 76130) et grepé (`ppg-dspace grep --regex`) : (1) 183/2024 : la décision
      présidentielle de hausse des pensions n'est CITÉE NULLE PART dans le dépôt ; le seul « 183 لسنة 2024 » est un
      homonyme (décision du conseil de la FRA du 28/8/2024, exercice des assurances, Waqa'i 200 تابع du 11/9/2024,
      modifiée par 273/2024) — ne pas le confondre ; fac-similé à chercher ailleurs (JO n° 21 مكرر du 25/5/2024).
      (2) Électricité 2024 : seulement des licences de l'EgyptERA (n° 190, 208, 238), aucune décision tarifaire du
      ministre ; confirme l'entrée ci-dessus. Piste SIS épuisée.
- [x] 2026-12-27 : TXT-24 (veille du JO) en place : `ppg-dspace watch` au socle (core #296 : liste de motifs → relevé CSV,
      colonne `new` par rapport au relevé précédent ; motifs regex à chiffres corrigés) ; fiche `docs/chaines/veille-jo.md`,
      motifs `veille-jo-motifs.csv` (14 : pensions, Takāful-Karāma, IR, TVA, timbre, douane, électricité, carburants,
      salaire minimum, assurance santé, budget, loi de règlement), premier relevé `veille-jo-releve.csv` (82 occurrences).
      À faire à chaque passage : index → fulltext --since → watch, trier les `new=1`. Reste : 3 numéros en échec réseau.
- [x] 2026-12-27 : TXT-23 (textes au fac-similé), 1er lot : loi 3/2026 (immeubles bâtis) trouvée au dépôt SIS (handle 124706,
      JO 14 تابع (أ) du 2/4/2026), capturée (sources PR #22), lue sur image (p. 3, 6, 7, 9), registre a_verifier → verifie ;
      page other-taxes : § 2026 réécrit d'après le JO (seuil 100 000 EGP de valeur locative nette, carte des prix 90 jours
      avant, réduction 25 %/10 %, mesures transitoires), colonne 2026 du tableau, TODO juriste levé ; Adsero n'est plus cité.
      Inventaire TXT-23 : sur 63 « annonce », ~55 sont presse/communiqués (statut juste, pas de texte à lire) ; candidats
      restants au fac-similé : 71 (décisions présidentielles 371/2020, 260/2021, 271/2026 ; 325/2025 déjà au JO), 90
      (butane, PM 2024-2026 : le dépôt SIS ne cite pas « البوتاجاز » en ce sens), 84 (gouverneur 4691/2026 : absent du
      dépôt), 20 et 154 (budget 2008/09, 8/2010), 150 (décision du 6/6/2020) ; « reproduction » : 52 (172/2023), 112-113
      (électricité 160/2022, 8/2023), 124/149 (MF 137/2016, 126/2006), 146-147 (Logement 575-576/2021) ; a_verifier : 42-43
      (pain 2024), 78 (douanes 207/2020).
- [x] TXT-23 lot 2 : décision 175/2024 (système du pain, 15/10/2024) FAIT 2026-12-27 : Waqa'i n° 245 du 5/11/2024 capturé
      (sources PR #23), en-tête lu sur image, corps sur la couche texte ; registre : entrée JO verifie, entrée presse
      renommée (coquille « 157 ») ; page subsidies : paragraphe réécrit d'après le texte (art. 2-4, 7-9 ; 18 infractions,
      mesures, recours 15 j), cite `egypt-decision-175-2024-pain` au lieu du résumé de presse.
- [x] TXT-23 CLOS par roadmap (27/12, feuille de route 552b50e) : registre 208 entrées — verifie 113, annonce 63
      (presse/communiqués pour l'essentiel), reproduction 19, a_verifier 12, bloque 1.
- [x] MOD-30 lot 1 (28/12) : dépôt openfisca/openfisca-egypt créé (Q237 a, accord de l'auteur), PR #1 ouverte, CI verte
      (3.11, 3.12), NON fusionnée (relecture) : IR des salaires (exonération art. 13 depuis 2005, barème art. 8 par
      classes depuis 7/2020, classe supérieure 25/27,5 %, arrondi 10 EGP) ; cotisations salariales 148/2019 (bornes
      2020-2026, 9 + 1 + 1 %) ; 11 cas types tirés des tableaux du guide.
- [x] MOD-31 (1) (28/12) : openfisca-egypt PR #2 (contrôle de version et de CHANGELOG, publication PyPI + tag à la fusion
      dans main, scripts repris d'openfisca-tunisia ; sans tag, 0.1.0 est publiée), CI verte, NON fusionnée (roadmap).
      Après fusion : vérifier la publication PyPI 0.1.0 (secret d'organisation PYPI_TOKEN ; nom libre sur PyPI le 28/12).
- [x] MOD-31 (2) (28/12) : openfisca-egypt PR #3 (cotisations patronales 148/2019 par catégorie de l'art. 2, 0.2.0 ; à
      fusionner après #2), CI verte. Art. 70 lu au JO p. 47-48 (OCR) : 3,25 % = 3 % soins + 0,25 % indemnités (items
      3-5) ; 0,25 % gardé sous l'ASU (interprétation à relire). Non modélisé : hausse accidents jusqu'à 1 % selon le
      risque (pas de barème publié), abattements accordés par l'Autorité, exclusion des occasionnels du chômage (art. 85).
- [x] MOD-31 (1)-(2) fusionnées par roadmap (28/12). Publication PyPI refusée (403 : PYPI_TOKEN d'organisation limité à
      un autre projet) ; Q240 à l'auteur (reco : éditeur de confiance). PR #4 (deploy en OIDC, environnement pypi ;
      publiera 0.2.0 ou plus, 0.1.0 jamais publiée), CI verte, À NE FUSIONNER qu'après déclaration du « pending
      publisher » sur PyPI (owner openfisca, dépôt openfisca-egypt, workflow.yml, environnement pypi).
- [x] MOD-31 (3) (28/12) : PR #5 (ASU loi 2/2018, tableaux 1-2 lus sur image JO p. 46-47, 49 ; 0.3.0), CI verte, non
      fusionnée. Lectures à relire : minimum employeur de 50 EGP par salarié (ou par employeur ?) ; hausse de 7 %/an
      de la note du tableau 4 non appliquée (portée et année de départ non écrites). Non modélisé : indépendants 5 %,
      retraités 2 %, loi 112/1980 (plafond familial 7 %), années avant 2020 ; cotisations ASU hors des totaux (déduction IR
      non établie).
- [x] MOD-31 (3) PR #5 fusionnée par roadmap (0.3.0) ; lectures ASU gardées (reco).
- [x] MOD-31 (4) (28/12) : openfisca-egypt PR #6 (barèmes art. 8 de 2005, 2011, 2013, 2015 ; réduction 2017-2018 selon
      la tranche la plus haute, limite haute incluse ; arrondi à 10 EGP dès 2005, relu aux JO 2011 et 2013 ; 0.4.0),
      CI verte, non fusionnée. Année = loi au 1er janvier (2020 au barème 2018, 2005 nulle). Non modélisé : impôt
      temporaire de 5 % (décret-loi 44/2014, fin non écrite), cotisations de la loi 79/1975 avant 2020, méthode de
      calcul du règlement d'exécution pour la réduction (non lu).
- [x] SOC (raccord guide ↔ modèle, 28/12) : data/arbre-modele.yml (26 feuilles, capturé sur openfisca-egypt main 7c85f76,
      environnement jetable : pas encore de version PyPI) et data/instantanes.yml ; chemins posés dans income-tax.yml
      (exonération, barème art. 8 2005-2024, arrondi, classe supérieure) et nouveau dispositif social-contributions.yml
      (bornes 2020-2026, taux 148/2019, ASU 2/2018) ; [modele] au socle.toml. Raccord : 23/26 feuilles couvertes,
      23 paramètres comparés, 0 écart. Non couverts : impot_revenu.classes, impot_revenu.reduction (barèmes à montant,
      type non saisi), taux_employeur.maladie_indemnites (0,25 % : la page dit « 3 % ou 3,25 % »). Sans chemin :
      tranche_taux_zero, taux_marginal_superieur (lus dans le barème, pas de feuille propre).
- [ ] SOC suite : bascule [parametres] source = "modele" (possible selon ppg-contribute) ; recapturer arbre et
      instantané après chaque version du modèle, puis sur la version PyPI quand Q240 sera levée.
- [ ] MOD-31 PyPI : PR #4 (OIDC) en attente du geste de l'auteur (Q240) ; après fusion, vérifier la publication et
      le tag ; puis monter la dépendance là où elle sert (aucune encore).
- [x] MOD-31 (5) suite (28/12) : #7 fusionnée (532324b, 0.5.0, non publiée) ; chemins impot_revenu.impot_temporaire.{seuil,
      taux} posés dans income-tax.yml (valeurs de la page au 5/6/2014, étape dl-2014) ; arbre (28 feuilles, 25 couvertes)
      et instantané recapturés sur main 532324b. ppg-agreement : valeur 50/56, date 49/53 (avant : 48/50, 49/49). Les 4+4
      nouveaux écarts sont la lecture du modèle : début au 1/1/2014 (année fiscale) et fin au 1/1/2015, que la page ne
      date pas (fin non écrite). Se résorbent quand la doctrine de l'Autorité fiscale fixera la fin (page puis modèle).
- [x] MOD-31 (6) (28/12) : openfisca-egypt#8 fusionnée (2e7d663, 0.6.0, non publiée) : plafond des cotisations et primes
      d'assurance exonérées (art. 13 points 3-4 et dernier alinéa ; 15 %/3 000 « le plus grand », puis dès 1/7/2014
      15 %/10 000 « le plus petit », DL 53/2014 JO p. 3) ; entrée primes_assurance, déduite du revenu net imposable.
      Lectures : « revenu net » = salaire net des cotisations sociales, avant exonération personnelle (à confirmer sur
      le règlement d'exécution, non lu) ; loi au 1er janvier (plafond de 7/2014 dès 2015). 26/2020, 30/2023 et 7/2024 ne
      réécrivent que l'art. 13 point 1. Guide : chemins plafond_primes_{taux,montant} dans income-tax.yml ; arbre
      (30 feuilles) et instantané recapturés ; ppg-agreement valeur 53/59, date 52/56 (3 points nouveaux, tous d'accord).
- [x] MOD-31 (7) (28/12) : openfisca-egypt#9 fusionnée (cfc9558, 0.7.0, non publiée) : salaires d'autres employeurs, impôt
      final de 10 % sans déduction (art. 11, réécrit par 11/2013) jusqu'en 2023, puis dès le 1/1/2024 intégration au
      barème de l'art. 8 et retenue de 10 % à valoir (art. 72 bis, loi 30/2023). Lecture : exonération personnelle et
      primes déduites du salaire principal seul (reliquat non reporté). Non modélisé : sommes versées aux non-résidents
      (art. 11 avant 2013). Guide : chemin autres_employeurs_taux ; arbre (31 feuilles) et instantané recapturés ;
      ppg-agreement valeur 54/60, date 53/57 (point nouveau d'accord).
- [ ] MOD-31 (9) cotisations de la loi 79/1975 avant 2020 — BLOQUÉ (28/12, textes absents) : le corpus n'a que le JO
      d'origine (n° 35 تابع du 28/8/1975, fac-similé image, manshurat-loi-ss-79-1975-ar.pdf). Lu sur image le 28/12 :
      art. 17 (JO p. 812) : vieillesse, invalidité, décès = employeur 15 %, assuré 10 % des salaires mensuels, Trésor 1 %
      par an ; art. 72 (JO p. 821) : maladie = employeur 3 % (entités de l'art. 2 point 1, qui versent elles-mêmes les
      indemnités et frais de transport) ou 4 % (autres), assuré 1 %, pensionnés 2 % de la pension ; réduction possible
      par décret présidentiel (jusqu'à 50 % ou 75 % selon les cas). Non lus : accidents du travail et chômage (texte de
      1975, autres articles). Manquent pour 2005-2019 : loi 47/1984 (salaire variable et ses taux), autres lois
      modificatives des art. 17 et 72 (à recenser), lois et décisions fixant chaque année le plafond (et le plancher) du
      salaire de base et du salaire variable. Sans eux, ni page ni modèle (la valeur de 1975 n'est pas celle de 2005-2019
      tant que la lignée n'est pas lue). Piste : manshurat (lois modificatives de 79/1975), dépôt SIS.
      Lignée relevée le 28/12 (consigne roadmap, 45 min) : `docs/notes/lignee-79-1975.md`. Lus sur fac-similé : 47/1984
      (salaire variable ; plafond du salaire de base 3 000 EGP/an ; art. 17 point 9, 5 % du salaire de base), 204/1994
      (plancher 45 EGP/mois ; plafond 3 000 EGP/an plus les primes spéciales intégrées), 86/2000 (art. 72 b, art. 83),
      130/2009 (pensions). Reste BLOQUÉ : manquent 110/1985 (répartition du 5 %), lois de primes spéciales 1987-2019,
      acte du plafond du salaire variable, plafonds appliqués 2005-2019. Fac-similés (22 lois) et OCR déposés au corpus
      (policy-guides-sources-egypt#30, 28/12). SIS injoignable.
- [x] MOD-31 (8) (28/12) : openfisca-egypt#10 fusionnée (b3610af, 0.8.0, non publiée) : revenus non salariaux dans le
      revenu net total (art. 6) : bénéfice commercial et industriel saisi net (art. 17-30 non modélisés) ; professions
      non commerciales (frais réels avec comptabilité régulière, sinon 10 % forfaitaires, art. 35 ; cotisations
      d'association et primes plafonnées à 3 000 EGP, puis dès 30/2023 (16/6/2023) 15 % ou 10 000 EGP le plus petit,
      art. 33) ; loyers d'immeubles bâtis moins 50 % (art. 39, 41). Lectures : catégories prises à zéro au moins (pas de
      compensation des pertes) ; « revenu net imposable » de l'art. 33 = revenu de la profession avant cette déduction.
      Non modélisés : déduction de l'impôt foncier bâti (art. 45), terres agricoles et valeurs locatives avant 196/2008,
      exonérations de l'art. 36, dons (art. 34). Guide : 4 chemins (professions, foncier) ; arbre (35 feuilles) et
      instantané recapturés ; ppg-agreement valeur 59/65, date 58/62 (5 points nouveaux d'accord).
- [x] MOD-31 (10) (29/12) : openfisca-egypt#13 fusionnée (ae51a88, 0.9.0, non publiée) : dons déduits du revenu net
      des professions non commerciales (art. 34 de 91/2005, lu sur l'image du JO n° 23 تابع du 9/6/2005, p. 24 ; inchangé
      au texte consolidé manshurat) : organismes publics jusqu'au revenu net annuel, associations, écoles, hôpitaux et
      recherche jusqu'à 10 %. Lecture : « revenu net annuel » = revenu de la profession après la déduction de l'art. 33.
      Avant : openfisca-egypt#11 (units.yaml, 0.8.1, OUT-11) et #12 (références de 3 paramètres, titre
      autres_employeurs, 0.8.2).
- [x] OUT-11 (29/12) : openfisca-egypt#14 fusionnée (62efcc4, 0.9.1, non publiée) : `ppg-explorer fix --tier A`
      (tranches de bareme, classes, reduction en `{value: x}`) et unité `rank` dans units.yaml ; `ppg-explorer audit`
      (json-model 5.2.0, tools construits depuis l'amont 960376a) : l'explorateur se construit, 13/13 titres,
      0 référence non datée, 6 manques C (plafond/plancher 2022-2026). egypt#131 : ppg-core 2c0a2f2 (core#434).
- [x] MOD-31 art. 45 (29/12) : openfisca-egypt#15 fusionnée (ee01eab, 0.10.0, non publiée). Lignée lue sur les JO :
      texte de 2005 (JO n° 23 تابع du 9/6/2005, p. 29) et 196/2008 art. 3 (JO n° 25 مكرر (ج) du 23/6/2008, p. 3) :
      impôts fonciers imputés sur l'impôt du titre V, dans la limite de cet impôt ; loi 73/2010, art. 16 (JO n° 21 تابع
      du 27/5/2010, en vigueur 1/7/2010) : « من الضريبة » → « من وعاء الضريبة », déduction de la base. Lectures
      (CHANGELOG) : impôt du titre V = quote-part au prorata du revenu foncier net ; après 2010, déduction plafonnée
      au revenu foncier net. Tests 2008, 2010, 2011, 2026. Guide : chemin à ajouter avec celui des dons.
- [x] MOD-31 art. 36 (29/12) : openfisca-egypt#16 fusionnée (c6cf073, 0.11.0, non publiée). Art. 36 (5), débuts
      d'activité des professions libérales : 2005 (JO n° 23 تابع du 9/6/2005, p. 25) revenu exonéré sans plafond
      (exercice seul) ; loi 11/2013 art. 2 (JO n° 20 مكرر du 18/5/2013), revenu net exonéré dans la limite de
      50 000 EGP/an dès l'exercice 2013 (art. 1, 3°). Entrée exoneration_debut_activite (éligibilité). Non modélisés :
      1° (établissements d'enseignement, abrogé par 114/2008), 2°-4° (revenus exonérés non saisis). Guide : chemin à
      ajouter avec ceux des dons et des impôts fonciers.
- [x] MOD-31 chemins (29/12) : dispositif impôt sur le revenu, chemins professions.plafond_dons_associations
      (art. 34, 10 %) et professions.plafond_exoneration_debut_activite (art. 36 (5), 50 000 EGP dès 2013) ; art. 45
      sans paramètre au modèle (formules seules) : pas de chemin, commentaire au dispositif. Page : loi 73/2010
      art. 16 (déduction de l'assiette dès le 1/7/2010, JO p. 30 lu à l'image ; registre : sources-egypt#33).
      Arbre (37 feuilles, 34 couvertes) et instantané recapturés sur 0.11.0 ; ppg-agreement valeur 61/67, date 60/64
      (écarts inchangés : impôt temporaire, arrondi/classe supérieure).
- [ ] MOD-31 reports (29/12) : revenus non salariaux, restes non modélisés (terres agricoles et valeurs
      locatives avant 196/2008 faites en 0.12.0, voir plus bas) : règles du
      bénéfice commercial (art. 17-30) : sourcés (JO 2005, 11/2013, DL 53/2014, 17/2015 au corpus) mais choix de fond
      (règles comptables d'entreprise dans un modèle ménages) : Q364 b tranchée le 30/12 : statu quo, bénéfice saisi net, art. 17-30 non modélisés. Ensuite MOD-31 (9)
      (cotisations 79/1975 avant 2020, BLOQUÉ). Audit de l'explorateur : dates 2022, 2024, 2026 du plafond et du
      plancher du salaire de cotisation sans texte (communiqués NOSI ; présence au corpus non vérifiée).
- [ ] MOD-31 (5) (28/12) : openfisca-egypt PR #7 (impôt additionnel temporaire de 5 % au-delà de 1 000 000 EGP,
      décret-loi 44/2014 art. 1 ; variable impot_temporaire hors impot_revenu, assiette du barème de l'art. 8 ; 0.5.0),
      CI verte, NON fusionnée (choix de lecture à relire). Année 2014 seule : fin non écrite (44/2014 : trois ans « à
      compter de la période fiscale en cours » ; 96/2015 art. 3 : un an « à compter de l'année fiscale en cours ») ;
      lectures tierces divergentes (2014 seule ; 2015 seule ; exercice 2015/16, Daily News Egypt 24/8/2015). À revoir
      sur la doctrine de l'Autorité fiscale. Bénéfices des sociétés non modélisés. Après fusion : chemin du dispositif
      et recapture de l'arbre (SOC suite).
- [ ] MOD-30 suites (lot 2+) : barèmes avant 7/2020 (2005-2015, réduction 2017-2018), revenus non salariaux, assurance santé universelle (loi 2/2018),
      retenue de 10 % de l'art. 72 bis, plafond des primes (art. 13) et revenus non salariaux FAITS le 28/12 (0.6.0-0.8.0) ; bornes 2021-2026 = communiqués NOSI
      (pas de texte publié) ; loi 7/2024 lue sur copie retapée de l'ETA ; dates d'effet « salaires » vs autres revenus
      (la loi distingue ; le modèle applique la date des salaires) ; période annuelle au 1er janvier (2024 calculé au
      barème 175/2023, la loi 7/2024 s'appliquant aux salaires dès mars 2024).
- [x] TXT-23 lot 4 (27/12) : décret du PM 715/2026 (butane, 275/550/22 000 EGP) lu au JO n° 10 مكرر (ب) du 10/3/2026
      (SIS handle 122921, sources PR #29) : registre verifie, @tbl-butane (note e), référence vers le JO ; ses visas
      établissent que 3752/2025 est un décret du PM (note g). 3001/2024, 1287/2025, 3752/2025 : absents du plein texte
      SIS (grep 27/12) ; restent presse.
- [x] TXT-23, SIS plein texte complété (janv.-août 2025, 27/12) : aucun acte de la hausse Takāful d'avril 2025, aucun
      décret PM de l'art. 14 de la loi 12/2025, aucune décision de la formule (grep 540/2015, 2703/2023, « 12 لسنه 2025 »,
      « تكافل وكرامه », « الدعم النقدي ») : indécidable sur le dépôt SIS (5/2024-5/2026) ; ne rouvrir qu'avec une nouvelle source.
- [ ] TXT-23, lot suivant : décision du 30/5/2024 (prix du pain 20 piastres, lacune SIS 11/5-27/6/2024 : chercher ses
      citations par `ppg-dspace grep` ; 175/2024 ne la vise pas). Grep du 27/12 (2024, 2026 complets, 2025 partiel) :
      aucune citation (couche texte coupée par les tatweel, motifs de phrase peu fiables).
- [x] TXT-23, bilan du 27/12 (après 175/2024) : les autres candidats de l'inventaire sont antérieurs à mi-2024 (dépôt SIS
      couvert de 2024 à mai 2026 seulement : 346 numéros 2024, 919 en 2025, 402 en 2026) et déjà cherchés sur manshurat
      (172/2023 : seulement les règles d'exécution ; électricité 160/2022, 8/2023 ; budget 2008/09 ; 6/6/2020) ; l'entrée
      groupée « Revalorisations 2020, 2021, 2025, 2026 » (annonce) est résiduelle, chaque décision a son entrée verifie.
      Restent ouverts : copie officielle de 271/2026 (quand le SIS la versera), fac-similé de 183/2024 (IDSC, 401).
- [x] Décision 152/2025 (épiciers d'approvisionnement, 31/8/2025) : FAIT 2026-12-27 (TXT-23 lot 3) : Waqa'i n° 221 du
      4/10/2025 (pas le 2/10 : en-tête lu) capturé (sources PR #27), en-tête et art. 12 lus sur image, registre verifie ;
      page subsidies : paragraphe après 175/2024 (définitions, horaires, interdictions, barème en multiples de
      l'incitation mensuelle, 2 000 / 500 EGP, recours, abrogations). Ne donne ni l'allocation par personne ni les
      critères des cartes (RECHERCHE eg-ration-criteres-exclusion reste ouverte). Reste : art. 12 abroge « 313/2014 »
      quand les visas citent 312/2014 (coquille du JO ou autre décision, non tranché) ; 183/2017 (catégories
      prioritaires) abrogée : la règle des cartes des catégories prioritaires (178/2017) reste à lire.
- [x] Décret PM 4586/2023 : FAIT 2026-12-27 (manshurat, JO n° 47 مكرر (د) du 28/11/2023, capturé, verifie ; publié dans
      social-contributions § UHI ; note pm-4586-2023-2026-12-27.md). Reste : base légale du taux de 5 % du salaire minimum
      (loi 2/2018, règlement 909/2018) ; barème annuel « 30 % les plus pauvres » du ministère ; décret 1948/2019 (abrogé).
- [x] Lois 18/2023 et 9/2024 : FAIT 2026-12-27 (JO lus sur image, capturés, verifie ; note loi-18-2023-9-2024-2026-12-27.md) :
      avancent la hausse des pensions (1/4/2023, 1/3/2024) sans fixer de taux ; 18/2023 art. 14 : art. 111, 5,9 % → 6 %.
      CORRECTION publiée : l'annuité du Trésor croît de 5,9 % depuis 2020 (loi 25/2020 art. 3) et 6 % depuis le 1/4/2023,
      et non de 5,7 % (social-contributions, glossaire, subsidies). Reste : fac-similé de 183/2024 (JO n° 21 مكرر,
      dépôt IDSC dspace.id.com.eg handle 4047, PDF en HTTP 401 : compte IDSC ou archive de l'Imprimerie) ; texte actuel
      de l'art. 111 (base annuelle) ; contrôle du registre « 160,5 × 1,057^7 » à reprendre avec 5,9 % / 6 %.
- [x] Montée du socle (core #258 ppg-dspace, #259 ppg-corpus sync) : FAIT 2026-12-27 (PR #72). Reste : rebâtir l'index
      SIS avec `ppg-dspace index/fulltext` (remplace /tmp/sis-txt). Pilier « protection_sociale » : absent du registre
      (seulement dans des fragments docs/notes/registre-*.yml déjà fusionnés), rien à corriger. Note : verify-all local
      compare désormais le golden au site/_site local (périmé si non rendu) : faux échec sans rendu.
- [x] Roadmap Q134 a : fiches « données » de l'Égypte dans roadmap/docs/notes/donnees/egypt/ (modèle cote-divoire), PR
      sans fusion ; déplacer les notes d'analyse de lots d'enquête du dépôt public. Q135 d : nettoyer AGENTS.md des doublons.
      FAIT 2026-12-27 : roadmap PR #11 (non fusionnée, à roadmap) ; AGENTS.md nettoyé (PR #71). Incident : le sous-agent a
      basculé le checkout de roadmap (3 commits roadmap sur origin/donnees-egypt, réparé) ; suppression des branches
      donnees-egypt* à l'accord de roadmap. Règle : écrire dans roadmap par worktree seulement.
- [ ] Fiche données Égypte (roadmap, message du 27/12, Q134) : à la prochaine PR de fiche, remplacer `a_verifier` par le
      vocabulaire commun (verifie | non verifie | indecidable) ; choisir entre `lignee` et `editions[].lignee` (forme pilote :
      cote-divoire) ; relever la loi statistique. Contrôle : `uv run python donnees.py --verifier` (roadmap). PR roadmap par worktree.

## Bandeau de vérification et validateur (30/12)

- [x] Q385 a : bandeau de vérification (ppg-core 7186f56, core#472 pour les volumes mono-chapitre en entrée) :
      verification.yml vide (aucune relecture consignée), `verification: true` et page au menu ; 8 chapitres en
      « first draft » (aucune disposition datée détectée : les étapes des dispositifs n'ont pas de `date_effet`) ;
      golden recapturé (page verification).
- [ ] Niveau 2 (« compared with the texts ») : donner `date_effet` aux étapes et relier leurs textes au registre des
      citations (`ppg-verification --provisions-csv`), si l'auteur le veut.
- [x] Q387 a : openfisca-egypt#19 (validate_yaml @v2.2.0) fusionnée le 31/12 (CI verte) ; worktree retiré.

## openfisca-egypt 0.12.0 (PR #17) — revenus fonciers avant la loi 196/2008

- [x] Art. 40, 43(2), 44 (30/12, openfisca-egypt#18, 0.13.0, c4e06b2 ; JO p. 27-28 relues à l'OCR ; les trois abrogés par 196/2008 art. 2) : option art. 40 modélisée (`option_revenu_reel_foncier`, `revenu_reel_foncier`) ; exonération art. 43(2) modélisée (`valeur_locative_terres_desertiques`, `date_mise_en_production_terres_desertiques`, 10 ans au prorata des jours) ; art. 44 non modélisable (obligation déclarative sans effet sur l'impôt).
- [x] Guide (30/12) : chemin art. 43(2) (`impot_revenu.foncier.terres_desertiques.duree_exoneration`) au dispositif ; art. 40 sans paramètre, pas de chemin ; arbre (43 feuilles, 40 couvertes) et instantané recapturés sur 0.13.0 ; ppg-agreement valeur 73/79, date 72/76 (écarts anciens).
- [x] Guide (29/12, egypt#136) : art. 38(2) corrigé (1× locataire, 2× propriétaire, pépinières ; JO p. 26 relu à l'OCR) ; 5 chemins foncier.{terres_agricoles,vergers_plantes,valeur_locative_batis}.* au dispositif ; arbre (42 feuilles, 39 couvertes) et instantané recapturés sur 0.12.0 ; ppg-agreement valeur 71/77, date 70/74 (écarts anciens).
- Valeurs locatives des lois 113/1939 et 56/1954 (et 154/2002 jusqu'en 2010) : non reconstituées, saisies en entrée.
- Date d'effet des paramètres 2005-07-01 : convention du modèle (JO + délai), non vérifiée pour ce dépôt.
- Art. 3 vs art. 2 de la loi 196/2008 pour la réécriture des art. 37/39 : à vérifier (le paramètre abattement.yaml cite art. 2).
