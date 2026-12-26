"""Classe corpus/egypte (mena) par producteur = auteur du document ; hébergeur = préfixe du nom."""
import csv, re, sys
from pathlib import Path
SRC = Path.home() / "data/policy-guides-sources/mena/corpus/egypte"
PRESSE = {"youm7","almasryalyoum","almasdar","dostor","elwatan","cnn","cairo24","masrawy","alqaheratimes",
          "amwalalghad","aleqaria","aljarida","ahram","elnabaa","elmuashir","alsolta","almal","vetogate","amay"}
SITES_JURIDIQUES = {"manshurat","lawhub","lawyeregypt","qanun","aldhshan","allied","egylawsite","egyls","laweg","lai",
                    "michaelnabil","mksegypt","cc","eda","eta","wipo","alamiria","amiriya","gafi","egyptera","qarar","jo","waqai"}
PRODUCTEURS = {"mof":"mof","budget":"mof","capmas":"capmas","cbe":"cbe","mped":"mped","nosi":"nosi","uhia":"uhia",
  "eehc":"eehc","mop":"mop","moere":"moere","cabinet":"cabinet","cm":"cabinet","idsc":"idsc","sczone":"sczone",
  "shmff":"shmff","asa":"asa","conseil":"conseil-etat","bm":"worldbank","worldbank":"worldbank","imf":"imf","fmi":"imf",
  "escwa":"escwa","un":"un","usda":"usda","wider":"unu-wider","eces":"eces","arab":"arab-reform-initiative",
  "andersen":"andersen","egyptera":"egyptera","gafi":"gafi","eta":"eta"}
LOI = re.compile(r"(^|-)(loi|dl|decret-loi|decret|decision-pm|decision-pr|qarar-ra-wuzara|qanun|jo)(-|$)")
WAQAI = re.compile(r"(^|-)(waqai|arrete|decision-mof|reglement-tva)(-|$)")
CONSOL = re.compile(r"consolid|recueil")
def classer(nom):
    base = nom.split(".")[0]
    pre = re.split(r"[-_]", base)[0]
    if nom in ("SHA256SUMS","capture.txt") or nom.startswith("idsc-catalogue"):
        return "", "", "métadonnée du corpus (racine)"
    if pre in PRESSE:
        return f"presse/{pre}", pre, "presse (seul document détenu)"
    if CONSOL.search(base):
        prod = PRODUCTEURS.get(pre, pre)
        return prod, pre, "consolidation ou recueil : auteur = qui l'a établi"
    if pre in ("andersen",) or (pre=="wipo" and "-en" in nom):
        return pre, pre, "traduction : auteur = traducteur"
    if pre in SITES_JURIDIQUES or pre in ("qarar",):
        if WAQAI.search(base): return "waqai", pre, "arrêté ou règlement ministériel → al-Waqa'i al-Misriyya"
        if LOI.search(base) or pre in ("qanun","qarar"): return "jo", pre, "loi, décret-loi, décision PM/PR → al-Jarida al-Rasmiyya"
        if pre=="egyptera": return "egyptera", pre, "document de l'EgyptERA"
        if pre=="gafi": return "gafi", pre, "document de la GAFI"
        if pre=="eta": return "eta", pre, "document de l'Autorité fiscale"
        if re.search(r"(^|-)decision(-|$)", base): return "?", pre, "décision : autorité à préciser"
    if pre in PRODUCTEURS: return PRODUCTEURS[pre], pre, "producteur = préfixe"
    if pre == "loi": return "jo", "?", "loi → JO (hébergeur inconnu)"
    return "?", pre, "à classer"
w = csv.writer(sys.stdout)
w.writerow(["fichier","producteur","hebergeur","regle"])
for p in sorted(SRC.iterdir()):
    if p.is_dir(): continue
    w.writerow([p.name, *classer(p.name)])
for p in sorted((SRC/"ocr").iterdir()):
    src = next((q.name for q in SRC.iterdir() if q.is_file() and q.stem == p.stem), None)
    prod = classer(src)[0] if src else "?"
    w.writerow([f"ocr/{p.name}", f"{prod}/ocr" if prod not in ("?","") else "?", "", f"texte dérivé de {src or '?'}"])
