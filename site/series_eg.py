"""Lecture des séries figées (data/series) pour les pages du site.

Les séries sont des instantanés versionnés : le rendu ne lit jamais la source vive. Les
regroupements ci-dessous ne font qu'additionner des postes publiés ; ils sont documentés dans
les pages (« Comment ces repères sont constitués »).
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd
from ppg_core.constant_currency import link_index, to_constant_frame

DATA = Path(__file__).resolve().parent.parent / "data" / "series"

LIBELLES_BUDGET = {
    "impots": "Taxes",
    "dons": "Grants",
    "autres_recettes": "Other revenue",
    "recettes": "Revenue",
    "salaires": "Wages and compensation",
    "biens_services": "Purchases of goods and services",
    "interets": "Interest",
    "subventions_prestations": "Subsidies, grants and social benefits",
    "autres_depenses": "Other expenditure",
    "investissements": "Investments",
    "depenses": "Expenditure",
}

# Regroupement des ~60 postes du tableau « الدعم والمنح والمزايا الاجتماعية » en neuf familles.
FAMILLES = {
    "Petroleum products": ["produits_petroliers", "taxes_produits_petroliers"],
    "Electricity": ["electricite"],
    "Ration goods and bread": ["aliments_rationnes"],
    "Other goods (farmers, medicines, water)": [
        "agriculteurs", "medicaments_lait_infantile", "eau"],
    "Contributions to pension funds": ["contributions_caisses_retraite"],
    "Social assistance (ḍamān pension, Takāful and Karāma)": [
        "daman", "takaful_karama", "daman_takaful_karama", "daman_takaful_karama_pension_enfant",
        "pension_enfant", "aides_affaires_sociales"],
    "Health (health insurance, treatment at State expense)": [
        "assurance_sante_eleves", "assurance_sante_femmes_chefs", "assurance_sante_jeunes_enfants",
        "assurance_sante_universelle_demunis", "assurance_sante_demunis_daman",
        "assurance_sante_paysans", "assurance_sante_demunis", "soins_citoyens"],
    "Other social services (transport, grants, housing…)": [
        "transport_voyageurs", "abonnements_etudiants_rail", "abonnements_etudiants_metro",
        "abonnements_etudiants", "lignes_non_rentables_rail", "privileges_rail_metro",
        "effet_impot_foncier", "emploi_jeunes", "autres_prestations_sociales", "dons_aides"],
    "Development and economic activities": [
        "total_developpement", "total_activites_eco", "credits_globaux_entites",
        "besoins_additionnels_reserves"],
}


def budget() -> pd.DataFrame:
    """Grandes masses réalisées, milliards d'EGP, une ligne par poste, une colonne par exercice."""
    d = pd.read_csv(DATA / "budget-realise.csv")
    t = d.pivot(index="poste", columns="exercice", values="egp") / 1e9
    t = t.loc[list(LIBELLES_BUDGET)].rename(index=LIBELLES_BUDGET)
    t.index.name = None
    t.columns.name = None
    return t


def parts_depenses() -> pd.DataFrame:
    """Part de chaque chapitre dans les dépenses réalisées (%)."""
    t = budget()
    dep = t.loc["Expenditure"]
    lignes = [v for k, v in LIBELLES_BUDGET.items()
              if k not in ("impots", "dons", "autres_recettes", "recettes", "depenses")]
    return t.loc[lignes] / dep * 100


def chapitre4_long() -> pd.DataFrame:
    """Chapitre 4 réalisé, millions d'EGP : pour chaque exercice, la dernière édition publiée."""
    d = pd.read_csv(DATA / "chapitre4-realise.csv")
    derniere = d.groupby("annee")["edition"].transform("max")
    return d[d["edition"] == derniere]


def chapitre4_familles() -> pd.DataFrame:
    """Chapitre 4 réalisé par famille (milliards d'EGP), exercices en lignes ; contrôle du total."""
    d = chapitre4_long()
    p = d.pivot(index="annee", columns="code", values="millions_egp").fillna(0)
    out = pd.DataFrame({f: p[[c for c in codes if c in p]].sum(axis=1)
                        for f, codes in FAMILLES.items()})
    ecart = (out.sum(axis=1) - p["total_chapitre4"]).abs()
    assert (ecart <= 3).all(), ecart[ecart > 3]  # arrondis du tableau publié
    out["Total"] = p["total_chapitre4"]
    out.index.name = None
    return out / 1000


def solidarite() -> pd.DataFrame:
    """Versements du ministère de la Solidarité (CAPMAS), millions d'EGP et bénéficiaires."""
    return pd.read_csv(DATA / "solidarite-versements.csv")


def fmt(x: float, dec: int = 1) -> str:
    """Nombre à l'anglaise (virgule des milliers, point décimal), comme le guide jordanien."""
    if pd.isna(x):
        return "–"
    return f"{x:,.{dec}f}"


POSTES_SOLIDARITE = {
    "takaful": "Takāful",
    "karama": "Karāma",
    "takaful_karama": "Takāful and Karāma (not separated)",
    "pensions_mss": "Social security pension (ḍamān)",
    "aides_mss": "One-off aid",
}


def solidarite_tableau(colonne: str = "valeur_m_egp") -> "pd.DataFrame":
    """Versements (millions d'EGP) ou bénéficiaires par exercice et par prestation."""
    d = solidarite()
    t = d.pivot(index="exercice", columns="poste", values=colonne)
    t = t[[c for c in POSTES_SOLIDARITE if c in t]].rename(columns=POSTES_SOLIDARITE)
    t.columns.name = None
    t.index.name = "fiscal year"
    return t


def transferts_bm() -> "pd.DataFrame":
    """Transferts du programme payés sur fonds du ministère des Finances (millions d'EGP) et
    sur le prêt de la Banque mondiale (millions d'USD), états audités."""
    d = pd.read_csv(DATA / "takaful-karama-transferts.csv")
    out = pd.DataFrame({
        "Ministry of Finance funds (EGP m)": d["mof_egp_annee"] / 1e6,
        "World Bank loan (USD m)": d["ibrd_usd_annee"] / 1e6,
    })
    partiel = {"2014/15": " (March-June 2015)", "2023/24": " (July 2023-January 2024)"}
    out.index = (d["annee"] + d["annee"].map(partiel).fillna("")
                 + d["statut"].map({"deduit": " (derived from cumulative totals)", "lu": ""}))
    out.index.name = "fiscal year"
    return out


# --- Prix : IPC urbain de CAPMAS en moyenne d'exercice -----------------------------------------
BASE_CONSTANTS = "2024/25"


def ipc() -> pd.DataFrame:
    """IPC urbain (CAPMAS), moyenne d'exercice, rebasé BASE_CONSTANTS = 100.

    Indices publiés (base 2018/19 = 100) de 2015/16 à 2024/25. Avant 2015/16, CAPMAS ne publie
    pas d'indice d'exercice dans cette base ; colonne `chaine` = True (indice raccordé, calculé) :
    indices d'exercice publiés en base janvier 2010 = 100, raccordés à la base 2018/19 en
    2015/16, exercice publié dans les deux bases. Bulletins CAPMAS, annexe 4/4 : juin 2013, p. PDF
    61 (2008/09-2009/10, lu à l'image) ; juin 2015, p. PDF 61 (2010/11) ; juillet 2016, p. PDF 59
    (2011/12-2015/16, lu à l'image). Taux 2008/09-2010/11 : rapport financier mensuel du MoF de
    février 2012, p.14 (d'après CAPMAS), identiques à ceux des bulletins.
    Contrôles : dans chaque base, indices publiés et taux publiés concordent à 0,15 point près.
    """
    d = pd.read_csv(DATA / "ipc-urbain-exercice.csv").set_index("exercice")
    chaine = d["indice_2018_19"].isna()
    for col in ("indice_2018_19", "indice_jan2010"):
        publie = d[col].dropna()
        for a, b in zip(publie.index[:-1], publie.index[1:]):
            assert abs(publie[a] * (1 + d.loc[b, "taux_pct"] / 100) - publie[b]) <= 0.15, (col, a, b)
    # Base janvier 2010 raccordée derrière la base 2018/19 au premier exercice de celle-ci (2015/16).
    lie = link_index(d["indice_2018_19"].dropna().to_dict(), d["indice_jan2010"].dropna().to_dict(),
                     direction="backward")
    idx = pd.Series(lie).reindex(d.index)
    assert idx.notna().all(), list(idx.index[idx.isna()])
    return pd.DataFrame({"indice": idx / idx[BASE_CONSTANTS] * 100, "chaine": chaine})


def en_constants(t: pd.DataFrame, axe: str = "columns") -> pd.DataFrame:
    """Convertit des montants courants en EGP de BASE_CONSTANTS (valeurs calculées).

    `axe` désigne où se trouvent les exercices : "columns" ou "index"."""
    return to_constant_frame(t, ipc()["indice"].to_dict(), BASE_CONSTANTS, axis=axe)


# --- Prix : IPC urbain de CAPMAS en année civile (montants fixés au 1er janvier) ---------------
BASE_CIVILE = 2025


def ipc_civil() -> pd.Series:
    """IPC urbain (CAPMAS), moyenne d'année civile, rebasé BASE_CIVILE = 100.

    Indices publiés (base 2018/19 = 100), ann. 3/1 « Urban Egypt (Calendar years) » : 2016-2017
    bulletin déc. 2019 p. 69 ; 2018-2020 bulletin 2022 p. 70 ; 2021-2025 bulletin déc. 2025 p. 81.
    Contrôle : indices et taux publiés (annexe 5, bulletin déc. 2025 p. 95) concordent à 0,15 point.
    """
    d = pd.read_csv(DATA / "ipc-urbain-annee-civile.csv").set_index("annee")
    idx = d["indice_2018_19"].dropna()
    for a, b in zip(idx.index[:-1], idx.index[1:]):
        assert abs((idx[b] / idx[a] - 1) * 100 - d.loc[b, "taux_pct"]) <= 0.15, (a, b)
    return idx / idx[BASE_CIVILE] * 100


def _bornes() -> pd.DataFrame:
    return pd.read_csv(DATA / "nosi-bornes-salaire-cotisation.csv").set_index("annee")


def _civil_constants(v: pd.Series) -> pd.Series:
    """Montants courants de l'année civile en EGP de BASE_CIVILE (NaN si l'indice manque)."""
    return to_constant_frame(v.to_frame(), ipc_civil().to_dict(), BASE_CIVILE, axis="index").iloc[:, 0].round(-1)


def bornes_salaire() -> pd.DataFrame:
    """Bornes du salaire de cotisation au 1er janvier : EGP courants (lus) et EGP de BASE_CIVILE
    (calculés, IPC urbain de l'année civile)."""
    b = _bornes()
    t = pd.DataFrame(index=b.index)
    t["Floor<br>(EGP per month)"] = b["plancher_egp"].map(lambda x: fmt(x, 0))
    t["Ceiling<br>(EGP per month)"] = b["plafond_egp"].map(lambda x: fmt(x, 0))
    t[f"Floor<br>({BASE_CIVILE} EGP)"] = _civil_constants(b["plancher_egp"]).map(lambda x: fmt(x, 0))
    t[f"Ceiling<br>({BASE_CIVILE} EGP)"] = _civil_constants(b["plafond_egp"]).map(lambda x: fmt(x, 0))
    t.index.name = "1 January"
    return t


def bornes_pension() -> pd.DataFrame:
    """Pension minimale (65 % du plancher) et maximale (80 % du plafond) à la date d'ouverture du
    droit (loi 148/2019, art. 24) : EGP courants et EGP de BASE_CIVILE (valeurs calculées)."""
    b = _bornes()
    mini, maxi = b["plancher_egp"] * 0.65, b["plafond_egp"] * 0.80
    t = pd.DataFrame(index=b.index)
    t["Minimum pension<br>(EGP per month)"] = mini.map(lambda x: fmt(x, 0))
    t["Maximum pension<br>(EGP per month)"] = maxi.map(lambda x: fmt(x, 0))
    t[f"Minimum pension<br>({BASE_CIVILE} EGP)"] = _civil_constants(mini).map(lambda x: fmt(x, 0))
    t[f"Maximum pension<br>({BASE_CIVILE} EGP)"] = _civil_constants(maxi).map(lambda x: fmt(x, 0))
    t.index.name = "Year of entitlement"
    return t


def exercices_chaines() -> list[str]:
    p = ipc()
    return list(p.index[p["chaine"]])


# --- PIB aux prix du marché (CAPMAS, annuaire statistique, d'après le ministère de la Planification)
def pib() -> pd.Series:
    """PIB aux prix du marché, milliards d'EGP courants, par exercice (2008/09-2024/25).

    Valeurs lues : annuaire 2024, tableau 17-2 (2012/13-2022/23) ; annuaire 2021, tableau 18-2
    (2010/11-2011/12) ; annuaire 2012, tableau 19-1, p.447 du PDF (scan lu à l'image ; 2008/09 :
    1 042,2, 2009/10 : 1 206,6, base 2006/07 ; 2010/11 y vaut 1 371,8 contre 1 371,1 en base
    2016/17) ; notes PIB T4 du ministère de la Planification, tableau 3 (2023/24 : 13 903,
    préliminaire ; 2024/25 : 18 136,3, préliminaire). 2022/23-2024/25 en base 2021/22, 2008/09-2009/10 en base 2006/07, les autres
    en base 2016/17.
    """
    return pd.read_csv(DATA / "pib-prix-marche.csv").set_index("exercice")["pib_md_egp"]


def en_part_du_pib(t: pd.DataFrame) -> pd.DataFrame:
    """Montants en milliards d'EGP (exercices en colonnes) → % du PIB (valeurs calculées).
    Les exercices sans PIB publié restent vides."""
    return t * 100 / pib().reindex(t.columns).values


# Recettes fiscales réalisées par impôt (tableaux d'impôts du البيان المالي, colonnes « فعلى »).
POSTES_IMPOTS = {
    "ir_salaires": "Personal income tax: wages",
    "ir_activites": "Personal income tax: business and professions",
    "ir_fonciere": "Personal income tax: real estate",
    "is_total": "Corporate profits tax",
    "divers_bons_obligations": "Tax on Treasury bills and bonds",
    "autres_revenu": "Other income taxes (stamp, capital, other)",
    "tva_biens_total": "VAT on goods",
    "services_total": "VAT on services",
    "tableau_total": "Table tax (tobacco, petroleum, other)",
    "douanes": "Customs duties",
    "autres_impots": "Other taxes",
}


def impots_long() -> pd.DataFrame:
    """Recettes fiscales réalisées, millions d'EGP : pour chaque exercice et chaque poste, la
    dernière édition qui le donne. L'édition 2025/26 (exercices 2021/22 à 2023/24) donne tous les
    tableaux, TVA et douanes compris, certaines pages transcrites depuis l'image (colonne
    « lecture ») ; les postes qu'elle omet (ligne fusionnée terrains + bâtiments, total ad valorem
    des douanes) restent pris dans l'édition antérieure."""
    d = pd.read_csv(DATA / "impots-realise.csv")
    d = d[(d["tableau"] != "synthese") | d["code"].isin(["autres_impots", "total_impots"])]
    # « autres impôts » : le tableau détaillé prime sur la synthèse pour les exercices qu'il couvre
    detail = set(d.loc[(d["tableau"] == "autres") & (d["code"] == "autres_impots"), "annee"])
    d = d[~((d["tableau"] == "synthese") & (d["code"] == "autres_impots")
            & d["annee"].isin(detail))]
    derniere = d.groupby(["annee", "code"])["edition"].transform("max")
    return d[d["edition"] == derniere]


def impots_postes() -> pd.DataFrame:
    """Recettes fiscales par poste (milliards d'EGP), exercices en lignes ; contrôle du total.

    Regroupements (sommes de lignes publiées) : activités = commerciales et industrielles +
    professions + cessions immobilières ; autres impôts sur le revenu = impôts généraux moins
    personnes physiques, sociétés et bons du Trésor (capitaux mobiliers, timbre, solidarité,
    plus-values, autres), plus l'impôt des personnes physiques sur les revenus des capitaux
    mobiliers (ligne des éditions 2010/11 et 2011/12 : 0 en 2008/09, 35 M en 2009/10).
    """
    p = impots_long().pivot(index="annee", columns="code", values="millions_egp").fillna(0)
    out = pd.DataFrame(index=p.index)
    out["ir_salaires"] = p["ir_salaires"]
    out["ir_activites"] = (p["ir_commercial_industriel"] + p["ir_professions"]
                           + p.get("ir_cessions_immobilieres", 0))
    out["ir_fonciere"] = p["ir_fonciere"]
    out["is_total"] = p["is_total"]
    out["divers_bons_obligations"] = p["divers_bons_obligations"]
    out["autres_revenu"] = (p["impots_generaux"] - p["ir_pp_total"] - p["is_total"]
                            - p["divers_bons_obligations"] + p["ir_capitaux_mobiliers"])
    for c in ("tva_biens_total", "services_total", "tableau_total", "douanes", "autres_impots"):
        out[c] = p[c]
    ecart = (out.sum(axis=1) - p["total_impots"]).abs()
    assert (ecart <= 3).all(), ecart[ecart > 3]  # arrondis du tableau publié
    out = out.rename(columns=POSTES_IMPOTS)
    out["Total taxes"] = p["total_impots"]
    out.index.name = None
    return out / 1000


GRANDS_IMPOTS = {
    "impots_generaux": "Taxes on income and profits",
    "tva": "VAT (general sales tax until 2015/16)",
    "douanes": "Customs duties",
    "autres_impots": "Other taxes",
    "total_impots": "Total taxes",
}
AUTRES_IMPOTS = {
    "autres_developpement_ressources": "Resource development fee",
    "autres_redevance_suez": "Suez Canal royalty",
    "autres_consulaires": "Consular fees",
    "autres_ports_phares": "Port and lighthouse dues",
    "autres_terrains": "Tax on land",
    "autres_batiments": "Tax on buildings",
    "autres_terrains_batiments": "Tax on land and buildings",
    "autres_transfert_propriete": "Property transfer fees",
    "autres_transit_sumed": "SUMED pipeline transit fees",
    "autres_frais_importation": "Administrative fees on imports",
    "autres_permis_travail": "Work permit fees",
    "autres_autres": "Other tax revenue",
    "autres_impots": "Total other taxes",
}


def impots_grands() -> pd.DataFrame:
    """Grandes catégories d'impôts (milliards d'EGP), une ligne par catégorie, exercices en
    colonnes ; contrôle : les quatre catégories font le total (±3 millions d'arrondis)."""
    p = impots_long().pivot(index="annee", columns="code", values="millions_egp")
    t = p[list(GRANDS_IMPOTS)]
    ecart = (t.iloc[:, :4].sum(axis=1) - t["total_impots"]).abs()
    assert (ecart <= 3).all(), ecart[ecart > 3]
    t = t.rename(columns=GRANDS_IMPOTS).T / 1000
    t.columns.name = None
    return t


def impots_autres() -> pd.DataFrame:
    """Détail du tableau « الضرائب الأخرى » (milliards d'EGP), lignes = postes, exercices en
    colonnes. Chaque exercice vient en bloc de la dernière édition qui donne ce tableau (et non
    poste par poste) : l'édition 2024/25 fusionne terrains et bâtiments (« ضريبة الأراضى والمبانى »),
    que les autres éditions séparent."""
    d = pd.read_csv(DATA / "impots-realise.csv")
    d = d[d["tableau"] == "autres"]
    d = d[d["edition"] == d.groupby("annee")["edition"].transform("max")]
    p = d.pivot(index="annee", columns="code", values="millions_egp")
    p = p[[c for c in AUTRES_IMPOTS if c in p.columns]]
    # une seule ligne terrains + bâtiments (somme des lignes publiées, ou ligne fusionnée de 2024/25)
    p["autres_terrains_batiments"] = p["autres_terrains_batiments"].fillna(
        p.pop("autres_terrains").fillna(0) + p.pop("autres_batiments").fillna(0))
    p = p[[c for c in AUTRES_IMPOTS if c in p.columns]]
    ecart = (p.drop(columns="autres_impots").sum(axis=1, min_count=1) - p["autres_impots"]).abs()
    assert (ecart <= 3).all(), ecart[ecart > 3]
    t = p.rename(columns=AUTRES_IMPOTS).T / 1000
    t.columns.name = None
    return t


# --- Cotisations sociales : annuité de l'art. 111 (loi 148/2019) et pensions de la NOSI ---------
def depenses_md() -> pd.Series:
    """Dépenses réalisées de l'État, milliards d'EGP courants, par exercice."""
    return budget().loc["Expenditure"]


def _pct(montant_md: pd.Series, denominateur: pd.Series) -> pd.Series:
    """Montant (milliards d'EGP, indexé par exercice) en % d'un dénominateur ; vide sans dénominateur."""
    return montant_md * 100 / denominateur.reindex(montant_md.index)


def nosi_annuite() -> pd.DataFrame:
    """Annuité de l'art. 111 par mode de paiement (millions d'EGP, projets de budget), avec la part
    des obligations, la part dans la dépense réalisée de l'État et le % du PIB (valeurs calculées)."""
    d = pd.read_csv(DATA / "nosi-annuite-art111.csv")
    v = d.pivot(index="exercice", columns="poste", values="valeur_m_egp")
    calc = d[(d["poste"] == "obligations_chapitre8") & (d["statut"] == "calcule")]["exercice"]
    src = d.drop_duplicates("exercice").set_index("exercice")
    a = v["annuite_art111"]
    t = pd.DataFrame(index=v.index)
    t["Annuity under art. 111<br>(million EGP)"] = a.map(lambda x: fmt(x, 0))
    t["Chapter 4, contributions to pension funds<br>(million EGP)"] = v[
        "chapitre4_contributions_caisses"].map(lambda x: fmt(x, 0))
    t["Bonds, Chapter 8<br>(million EGP)"] = [
        fmt(x, 0) + (" (computed)" if ex in set(calc) else "")
        for ex, x in v["obligations_chapitre8"].items()]
    t["Bonds<br>(% of the annuity)"] = (v["obligations_chapitre8"] / a * 100).map(fmt)
    t["Annuity<br>(% of actual State expenditure)"] = _pct(a / 1000, depenses_md()).map(fmt)
    t["Annuity<br>(% of GDP)"] = _pct(a / 1000, pib()).map(fmt)
    t["Source"] = [f"[@{src.loc[ex, 'source']}, p. {src.loc[ex, 'page']}]" for ex in t.index]
    t.index.name = "Fiscal year"
    return t


def nosi_pensions() -> pd.DataFrame:
    """Pensions versées par la NOSI (CAPMAS), millions d'EGP et effectifs, avec la part dans la
    dépense réalisée de l'État et le % du PIB des pensions versées (valeurs calculées)."""
    d = pd.read_csv(DATA / "nosi-pensions-versees.csv").set_index(["exercice", "poste"])
    tot = d.xs("pensions_nosi", level="poste")
    ad = d.xs("pensions_ayants_droit", level="poste")
    t = pd.DataFrame(index=tot.index)
    t["Pensions paid<br>(million EGP)"] = tot["valeur_m_egp"].map(lambda x: fmt(x, 0))
    t["Pension files, living pensioners and heirs<br>(number)"] = tot["beneficiaires"].map(
        lambda x: fmt(x, 0))
    t["of which heirs' pensions<br>(million EGP)"] = ad["valeur_m_egp"].map(lambda x: fmt(x, 0))
    t["Beneficiaries of heirs' pensions<br>(number)"] = ad["beneficiaires"].map(lambda x: fmt(x, 0))
    t["Pensions paid<br>(% of actual State expenditure)"] = _pct(
        tot["valeur_m_egp"] / 1000, depenses_md()).map(fmt)
    t["Pensions paid<br>(% of GDP)"] = _pct(tot["valeur_m_egp"] / 1000, pib()).map(fmt)
    t.index.name = "Fiscal year"
    return t


POSTES_NOSI_ESCWA = {
    "cotisations": "Insurance contributions",
    "cotisations_vid": "&nbsp;&nbsp;of which old age, disability and death",
    "obligations_tresor": "Public Treasury obligations",
    "revenus_placement": "Investment return",
    "autres_recettes": "Other revenue",
    "total_recettes": "**Total revenue**",
    "depenses_assurance": "Insurance expenditure",
    "pensions_vid": "&nbsp;&nbsp;of which old age, disability and death pensions",
    "droits_ancien_systeme": "Pension rights related to the old system",
    "frais_administratifs": "Administrative expenditure",
    "charges_pertes": "Charges and losses",
    "total_depenses": "**Total expenditure**",
}


def nosi_comptes_escwa() -> pd.DataFrame:
    """Recettes et dépenses de la NOSI selon l'ESCWA (2025), millions d'EGP, telles que publiées
    (tableaux 22 et 24) ; aucune valeur calculée."""
    d = pd.read_csv(DATA / "nosi-comptes-escwa.csv")
    v = d.pivot(index="poste", columns="exercice", values="valeur_m_egp").reindex(
        list(POSTES_NOSI_ESCWA))
    t = v.apply(lambda col: col.map(lambda x: "–" if pd.isna(x) else fmt(x, 0)))
    for p in ("total_recettes", "total_depenses"):
        t.loc[p] = [f"**{x}**" for x in t.loc[p]]
    t.index = [POSTES_NOSI_ESCWA[p] for p in t.index]
    t.index.name = "Item<br>(million EGP)"
    t.columns.name = None
    return t


# --- Subventions : lignes transport, exportations et agriculteurs du البيان 2026/27 -------------
POSTES_TRANSPORT = {
    "transport_voyageurs": "Passenger transport (Cairo and Alexandria authorities)",
    "abonnements_etudiants_rail": "Student passes, railways",
    "abonnements_etudiants_metro": "Student passes, Cairo metro",
    "lignes_non_rentables_rail": "Uneconomic railway lines",
    "privileges_rail_metro": "Concessions (railways and metro)",
    "promotion_exportations": "Export promotion",
    "agriculteurs": "Farmers",
}
COLONNES_BAYAN = {"realise": "actual", "budget": "budget", "attendu": "expected", "projet": "draft"}


def transport_detail() -> pd.DataFrame:
    """Sept lignes du chapitre 4 (millions d'EGP) ; leur somme en % de la dépense réalisée de
    l'État et du PIB, pour les seules colonnes « réalisé » (valeurs calculées)."""
    d = pd.read_csv(DATA / "chapitre4-transport-2026-27.csv")
    d["col"] = d["exercice"] + "<br>(" + d["colonne"].map(COLONNES_BAYAN) + ")"
    ordre = list(dict.fromkeys(d["col"]))
    v = d.pivot(index="code", columns="col", values="millions_egp").loc[
        list(POSTES_TRANSPORT), ordre]
    t = v.map(lambda x: fmt(x, 0)).rename(index=POSTES_TRANSPORT)
    somme = v.sum()
    reel = d.drop_duplicates("col").set_index("col")
    ex = reel["exercice"].where(reel["colonne"] == "realise")
    dep, p = depenses_md(), pib()
    t.loc["Seven lines, total"] = somme.map(lambda x: fmt(x, 0))
    t.loc["Seven lines, % of actual State expenditure"] = [
        fmt(somme[c] / 1000 * 100 / dep.get(ex[c], float("nan"))) if pd.notna(ex[c]) else "–"
        for c in ordre]
    t.loc["Seven lines, % of GDP"] = [
        fmt(somme[c] / 1000 * 100 / p.get(ex[c], float("nan"))) if pd.notna(ex[c]) else "–"
        for c in ordre]
    t.index.name = "Item"
    t.columns.name = None
    return t
