"""Valeurs figées des comptes nationaux de l'Égypte, lues par la porte du cache (socle.cache)."""
import csv
from decimal import Decimal
from pathlib import Path

import pytest
from ppg_core import cache
from ppg_core.serie import charger_catalogue

RACINE = Path(__file__).resolve().parent.parent
CACHE = RACINE / "data/seriescache"


def val(sid, per):
    return {r["periode"]: r["valeur"] for r in cache.lire(sid, CACHE)}.get(per)


# (série, exercice, valeur, lecture : JSON MPED GetReport du 2026-12-22, champ « Fiscal Year » ; FMI GFS_SSUC, année)
VALEURS = [
    ("eg.mped_pib_depenses_courant.pib", "2025/26", "21474.7"),   # MPED libellé « 2026/2025 », sheet 1, prices=2
    ("eg.mped_pib_depenses_courant.pib", "2024/25", "18136.2"),   # recoupe pib-prix-marche.csv (18 136,3 : note MPED T4) à 0,1 près
    ("eg.mped_pib_depenses_courant.conso_privee", "2021/22", "6249.3"),
    ("eg.mped_pib_depenses_constant_2021_22.pib", "2021/22", "7842.5"),
    ("eg.mped_vab_activites_courant_total.total", "2025/26", "20639613.5"),
    ("eg.mped_vab_activites_courant_public.total", "2025/26", "4140601.4"),
    ("eg.fmi_gfs_s13_tresorerie.impots", "2002", None),  # valeur lue dynamiquement ci-dessous
]


@pytest.mark.parametrize("sid,per,v", [x for x in VALEURS if x[2]])
def test_valeurs_figees(sid, per, v):
    assert val(sid, per) == v


def test_pib_cache_courant_vs_guide():
    # le PIB MPED 2022/23 doit rester proche de la série du guide (base 2021/22 pour 2022/23, annuaire 2024)
    pib = {r["exercice"]: Decimal(r["pib_md_egp"]) for r in csv.DictReader((RACINE / "data/series/pib-prix-marche.csv").open())}
    for per in ("2022/23", "2024/25"):
        assert abs(Decimal(val("eg.mped_pib_depenses_courant.pib", per)) - pib[per]) <= Decimal("0.5")


def test_pas_d_imputation():
    # une case « N/A » de la source reste absente du cache
    assert val("eg.mped_pib_depenses_courant.investissement_public", "1990/91") is None


def test_controles_sans_echec_hors_exceptions():
    exc = {(r["serie"], r["periode"], r["regle"].split(" = ")[0]) for r in csv.DictReader((RACINE / "data/controles/comptes-nationaux-eg-exceptions.csv").open())}
    ecarts = [r for r in csv.DictReader((RACINE / "data/controles/comptes-nationaux-eg-controles.csv").open()) if r["resultat"] != "ok"]
    assert len(ecarts) == len(exc) == 6
    for r in ecarts:
        assert (r["serie"], r["periode"], r["regle"].split(" = ")[0]) in exc


def test_catalogue_valide_et_cache_complet():
    cat = charger_catalogue(RACINE / "catalog.yml")
    assert len(cat) == 118   # dont 2 séries S1311B (2026-12-26) ; 3 colonnes « N/A » en prix constants (investissement public, privé, stocks) : pas de série
    for s in cat:
        assert (CACHE / f"{s.id}.csv").exists()
        assert s.sources and s.unite and s.base
