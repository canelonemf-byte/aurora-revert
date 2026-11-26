#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Autoría: Lázaro López Paz, El Prat de Llobregat, Barcelona, España,
# con asistencia de inteligencia artificial.
"""
Modelo ejecutable del bloque reológico Carreau-Yasuda y de las métricas
parietales TAWSS/OSI descritas en el dossier AURORA-REVERT v4.1.

Parámetros de viscosidad (Cho y Kensey, 1991, Biorheology 28:241-262,
DOI 10.3233/bir-1991-283-415): corresponden al modelo de Carreau, caso
particular de Carreau-Yasuda con a = 2. El mismo trabajo reporta un ajuste
Carreau-Yasuda con λ = 1.902 s, n = 0.22 y a = 1.25; aquí se emplean los
parámetros de Carreau citados en el dossier.

Las series temporales de esfuerzo cortante son sintéticas y se etiquetan
como ejemplo: no son registros clínicos ni predicciones de un paciente.

Uso:
    python3 code/carreau_yasuda.py
"""

from __future__ import annotations

import math
import unittest
from typing import Iterable

import numpy as np

# Parámetros de Cho y Kensey (1991), modelo de Carreau (a = 2).
MU0_PA_S = 0.056
MU_INF_PA_S = 0.00345
LAMBDA_S = 3.313
N_EXP = 0.3568
A_YASUDA = 2.0


def viscosidad_carreau_yasuda(
    gamma_punto: float | np.ndarray,
    mu0: float = MU0_PA_S,
    mu_inf: float = MU_INF_PA_S,
    lam: float = LAMBDA_S,
    n: float = N_EXP,
    a: float = A_YASUDA,
) -> float | np.ndarray:
    """Viscosidad efectiva μ_eff(γ̇) en Pa·s.

    μ_eff(γ̇) = μ∞ + (μ0 − μ∞) [1 + (λ γ̇)^a]^((n−1)/a)
    """
    g = np.asarray(gamma_punto, dtype=float)
    if np.any(g < 0.0):
        raise ValueError("La tasa de cizallamiento γ̇ debe ser no negativa.")
    expo = (n - 1.0) / a
    mu = mu_inf + (mu0 - mu_inf) * (1.0 + (lam * g) ** a) ** expo
    if np.isscalar(gamma_punto):
        return float(mu)
    return mu


def tawss(tau_w: Iterable[float], dt: float | None = None) -> float:
    """Esfuerzo cortante parietal medio temporal, en las mismas unidades que τ_w.

    Definición del dossier: TAWSS = (1/T) ∫_0^T |τ_w| dt
    Con muestras uniformes se usa la media aritmética de |τ_w| (equivalente a
    regla rectangular con paso constante). dt se admite por compatibilidad
    de interfaz; no altera el resultado si el muestreo es uniforme.
    """
    tau = np.asarray(list(tau_w), dtype=float)
    if tau.size == 0:
        raise ValueError("Se requiere al menos una muestra de τ_w.")
    if dt is not None and dt <= 0.0:
        raise ValueError("dt debe ser positivo.")
    return float(np.mean(np.abs(tau)))


def osi(tau_w: Iterable[float]) -> float:
    """Índice de cizallamiento oscilatorio (adimensional).

    Definición del dossier:
        OSI = (1/2) (1 − |∫ τ_w dt| / ∫ |τ_w| dt)
    Con muestreo uniforme los factores de paso se cancelan. Si la integral de
    |τ_w| es nula (reposo), se define OSI = 0.
    """
    tau = np.asarray(list(tau_w), dtype=float)
    if tau.size == 0:
        raise ValueError("Se requiere al menos una muestra de τ_w.")
    num = float(np.abs(np.sum(tau)))
    den = float(np.sum(np.abs(tau)))
    if den == 0.0:
        return 0.0
    return 0.5 * (1.0 - num / den)


class TestCarreauYasudaAnalitico(unittest.TestCase):
    def test_mu_en_reposo_igual_a_mu0(self):
        self.assertAlmostEqual(viscosidad_carreau_yasuda(0.0), MU0_PA_S, places=15)

    def test_mu_alta_tasa_tiende_a_mu_inf(self):
        # Con a=2 y n=0.3568, γ̇ = 1e12 s^-1 ya sitúa el exceso (μ−μ∞)/μ∞
        # por debajo de 1e-6, suficiente para documentar el límite analítico μ(∞)→μ∞.
        mu = viscosidad_carreau_yasuda(1.0e12)
        self.assertAlmostEqual(mu / MU_INF_PA_S, 1.0, places=6)

    def test_monotonia_en_tasa_de_cizalla(self):
        g = np.array([0.0, 0.1, 1.0, 10.0, 100.0, 1.0e4])
        mu = viscosidad_carreau_yasuda(g)
        self.assertTrue(np.all(np.diff(mu) <= 0.0))
        self.assertTrue(np.all(mu <= MU0_PA_S + 1e-15))
        self.assertTrue(np.all(mu >= MU_INF_PA_S - 1e-15))


class TestTAWSS_OSI_EjemploSintetico(unittest.TestCase):
    """Series sintéticas de ejemplo; no son datos clínicos."""

    def test_osi_cero_flujo_unidireccional(self):
        tau = np.array([1.2, 1.2, 1.2, 1.2, 1.2])  # ejemplo sintético, Pa
        self.assertEqual(osi(tau), 0.0)
        self.assertAlmostEqual(tawss(tau), 1.2, places=15)

    def test_osi_medio_flujo_oscilante_simetrico(self):
        tau = np.array([1.0, -1.0, 1.0, -1.0, 1.0, -1.0])  # ejemplo sintético, Pa
        self.assertEqual(osi(tau), 0.5)
        self.assertAlmostEqual(tawss(tau), 1.0, places=15)

    def test_seno_entero_de_periodos_cerca_de_osi_0_5(self):
        # Serie senoidal sintética de ejemplo (dos periodos exactos).
        n = 400
        t = np.linspace(0.0, 2.0 * 2.0 * math.pi, n, endpoint=False)
        tau = np.sin(t)
        self.assertAlmostEqual(osi(tau), 0.5, places=12)
        self.assertAlmostEqual(tawss(tau), float(np.mean(np.abs(tau))), places=15)


if __name__ == "__main__":
    unittest.main(verbosity=2)
