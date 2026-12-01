# SPDX-License-Identifier: MIT
# Autoría: Lázaro López Paz, El Prat de Llobregat, Barcelona, España,
# con asistencia de inteligencia artificial. ORCID 0000-0001-8601-1963.
"""Tests de code/kedem_katchalsky_tres_poros.py (Olgac et al. 2008; máx. E1).

Adaptados de la suite de verificación de ORÁCULO MESOSCÓPICO (28-11-2026).
Las ec. 32-35 (SI, #MC, #LC, φ) se verificaron el 01-12-2026 en el texto
primario; la unidad de WSS (Pa) se comprueba reproduciendo el φ del punto base.
"""
import math

import numpy as np
import pint
import pytest

import kedem_katchalsky_tres_poros as kk

U = pint.UnitRegistry()


def test_c_media_log_limites():
    assert kk.c_media_log(2.0, 2.0) == pytest.approx(2.0)
    assert kk.c_media_log(2.0, 1.0) == pytest.approx(1 / math.log(2))
    assert math.sqrt(2.0) < kk.c_media_log(2.0, 1.0) < 1.5
    with pytest.raises(ValueError):
        kk.c_media_log(0.0, 1.0)


def test_solutos_separados_sigma_d_proteinas_y_sigma_f_ldl():
    Jv = kk.jv(2e-12, 2000.0, 0.9, 1000.0)
    assert Jv == pytest.approx(2e-12 * (2000 - 900))
    # σ_f(LDL)=1: sin arrastre convectivo, solo difusión
    assert kk.js_ldl(1e-9, 2.0, 1.0, 1.0, Jv) == pytest.approx(1e-9)


def test_tres_poros_monotonia_en_wss():
    wss = np.array([0.1, 0.4, 1.0, 2.0, 5.0])
    si = kk.shape_index(wss)
    assert np.all(np.diff(si) < 0)
    lp, phi = kk.lp_total(wss, 0.0, 1e-3)
    assert np.all(np.diff(phi) < 0) and np.all(np.diff(lp) < 0) and np.all(phi < 1)


def test_unidades_lp_leaky():
    w, R, l, mu = 20e-9 * U.m, 15e-6 * U.m, 2e-6 * U.m, 1e-3 * U.Pa * U.s
    q = (4 * w / R) * w**2 / (3 * mu * l)
    assert q.dimensionality == (U.m / U.Pa / U.s).dimensionality


def test_constantes_geometricas_olgac_2008():
    assert kk.R_CELL_M == pytest.approx(15e-6)
    assert kk.W_LJ_M == pytest.approx(20e-9)
    assert kk.L_LJ_M == pytest.approx(2e-6)
    assert kk.A_UNIT_M2 == pytest.approx(0.64e-6)


@pytest.mark.parametrize("opcion", ["densidad_celular", "fraccion"])
def test_unidades_phi_m1(opcion):
    objetivo = (U.mol / U.m**3 / U.s).dimensionality
    if opcion == "densidad_celular":
        k_end = 1 * U.mol / U.count / U.s  # mol·célula^-1·s^-1
        phi = 1 * U.count / U.m**3         # células·m^-3
    else:
        k_end = 1 * U.mol / U.m**3 / U.s
        phi = 1 * U.dimensionless
    assert (k_end * phi).dimensionality == objetivo
    assert ((1 / U.s) * (1 * U.dimensionless)).dimensionality != objetivo


def test_punto_base_olgac_2008_wss_en_pa():
    """Olgac 2008: WSS = 1.79 Pa en z*_b da φ = 6.2e-4 (valor publicado)."""
    assert float(kk.fraccion_leaky_de_wss(1.79)) == pytest.approx(6.2e-4, rel=0.01)
    # Si la correlación fuera en dyn/cm² (17.9 dyn/cm² = 1.79 Pa), φ no coincidiría.
    assert float(kk.fraccion_leaky_de_wss(17.9)) < 4e-4


def test_termino_constante_0_307_consistente_con_lin():
    """0.307 = (0.805·MC/0.453) − 0.805·MC en el punto base (proporciones de Lin et al.)."""
    mc = float(kk.celulas_mitoticas(kk.shape_index(1.79)))
    no_mitoticas = 0.805 * mc / 0.453 - 0.805 * mc
    assert no_mitoticas == pytest.approx(0.307, abs=0.01)
    assert float(kk.celulas_leaky(mc)) == pytest.approx(0.307 + 0.805 * mc)
