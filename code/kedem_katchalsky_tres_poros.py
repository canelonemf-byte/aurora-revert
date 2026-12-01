# SPDX-License-Identifier: MIT
# Autoría: Lázaro López Paz, El Prat de Llobregat, Barcelona, España,
# con asistencia de inteligencia artificial. ORCID 0000-0001-8601-1963.
"""Kedem-Katchalsky con solutos separados y modelo de tres poros (Olgac et al. 2008,
DOI 10.1152/ajpheart.01082.2007). Borrador; máx. E1.

Solutos: σ_d = coeficiente de reflexión osmótico de proteínas plasmáticas (albúmina),
que genera ΔΠ; σ_f = coeficiente de reflexión (arrastre por solvente) de LDL.
Estado de las constantes:
  - Ec. 23, 24, 28-30 (φ = R²/ξ², L_p,slj = w²/(3 μ_p l_lj), L_p,lj = (A_p/S) L_p,slj,
    A_p/S = 4 w φ / R_cell) y R_cell=15 µm, w=20 nm, l_lj=2 µm: leídas en el texto primario (extracto).
  - Ec. 32-35 verificadas el 01-12-2026 en el texto primario (página del editor APS, leída a través
    del índice de un buscador porque el acceso directo responde 403):
      SI = 0.380 e^(−0.790 WSS) + 0.225 e^(−0.043 WSS)   (eq. 32)
      #MC = 0.003797 e^(14.75 SI), por 0.64 mm²           (eq. 33)
      #LC = 0.307 + 0.805·#MC, por 0.64 mm²               (eq. 34)
      φ = #LC·π R_cell² / área unidad                     (eq. 35)
    La variante «0.805·MC/0.453» de algunas secundarias NO es la eq. 34: el cociente 0.453 solo se usa
    en el texto para deducir el término constante 0.307 en el punto base.
  - Unidad de WSS de la eq. 32: Pa. Comprobación de consistencia interna con el propio artículo:
    con WSS = 1.79 Pa en el punto base, las ec. 32-35 dan φ = 6.24e-4, que coincide con el
    φ = 6.2e-4 publicado; con dyn/cm² darían 3.5e-4 (ver tests/test_kedem_katchalsky_tres_poros.py).
"""
from __future__ import annotations
import math
import numpy as np

R_CELL_M = 15e-6        # Olgac 2008 (texto primario, extracto)
W_LJ_M = 20e-9          # idem
L_LJ_M = 2e-6           # idem
A_UNIT_M2 = 0.64e-6     # 0.64 mm², Olgac 2008 eq. 33-35 (texto primario)


def c_media_log(Cl, Cw):
    """C̄ de KK: media logarítmica ΔC / ln(Cl/Cw); → media aritmética si Cl≈Cw."""
    if Cl <= 0 or Cw <= 0:
        raise ValueError("concentraciones > 0")
    if abs(Cl - Cw) < 1e-12 * max(Cl, Cw):
        return 0.5 * (Cl + Cw)
    return (Cl - Cw) / math.log(Cl / Cw)


def shape_index(wss_pa):
    w = np.abs(np.asarray(wss_pa, float))
    return 0.380 * np.exp(-0.790 * w) + 0.225 * np.exp(-0.043 * w)


def celulas_mitoticas(si):
    return 0.003797 * np.exp(14.75 * np.asarray(si, float))


def fraccion_leaky(lc_por_unidad):
    return np.asarray(lc_por_unidad, float) * math.pi * R_CELL_M**2 / A_UNIT_M2


def lp_leaky(phi, mu_p):
    """L_p,lj [m Pa^-1 s^-1] = (4 w φ / R_cell) · w² / (3 μ_p l_lj). μ_p en Pa·s (valor: usuario)."""
    return 4 * W_LJ_M / R_CELL_M * np.asarray(phi, float) * W_LJ_M**2 / (3 * mu_p * L_LJ_M)


def celulas_leaky(mc):
    """#LC por 0.64 mm² en función de #MC (Olgac et al. 2008, eq. 34)."""
    return 0.307 + 0.805 * np.asarray(mc, float)


def fraccion_leaky_de_wss(wss_pa):
    """φ(WSS) con las ec. 32-35 de Olgac et al. 2008 (WSS en Pa)."""
    return fraccion_leaky(celulas_leaky(celulas_mitoticas(shape_index(wss_pa))))


def lp_total(wss_pa, lp_nj, mu_p, lc_de_mc=celulas_leaky):
    """L_p(WSS) = L_p,nj + L_p,lj(φ(WSS)). Por defecto LC(MC) = eq. 34 de Olgac 2008."""
    phi = fraccion_leaky(lc_de_mc(celulas_mitoticas(shape_index(wss_pa))))
    return lp_nj + lp_leaky(phi, mu_p), phi


def jv(Lp, dP, sigma_d_prot, dPi_prot):
    return Lp * (dP - sigma_d_prot * dPi_prot)


def js_ldl(Pe_ldl, Cl, Cw, sigma_f_ldl, Jv):
    return Pe_ldl * (Cl - Cw) + (1 - sigma_f_ldl) * Jv * c_media_log(Cl, Cw)
