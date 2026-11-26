#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Autoría: Lázaro López Paz, El Prat de Llobregat, Barcelona, España,
# con asistencia de inteligencia artificial.
"""
Comprobaciones analíticas y dimensionales de las relaciones de
Kedem-Katchalsky usadas en el dossier AURORA-REVERT v4.1
(transporte transmural de lipoproteínas).

    J_v = L_p (ΔP − σ_d ΔΠ)
    J_s = P_e ΔC + (1 − σ_f) J_v C̄

Los valores numéricos empleados en los tests son de ejemplo para verificar
identidades y coherencia de unidades SI. No son parámetros fisiológicos
calibrados ni datos de paciente.

Uso:
    python3 code/kedem_katchalsky.py
"""

from __future__ import annotations

import unittest
from dataclasses import dataclass

# Unidades SI de cada magnitud, documentadas para la comprobación dimensional.
UNIDADES = {
    "J_v": "m·s^-1",
    "J_s": "mol·m^-2·s^-1",
    "L_p": "m·Pa^-1·s^-1",
    "P_e": "m·s^-1",
    "DeltaP": "Pa",
    "DeltaPi": "Pa",
    "sigma_d": "1",
    "sigma_f": "1",
    "DeltaC": "mol·m^-3",
    "C_bar": "mol·m^-3",
}


def _parse_unidades(expr: str):
    """Convierte un monomio SI (p. ej. m·Pa^-1·s^-1) en un diccionario de exponentes."""
    from collections import Counter
    c: Counter = Counter()
    if expr == "1":
        return c
    for tok in expr.split("·"):
        if "^" in tok:
            base, exp = tok.split("^", 1)
            c[base] += int(exp)
        else:
            c[tok] += 1
    return c


def _fmt_unidades(c) -> str:
    partes = []
    for base in sorted(c, key=lambda x: (x != "m", x)):
        e = c[base]
        if e == 0:
            continue
        partes.append(base if e == 1 else f"{base}^{e}")
    return "·".join(partes) if partes else "1"


def _mul_unidades(a: str, b: str) -> str:
    """Producto simbólico de monomios SI. Conserva exponentes negativos."""
    tot = _parse_unidades(a)
    tot.update(_parse_unidades(b))
    return _fmt_unidades(tot)


def _eq_unidades(u: str, v: str) -> bool:
    a = {k: e for k, e in _parse_unidades(u).items() if e != 0}
    b = {k: e for k, e in _parse_unidades(v).items() if e != 0}
    return a == b


@dataclass(frozen=True)
class ParametrosEjemplo:
    """Valores de ejemplo (SI) para tests; no constituyen una calibración clínica."""
    L_p: float = 1.0e-12
    P_e: float = 1.0e-9
    DeltaP: float = 2000.0
    DeltaPi: float = 1000.0
    sigma_d: float = 0.8
    sigma_f: float = 0.8
    DeltaC: float = 1.0e-3
    C_bar: float = 2.0e-3


def flujo_volumetrico(p: ParametrosEjemplo) -> float:
    """J_v [m·s^-1]."""
    return p.L_p * (p.DeltaP - p.sigma_d * p.DeltaPi)


def flujo_molar(p: ParametrosEjemplo, j_v: float | None = None) -> float:
    """J_s [mol·m^-2·s^-1]."""
    if j_v is None:
        j_v = flujo_volumetrico(p)
    return p.P_e * p.DeltaC + (1.0 - p.sigma_f) * j_v * p.C_bar


class TestKedemKatchalsky(unittest.TestCase):
    def test_unidades_de_Jv_y_Js(self):
        u_jv = _mul_unidades(UNIDADES["L_p"], UNIDADES["DeltaP"])
        self.assertTrue(_eq_unidades(u_jv, UNIDADES["J_v"]), f"{u_jv} vs {UNIDADES['J_v']}")
        # L_p * (σ_d ΔΠ) también es m·s^-1 porque σ_d es adimensional y ΔΠ es Pa.
        u_lp_pi = _mul_unidades(_mul_unidades(UNIDADES["L_p"], UNIDADES["sigma_d"]), UNIDADES["DeltaPi"])
        self.assertTrue(_eq_unidades(u_lp_pi, UNIDADES["J_v"]))
        u_diff = _mul_unidades(UNIDADES["P_e"], UNIDADES["DeltaC"])
        u_conv = _mul_unidades(_mul_unidades(UNIDADES["J_v"], UNIDADES["C_bar"]), UNIDADES["sigma_f"])
        self.assertTrue(_eq_unidades(u_diff, UNIDADES["J_s"]), f"{u_diff} vs {UNIDADES['J_s']}")
        self.assertTrue(_eq_unidades(u_conv, UNIDADES["J_s"]), f"{u_conv} vs {UNIDADES['J_s']}")

    def test_equilibrio_hidraulico_anula_Jv(self):
        # Ejemplo: ΔP = σ_d ΔΠ ⇒ J_v = 0 y J_s se reduce al término difusivo.
        p = ParametrosEjemplo(DeltaP=800.0, DeltaPi=1000.0, sigma_d=0.8)
        self.assertAlmostEqual(p.DeltaP, p.sigma_d * p.DeltaPi, places=12)
        j_v = flujo_volumetrico(p)
        self.assertAlmostEqual(j_v, 0.0, places=20)
        self.assertAlmostEqual(flujo_molar(p, j_v), p.P_e * p.DeltaC, places=20)

    def test_sin_permeabilidad_ni_conveccion_Js_nulo(self):
        p = ParametrosEjemplo(P_e=0.0, sigma_f=1.0)
        self.assertAlmostEqual(flujo_molar(p), 0.0, places=20)

    def test_evaluacion_numerica_de_ejemplo(self):
        p = ParametrosEjemplo()
        j_v = flujo_volumetrico(p)
        esperado_jv = 1.0e-12 * (2000.0 - 0.8 * 1000.0)
        self.assertAlmostEqual(j_v, esperado_jv, places=24)
        esperado_js = 1.0e-9 * 1.0e-3 + (1.0 - 0.8) * esperado_jv * 2.0e-3
        self.assertAlmostEqual(flujo_molar(p, j_v), esperado_js, places=24)


if __name__ == "__main__":
    unittest.main(verbosity=2)
