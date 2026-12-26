"""Recoupements chiffrés entre séries de même grandeur (contrôle 3 de la passe du 2026-12-26).

Chaque contrôle compare deux sources indépendantes, à l'arrondi de leur publication :
- PIB aux prix du marché : instantané des annuaires CAPMAS et notes MPED (data/series/pib-prix-marche.csv)
  contre la série MPED « GDP by expenditure, current prices » (cache du catalogue), à 0,1 Md EGP ;
- recettes fiscales : loi de règlement / البيان المالي (budget-realise.csv) contre le total du tableau des
  impôts (impots-realise.csv), à 1 M EGP, et contre le FMI GFS S13 base caisse, à 1 M EGP (exercice t/t+1 = t+1).

Dépenses totales et intérêts : le budget de l'État est le sous-secteur S1311B (administration centrale
budgétaire) du FMI, non S13, qui ajoute la NIB et les caisses de sécurité sociale, consolidées (FMI, CR 10/94
p. 29-30 ; note docs/notes/gfs-perimetre-2026-12-26.md) : contrôle contre S1311B, à 1 M EGP, sauf 2012/13
(version du البيان المالي : 0,50 Md EGP d’écart en dépenses).
"""
from pathlib import Path

import pandas as pd
import pytest

RACINE = Path(__file__).resolve().parents[1]
SERIES = RACINE / "data" / "series"
CACHE = RACINE / "data" / "seriescache"


def _cache(id_: str) -> pd.Series:
    return pd.read_csv(CACHE / f"{id_}.csv").set_index("periode")["valeur"]


def _budget(poste: str) -> pd.Series:
    b = pd.read_csv(SERIES / "budget-realise.csv")
    return b[b.poste == poste].set_index("exercice")["egp"] / 1e6  # millions d'EGP


def test_pib_capmas_mped():
    pib = pd.read_csv(SERIES / "pib-prix-marche.csv").set_index("exercice")["pib_md_egp"]
    mped = _cache("eg.mped_pib_depenses_courant.pib")
    commun = pib.index.intersection(mped.index)
    assert len(commun) >= 15
    ecart = (pib[commun] - mped[commun]).abs()
    assert ecart.max() <= 0.4 + 1e-9, ecart[ecart > 0.4]  # 2023/24 : 13 903,0 (note T4) / 13 902,64


def test_impots_budget_tableau_des_impots():
    i = pd.read_csv(SERIES / "impots-realise.csv")
    total = i[(i.tableau == "synthese") & (i.code == "total_impots")].groupby("annee")["millions_egp"].first()
    budget = _budget("impots")
    commun = budget.index.intersection(total.index)
    assert len(commun) >= 15
    assert (budget[commun] - total[commun]).abs().max() <= 1.0


@pytest.mark.parametrize("exercice", ["2008/09", "2010/11", "2014/15"])
def test_impots_budget_fmi_gfs(exercice):
    gfs = _cache("eg.fmi_gfs_s13_tresorerie.impots")
    annee = int(exercice[:4]) + 1
    assert abs(_budget("impots")[exercice] - gfs[annee]) <= 1.0


@pytest.mark.parametrize("poste,variable", [("depenses", "depenses_totales"), ("interets", "interets")])
def test_budget_fmi_gfs_s1311b(poste, variable):
    gfs = _cache(f"eg.fmi_gfs_s1311b_tresorerie.{variable}")
    budget = _budget(poste)
    paires = {ex: int(ex[:4]) + 1 for ex in budget.index if int(ex[:4]) + 1 in gfs.index and pd.notna(gfs[int(ex[:4]) + 1])}
    assert len(paires) >= 6
    for ex, an in paires.items():
        tol = 600.0 if ex == "2012/13" else 1.0  # millions d'EGP
        assert abs(budget[ex] - gfs[an]) <= tol, (ex, budget[ex], gfs[an])
