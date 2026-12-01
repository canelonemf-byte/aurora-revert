# SPDX-License-Identifier: MIT
# Autoría: Lázaro López Paz, El Prat de Llobregat, Barcelona, España,
# con asistencia de inteligencia artificial. ORCID 0000-0001-8601-1963.
"""Módulo térmico Pennes 1D + integral de Arrhenius con control de unidades (pint).

Borrador ORÁCULO MESOSCÓPICO. Modelo != realidad; simulación != experimento (máx. E1).
No incluye propiedades térmicas de pared arterial ni parámetros de láser: deben
venir del usuario/laboratorio (PENDIENTE DE VERIFICACIÓN). Solo A y Ea arteriales
tienen cita verificada: Agah et al. 1994, DOI 10.1002/lsm.1900150205.
"""
from __future__ import annotations
import math
import numpy as np
import pint

U = pint.UnitRegistry()
R_GAS = 8.314462618 * U.J / U.mol / U.K

ARRHENIUS_ARTERIA_AGAH_1994 = {"A": 5.6e63 / U.s, "Ea": 430e3 * U.J / U.mol,
                               "rango_calibracion_C": (66.0, 76.0), "doi": "10.1002/lsm.1900150205"}


def _exigir(q, dim, nombre):
    if not isinstance(q, U.Quantity):
        raise TypeError(f"{nombre} debe ser una cantidad con unidades (pint)")
    if q.dimensionality != U.Quantity(1, dim).dimensionality:
        raise pint.DimensionalityError(q.units, dim, extra_msg=f" en {nombre}")
    return q


def omega(T, t, A, Ea):
    """Ω(t) = ∫ A exp(-Ea/(R T)) dt. T en K (array), t en s (array). Devuelve adimensional."""
    T = _exigir(T, "K", "T").to(U.K).magnitude
    t = _exigir(t, "s", "t").to(U.s).magnitude
    A = _exigir(A, "1/s", "A").to(1 / U.s).magnitude
    Ea = _exigir(Ea, "J/mol", "Ea").to(U.J / U.mol).magnitude
    k = A * np.exp(-Ea / (R_GAS.magnitude * T))
    return np.concatenate([[0.0], np.cumsum(0.5 * (k[1:] + k[:-1]) * np.diff(t))]) * U.dimensionless


def fraccion_danada(om):
    return 1.0 - np.exp(-np.asarray(om.to(U.dimensionless).magnitude if isinstance(om, U.Quantity) else om))


def numero_perfusion(omega_b, rho_b, c_b, L, k_t):
    """β = ω_b ρ_b c_b L² / k_t (adimensional)."""
    _exigir(omega_b, "1/s", "omega_b"); _exigir(rho_b, "kg/m**3", "rho_b")
    _exigir(c_b, "J/kg/K", "c_b"); _exigir(L, "m", "L"); _exigir(k_t, "W/m/K", "k_t")
    b = (omega_b * rho_b * c_b * L**2 / k_t).to(U.dimensionless)
    return float(b.magnitude)


def pennes_1d(L, k_t, rho_t, c_t, omega_b, rho_b, c_b, T_a, Q, t_end, nx=80, nt=800, h_lumen=None, T_lumen=None):
    """ρc ∂T/∂t = ∂x(k ∂T/∂x) + ω_b ρ_b c_b (T_a − T) + Q(x,t) en x∈[0,L].
    x=0 lumen: Dirichlet T_lumen o Robin (−k ∂T/∂x = h (T_lumen − T)) si h_lumen; x=L: T=T_a.
    Q: callable(x[m], t[s]) -> W/m^3 (magnitud). Crank-Nicolson. Todas las entradas con unidades."""
    L = _exigir(L, "m", "L").to(U.m).magnitude
    k = _exigir(k_t, "W/m/K", "k_t").to(U.W / U.m / U.K).magnitude
    rc = (_exigir(rho_t, "kg/m**3", "rho_t") * _exigir(c_t, "J/kg/K", "c_t")).to(U.J / U.m**3 / U.K).magnitude
    perf = (_exigir(omega_b, "1/s", "omega_b") * _exigir(rho_b, "kg/m**3", "rho_b")
            * _exigir(c_b, "J/kg/K", "c_b")).to(U.W / U.m**3 / U.K).magnitude
    Ta = _exigir(T_a, "K", "T_a").to(U.K).magnitude
    Tl = Ta if T_lumen is None else _exigir(T_lumen, "K", "T_lumen").to(U.K).magnitude
    tend = _exigir(t_end, "s", "t_end").to(U.s).magnitude
    x = np.linspace(0, L, nx + 1); dx = L / nx; dt = tend / nt
    n = nx + 1
    M = np.zeros((n, n)); b0 = np.zeros(n)
    for i in range(1, nx):
        M[i, i - 1] = M[i, i + 1] = k / dx**2 / rc
        M[i, i] = -2 * k / dx**2 / rc - perf / rc
        b0[i] = perf * Ta / rc
    T = np.full(n, Ta)
    I = np.eye(n)
    Aim, Aex = I - 0.5 * dt * M, I + 0.5 * dt * M
    # condiciones de contorno en filas 0 y n-1
    for Am in (Aim,):
        Am[0, :] = 0; Am[-1, :] = 0; Am[-1, -1] = 1
        if h_lumen is None:
            Am[0, 0] = 1
        else:
            h = _exigir(h_lumen, "W/m**2/K", "h_lumen").to(U.W / U.m**2 / U.K).magnitude
            Am[0, 0] = k / dx + h; Am[0, 1] = -k / dx
    hist = [T.copy()]
    Ainv = np.linalg.inv(Aim)
    for s in range(nt):
        tm = (s + 0.5) * dt
        rhs = Aex @ T + dt * (b0 + np.concatenate([[0], Q(x[1:-1], tm) / rc, [0]]))
        rhs[-1] = Ta
        rhs[0] = Tl if h_lumen is None else h * Tl
        T = Ainv @ rhs
        hist.append(T.copy())
    return x * U.m, np.linspace(0, tend, nt + 1) * U.s, np.array(hist) * U.K
