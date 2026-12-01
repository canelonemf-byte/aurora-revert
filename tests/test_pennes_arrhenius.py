# SPDX-License-Identifier: MIT
# Autoría: Lázaro López Paz, El Prat de Llobregat, Barcelona, España,
# con asistencia de inteligencia artificial. ORCID 0000-0001-8601-1963.
"""Tests de code/pennes_arrhenius.py (máx. E1; modelo != realidad).

Adaptados de la suite de verificación de ORÁCULO MESOSCÓPICO (28-11-2026).
Los números de Pennes son valores de PRUEBA redondos, no propiedades de
tejido arterial ni parámetros de láser.
"""
import math

import numpy as np
import pint
import pytest

import pennes_arrhenius as th

U = th.U
AG = th.ARRHENIUS_ARTERIA_AGAH_1994


def test_constantes_agah_1994_y_rango_de_calibracion():
    # Agah et al. 1994, DOI 10.1002/lsm.1900150205 (verificado en Crossref).
    assert AG["A"].to(1 / U.s).magnitude == pytest.approx(5.6e63)
    assert AG["Ea"].to(U.J / U.mol).magnitude == pytest.approx(430e3)
    assert AG["rango_calibracion_C"] == (66.0, 76.0)
    assert AG["doi"] == "10.1002/lsm.1900150205"


def test_fraccion_danada_omega_053_es_41_por_ciento():
    # Ω=0,53 (referencia importada de piel, E0 para arteria) -> F = 1 - e^-Ω ≈ 41,1 %
    assert th.fraccion_danada(0.53) == pytest.approx(0.4114, abs=1e-4)
    assert th.fraccion_danada(1.0) == pytest.approx(1 - math.exp(-1))


def test_omega_dimensional_rechaza_unidades_erroneas():
    t = np.linspace(0, 10, 11) * U.s
    with pytest.raises(pint.DimensionalityError):
        th.omega(np.full(11, 340.0) * U.s, t, AG["A"], AG["Ea"])
    with pytest.raises(pint.DimensionalityError):
        th.omega(np.full(11, 340.0) * U.K, t, AG["A"], 430 * U.kJ)
    with pytest.raises(TypeError):
        th.omega(np.full(11, 340.0), t, AG["A"], AG["Ea"])


def test_omega_isotermo_analitico_y_conversion_unidades():
    T = U.Quantity(70, U.degC).to(U.K)  # dentro de 66–76 °C
    t = np.linspace(0, 60, 601) * U.s
    om = th.omega(np.full(601, T.magnitude) * U.K, t, AG["A"], 430 * U.kJ / U.mol)
    exacto = 5.6e63 * 60 * math.exp(-430e3 / (8.314462618 * 343.15))
    assert om[-1].magnitude == pytest.approx(exacto, rel=1e-12)
    om2 = th.omega(np.full(601, T.magnitude) * U.K, t.to(U.min), AG["A"], AG["Ea"])
    assert om2[-1].magnitude == pytest.approx(exacto, rel=1e-12)


def test_omega_monotono_en_temperatura():
    t = np.linspace(0, 30, 31) * U.s
    vals = [th.omega(np.full(31, T) * U.K, t, AG["A"], AG["Ea"])[-1].magnitude
            for T in (335, 340, 345, 350)]
    assert np.all(np.diff(vals) > 0)


def test_numero_perfusion_adimensional_y_error():
    b = th.numero_perfusion(1e-3 / U.s, 1000 * U.kg / U.m**3, 4000 * U.J / U.kg / U.K,
                            1e-3 * U.m, 0.5 * U.W / U.m / U.K)
    assert b == pytest.approx(1e-3 * 1000 * 4000 * 1e-6 / 0.5)
    with pytest.raises(pint.DimensionalityError):
        th.numero_perfusion(1e-3 * U.s, 1000 * U.kg / U.m**3, 4000 * U.J / U.kg / U.K,
                            1e-3 * U.m, 0.5 * U.W / U.m / U.K)


def test_pennes_estacionario_frente_a_solucion_analitica():
    L, k = 1e-3 * U.m, 0.5 * U.W / U.m / U.K
    rho, c = 1000 * U.kg / U.m**3, 4000 * U.J / U.kg / U.K
    wb, Ta = 2.0 / U.s, 310.15 * U.K
    Q0 = 1e6
    x, _, T = th.pennes_1d(L, k, rho, c, wb, rho, c, Ta,
                           lambda x, t: np.full(x.size, Q0), 20 * U.s, nx=100, nt=2000)
    perf = 2.0 * 1000 * 4000
    m = math.sqrt(perf / 0.5)
    xm = x.magnitude
    exacto = 310.15 + Q0 / perf * (1 - np.cosh(m * (xm - 0.5e-3)) / math.cosh(m * 0.5e-3))
    assert np.max(np.abs(T[-1].magnitude - exacto)) < 1e-3 * (exacto.max() - 310.15)


def test_pennes_robin_mas_conveccion_luminal_menos_calentamiento():
    args = (1e-3 * U.m, 0.5 * U.W / U.m / U.K, 1000 * U.kg / U.m**3, 4000 * U.J / U.kg / U.K,
            0 / U.s, 1000 * U.kg / U.m**3, 4000 * U.J / U.kg / U.K, 310.15 * U.K,
            lambda x, t: np.full(x.size, 1e6), 5 * U.s)
    _, _, Ta = th.pennes_1d(*args, h_lumen=1e2 * U.W / U.m**2 / U.K, nt=500)
    _, _, Tb = th.pennes_1d(*args, h_lumen=1e5 * U.W / U.m**2 / U.K, nt=500)
    assert Tb[-1].magnitude.max() < Ta[-1].magnitude.max()
