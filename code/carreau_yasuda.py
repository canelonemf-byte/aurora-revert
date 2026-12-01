#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Autoría: Lázaro López Paz, El Prat de Llobregat, Barcelona, España,
# con asistencia de inteligencia artificial.
"""
Modelo ejecutable del bloque reológico Carreau-Yasuda y de las métricas
parietales TAWSS/OSI descritas en el dossier AURORA-REVERT v4.1.

Parámetros de viscosidad (Cho y Kensey, 1991, Biorheology 28:241-262,
DOI 10.3233/bir-1991-283-415): corresponden al modelo de Carreau, caso
particular de Carreau-Yasuda con a = 2. Al mismo trabajo se le atribuye un ajuste
Carreau-Yasuda con λ = 1.902 s, n = 0.22 y a = 1.25 (PENDIENTE DE VERIFICACIÓN
en la tabla 2 primaria); aquí se emplean los parámetros de Carreau citados en el
dossier. La incertidumbre de forma (H-14) está en code/uq_reologia_h14.py.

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


def _pesos_temporales(n: int, t) -> np.ndarray:
    """Pesos de la regla del trapecio para tiempos t (no uniformes); None -> uniforme."""
    if t is None:
        return np.full(n, 1.0 / n)
    t = np.asarray(t, dtype=float)
    if t.shape != (n,) or np.any(np.diff(t) <= 0.0):
        raise ValueError("t debe ser creciente y tener una muestra por cada τ_w.")
    w = np.zeros(n)
    w[:-1] += np.diff(t) / 2.0
    w[1:] += np.diff(t) / 2.0
    return w / (t[-1] - t[0])


def _como_matriz(tau_w) -> np.ndarray:
    tau = np.asarray(list(tau_w), dtype=float)
    if tau.size == 0:
        raise ValueError("Se requiere al menos una muestra de τ_w.")
    return tau[:, None] if tau.ndim == 1 else tau


def tawss(tau_w: Iterable[float], dt: float | None = None, t=None) -> float:
    """Esfuerzo cortante parietal medio temporal, en las mismas unidades que τ_w.

    Definición del dossier: TAWSS = (1/T) ∫_0^T |τ_w| dt
    τ_w puede ser escalar (N,) o vectorial (N, 3). Sin `t` se asume muestreo
    uniforme (media aritmética); con `t` se usa la regla del trapecio, válida
    para muestreo no uniforme. `dt` se conserva por compatibilidad.
    """
    if dt is not None and dt <= 0.0:
        raise ValueError("dt debe ser positivo.")
    tau = _como_matriz(tau_w)
    w = _pesos_temporales(tau.shape[0], t)
    return float(np.sum(w * np.linalg.norm(tau, axis=1)))


def osi(tau_w: Iterable[float], t=None) -> float:
    """Índice de cizallamiento oscilatorio (adimensional), en [0, 0.5].

    Definición del dossier (He y Ku 1996, DOI 10.1115/1.2795948):
        OSI = (1/2) (1 − |∫ τ_w dt| / ∫ |τ_w| dt)
    τ_w puede ser escalar (N,) o vectorial (N, 3); en el caso vectorial |·| es
    la norma euclídea. Si la integral de |τ_w| es nula (reposo), OSI = 0.
    """
    tau = _como_matriz(tau_w)
    w = _pesos_temporales(tau.shape[0], t)
    num = float(np.linalg.norm(np.sum(w[:, None] * tau, axis=0)))
    den = float(np.sum(w * np.linalg.norm(tau, axis=1)))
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


class TestTAWSS_OSI_Vectorial_NoUniforme(unittest.TestCase):
    """Ejemplos sintéticos; no son datos clínicos."""

    def test_vector_que_gira_osi_0_5(self):
        t = np.linspace(0.0, 1.0, 4001)
        tau = np.stack([np.cos(2 * math.pi * t), np.sin(2 * math.pi * t), 0 * t], axis=1)
        self.assertAlmostEqual(osi(tau, t=t), 0.5, places=6)
        self.assertAlmostEqual(tawss(tau, t=t), 1.0, places=9)

    def test_muestreo_no_uniforme_con_t(self):
        t = np.concatenate([np.linspace(0, 0.5, 900, endpoint=False), np.linspace(0.5, 1.0, 100)])
        tau = np.where(t < 0.5, 0.2, 2.0)
        self.assertAlmostEqual(tawss(tau, t=t), 1.1, delta=1.1 * 5e-3)


if __name__ == "__main__":
    unittest.main(verbosity=2)
