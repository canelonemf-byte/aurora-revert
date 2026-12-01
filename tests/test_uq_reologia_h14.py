# SPDX-License-Identifier: MIT
# Autoría: Lázaro López Paz, El Prat de Llobregat, Barcelona, España,
# con asistencia de inteligencia artificial. ORCID 0000-0001-8601-1963.
"""Tests de code/uq_reologia_h14.py (UQ de forma reológica, H-14; simulación E2).

Comprueban el método (Sobol frente a Ishigami analítico, Poiseuille newtoniano)
y la reproducibilidad con la semilla registrada 20261201. No validan la física.
"""
import json
import math
from pathlib import Path

import numpy as np
import pytest

import uq_reologia_h14 as uq

RAIZ = Path(__file__).resolve().parents[1]


def test_semilla_registrada_distinta_de_42():
    assert uq.SEMILLA == 20261201 and uq.SEMILLA != 42


def test_sobol_reproduce_ishigami_analitico():
    r = uq.sobol(uq.ishigami, [(-math.pi, math.pi)] * 3, 8192, np.random.default_rng(uq.SEMILLA), n_boot=20)
    ref = uq.ishigami_analitico()
    assert r["s1"][:, 0] == pytest.approx(ref["s1"], abs=0.03)
    assert r["st"][:, 0] == pytest.approx(ref["st"], abs=0.03)


def test_poiseuille_newtoniano_tau_igual_mu_gamma():
    # n = 1 anula el adelgazamiento: μ = μ0 constante y τ_w = μ0·4Q/(πR³).
    for gn in (10.0, 100.0, 1000.0):
        tau = uq.tau_pared_poiseuille(gn, np.array(3.313), np.array(1.0), np.array(2.0))
        assert float(tau) == pytest.approx(uq.MU0 * gn, rel=1e-9)


def test_poiseuille_adelgazante_respeta_cotas():
    # Fluido adelgazante: μ∞·γ̇_N < τ_w < μ0·γ̇_N.
    for gn in uq.GAMMA_N_PARED:
        tau = float(uq.tau_pared_poiseuille(gn, *(np.array(uq.CARREAU[k]) for k in uq.NOMBRES)))
        assert uq.MU_INF * gn < tau < uq.MU0 * gn


def test_diferencias_carreau_frente_a_cy_coinciden_con_h14():
    out = uq.correr(N=64)
    dif = {f["magnitud"]: f["dif_cy_vs_carreau_pct"] for f in out["filas"]}
    assert dif["mu_mpa_s_gamma_100"] == pytest.approx(-8.1, abs=0.05)
    assert dif["mu_mpa_s_gamma_1"] == pytest.approx(6.0, abs=0.05)


def test_resultado_registrado_es_reproducible():
    llp = json.loads((RAIZ / "data" / "uq_reologia_h14_llp.json").read_text(encoding="utf-8"))
    assert llp["meta"]["semilla"] == uq.SEMILLA
    assert llp["meta"]["nivel_e"].startswith("E2")
    out = uq.correr(N=llp["datos_clave"]["n_base"])
    for a, b in zip(out["filas"], llp["datos_clave"]["resultados"]):
        assert a["magnitud"] == b["magnitud"]
        assert a["p50"] == pytest.approx(b["p50"], rel=1e-9)
        assert a["s1_n"] == pytest.approx(b["s1_n"], abs=1e-9)


def _sin_null(x):
    if x is None:
        return False
    if isinstance(x, dict):
        return all(_sin_null(v) for v in x.values())
    if isinstance(x, list):
        return all(_sin_null(v) for v in x)
    return True


@pytest.mark.parametrize("fichero", ["parametros_mbm_llp.json", "mbm_vvuq_llp.json",
                                     "verificacion_2026-11-28.json", "uq_reologia_h14_llp.json"])
def test_llp_sin_null(fichero):
    assert _sin_null(json.loads((RAIZ / "data" / fichero).read_text(encoding="utf-8")))


def test_tabla_parametros_contador_de_pendientes():
    d = json.loads((RAIZ / "data" / "parametros_mbm_llp.json").read_text(encoding="utf-8"))["proyecto"]["datos_clave"]
    pend = [p for p in d["parametros"] if p["valor"] == "PENDIENTE DE VERIFICACIÓN"]
    assert d["n_parametros"] == len(d["parametros"])
    assert d["n_pendientes"] == len(pend)
    assert all(p["nivel_e"] in ("E0", "E1", "E2") for p in d["parametros"])
