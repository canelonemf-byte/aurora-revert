#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Autoría: Lázaro López Paz, El Prat de Llobregat, Barcelona, España,
# con asistencia de inteligencia artificial. ORCID 0000-0001-8601-1963.
"""
AURORA-REVERT · simulacion_regla_bayesiana_rediseno.py  (T-19, prioritario)

SIMULACIÓN, NO EXPERIMENTO. Nivel: E2 (simulación reproducible de la regla de
un ensayo: cálculo exacto + Monte Carlo, semilla 20261128). El tope E1 del
dossier se aplica a la física acoplada, no a esta simulación de diseño. No es
un experimento ni una validación en fantoma y no aporta evidencia clínica.
No contiene datos de pacientes.

Calcula las curvas de operación (OC) de la regla secuencial bayesiana de parada
por toxicidad del dossier (sección 6.3):

    θ | k, n ~ Beta(α0 + k, β0 + n − k);  parar si P(θ > θ_max | k, n) > c

con monitorización continua (tras cada participante evaluable) desde n_min
hasta N_max. Para cada diseño y cada θ verdadero se obtienen, de forma EXACTA
por programación dinámica sobre (n, k):
  · P(parada), · N esperado, · error tipo I = P(parada | θ = θ_aceptable),
  · error tipo II = P(no parada | θ = θ_inaceptable).
Una réplica Monte Carlo con semilla fija (SEMILLA = 20261128) contrasta el
cálculo exacto.

SUPUESTOS (no proceden del dossier, que no fija α0, β0, θ_max, c ni N; son
parámetros de diseño a decidir por el equipo clínico y el comité):
  · θ_aceptable = 0.10, θ_inaceptable = 0.25 (valor citado por Lázaro).
  · Prior Beta(1, 9): media 0.10, tamaño muestral efectivo 10.
  · El CSV original simulacion_regla_bayesiana_resultados.csv (v4.2.1) y su
    script NO están en la copia local; el diseño «referencia» de abajo es una
    reconstrucción supuesta, no el diseño original. PENDIENTE DE VERIFICACIÓN.

Futilidad (opcional, eficacia): parar si P(p_resp > p0 | r, n) < c_fut, con
prior Beta(0.5, 0.5). p0 y p1 son supuestos ilustrativos.

Uso:
    python3 code/simulacion_regla_bayesiana_rediseno.py          # tests
    python3 code/simulacion_regla_bayesiana_rediseno.py --csv    # escribe data/*.csv
"""

from __future__ import annotations

import csv
import sys
import unittest
from dataclasses import dataclass, asdict
from pathlib import Path

import numpy as np
from scipy.stats import beta as beta_dist

SEMILLA = 20261128
THETA_ACEPTABLE = 0.10
THETA_INACEPTABLE = 0.25
THETAS = (0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40)


@dataclass(frozen=True)
class Diseno:
    nombre: str
    alfa0: float
    beta0: float
    theta_max: float
    c: float
    n_max: int
    n_min: int = 1


DISENOS = (
    # Reconstrucción supuesta del diseño de referencia (NO el original de v4.2.1):
    # θ_max igual al valor inaceptable (0.25), c = 0.90, N = 20.
    Diseno("referencia_supuesta", 1.0, 9.0, 0.25, 0.90, 20),
    # Variantes de una sola palanca.
    Diseno("solo_mas_n_40", 1.0, 9.0, 0.25, 0.90, 40),
    Diseno("solo_umbral_c_075", 1.0, 9.0, 0.25, 0.75, 20),
    Diseno("solo_theta_max_015", 1.0, 9.0, 0.15, 0.90, 20),
    # Rediseños propuestos: θ_max entre el valor aceptable y el inaceptable.
    Diseno("propuesto_a_n40_tmax015_c075", 1.0, 9.0, 0.15, 0.75, 40),
    Diseno("propuesto_b_n60_tmax015_c085", 1.0, 9.0, 0.15, 0.85, 60),
    # Sensibilidad al prior (más débil, misma media) sobre el propuesto A.
    Diseno("propuesto_a_prior_debil", 0.2, 1.8, 0.15, 0.75, 40),
)


def frontera_parada(d: Diseno) -> np.ndarray:
    """k mínimo que dispara la parada en cada n (n_max+1 si nunca se para)."""
    frontera = np.full(d.n_max + 1, d.n_max + 1, dtype=int)
    for n in range(d.n_min, d.n_max + 1):
        k = np.arange(n + 1)
        post = beta_dist.sf(d.theta_max, d.alfa0 + k, d.beta0 + n - k)
        idx = np.nonzero(post > d.c)[0]
        if idx.size:
            frontera[n] = int(idx[0])
    return frontera


def oc_exacta(d: Diseno, theta: float) -> tuple[float, float]:
    """(P(parada), N esperado) por programación dinámica exacta."""
    fr = frontera_parada(d)
    activo = np.zeros(d.n_max + 1)
    activo[0] = 1.0
    p_parada, n_esp = 0.0, 0.0
    for n in range(1, d.n_max + 1):
        nuevo = np.zeros(d.n_max + 1)
        nuevo[: n + 1] += activo[: n + 1] * (1 - theta)
        nuevo[1 : n + 1] += activo[:n] * theta
        para = nuevo[fr[n]:].sum() if fr[n] <= n else 0.0
        if para:
            p_parada += para
            n_esp += n * para
            nuevo[fr[n]:] = 0.0
        activo = nuevo
    n_esp += d.n_max * activo.sum()
    return float(p_parada), float(n_esp)


def oc_montecarlo(d: Diseno, theta: float, n_sim: int, rng: np.random.Generator) -> tuple[float, float]:
    fr = frontera_parada(d)
    x = rng.random((n_sim, d.n_max)) < theta
    k = np.cumsum(x, axis=1)
    n = np.arange(1, d.n_max + 1)
    cruza = k >= fr[1:][None, :]
    para = cruza.any(axis=1)
    n_fin = np.where(para, n[np.argmax(cruza, axis=1)], d.n_max)
    return float(para.mean()), float(n_fin.mean())


def futilidad_oc(p_resp: float, n_max: int = 40, p0: float = 0.20, c_fut: float = 0.05,
                 n_min: int = 10, a0: float = 0.5, b0: float = 0.5) -> tuple[float, float]:
    """(P(parada por futilidad), N esperado) para la regla de eficacia, exacta."""
    activo = np.zeros(n_max + 1)
    activo[0] = 1.0
    p_par, n_esp = 0.0, 0.0
    for n in range(1, n_max + 1):
        nuevo = np.zeros(n_max + 1)
        nuevo[: n + 1] += activo[: n + 1] * (1 - p_resp)
        nuevo[1 : n + 1] += activo[:n] * p_resp
        if n >= n_min:
            r = np.arange(n + 1)
            fut = beta_dist.sf(p0, a0 + r, b0 + n - r) < c_fut
            para = nuevo[: n + 1][fut].sum()
            p_par += para
            n_esp += n * para
            nuevo[: n + 1][fut] = 0.0
        activo = nuevo
    n_esp += n_max * activo.sum()
    return float(p_par), float(n_esp)


def tabla_oc(n_sim: int = 20000) -> list[dict]:
    rng = np.random.default_rng(SEMILLA)
    filas = []
    for d in DISENOS:
        for t in THETAS:
            p, ne = oc_exacta(d, t)
            pmc, nemc = oc_montecarlo(d, t, n_sim, rng)
            filas.append({**asdict(d), "theta": t, "p_parada_exacta": round(p, 4),
                          "n_esperado_exacto": round(ne, 2), "p_parada_mc": round(pmc, 4),
                          "n_esperado_mc": round(nemc, 2), "n_sim": n_sim, "semilla": SEMILLA,
                          "tipo": "simulacion", "nivel_e": "E2_simulacion"})
    return filas


def resumen_errores() -> list[dict]:
    out = []
    for d in DISENOS:
        p_ok, n_ok = oc_exacta(d, THETA_ACEPTABLE)
        p_tox, n_tox = oc_exacta(d, THETA_INACEPTABLE)
        out.append({"nombre": d.nombre, "error_tipo_i": round(p_ok, 4),
                    "error_tipo_ii": round(1 - p_tox, 4), "potencia_theta_025": round(p_tox, 4),
                    "n_esperado_theta_010": round(n_ok, 2), "n_esperado_theta_025": round(n_tox, 2)})
    return out


def escribir_csv(raiz: Path) -> list[Path]:
    rutas = []
    datos = raiz / "data"
    datos.mkdir(exist_ok=True)
    for nombre, filas in (("simulacion_regla_bayesiana_rediseno_resultados.csv", tabla_oc()),
                          ("simulacion_regla_bayesiana_rediseno_errores.csv", resumen_errores())):
        ruta = datos / nombre
        with ruta.open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(filas[0]))
            w.writeheader()
            w.writerows(filas)
        rutas.append(ruta)
    fut = [{"p_resp": p, "p_parada_futilidad": round(a, 4), "n_esperado": round(b, 2),
            "p0": 0.20, "c_fut": 0.05, "n_min": 10, "n_max": 40, "tipo": "simulacion"}
           for p in (0.10, 0.20, 0.30, 0.40) for a, b in [futilidad_oc(p)]]
    ruta = datos / "simulacion_regla_bayesiana_rediseno_futilidad.csv"
    with ruta.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(fut[0]))
        w.writeheader()
        w.writerows(fut)
    rutas.append(ruta)
    return rutas


class TestReglaBayesiana(unittest.TestCase):
    def test_exacta_coincide_con_montecarlo(self):
        rng = np.random.default_rng(SEMILLA)
        d = DISENOS[4]  # propuesto A
        for t in (0.10, 0.25):
            p, ne = oc_exacta(d, t)
            pmc, nemc = oc_montecarlo(d, t, 40000, rng)
            self.assertLess(abs(p - pmc), 0.01)
            self.assertLess(abs(ne - nemc), 0.3)

    def test_monotonia_en_theta(self):
        for d in DISENOS:
            ps = [oc_exacta(d, t)[0] for t in THETAS]
            self.assertTrue(all(b >= a - 1e-12 for a, b in zip(ps, ps[1:])), d.nombre)

    def test_caso_trivial_un_paso(self):
        d = Diseno("t", 1.0, 1.0, 0.5, 0.70, 1)
        # Beta(2,1): P(θ>0.5) = 0.75 > 0.70 → para con k=1; Beta(1,2): 0.25 → no.
        self.assertAlmostEqual(oc_exacta(d, 0.3)[0], 0.3, places=12)

    def test_propuesto_cumple_objetivos(self):
        e = {r["nombre"]: r for r in resumen_errores()}
        for nombre, max_tipo_i in (("propuesto_a_n40_tmax015_c075", 0.10),
                                   ("propuesto_b_n60_tmax015_c085", 0.05)):
            self.assertGreaterEqual(e[nombre]["potencia_theta_025"], 0.80, nombre)
            self.assertLessEqual(e[nombre]["error_tipo_i"], max_tipo_i, nombre)


if __name__ == "__main__":
    if "--csv" in sys.argv:
        for r in escribir_csv(Path(__file__).resolve().parents[1]):
            print(r)
        for r in resumen_errores():
            print(r)
    else:
        unittest.main(verbosity=2)
