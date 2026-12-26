"""Comptes nationaux de l'Égypte : instantanés (data/seriescache/) + catalogue + contrôles.

Lit les JSON bruts capturés dans ${POLICY_GUIDES_SOURCES:-~/data/policy-guides-sources}/egypt/corpus/<producteur>/ :
  mped-*  : MPED « National Accounts Data », POST /GrossDomestic/GetReport (PIB par dépenses ; VAB par activité)
  fmi-gfs-ssuc-egy-* : FMI GFS (SDMX), flux de trésorerie des administrations publiques S13.
Une valeur « N/A » ou absente reste une case vide (jamais imputée). Une série par variable, une famille
par édition de source : aucun raccord entre bases. Écrit aussi data/controles/*.csv et catalog.yml
(entrées générées entre les marqueurs ; ne pas éditer à la main). Sortie : un bilan de quelques lignes.

    uv run python scripts/comptes_nationaux_eg.py
"""
from __future__ import annotations

import csv
import json
import os
import re
import sys
from decimal import Decimal
from pathlib import Path

import yaml

RACINE = Path(__file__).resolve().parent.parent
CORPUS = Path(os.environ.get("POLICY_GUIDES_SOURCES", Path.home() / "data/policy-guides-sources")) / "egypt/corpus"


def _trouver(nom: str) -> Path:
    """Fichier brut sous corpus/<producteur>/ du dépôt de sources de l'Égypte."""
    return next(CORPUS.rglob(nom), CORPUS / nom)


def _cite(nom: str) -> str:
    """Chemin cité dans le catalogue : corpus/<producteur>/<nom>."""
    return "corpus/" + _trouver(nom).relative_to(CORPUS).as_posix()
CACHE = RACINE / "data/seriescache"
CONTROLES = RACINE / "data/controles"
DATE = "2026-12-22"
MPED_URL = "https://mped.gov.eg/GrossDomestic?lang=en"
FMI_URL = "https://api.imf.org/external/sdmx/2.1/data/GFS_SSUC/EGY.*.*.*.*.*?startPeriod=1990"
FMI_DOC = "https://data.imf.org (Government Finance Statistics, GFS_SSUC)"

# libellé MPED -> (variable, code SCN 2008, libellé français)
DEPENSES = {
    "Private consumption": ("conso_privee", "P.3 (S.14+S.15)", "Consommation finale privée"),
    "Government consumption": ("conso_publique", "P.3 (S.13)", "Consommation finale des administrations publiques"),
    "Gross capital formation": ("fbc", "P.5", "Formation brute de capital"),
    "Public Investment": ("investissement_public", "P.51g (public, à confirmer)", "Investissement public"),
    "Private Investment": ("investissement_prive", "P.51g (privé, à confirmer)", "Investissement privé"),
    "Change in Inventory": ("variation_stocks", "P.52+P.53", "Variation des stocks"),
    "Exports of goods and services": ("exportations", "P.6", "Exportations de biens et services"),
    "Imports of goods and services": ("importations", "P.7", "Importations de biens et services"),
    "Gross Domestic Product at market prices": ("pib", "B.1*g", "PIB aux prix du marché"),
}
ACTIVITES = {  # libellé MPED -> (variable, libellé français, parent)
    "Agriculture Forestry Fishing": ("agriculture", "Agriculture, sylviculture, pêche", None),
    "Mining Quarrying": ("industries_extractives", "Industries extractives", None),
    "Petroleum": ("petrole", "dont pétrole", "industries_extractives"),
    "Gas": ("gaz", "dont gaz", "industries_extractives"),
    "Other Extraction": ("autres_extractives", "dont autres extractions", "industries_extractives"),
    "Manufacturing Industries": ("industries_manufacturieres", "Industries manufacturières", None),
    "petroleum Refining": ("raffinage", "dont raffinage du pétrole", "industries_manufacturieres"),
    "Other Manufacturing": ("autres_manufacturieres", "dont autres industries manufacturières", "industries_manufacturieres"),
    "Electricity": ("electricite", "Électricité", None),
    "Water Sewerage Remediation Activitie": ("eau_assainissement", "Eau, assainissement, dépollution", None),
    "Construction": ("construction", "Construction", None),
    "Transportation And Storage": ("transports", "Transports et entreposage", None),
    "Communication": ("communication", "Communication", None),
    "Information": ("information", "Information", None),
    "Suezc Canal": ("canal_suez", "Canal de Suez", None),
    "Wholesale And Retail Trade": ("commerce", "Commerce de gros et de détail", None),
    "Financial Intermediaries Auxiliary Services": ("finance", "Intermédiation financière et services auxiliaires", None),
    "Social Security And Insurance": ("securite_sociale_assurance", "Sécurité sociale et assurance", None),
    "Accommodation And Food Service Activities": ("hebergement_restauration", "Hébergement et restauration", None),
    "Real Estate Activitie": ("immobilier", "Activités immobilières", None),
    "Real Estate Ownership": ("immobilier_propriete", "dont propriété immobilière", "immobilier"),
    "Business Services": ("services_aux_entreprises", "dont services aux entreprises", "immobilier"),
    "General Government": ("administration_publique", "Administration publique", None),
    "Social Services": ("services_sociaux", "Services sociaux", None),
    "Education": ("education", "dont éducation", "services_sociaux"),
    "Health": ("sante", "dont santé", "services_sociaux"),
    "Other Services": ("autres_services", "dont autres services", "services_sociaux"),
    "Total GDP (Total Gross Value Added)": ("total", "Total (valeur ajoutée brute totale)", None),
}
GFS = {  # indicateur FMI -> (variable, code SCN/GFSM, libellé)
    "G1_TCB_CAB": ("recettes", "GFS 1 (≈ P.1 hors ventes… cf. GFSM 2014)", "Recettes"),
    "G11_TCB_CAB": ("impots", "D.2+D.5+D.91", "Impôts"),
    "G12_TCB_CAB": ("cotisations_sociales", "D.61", "Cotisations sociales"),
    "G13_TCB_CAB": ("dons_recus", "D.74 (reçus)", "Dons reçus"),
    "G14_TCB_CAB": ("autres_recettes", "D.4+D.7+P.11/P.12", "Autres recettes"),
    "G2_TCB_CAB": ("depenses_courantes", "GFS 2", "Dépenses courantes (expense)"),
    "G21_TCB_CAB": ("remuneration_salaries", "D.1", "Rémunération des salariés"),
    "G22_TCB_CAB": ("biens_services", "P.2", "Utilisation de biens et services"),
    "G24_TCB_CAB": ("interets", "D.41", "Intérêts payés"),
    "G25_TCB_CAB": ("subventions", "D.3", "Subventions"),
    "G26_TCB_CAB": ("dons_verses", "D.74 (versés)", "Dons versés"),
    "G27_TCB_CAB": ("prestations_sociales", "D.62+D.632", "Prestations sociales"),
    "G28_TCB_CAB": ("autres_depenses", "D.7 autres", "Autres dépenses"),
    "G31_A_TCB_CAB": ("investissement_non_financier", "P.5+NP", "Investissement en actifs non financiers"),
    "G2M_TCB_CAB": ("depenses_totales", "GFS 2M", "Dépenses totales (expenditure)"),
    "GNLB_TCB_CAB": ("capacite_besoin_financement", "B.9", "Capacité / besoin de financement"),
    "GPB_TCB_CAB": ("solde_primaire", "B.9 + D.41", "Solde primaire"),
}


def periode(lbl: str) -> str:
    """« 2026/2025 » (MPED : exercice écrit à l'envers) -> « 2025/26 »."""
    a, b = lbl.split("/")
    return f"{b}/{a[-2:]}"


def charge_mped(nom: str) -> dict:
    return json.loads((_trouver(nom)).read_text(), parse_float=Decimal, parse_int=Decimal)


def table_mped(nom: str) -> tuple[list[str], dict[str, dict[str, Decimal | None]]]:
    d = charge_mped(nom)
    cols = d["headerColumns"]
    iy = cols.index("Fiscal Year") if "Fiscal Year" in cols else cols.index("Year")
    iu = cols.index("Unit")
    res: dict[str, dict[str, Decimal | None]] = {c: {} for c in cols[iu + 1:]}
    for r in d["result"]:
        p = periode(r[iy])
        for c, v in zip(cols[iu + 1:], r[iu + 1:]):
            res[c][p] = v if isinstance(v, Decimal) else None
    return cols[iu + 1:], res


def decimales(x: Decimal) -> int:
    return max(0, -x.as_tuple().exponent)


def unite_zeros(x: Decimal) -> int:
    s = format(x, "f").split(".")[0]
    return len(s) - len(s.rstrip("0")) if s.strip("0") else 6


def ecrire(sid: str, valeurs: dict[str, Decimal | None], base: str, source: str) -> int:
    """Écrit la série ; une série sans aucune valeur n'est pas écrite (écriture complète ou rien)."""
    CACHE.mkdir(parents=True, exist_ok=True)
    if all(v is None for v in valeurs.values()):
        (CACHE / f"{sid}.csv").unlink(missing_ok=True)
        return 0
    n = 0
    with (CACHE / f"{sid}.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["periode", "valeur", "base", "source"])
        for p in sorted(valeurs, key=lambda s: int(s[:4])):
            v = valeurs[p]
            if v is None:
                continue
            w.writerow([p, format(v, "f"), base, source])
            n += 1
    return n


def contr(rows: list, nom: str, per, attendu: Decimal, trouve: Decimal, tol: Decimal, regle: str):
    ecart = trouve - attendu
    rows.append([nom, per, str(attendu), str(trouve), str(ecart), str(tol), "ok" if abs(ecart) <= tol else "ECART", regle])


def main() -> int:
    catalog, controles = [], []
    bilan = {}
    # ---- PIB par dépenses (courant, constant 2021/22) ----
    for fam, fichier, unite, base, ttl in [
        ("eg.mped_pib_depenses_courant", "mped-pib-depenses-prix-courants-2026-12-22-en.json", "milliards de livres égyptiennes (EGP)", "prix courants", "PIB par composante de la dépense, prix courants"),
        ("eg.mped_pib_depenses_constant_2021_22", "mped-pib-depenses-prix-constants-2021-22-2026-12-22-en.json", "milliards de livres égyptiennes (EGP), prix 2021/22", "2021/22", "PIB par composante de la dépense, prix constants 2021/22"),
    ]:
        cols, t = table_mped(fichier)
        src = f"MPED, National Accounts Data, GDP by expenditure ({'constant 2021/22' if 'constant' in fam else 'current'} prices), consulté le {DATE}"
        n = 0
        for lib, (var, code, fr) in DEPENSES.items():
            sid = f"{fam}.{var}"
            k = ecrire(sid, t[lib], base, src)
            if not k:      # colonne entièrement « N/A » à la source (prix constants) : pas de série
                continue
            n += k
            catalog.append(dict(id=sid, famille=fam, titre=f"{ttl} : {fr}", unite=unite, perimetre="Égypte, économie totale (S.1)",
                                frequence="A", base=base, code_scn=code, exercice="juillet-juin (« 2025/26 » = juil. 2025-juin 2026)",
                                sources=[dict(nom="MPED — National Accounts Data (Gross Domestic Product, GetReport sheet 1)", url=MPED_URL, consulte_le=DATE)],
                                caveats=["Brut : " + _cite(fichier), "Cases « N/A » de la source laissées vides ; SCN 1993 avec amendements 2008 (MPED).",
                                         "Base 2021/22 (constant) ; aux prix courants, la série juxtapose les bases sans raccord : 2008/09-2024/25 identiques aux annuaires CAPMAS et notes MPED de pib-prix-marche.csv (base 2006/07 jusqu'en 2009/10, 2016/17 de 2010/11 à 2021/22, 2021/22 ensuite ; recoupement tests/test_recoupements.py)."]))
        bilan[fam] = n
        # contrôles
        for p in sorted(t["Private consumption"], key=lambda s: int(s[:4])):
            g = lambda k: t[k].get(p)
            comp = [g("Private consumption"), g("Government consumption"), g("Gross capital formation"), g("Exports of goods and services"), g("Imports of goods and services")]
            pib = g("Gross Domestic Product at market prices")
            if pib is not None and all(c is not None for c in comp):
                tol = sum(Decimal("0.5") * Decimal(10) ** -max(decimales(x), 1) for x in comp + [pib])
                contr(controles, fam, p, pib, comp[0] + comp[1] + comp[2] + comp[3] - comp[4], tol, "P.3 privé + P.3 public + P.5 + P.6 − P.7 = B.1*g")
            parts = [g("Public Investment"), g("Private Investment"), g("Change in Inventory")]
            fbc = g("Gross capital formation")
            if fbc is not None and all(c is not None for c in parts):
                tol = sum(Decimal("0.5") * Decimal(10) ** -max(decimales(x), 1) for x in parts + [fbc])
                contr(controles, fam, p, fbc, sum(parts), tol, "investissement public + privé + variation des stocks = formation brute de capital")
    # ---- VAB par activité (courant) ----
    fams = {"total": ("mped-vab-activites-total-prix-courants-2026-12-22-en.json", "Total"),
            "public": ("mped-vab-activites-public-prix-courants-2026-12-22-en.json", "secteur public"),
            "prive": ("mped-vab-activites-prive-prix-courants-2026-12-22-en.json", "secteur privé")}
    tabs = {}
    for k, (fichier, lib_s) in fams.items():
        cols, t = table_mped(fichier)
        tabs[k] = t
        fam = f"eg.mped_vab_activites_courant_{k}"
        src = f"MPED, National Accounts Data, GDP by economic activity (current prices, {lib_s}), consulté le {DATE}"
        n = 0
        for lib, (var, fr, parent) in ACTIVITES.items():
            sid = f"{fam}.{var}"
            n += ecrire(sid, t[lib], "prix courants", src)
            catalog.append(dict(id=sid, famille=fam, titre=f"Valeur ajoutée brute au coût des facteurs, {lib_s} : {fr}", unite="millions de livres égyptiennes (EGP)",
                                perimetre=f"Égypte, {lib_s}" + (" (distinction publique/privée MPED, non un secteur institutionnel SCN)" if k != "total" else ""),
                                frequence="A", base="prix courants", code_scn="B.1g par activité (au coût des facteurs MPED, à confirmer)",
                                exercice="juillet-juin", sources=[dict(nom="MPED — National Accounts Data (Gross Domestic Product, GetReport sheet 2)", url=MPED_URL, consulte_le=DATE)],
                                caveats=["Brut : " + _cite(fichier), "Cases « N/A » vides" + ("; exercices 2022/23-2024/25 absents de la réponse MPED pour public et privé." if k != "total" else "."), "Publique/privée = propriété de l'unité, pas S.13/S.11."]))
        bilan[fam] = n
    t = tabs["total"]
    mains = [v[0] for l, v in ACTIVITES.items() if v[2] is None and l != "Total GDP (Total Gross Value Added)"]
    inv = {v[0]: l for l, v in ACTIVITES.items()}
    kids = {}
    for l, v in ACTIVITES.items():
        if v[2]:
            kids.setdefault(v[2], []).append(l)
    for k, tt in tabs.items():
        for p in sorted(tt["Total GDP (Total Gross Value Added)"], key=lambda s: int(s[:4])):
            tot = tt["Total GDP (Total Gross Value Added)"][p]
            vals = [tt[inv[m]].get(p) for m in mains]
            if tot is not None and all(v is not None for v in vals):
                contr(controles, f"vab_{k}", p, tot, sum(vals), Decimal("0.05") * (len(vals) + 1), "total VAB = somme des branches principales")
            for par, enf in kids.items():
                pv = tt[inv[par]].get(p)
                ev = [tt[e].get(p) for e in enf]
                if pv is not None and all(v is not None for v in ev):
                    contr(controles, f"vab_{k}_{par}", p, pv, sum(ev), Decimal("0.05") * (len(ev) + 1), "branche = somme de ses sous-branches")
    for p in t["Total GDP (Total Gross Value Added)"]:
        for l in ACTIVITES:
            a, b, c = (tabs[k][l].get(p) for k in ("total", "public", "prive"))
            if None not in (a, b, c):
                contr(controles, "vab_public_prive", p + "|" + l, a, b + c, Decimal("0.15"), "public + privé = total")
    # ---- FMI GFS S13 ----
    d = json.loads((_trouver("fmi-gfs-ssuc-egy-2026-12-22-en.json")).read_text(), parse_float=Decimal, parse_int=Decimal)
    s = d["structure"]
    dims = s["dimensions"]["series"]
    obs = [o["id"] for o in s["dimensions"]["observation"][0]["values"]]
    scales = [v["id"] for a in s["attributes"]["series"] if a["id"] == "SCALE" for v in a["values"]]
    gfs: dict[str, dict[str, Decimal | None]] = {}
    gfs_b: dict[str, dict[str, Decimal | None]] = {}  # S1311B : administration centrale budgétaire
    for k, v in d["dataSets"][0]["series"].items():
        ix = [int(i) for i in k.split(":")]
        sec, ind, tr = dims[1]["values"][ix[1]]["id"], dims[3]["values"][ix[3]]["id"], dims[4]["values"][ix[4]]["id"]
        if sec not in ("S13", "S1311B") or tr != "XDC" or ind not in GFS:
            continue
        # valeurs en EGP (unités), imprimées en millions d'EGP (6 zéros finaux) ; l'attribut SCALE ne sert pas
        valeurs = {obs[int(o)]: (Decimal(str(x[0])) if x[0] is not None else None) for o, x in v["observations"].items()}
        if sec == "S13":
            gfs[ind] = valeurs
        else:
            gfs_b[ind] = valeurs
    fam = "eg.fmi_gfs_s13_tresorerie"
    n = 0
    for ind, (var, code, fr) in GFS.items():
        vals = {p: (x / 10**6 if x is not None else None) for p, x in gfs.get(ind, {}).items()}
        sid = f"{fam}.{var}"
        n += ecrire(sid, vals, "GFS (base caisse)", f"FMI, GFS, Statement of Sources and Uses of Cash, S13, Égypte, consulté le {DATE}")
        catalog.append(dict(id=sid, famille=fam, titre=f"Administrations publiques (S.13), flux de trésorerie : {fr}", unite="millions de livres égyptiennes (EGP)",
                            perimetre="Égypte, administrations publiques (S.13) ; année notée en année civile par le FMI (exercice juil.-juin non précisé)",
                            frequence="A", base="GFS base caisse (GFSM 2001/2014)", code_scn=code,
                            sources=[dict(nom="FMI — Government Finance Statistics, GFS_SSUC (SDMX, api.imf.org)", url=FMI_URL, consulte_le=DATE)],
                            caveats=["Brut : " + _cite("fmi-gfs-ssuc-egy-2026-12-22-en.json"), "Base caisse, non SCN : pas de D.45/D.99 ni de consommation de capital fixe ; codes SCN indicatifs.",
                                     "Sous-secteurs : S1311B versé (dépenses totales, intérêts, famille eg.fmi_gfs_s1311b_tresorerie) ; S13112, S1314, S1321 disponibles à la source, non versés."]))
    bilan[fam] = n
    # S1311B (administration centrale budgétaire) : périmètre du budget de l'État (FMI, CR 10/94 p. 29-30) ;
    # seuls les postes qui ne se recoupent pas avec S13 (dépenses totales, intérêts) sont versés.
    fam = "eg.fmi_gfs_s1311b_tresorerie"
    n = 0
    for ind in ("G2M_TCB_CAB", "G24_TCB_CAB"):
        var, code, fr = GFS[ind]
        vals = {p: (x / 10**6 if x is not None else None) for p, x in gfs_b.get(ind, {}).items()}
        sid = f"{fam}.{var}"
        n += ecrire(sid, vals, "GFS (base caisse)", f"FMI, GFS, Statement of Sources and Uses of Cash, S1311B, Égypte, consulté le {DATE}")
        catalog.append(dict(id=sid, famille=fam, titre=f"Administration centrale budgétaire (S.1311B), flux de trésorerie : {fr}", unite="millions de livres égyptiennes (EGP)",
                            perimetre="Égypte, administration centrale budgétaire (S.1311B : budget de l'État, collectivités locales comprises) ; année civile du FMI = fin de l'exercice juil.-juin",
                            frequence="A", base="GFS base caisse (GFSM 2001/2014)", code_scn=code,
                            sources=[dict(nom="FMI — Government Finance Statistics, GFS_SSUC (SDMX, api.imf.org)", url=FMI_URL, consulte_le=DATE)],
                            caveats=["Brut : " + _cite("fmi-gfs-ssuc-egy-2026-12-22-en.json"), "Égal au budget de l'État (البيان المالي) à 0,5 Md EGP près ; S.13 ajoute la NIB et les caisses de sécurité sociale, consolidées (FMI, CR 10/94 p. 30)."]))
    bilan[fam] = n
    g = lambda i, p: gfs[i].get(p)
    ind = {"R": "G1_TCB_CAB", "T": "G11_TCB_CAB", "C": "G12_TCB_CAB", "D": "G13_TCB_CAB", "A": "G14_TCB_CAB", "E": "G2_TCB_CAB",
           "W": "G21_TCB_CAB", "B": "G22_TCB_CAB", "I": "G24_TCB_CAB", "S": "G25_TCB_CAB", "Dv": "G26_TCB_CAB", "P": "G27_TCB_CAB",
           "O": "G28_TCB_CAB", "K": "G31_A_TCB_CAB", "EM": "G2M_TCB_CAB", "N": "GNLB_TCB_CAB", "PB": "GPB_TCB_CAB"}
    regles = [("R", ["T", "C", "D", "A"], "recettes = impôts + cotisations + dons + autres"),
              ("E", ["W", "B", "I", "S", "Dv", "P", "O"], "dépenses courantes = D.1+P.2+intérêts+subventions+dons versés+prestations+autres"),
              ("EM", ["E", "K"], "dépenses totales = dépenses courantes + investissement non financier"),
              ("N", ["R", "-EM"], "B.9 = recettes − dépenses totales"),
              ("PB", ["N", "I"], "solde primaire = B.9 + intérêts")]
    for p in sorted(gfs["G1_TCB_CAB"]):
        for tot, parts, regle in regles:
            ids = [ind[x.lstrip("-")] for x in parts]
            vals = [g(i, p) for i in ids] + [g(ind[tot], p)]
            if None in vals:
                continue
            calc = sum((-1 if x.startswith("-") else 1) * g(ind[x.lstrip("-")], p) for x in parts)
            tol = sum(Decimal("0.5") * Decimal(10) ** min(unite_zeros(v), 6) for v in vals) / 10**6  # demi-unité d'impression, en millions
            contr(controles, "gfs_s13", p, g(ind[tot], p) / 10**6, calc / 10**6, tol, regle)
    # ---- écritures ----
    CONTROLES.mkdir(parents=True, exist_ok=True)
    with (CONTROLES / "comptes-nationaux-eg-controles.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["serie", "periode", "attendu", "calcule", "ecart", "tolerance", "resultat", "regle"])
        w.writerows(controles)
    # Séries de contrôle (recoupements, tests/test_recoupements.py) : aucune page ne les trace (ppg-sanity).
    for e in catalog:
        e.setdefault("caveats", []).append("Série de contrôle (recoupements) : tracée dans aucune page.")
    cat = yaml.safe_dump(catalog, allow_unicode=True, sort_keys=False, width=140)
    ent = ("# Catalogue des séries de l'Égypte. Validé par socle.serie.charger_catalogue().\n"
           "# Entrées des comptes nationaux GÉNÉRÉES par scripts/comptes_nationaux_eg.py (ne pas éditer à la main).\n"
           "# Une famille par édition de source, jamais de raccord implicite entre bases ou éditions.\n")
    (RACINE / "catalog.yml").write_text(ent + cat, encoding="utf-8")
    ok = sum(1 for r in controles if r[6] == "ok")
    ec = [r for r in controles if r[6] != "ok"]
    print(f"séries : {sum(bilan.values())} valeurs dans {len(catalog)} fichiers ; " + ", ".join(f"{k.split('.')[1]}={v}" for k, v in bilan.items()))
    print(f"contrôles : {len(controles)} dont {ok} dans la tolérance, {len(ec)} écarts")
    return 0


if __name__ == "__main__":
    sys.exit(main())
