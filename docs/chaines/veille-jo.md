# Fiche de chaîne — veille du Journal officiel (dépôt SIS)

Chantier roadmap TXT-24. Objet : repérer, à chaque passage, les numéros du *Journal officiel* (الجريدة الرسمية) et des
*Waqa'i* (الوقائع المصرية) **nouvellement versés** qui touchent un dispositif du guide, pour les capturer et les lire.

## Source

Dépôt DSpace du Service d'information de l'État, `https://mediadr.sis.gov.eg`, collection `123456789/69244`
(copies électroniques de l'Imprimerie nationale, « لا يعتد بها عند التداول » : copie, non original). Couverture au
27/12/2026 : 5/2024 → 5/2026 (1 681 numéros ; lacune du 11/5 au 27/6/2024 ; aucun numéro de 2023). Certificat TLS
incomplet : `--insecure`.

## Commandes (socle : `ppg-dspace`)

Depuis la racine du dépôt egypt ; textes hors `~/data`, dans `~/.cache/ppg/sis/` (cache persistant, non versionné).

```sh
# 1. index (≈ 17 pages, quelques minutes)
uv run ppg-dspace index https://mediadr.sis.gov.eg 123456789/69244 -o ~/.cache/ppg/sis/idx.csv --insecure
# 2. plein texte des seuls numéros nouveaux (les fichiers présents sont sautés) ; borner par --since pour aller vite
uv run ppg-dspace fulltext ~/.cache/ppg/sis/idx.csv ~/.cache/ppg/sis/txt --insecure --since 2026-05
# 3. relevé : une ligne par (motif, numéro) ; « new » = absent du relevé précédent
uv run ppg-dspace watch docs/chaines/veille-jo-motifs.csv ~/.cache/ppg/sis/txt -o docs/chaines/veille-jo-releve.csv
```

Mémoire : léger (réseau + pdftotext) ; le lancer sous `systemd-run --user --scope -q -p MemoryMax=4G` par prudence.

## Paramètres du pays

- `veille-jo-motifs.csv` : `id,pattern,regex,note`. Motifs écrits en arabe ordinaire : la normalisation du socle
  (ة→ه, أ/إ/آ→ا, « لا »→« ال », chiffres) est appliquée au motif comme au texte. Ligne dont l'id commence par `#` :
  désactivée. Regex (`regex=1`) : chiffres et métacaractères permis (`20\d\d`), depuis core bf41eb4.
- `veille-jo-releve.csv` : relevé versionné (sert d'état pour la colonne `new`). Premier relevé : 27/12/2026, sur
  1 667 numéros convertis (82 occurrences, 14 motifs ; électricité, carburants, loi de règlement : 0).

## Triage d'un passage

1. Lire les lignes `new=1` ; écarter les simples visas (« وعلى القانون رقم … » : le texte est cité, non modifié).
2. Pour un texte qui modifie un dispositif du guide : capture `ppg-capture --insecure` depuis
   `~/data/policy-guides-sources/egypt` (branche + PR du dépôt de sources), entrée au registre, lecture sur l'image.
3. Verser au backlog ce qui est retenu (numéro, date, handle) ; commiter le relevé avec la PR.

## Limites connues

- Le dépôt ne verse ni les décisions tarifaires de l'électricité ni les prix des carburants (aucune sur 5/2024-5/2026) :
  ces motifs restent à 0 ; la source de ces prix est le communiqué officiel.
- Couche texte parfois fautive (ligatures, ordre des mots inversé) : un motif trop long peut manquer ; préférer des
  motifs courts et distinctifs.
- Échecs réseau de `fulltext` : relancer (reprise automatique). Au 27/12 : handles 70194, 75170, 76130 en échec.
