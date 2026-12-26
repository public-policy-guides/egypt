# Passer les sources d'un pays d'un dépôt régional à son dépôt pays (INF-22, pilote Égypte du 2026-12-26)

Convention : `core/docs/conventions/donnees.md` (arborescence pays d'abord) ; sauvegarde :
`roadmap/docs/notes/deplacements-donnees-sauvegarde.md` § 4. **Aucun `mv`, aucune suppression** : les anciens chemins
restent en place jusqu'à une passe de sauvegarde A vérifiée et l'accord de l'auteur, lot par lot.

1. **Manifeste** (`~/data/MANIFEST.yml`, accord) : entrées `policy-guides-sources/<pays>` (`form: git`) et
   `policy-guides-sources/<pays>/corpus` (`form: corpus`, écrivains `ppg-collect`, `ppg-corpus`).
2. **Table de classement** : un script (ici `classer.py`) attribue chaque fichier à `corpus/<producteur>/`, producteur =
   auteur du document (lois → `jo`, arrêtés → `waqai` ou l'équivalent du pays, presse → `presse/<titre>`, traductions et
   consolidations → leur auteur), hébergeur = site d'origine ; relire les cas « ? » un par un (ici 12 sur 490).
   Sortie : `correspondance.csv` (ancien, nouveau, producteur, hébergeur, règle).
3. **Liens physiques** : `os.link` (ou `cp -al`) de chaque fichier vers son nouveau chemin. Les journaux hérités
   (`SHA256SUMS`, `capture.txt`) sont liés sous un nom suffixé `-mena`.
4. **Catalogue** : `corpus/provenance.csv` (fichier, url, date_collecte, octets, sha256, pages, statut, note), SHA256
   recalculés et comparés aux SHA256SUMS hérités (0 écart attendu), URL et date reprises de `capture.txt`, hébergeur dans
   `note`. Contrôle : `ppg-catalog check corpus`.
5. **Dépôt git** : bloc du pays extrait du registre régional (`sources/registre.yml`, même clé de pays), séries,
   scripts du pays et outils de capture copiés ; chemins du registre réécrits avec la table (`corpus/<pays-fr>/x` →
   `corpus/<producteur>/x`), résidus repris à la main (motifs `<année>`, `ocr/*.txt`) ; scripts : lecture du corpus
   par nom (`next(CORPUS.rglob(nom))`). `.gitignore` : `corpus/*` sauf `corpus/provenance.csv`. Preuve : relancer les
   scripts, séries identiques à celles du dépôt régional (`cmp`), tests verts. Premier commit, remote
   `benjello/policy-guides-sources-<pays>` (privé).
6. **Contrôles** (roadmap) : `ppg-repath table <ABS ancien> <ABS nouveau> -o table.csv` sans `missing` (chemins
   ABSOLUS avant core #193 ; depuis, un arbre relatif est cherché sous --root puis dans le dossier courant, et un arbre
   introuvable ou une table vide sort en code 2) ; `find <pays>/corpus -type f -links 1` réduit aux
   fichiers neufs (ici `provenance.csv`) ; `df` inchangé.
7. **Guide** : `socle.toml` (`voisins`), scripts qui lisent les séries ou le corpus, `AGENTS.md`, commentaires de
   `references.py` ; `ppg-repath rewrite --table table.csv <fichiers>` (essai à blanc, puis `--apply`) ; ne pas lui
   donner le dossier qui contient la table (il la réécrivait avant core #193 ; il n'écrit plus jamais une table).
   `ppg-repath rewrite --repo mena=egypt` (répétable, core #193) réécrit aussi les chemins relatifs au dépôt. Les notes de chantier datées gardent leurs anciens
   chemins (résidus assumés). Preuve : séries `data/series` et contrôles identiques (md5), `ppg-verify-all` OK.
8. **Plus tard, avec accord** : PR dans le dépôt régional (bloc du pays remplacé par un renvoi), suppression de
   `corpus/<pays-fr>` après une passe A vérifiée.
   Égypte (décision Q81 du 26/12) : PR mena #6 fusionnée (bloc `egypte: []` + renvoi commenté, rien supprimé) ;
   suppression de `mena/corpus/egypte` et des scripts `egypte_*` au feu de roadmap (passe A incluant egypt).

Pilote Égypte : 490 fichiers (64 dossiers producteur), 487 lignes de catalogue, 0 écart de SHA256, 20 séries
identiques sauf un diagnostic (lignes « ok » en plus : diagnostic de mena antérieur au script), 20 tests verts.
