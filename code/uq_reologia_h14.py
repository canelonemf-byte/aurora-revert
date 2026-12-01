#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Autoría: Lázaro López Paz, El Prat de Llobregat, Barcelona, España,
# con asistencia de inteligencia artificial. ORCID 0000-0001-8601-1963.
"""UQ de la forma reológica (hallazgo H-14): análisis de sensibilidad numérico.

Nivel: E2 (simulación numérica propia, reproducible). La física sigue en E1:
esto NO es un experimento ni una validación, y los rangos son hipótesis de
exploración, no distribuciones medidas.

Qué hace
--------
1. Compara de forma determinista Carreau (λ = 3.313 s, n = 0.3568, a = 2;
   Cho y Kensey 1991) con la fila Carreau-Yasuda atribuida al mismo trabajo
   (λ = 1.902 s, n = 0.22, a = 1.25; PENDIENTE DE VERIFICACIÓN en la tabla
   primaria). μ0 = 0.056 Pa·s y μ∞ = 0.00345 Pa·s fijos en ambos.
2. Muestrea (λ, n, a) uniformes e independientes en la envolvente entre los dos
   ajustes (hipótesis de exploración) y estima índices de Sobol de primer orden
   (Saltelli 2010) y totales (Jansen 1999) con IC95 % por bootstrap.
3. Magnitudes de interés: μ(γ̇) en 0.1–1000 s^-1 y τ_w de un flujo de
   Hagen-Poiseuille estacionario de fluido newtoniano generalizado (tubo
   rígido de radio R; ejemplo sintético, no un paciente), a caudales cuya tasa
   de cizalla newtoniana de pared 4Q/(πR³) es 10, 100 y 1000 s^-1.

Semilla registrada: 20261201 (distinta de 42).

Referencias de método: Saltelli A et al. Comput Phys Commun 2010;181:259-270,
DOI 10.1016/j.cpc.2009.09.018. Jansen MJW. Comput Phys Commun 1999;117:35-43,
DOI 10.1016/S0010-4655(98)00154-4. Ishigami T, Homma T. ISUMA 1990,
DOI 10.1109/ISUMA.1990.151285 (función de prueba).

Uso:
    python3 code/uq_reologia_h14.py            # escribe data/uq_reologia_h14_*.{json,csv}
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
import sys
from pathlib import Path

import numpy as np

SEMILLA = 20261201
MU0 = 0.056        # Pa·s, Cho y Kensey 1991 (texto primario)
MU_INF = 0.00345   # Pa·s, ídem
CARREAU = {"lam": 3.313, "n": 0.3568, "a": 2.0}            # E1 (secundarias concordantes)
CY_ATRIBUIDO = {"lam": 1.902, "n": 0.22, "a": 1.25}        # PENDIENTE DE VERIFICACIÓN
RANGOS = {"lam": (1.902, 3.313), "n": (0.22, 0.3568), "a": (1.25, 2.0)}  # hipótesis
NOMBRES = ("lam", "n", "a")
GAMMAS = (0.1, 1.0, 10.0, 100.0, 1000.0)                   # s^-1
GAMMA_N_PARED = (10.0, 100.0, 1000.0)                      # s^-1, 4Q/(πR³)
R_TUBO_M = 1.5e-3                                          # ejemplo sintético

# Cuadratura de Gauss-Legendre en [0, 1] para Q(γ̇_w).
_XG, _WG = np.polynomial.legendre.leggauss(96)
_XG = 0.5 * (_XG + 1.0)
_WG = 0.5 * _WG


def mu_cy(g, lam, n, a, mu0=MU0, mu_inf=MU_INF):
    """μ(γ̇) de Carreau-Yasuda en Pa·s (vectorizada, admite difusión de formas)."""
    g = np.asarray(g, float)
    return mu_inf + (mu0 - mu_inf) * (1.0 + (lam * g) ** a) ** ((n - 1.0) / a)


def _dtau_dg(g, lam, n, a, mu0=MU0, mu_inf=MU_INF):
    """dτ/dγ̇ con τ = μ(γ̇) γ̇ (analítica)."""
    s = 1.0 + (lam * g) ** a
    base = s ** ((n - 1.0) / a)
    dmu = (mu0 - mu_inf) * (n - 1.0) * s ** ((n - 1.0) / a - 1.0) * lam**a * g ** (a - 1.0)
    return mu_inf + (mu0 - mu_inf) * base + g * dmu


def caudal_reducido(gw, lam, n, a):
    """Q/(πR³) para tasa de cizalla de pared γ̇_w (Rabinowitsch-Mooney):

    Q/(πR³) = (1/τ_w³) ∫_0^{γ̇_w} τ(γ̇)² γ̇ (dτ/dγ̇) dγ̇.
    """
    gw = np.asarray(gw, float)[..., None]
    lam_, n_, a_ = (np.asarray(v, float)[..., None] for v in (lam, n, a))
    g = gw * _XG
    tau = mu_cy(g, lam_, n_, a_) * g
    integ = tau**2 * g * _dtau_dg(g, lam_, n_, a_)
    tw = mu_cy(gw, lam_, n_, a_) * gw
    return (gw[..., 0] * np.sum(integ * _WG, axis=-1)) / tw[..., 0] ** 3


def tau_pared_poiseuille(gamma_n, lam, n, a, iters=80):
    """τ_w [Pa] para el caudal Q = γ̇_N πR³/4 (bisección vectorizada en log γ̇_w)."""
    lam, n, a = (np.asarray(v, float) for v in (lam, n, a))
    objetivo = gamma_n / 4.0
    lo = np.full(np.broadcast(lam, n, a).shape, math.log(gamma_n * 1e-3))
    hi = np.full_like(lo, math.log(gamma_n * 1e3))
    for _ in range(iters):
        mid = 0.5 * (lo + hi)
        q = caudal_reducido(np.exp(mid), lam, n, a)
        mayor = q > objetivo
        hi = np.where(mayor, mid, hi)
        lo = np.where(mayor, lo, mid)
    gw = np.exp(0.5 * (lo + hi))
    return mu_cy(gw, lam, n, a) * gw


def magnitudes(lam, n, a):
    """Matriz (muestras, magnitudes): μ en GAMMAS [mPa·s] y τ_w en GAMMA_N_PARED [Pa]."""
    cols = [1e3 * mu_cy(g, lam, n, a) for g in GAMMAS]
    cols += [tau_pared_poiseuille(gn, lam, n, a) for gn in GAMMA_N_PARED]
    return np.stack(cols, axis=-1)


def nombres_magnitudes():
    return [f"mu_mpa_s_gamma_{g:g}" for g in GAMMAS] + [f"tau_w_pa_gamman_{g:g}" for g in GAMMA_N_PARED]


def sobol(f, rangos, N, rng, n_boot=200):
    """Índices S1 (Saltelli 2010) y ST (Jansen 1999) con IC95 % bootstrap.

    f: función (X[:, d]) -> Y[:, k]. Devuelve dict con s1, st, ic y nº de evaluaciones.
    """
    d = len(rangos)
    lo = np.array([r[0] for r in rangos]); hi = np.array([r[1] for r in rangos])
    A = lo + (hi - lo) * rng.random((N, d))
    B = lo + (hi - lo) * rng.random((N, d))
    fA, fB = f(A), f(B)
    fAB = []
    for i in range(d):
        ABi = A.copy(); ABi[:, i] = B[:, i]
        fAB.append(f(ABi))

    def indices(idx):
        ya, yb = fA[idx], fB[idx]
        centro = np.mean(np.concatenate([ya, yb]), axis=0)  # centrar reduce el sesgo numérico
        ya, yb = ya - centro, yb - centro
        yab = [fAB[i][idx] - centro for i in range(d)]
        var = np.var(np.concatenate([ya, yb]), axis=0)
        s1 = np.stack([np.mean(yb * (yab[i] - ya), axis=0) / var for i in range(d)])
        st = np.stack([0.5 * np.mean((ya - yab[i]) ** 2, axis=0) / var for i in range(d)])
        return s1, st

    s1, st = indices(np.arange(N))
    bs1, bst = [], []
    for _ in range(n_boot):
        idx = rng.integers(0, N, N)
        a_, b_ = indices(idx); bs1.append(a_); bst.append(b_)
    bs1, bst = np.array(bs1), np.array(bst)
    return {
        "s1": s1, "st": st,
        "s1_ic95": np.percentile(bs1, [2.5, 97.5], axis=0),
        "st_ic95": np.percentile(bst, [2.5, 97.5], axis=0),
        "fA": fA, "n_evaluaciones": N * (d + 2),
    }


def ishigami(X, a=7.0, b=0.1):
    """Función de prueba de Ishigami (índices analíticos conocidos)."""
    x1, x2, x3 = X[:, 0], X[:, 1], X[:, 2]
    return (np.sin(x1) + a * np.sin(x2) ** 2 + b * x3**4 * np.sin(x1))[:, None]


def ishigami_analitico(a=7.0, b=0.1):
    v1 = 0.5 * (1 + b * math.pi**4 / 5) ** 2
    v2 = a**2 / 8
    v13 = b**2 * math.pi**8 * (1 / 18 - 1 / 50)
    V = v1 + v2 + v13
    return {"s1": [v1 / V, v2 / V, 0.0], "st": [(v1 + v13) / V, v2 / V, v13 / V]}


def correr(N=4096, semilla=SEMILLA):
    rng = np.random.default_rng(semilla)
    f = lambda X: magnitudes(X[:, 0], X[:, 1], X[:, 2])
    res = sobol(f, [RANGOS[k] for k in NOMBRES], N, rng)
    nombres = nombres_magnitudes()
    ref_c = magnitudes(*(np.array(CARREAU[k]) for k in NOMBRES))
    ref_cy = magnitudes(*(np.array(CY_ATRIBUIDO[k]) for k in NOMBRES))
    newt = [1e3 * MU_INF for _ in GAMMAS] + [MU_INF * g for g in GAMMA_N_PARED]
    fA = res["fA"]
    filas = []
    for j, nom in enumerate(nombres):
        p = np.percentile(fA[:, j], [2.5, 50, 97.5])
        filas.append({
            "magnitud": nom,
            "carreau": round(float(ref_c[j]), 6),
            "carreau_yasuda_atribuido": round(float(ref_cy[j]), 6),
            "dif_cy_vs_carreau_pct": round(100 * float(ref_cy[j] / ref_c[j] - 1), 3),
            "newtoniano_mu_inf": round(float(newt[j]), 6),
            "p2_5": round(float(p[0]), 6), "p50": round(float(p[1]), 6), "p97_5": round(float(p[2]), 6),
            "banda_rel_p2_5_pct": round(100 * float(p[0] / ref_c[j] - 1), 3),
            "banda_rel_p97_5_pct": round(100 * float(p[2] / ref_c[j] - 1), 3),
            **{f"s1_{k}": round(float(res["s1"][i, j]), 4) for i, k in enumerate(NOMBRES)},
            **{f"s1_{k}_ic95": [round(float(res["s1_ic95"][0, i, j]), 4), round(float(res["s1_ic95"][1, i, j]), 4)] for i, k in enumerate(NOMBRES)},
            **{f"st_{k}": round(float(res["st"][i, j]), 4) for i, k in enumerate(NOMBRES)},
        })
    return {"filas": filas, "n_evaluaciones": res["n_evaluaciones"], "N_base": N, "semilla": semilla}


def main(argv=None) -> int:
    raiz = Path(__file__).resolve().parents[1]
    out = correr()
    csv_path = raiz / "data" / "uq_reologia_h14_resultados.csv"
    claves = [k for k in out["filas"][0] if not k.endswith("_ic95")]
    with csv_path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=claves, extrasaction="ignore")
        w.writeheader(); w.writerows(out["filas"])
    contenido = csv_path.read_bytes()
    llp = {
        "meta": {
            "id": "aurora-revert-uq-reologia-h14",
            "documento": "uq_reologia_h14_llp",
            "fecha": "2026-12-01",
            "zona": "Europe/Madrid",
            "autoria": "Lázaro López Paz, El Prat de Llobregat, Barcelona, España, con asistencia de IA",
            "licencias": {"documentos": "CC BY 4.0", "codigo": "MIT"},
            "nivel_e": "E2_simulacion_numerica_propia",
            "nivel_e_fisica": "E1",
            "aviso": ["Simulación ≠ experimento", "Modelo ≠ realidad", "Rangos = hipótesis de exploración, no distribuciones medidas"],
            "script": "code/uq_reologia_h14.py",
            "semilla": out["semilla"],
            "sha256_csv": hashlib.sha256(contenido).hexdigest(),
        },
        "objetivo": "Cuantificar la incertidumbre de forma reológica (λ, n, a) pedida en H-14, con μ0 y μ∞ fijos",
        "datos_clave": {
            "metodo": "Sobol S1 (Saltelli 2010) y ST (Jansen 1999), muestreo uniforme independiente, bootstrap 200",
            "rangos_hipotesis": {k: list(v) for k, v in RANGOS.items()},
            "n_base": out["N_base"],
            "n_evaluaciones": out["n_evaluaciones"],
            "geometria_sintetica": {"radio_tubo_m": R_TUBO_M, "flujo": "Hagen-Poiseuille estacionario, pared rígida"},
            "resultados": out["filas"],
        },
        "tareas": ["Sustituir los rangos de hipótesis por la incertidumbre de ajuste cuando se lea la tabla 2 primaria", "Propagar a TAWSS en la geometría CFD real (MBM-T04)"],
        "riesgos": ["La fila Carreau-Yasuda sigue PENDIENTE DE VERIFICACIÓN en la primaria", "El ejemplo de Poiseuille no representa una estenosis ni flujo pulsátil"],
        "decisiones": ["μ0 y μ∞ fijos (verificados en primaria); solo varía la forma"],
        "proximo_paso": "Revisión de Lázaro; sin efecto sobre el MVP",
    }
    (raiz / "data" / "uq_reologia_h14_llp.json").write_text(json.dumps(llp, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({"sha256_csv": llp["meta"]["sha256_csv"], "n_evaluaciones": out["n_evaluaciones"]}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
