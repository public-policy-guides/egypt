# Accès aux sources égyptiennes : ce qui se trouve où, comment l'automatiser

État au 2026-12-24 (tests faits le jour même depuis la machine de travail, sauf mention contraire).
Outils de capture existants : `sources-mena/scripts/capturer.sh` (un document, consigné dans `capture.txt` +
`SHA256SUMS`), `capturer_lot.sh`, `web.py` (`liens`, `cdx`, `sonder`…), `importer_local.py` (verse au corpus un
fichier téléchargé ailleurs), `ppg-wayback` (socle).

## 1. Carte des sources

| Source | Ce qu'on y trouve | Valeur pour les guides | Accès automatique aujourd'hui |
|---|---|---|---|
| **manshurat.org** (`/node/N`, `/file/N`) | Fac-similés du *Journal officiel* (lois, comptes définitifs, quelques décisions) | Très haute : texte officiel à l'image | **Oui** (curl). Pas de recherche par numéro de loi ; le parcours par année ne répond pas. Il faut trouver le nœud par un moteur de recherche ou de proche en proche |
| **alamiria.com** (Imprimerie nationale) | Pages `TashTxt` : texte intégral des décisions récentes (*Waqa'i'*) | Très haute : seule source officielle des décisions ministérielles (prix de l'énergie, logement) | **En partie** : `curl -k` (certificat auto-signé). L'accueil ne liste que les derniers textes ; les archives (`Sec/Archive.aspx`) exigent un **compte abonné** |
| **alamiria-ai.laalaws.com** (« بوابة التشريعات », redirigé depuis alamiria.laalaws.com) | Moteur de recherche des textes d'Al-Amiria | Très haute : c'est le moyen de trouver le numéro et l'URL d'un texte | **Non** : défi Cloudflare interactif (Turnstile), qui résiste aussi à curl_cffi. Le compte n'est peut-être pas exigé : à vérifier |
| **eastlaws.com** | Base juridique privée (textes consolidés) | Haute | **Non** : Cloudflare interactif, abonnement probable |
| **lawhub.info** | Reproductions typographiées de lois (p. ex. loi 12/2025) | Moyenne : reproduction, à dire telle | **Oui** (curl) ; la couche texte de ses PDF est exploitable |
| **Presse** : almasryalyoum, elwatannews, aljarida, cairo24, masrawy… | Annonces (montants, dates de versement, décisions du Conseil des ministres) | Faible à moyenne : source secondaire, mais souvent la seule datée | almasryalyoum, elwatannews : **oui avec curl_cffi** (`impersonate="chrome"`, test du 24/12 : HTTP 200, article complet) ; curl simple : 403 Cloudflare. Wayback : copies d'almasryalyoum 1937386 (2020), 3261255 (2024) et d'elwatannews 6846541 (2025) |
| **cabinet.gov.eg**, **asa.gov.eg** | Communiqués du Conseil des ministres (Takāful 2016, assurance santé) ; liste des textes du ministère de l'Électricité | Moyenne | **Non, de façon instable** : la connexion TLS est coupée, avec curl comme avec curl_cffi. C'est sans doute un **filtrage par IP** ; asa.gov.eg a répondu une fois sur deux le 24/12. Un navigateur sur la même connexion échouera sans doute aussi |
| **Portails du logement social** (cservices.shmff.gov.eg, assign.newcities.gov.eg) | Cahiers des charges, plafonds de revenu | Moyenne | **Oui** : chromium sans tête (`--headless=new --dump-dom`) |
| **Wayback Machine** / archive.today | Copies anciennes de tout ce qui précède, y compris les pages `TashTxt` d'Al-Amiria | Variable | **Oui mais instable** : « Temporarily Offline » par intermittence le 24/12, et des 429 renvoyés au client Python (pas à curl). archive.ph répond |
| **Dépôt DSpace de la MELES** | *Waqa'i'* 2021-2022, JO 2024, suppléments | Haute | **Non** : abonnement. Piste close par l'utilisateur (11/12) |
| **Recherche Brave** (`web_search`) | Trouver les nœuds manshurat et les URL `TashTxt` (`site:alamiria.com`) | Indispensable pour localiser les documents | Oui, tant qu'il reste du **crédit** (épuisé à plusieurs reprises, recharge par `/web-tools`) |

## 2. Démarches possibles, classées par rapport coût humain / bénéfice pour les guides

Le coût compte surtout la pénibilité pour l'humain ; le temps de développement d'un agent est noté à part. Le
bénéfice se mesure aux pages qui y gagnent. Les guides exigent la *Gazette* pour tout barème : passer d'une
annonce de presse à un texte officiel vaut donc beaucoup.

| Rang | Démarche | Coût humain | Bénéfice | Débloque |
|---|---|---|---|---|
| 1 | **FAIT le 2026-12-24** (sources-mena `scripts/recuperer.py`, `CAPTURER_REPLI=oui`) — **curl_cffi dans la chaîne de capture** : option `CAPTURER_IMPERSONATE=chrome` dans `capturer.sh` / `web.py`, ou repli automatique sur 403 Cloudflare | **Nul** (≈ 1 h d'agent) | Moyen | Toute la presse derrière Cloudflare « passif » (les 5 articles de la tâche Humain, et les suivants), sans personne |
| 2 | **FAIT le 2026-12-24 en option** (même script ; voie et URL effective dans `capture.txt` ; portage au socle : backlog) — **Chaîne de repli systématique** : direct → curl_cffi → Wayback (`id_`, via curl) → archive.today, avec trace de la voie dans `capture.txt` | **Nul** (≈ 1-2 h d'agent, au socle : générique) | Moyen | URL mortes ou bloquées, y compris les `TashTxt` d'Al-Amiria déjà archivées |
| 3 | **Dossier de dépôt** pour l'humain : extension SingleFile (ou « Enregistrer sous ») vers `~/Téléchargements/ppg-depot/`, que la session ingère avec `importer_local.py` (liste TSV : fichier, nom cible, URL, note) | Très faible : 1 clic par page ; réglage unique de 5 min | Moyen | Tout ce qu'un navigateur ordinaire ouvre et que l'automate ne peut pas ouvrir |
| 4 | **Piloter le navigateur de l'humain** (Chrome/Chromium lancé avec `--remote-debugging-port=9222` et un profil dédié ; un script Playwright/CDP s'y attache). L'humain franchit Turnstile (et se connecte s'il le faut) une fois par session ; l'agent enchaîne ensuite les recherches laalaws et les captures | Faible : ≈ 2 min par session de travail, mais il faut être présent au lancement | **Très haut** | Le moteur d'Al-Amiria : décisions du Pétrole 139, 339, 581/2022, 140/2023 ; butane 3001/2024, 3752/2025, 3945/2026 ; électricité 342/2023, 146/2024, 160/2022, 8/2023 et les décisions d'avril et d'août 2026 ; décision du PM 151/2026 ; logement 4/35/2026. Les tableaux énergie passent de la presse au texte officiel |
| 5 | **Recherche manuelle sur laalaws** par l'humain, qui rapporte les URL `TashTxt` (la tâche Humain actuelle) | Moyen à élevé : ≈ 30-60 min pour une quinzaine de textes, interface en arabe | Très haut (le même que 4) | Comme 4, sans développement, mais à refaire à chaque nouveau besoin |
| 6 | **Sortie par une IP égyptienne** (VPN commercial avec sortie en Égypte, ou proxy) pour cabinet.gov.eg et asa.gov.eg | Faible en temps, mais **payant** et soumis à décision. À vérifier d'abord : l'humain ouvre cabinet.gov.eg dans son navigateur ; si cela échoue aussi, le blocage est bien géographique | Moyen | Communiqués du Conseil des ministres (Takāful 2016, assurance santé), textes du ministère de l'Électricité |
| 7 | **Abonnement Al-Amiria** (archives `Sec/Archive.aspx`) ou **eastlaws** | Payant + inscription (formalités égyptiennes possibles) ; décision de l'utilisateur | Haut | *Waqa'i'* anciens, textes consolidés ; recoupe en partie 4 |
| 8 | **MELES DSpace** | Payant ; refusé le 11/12 | Haut | *Waqa'i'* 2021-2022, JO 2024 — clos |

**Recommandation** : 1 et 2 tout de suite (aucun coût humain ; je peux les faire). Ensuite 4, dont le bénéfice est
le plus fort ; à défaut 5, une seule fois. 3 sert de filet pour le reste. 6 seulement après le test gratuit. 7 et 8
seulement si 4 montre que laalaws exige un compte payant pour les textes visés.

Ce qui changerait l'ordre :
- si laalaws exige un compte abonné, 4 et 5 s'effondrent sur 7 ;
- si Cloudflare durcit la presse (Turnstile), 1 cède la place à 3 ou 4 ;
- si la Wayback reste hors ligne, 2 perd une partie de son intérêt.

## 3. Ce qu'il faut à 4 (piloter le navigateur)

1. `uv add --dev playwright` dans sources-mena ; pas besoin de `playwright install` si l'on s'attache au Chrome de
   l'utilisateur par CDP (`chromium.connect_over_cdp("http://localhost:9222")`).
2. Lancement par l'humain : `chromium-browser --remote-debugging-port=9222 --user-data-dir=$HOME/.ppg-navigateur`.
   Il ouvre alamiria-ai.laalaws.com, coche la case Cloudflare, se connecte si demandé.
3. Script `scripts/navigateur.py chercher <type> <numéro> <année>` : remplit le formulaire de recherche, relève les
   URL `TashTxt`. Puis `capturer.sh` (curl -k sur alamiria.com, qui n'est pas derrière Cloudflare) consigne chaque
   texte.
4. Limites : le jeton Cloudflare (`cf_clearance`) est lié à l'IP et à l'empreinte du navigateur ; il ne se recopie
   pas dans curl. Tout doit donc passer par le navigateur attaché.

## 4. Mémo pour les agents

- Avant de déclarer une page « bloquée par Cloudflare » : essayer `uv run --with curl_cffi` (`impersonate="chrome"`),
  puis l'API `archive.org/wayback/available?url=…`, puis la capture `web.archive.org/web/<horodatage>id_/<url>`
  par curl.
- Al-Amiria : `curl -k` sur alamiria.com ; le moteur laalaws reste hors de portée de l'automate.
- manshurat : chercher le nœud par moteur de recherche (titre arabe exact de la loi, numéro et année) ; le PDF est
  en `/file/N`, souvent à faible résolution : contrôler à l'image (`pdftoppm -r 300`).

## 5. Précisions du 2026-12-24 (VPN de Firefox, coût des abonnements)

- **VPN intégré de Firefox** (gratuit, Firefox 149 et suivants ; données illimitées jusqu'en janvier 2027 ; choix du pays
  de sortie depuis le 19/5/2026 pour les utilisateurs en France) : les pays de sortie sont ceux où le service est
  lancé (Australie, Europe de l'Ouest, Japon, Afrique du Sud, Singapour, États-Unis…). **Pas l'Égypte.** Il ne donne
  donc pas d'IP égyptienne. En revanche, c'est un **test gratuit** : si cabinet.gov.eg s'ouvre depuis un autre pays
  (États-Unis, Afrique du Sud…), le blocage vise des plages d'IP et non « tout ce qui n'est pas égyptien », et le
  VPN de Firefox suffit. Limite : il ne couvre que Firefox (mandataire du navigateur), pas curl. L'usage passe par
  l'humain (rang 3) ou par un Firefox piloté (WebDriver BiDi : `firefox --remote-debugging-port`), comme au rang 4.
  Mozilla VPN (payant, serveurs Mullvad) n'a pas non plus de sortie en Égypte, à notre connaissance.
- **Al-Amiria (abonnement)** : prix **non publié** en ligne. La page `alamiria.com/Sec/Subscribe.aspx` (lue le 24/12)
  ne donne que les modalités : abonnement annuel à compter du 1er janvier ou du 1er juillet, payé en espèces ou par
  carte au siège (Imbaba, Gizeh), par mandat postal égyptien (code 2521) ou par virement sur un compte de la Banque
  centrale ou du Trésor ; téléphones 02 3311 4381 et suivants. Depuis l'étranger, cela suppose un appel et un virement
  international. Une presse de 2026 évoque aussi un achat au numéro en PDF par carte, montant non indiqué.
- **eastlaws** : prix sur devis (formulaire de contact). Un message de 2024 cite 1 237 SAR par an + 14 % de TVA
  (≈ 330 €) pour la recherche dans les textes ; il n'est pas établi que ce chiffre porte sur eastlaws et non sur une
  plateforme concurrente : **non vérifié**.
- **MELES** (egyptlaws.com/subscription) : bulletin annuel des lois et décrets économiques de l'année, **en traduction
  anglaise**, à **5 000 EGP par an** (≈ 90-100 € ; date de la page inconnue). Ce sont des traductions, pas les
  fac-similés de la *Gazette*, et ce n'est pas l'accès aux archives du dépôt DSpace (Waqa'i 2021-2022), dont le prix
  n'est pas affiché.

### Test du 2026-12-24 (Firefox piloté par Selenium/geckodriver, instance sans affichage)

- L'IP de sortie de la machine est **tunisienne** (197.10.57.151, selon ifconfig.co).
- **asa.gov.eg s'ouvre** (page d'accueil du Central Auditing Organization) : l'échec TLS d'avant était passager.
- **cabinet.gov.eg** : connexion réinitialisée (`netReset`), dans Firefox comme dans curl et curl_cffi.
- Pays de sortie offerts par le VPN de Firefox (liste lue dans le navigateur) : GB, SG, NZ, KR, AR, AT, SE, ES, JP,
  BG, MX, BR, MY, DE, ZA, DK, NO, BE, NL, PH, GH, IT, PE, TH, CL, FR, CO, AU, CA, FI, US, IE, PT. **Pas l'Égypte.**
- Le VPN n'a **pas pu être activé** dans l'instance de test : sur une copie minimale du profil, le compte Mozilla
  n'est pas reconnu (état « unauthenticated »). Copie supprimée aussitôt. Il reste deux moyens d'achever le test :
  (a) l'humain, dans son Firefox : choisir une sortie États-Unis, ouvrir cabinet.gov.eg (30 s) ; (b) un **profil Firefox dédié** (`firefox -P ppg-agent -no-remote`), sans mots de passe ni historique, connecté
  à un compte Mozilla créé pour l'agent ; seul ce profil est lancé en mode pilotable (code prêt :
  `IPPProxyManager.start(true, false, "US")` dans le contexte chrome).

**Règle de sécurité (utilisateur, 2026-12-24)** : ne jamais piloter le profil personnel de l'humain, ni en copier
les fichiers. Le mode pilotable (Marionette, CDP) avec accès système donne accès aux mots de passe, aux cookies et
au compte. Pilotage seulement sur des profils dédiés, vides (Firefox `-P ppg-agent`, Chromium
`--user-data-dir=~/.ppg-navigateur`), où l'humain ne saisit que ce qui sert à l'agent.

**Résultat (humain, 2026-12-24)** : avec le VPN de Firefox en sortie **États-Unis**, cabinet.gov.eg s'ouvre (accueil
avec les nouvelles du 21-22/12/2026). Le blocage vise donc l'IP tunisienne, non « tout ce qui n'est pas égyptien ».
Le VPN gratuit de Firefox suffit ; aucun VPN payant n'est nécessaire pour ce site.


## 6. Firefox à profil dédié avec VPN, piloté sans accès système (2026-12-24)

Pour les sites qui filtrent l'IP (cabinet.gov.eg) : `sources-mena/scripts/firefox_vpn.py DOSSIER URL…`.
- Profil dédié `~/snap/firefox/common/ppg-agent-firefox`, dont le `user.js` active le VPN, le démarre seul
  (`browser.ipProtection.features.autoStart`, `autoStartEnabled`) et fixe la sortie (`egressLocation` = US). Les mots
  de passe n'y sont pas enregistrés et la synchronisation est coupée.
- Pilotage Marionette **sans** `MOZ_REMOTE_ALLOW_SYSTEM_ACCESS` : l'agent ne lit que le contenu des pages. Le VPN se
  règle par préférences, sans contexte chrome.
- Testé : le profil se lance et le script tourne. Il refuse d'enregistrer quand la sortie reste en Tunisie : le VPN
  est inactif tant qu'aucun compte Mozilla n'est connecté dans ce profil.
- **Préalable humain, une fois** : `snap run firefox -profile ~/snap/firefox/common/ppg-agent-firefox -no-remote`,
  connexion à un compte Mozilla (de préférence un compte dédié : le jeton de session vit dans ce profil, lisible par
  l'agent), puis fermer.
- Ne vaut pas pour laalaws : le défi Turnstile n'est pas un filtrage d'IP, et un Firefox piloté se signale comme
  automatisé (`navigator.webdriver`).

**Mise en service (2026-12-24)** : compte Mozilla de l'humain connecté au profil dédié et VPN activé une fois à la main
(le démarrage automatique ne démarre rien tant que le VPN n'a jamais été activé). Test : sortie « United States »,
cabinet.gov.eg/News/Details/5961 enregistré sans l'humain.

**Portée** : sur 26 sites publics égyptiens essayés depuis l'IP tunisienne, ceux qui publient des **textes** (eta.gov.eg,
mof.gov.eg, egyptera.org, petroleum.gov.eg, parliament.gov.eg, cc.gov.eg, nosi, moss, customs, cbe, capmas, gafi, fra,
moj, uhia…) répondent sans VPN. Refusent l'IP : cabinet.gov.eg (communiqués : s'ouvre par le VPN), idsc.gov.eg (s'ouvre
par le VPN). shmff.gov.eg est instable (500 ; s'ouvre parfois par le VPN, rubrique « laws and regulation » rendue en
JavaScript, vide). moee.gov.eg, egypt.gov.eg et mohp.gov.eg échouent aussi par le VPN (sites hors service, ou étranger
refusé en bloc). Pour les **textes de loi**, l'obstacle n'est donc pas l'IP : c'est la recherche (laalaws : Turnstile ;
archives d'Al-Amiria : abonnement). Le VPN ne sert qu'aux communiqués et à quelques portails.

**Essai à faire (laalaws)** : l'humain franchit Turnstile une fois dans le profil dédié (avec affichage), puis ferme la
fenêtre ; l'agent relance le même profil sans affichage. Le cookie `cf_clearance` reste dans le profil, lié à l'agent
utilisateur (identique : Firefox sans affichage ne change pas d'agent utilisateur) et à l'IP (même sortie VPN). Risque :
Marionette signale l'automatisation (`navigator.webdriver`) et peut provoquer un nouveau défi.

**idsc.gov.eg** (Information and Decision Support Center, rattaché au Conseil des ministres), vu par le VPN le
2026-12-24 : application JavaScript (contenu visible après ≈ 12 s : `PAUSE=12`). On y trouve un « مركز البيانات »
(tableaux d'indicateurs avec export CSV : population, emploi, chômage, investissement public, balance des paiements,
inflation ; données reprises de CAPMAS, de la Banque centrale et du Plan), une base des études sur l'Égypte, des
publications (revues « آفاق », notes de politique, **sondages d'opinion**, rubrique « وثائق رسمية ») et des
infographies. Pas de textes de loi. Intérêt pour les guides : faible à moyen (sources secondaires ; peut-être des
sondages sur les subventions ou les transferts, et des documents officiels à explorer). Les rubriques sont des onglets
JavaScript : il faudrait cliquer, ou trouver l'API derrière l'application. Non prioritaire.

**idsc.gov.eg, suite (2026-12-24)** : l'application s'appuie sur une API JSON (même hôte, IP tunisienne refusée), lue
par `fetch()` dans le Firefox dédié : `sources-mena/scripts/egypte_idsc.py catalogue 99 74 2` (catalogue complet) et
`… pdf ID --dans DOSSIER` (pièce jointe arabe, `/upload/DocumentLibrary/AttachmentA/ID/<fichier>`). Catalogue du
24/12 : 89 documents officiels, 186 bulletins de sondages, 173 études (`corpus/egypte/idsc-catalogue-2026-12-24.tsv`,
non versionné). Pour les guides :
- « حكاية وطن » (2023, livres sectoriels : protection sociale, solidarité, approvisionnement, électricité, santé,
  eau) : bilans gouvernementaux en infographies (p. ex. 10557, 23 p.), chiffres de communication sans source
  primaire ; au mieux des recoupements ;
- étude 10375 (juillet 2024, 40 p.) : évaluation de la protection sociale au regard de l'initiative « حياة كريمة » ;
- sondage 4875 (2020) : opinion sur l'initiative « ما يغلاش عليك » de soutien aux consommateurs ;
- aucun texte juridique. Intérêt faible à moyen ; outil prêt si un chapitre en a besoin.

**laalaws, résultat (2026-12-24)** : Turnstile franchi par l'humain dans le profil dédié (cookie `cf_clearance` valable
un an). Derrière : page de connexion de « بوابة التشريعات والأحكام », avec création de compte (abonnements et
ventes : 01200444496, 01060099678). Elle porte un avertissement : « يُحظر استخدام الأدوات الآلية ومساعدات الذكاء
الاصطناعي داخل المتصفح لاستخراج المحتوى (البند الخامس عشر) ». **Pilotage par l'agent exclu** (conditions
d'utilisation, clause 15), même avec un compte. Seule voie conforme : recherche manuelle par l'humain, puis capture
par l'agent des pages publiques `TashTxt` d'alamiria.com qu'il désigne. Prix de l'abonnement inconnu (à demander).

**Décision de l'humain (2026-12-24)** : portail laalaws abandonné (option B), ni compte ni abonnement.
