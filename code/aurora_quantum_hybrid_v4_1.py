#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Autoría: Lázaro López Paz, El Prat de Llobregat, Barcelona, España,
# con asistencia de inteligencia artificial.
"""
AURORA-REVERT v4.1 · aurora_quantum_hybrid_v4_1.py
Revisión de aurora_quantum_hybrid.py (dossier v4.0, AURORA-REVERT-TECH-004).

Contenido:
  1. Solver QUBO clásico por recocido simulado, con verificación por fuerza bruta.
     Usa solo NumPy. Se puede ejecutar y comprobar sin hardware cuántico.
  2. Bloque VQE de DEMOSTRACIÓN (requiere qiskit).

  *** HAMILTONIANO DIDÁCTICO — NO ES UN MODELO DE MnO2 NI DE BPQDs ***
     Los 5 coeficientes de Pauli están escritos a mano (redondeados a 4
     decimales) y no se calculan aquí a partir de integrales moleculares.
     Coinciden con el ejemplo estándar de H2 en STO-3G reducido a 2 cúbits
     (R ≈ 0,735 Å, energía electrónica, sin repulsión nuclear): comprobado el
     2026-11-28 con PySCF, E0 = −1,85720 Ha frente a E_FCI,elec = −1,85728 Ha
     (diferencia 0,07 mHa por el redondeo). Para catálisis de MnO2/BPQDs estos
     coeficientes son ARBITRARIOS: no contienen Mn, O ni P y no predicen nada
     sobre los sitios catalíticos. Nivel: E1 (demostración de código), E0 para
     cualquier afirmación sobre materiales. Línea exploratoria sin dependencia
     del MVP. Ejecución en simulador statevector clásico, no en hardware cuántico.
     Mejora propuesta (T-05): docs/verificacion_2026-11-28.md, sección VQE.

No contiene: parámetros de láser, dosis, formulaciones, rutas de síntesis ni lógica
de decisión clínica. No es un dispositivo ni una herramienta de uso en pacientes.
"""

import itertools
import math
import random
import unittest
from typing import Dict, Tuple

import numpy as np


# ---------------------------------------------------------------------------
# 1. Solver QUBO clásico (sin dependencias externas)
# ---------------------------------------------------------------------------

def qubo_energia(Q: np.ndarray, x) -> float:
    """Calcula x^T Q x para un vector binario x."""
    v = np.asarray(x, dtype=float)
    return float(v @ Q @ v)


def qubo_fuerza_bruta(Q: np.ndarray) -> Tuple[np.ndarray, float]:
    """Óptimo global por enumeración exhaustiva. Solo para n <= 20."""
    n = Q.shape[0]
    if n > 20:
        raise ValueError("La fuerza bruta se limita a n <= 20 variables.")
    mejor_x, mejor_e = None, float("inf")
    for bits in itertools.product((0, 1), repeat=n):
        e = qubo_energia(Q, bits)
        if e < mejor_e:
            mejor_x, mejor_e = np.array(bits, dtype=int), e
    return mejor_x, mejor_e


def qubo_recocido(Q: np.ndarray, n_pasos: int = 1500, seed: int = 7) -> Tuple[np.ndarray, float]:
    """Recocido simulado: invierte un bit por paso y enfría de forma geométrica."""
    rng = random.Random(seed)
    n = Q.shape[0]
    x = np.array([rng.randint(0, 1) for _ in range(n)], dtype=float)
    costo_actual = qubo_energia(Q, x)
    mejor_x, mejor_costo = x.copy(), costo_actual
    for paso in range(n_pasos):
        temp = 2.0 * ((0.01 / 2.0) ** (paso / max(1, n_pasos)))
        idx = rng.randrange(n)
        x_cand = x.copy()
        x_cand[idx] = 1.0 - x_cand[idx]
        costo_cand = qubo_energia(Q, x_cand)
        delta = costo_cand - costo_actual
        if delta < 0.0 or rng.random() < math.exp(-delta / max(temp, 1e-8)):
            x, costo_actual = x_cand, costo_cand
            if costo_actual < mejor_costo:
                mejor_x, mejor_costo = x.copy(), costo_actual
    return mejor_x.astype(int), mejor_costo


# ---------------------------------------------------------------------------
# 2. Bloque VQE de demostración (requiere qiskit; NO es química cuántica real)
# ---------------------------------------------------------------------------

class OptimizadorRecocidoAdaptativo:
    """Recocido simulado continuo con enfriamiento exponencial y reinicio por estancamiento."""

    def __init__(self, limites: Dict[str, Tuple[float, float]], seed: int = 42,
                 patience: int = 80, t0: float = 0.35, cooling: float = 0.975):
        self.limites = limites
        self.rng = random.Random(seed)
        self.patience = patience
        self.cooling = cooling
        self.temperatura = t0
        self.estancamiento = 0
        self.pos_actual = {k: self.rng.uniform(v[0], v[1]) for k, v in limites.items()}
        self.costo_actual = float("inf")
        self.mejor_pos = dict(self.pos_actual)
        self.mejor_costo = float("inf")

    def _perturbar(self, clave: str) -> float:
        low, high = self.limites[clave]
        span = high - low
        sigma = 0.12 * span * math.exp(-self.estancamiento / max(1, self.patience))
        cand = self.pos_actual[clave] + self.rng.gauss(0.0, sigma)
        periodo = 2.0 * span
        cand = (cand - low) % periodo
        if cand > span:
            cand = periodo - cand
        return cand + low

    def minimizar(self, fn_costo, max_iter: int = 1000) -> Tuple[Dict[str, float], float]:
        for _ in range(max_iter):
            candidato = {k: self._perturbar(k) for k in self.limites}
            costo_cand = fn_costo(candidato)
            if costo_cand < self.mejor_costo:
                self.mejor_costo = costo_cand
                self.mejor_pos = dict(candidato)
                self.estancamiento = 0
            else:
                self.estancamiento += 1
            delta = costo_cand - self.costo_actual
            if delta < 0.0 or self.rng.random() < math.exp(-delta / max(self.temperatura, 1e-6)):
                self.pos_actual = candidato
                self.costo_actual = costo_cand
            self.temperatura = max(self.temperatura * self.cooling, 1e-4)
            if self.estancamiento >= self.patience:
                break
        return self.mejor_pos, self.mejor_costo


ETIQUETA_HAMILTONIANO = (
    "DIDACTICO: coeficientes escritos a mano (H2/STO-3G reducido a 2 cubits, "
    "redondeados); no son integrales de MnO2 ni de BPQDs; E1 codigo, E0 materiales"
)


def _hamiltoniano_toy():
    """HAMILTONIANO DIDÁCTICO (véase ETIQUETA_HAMILTONIANO).

    Coeficientes escritos a mano del ejemplo estándar de H2 en STO-3G reducido a
    2 cúbits (R ≈ 0,735 Å, solo parte electrónica). Solo demuestra el flujo VQE;
    no es un modelo de MnO2 ni de BPQDs ni una medida de precisión química.
    """
    from qiskit.quantum_info import SparsePauliOp
    return SparsePauliOp.from_list([
        ("II", -1.0523),
        ("ZI", 0.3979),
        ("IZ", -0.3979),
        ("ZZ", -0.0112),
        ("XX", 0.1809),
    ])


def _pulido_local_coordenado(fn_costo, pos, limites, pasos: int = 80, step: float = 0.2):
    """Refinamiento local determinista por descenso coordenado.

    Se añade en v4.1 porque el recocido simulado aislado, con seed=42 y los
    hiperparámetros originales (patience=80, max_iter=1000), se estancaba en
    un error de ~8,4 mHa, por encima del umbral de 1,6 mHa del test. No altera
    el Hamiltoniano ni el ansatz; solo pulimenta el resultado del recocido.
    """
    mejor = dict(pos)
    mejor_e = float(fn_costo(mejor))
    paso = float(step)
    for _ in range(pasos):
        mejoro = False
        for clave in list(mejor):
            for delta in (+paso, -paso):
                cand = dict(mejor)
                low, high = limites[clave]
                span = high - low
                cand[clave] = (cand[clave] + delta - low) % span + low
                energia = float(fn_costo(cand))
                if energia < mejor_e:
                    mejor, mejor_e = cand, energia
                    mejoro = True
        if not mejoro:
            paso *= 0.5
            if paso < 1e-8:
                break
    return mejor, mejor_e


def ejecutar_vqe_toy(seed: int = 42, reps: int = 2) -> Dict[str, float]:
    """VQE sobre el Hamiltoniano didáctico H2/STO-3G. Devuelve energías y error absoluto en mHa."""
    from qiskit import QuantumCircuit
    from qiskit.circuit import ParameterVector
    from qiskit.quantum_info import Statevector

    n_qubits = 2
    theta = ParameterVector("theta", n_qubits * (reps + 1))
    qc = QuantumCircuit(n_qubits)
    idx = 0
    for r in range(reps + 1):
        for q in range(n_qubits):
            qc.ry(theta[idx], q)
            idx += 1
        if r < reps:
            qc.cx(0, 1)

    hamiltoniano = _hamiltoniano_toy()
    nombres = [p.name for p in theta]

    def energia(params: Dict[str, float]) -> float:
        valores = {p: params[p.name] for p in theta}
        estado = Statevector.from_instruction(qc.assign_parameters(valores))
        return float(estado.expectation_value(hamiltoniano).real)

    limites = {nombre: (0.0, 2.0 * math.pi) for nombre in nombres}
    opt = OptimizadorRecocidoAdaptativo(limites, seed=seed, patience=80)
    pos, e_vqe = opt.minimizar(energia, max_iter=1000)
    _, e_vqe = _pulido_local_coordenado(energia, pos, limites)
    e_exacta = float(np.linalg.eigvalsh(hamiltoniano.to_matrix())[0])
    return {
        "energia_vqe_Ha": e_vqe,
        "energia_exacta_Ha": e_exacta,
        "error_absoluto_mHa": abs(e_vqe - e_exacta) * 1000.0,
    }


# ---------------------------------------------------------------------------
# 3. Pruebas
# ---------------------------------------------------------------------------

Q_EJEMPLO = np.array([
    [-3.5,  2.0,  0.2,  0.1],
    [ 2.0, -3.2,  0.3,  0.1],
    [ 0.2,  0.3, -4.0,  1.8],
    [ 0.1,  0.1,  1.8, -2.5],
])
# Lectura: Q_ii < 0 recompensa seleccionar la variable i; Q_ij > 0 penaliza seleccionar
# i y j juntas. Con datos reales, Q debe construirse a partir de correlaciones medidas
# y de la utilidad de cada biomarcador; estos valores son de ejemplo.


class TestQUBOClasico(unittest.TestCase):

    def test_fuerza_bruta_optimo_conocido(self):
        x, e = qubo_fuerza_bruta(Q_EJEMPLO)
        self.assertEqual(x.tolist(), [1, 0, 1, 0])
        self.assertAlmostEqual(e, -7.1, places=9)

    def test_recocido_multiarranque_iguala_fuerza_bruta(self):
        _, e_bf = qubo_fuerza_bruta(Q_EJEMPLO)
        e_sa = min(qubo_recocido(Q_EJEMPLO, seed=s)[1] for s in range(5))
        self.assertAlmostEqual(e_sa, e_bf, places=9)

    def test_matriz_simetrica_aleatoria_n8(self):
        rng = np.random.default_rng(123)
        A = rng.normal(size=(8, 8))
        Q = (A + A.T) / 2.0
        _, e_bf = qubo_fuerza_bruta(Q)
        e_sa = min(qubo_recocido(Q, n_pasos=4000, seed=s)[1] for s in range(10))
        self.assertAlmostEqual(e_sa, e_bf, places=6)


class TestEtiquetaDidactica(unittest.TestCase):

    def test_etiqueta_presente(self):
        self.assertIn("DIDACTICO", ETIQUETA_HAMILTONIANO)
        self.assertIn("DIDÁCTICO", _hamiltoniano_toy.__doc__)


class TestVQEToy(unittest.TestCase):

    def setUp(self):
        try:
            import qiskit  # noqa: F401
        except ImportError:
            self.skipTest("qiskit no instalado: bloque VQE omitido")

    def test_vqe_toy_converge_al_exacto(self):
        # Comprueba el flujo de código sobre el Hamiltoniano didáctico H2/STO-3G.
        # No valida un modelo de MnO2 ni de BPQDs, ni precisión química de materiales.
        r = ejecutar_vqe_toy(seed=42, reps=2)
        self.assertLess(r["error_absoluto_mHa"], 1.6)

    def test_coeficientes_coinciden_con_h2_fci_si_hay_pyscf(self):
        # Comprobación de procedencia: no convierte el Hamiltoniano en un modelo de materiales.
        try:
            from pyscf import fci, gto, scf
        except ImportError:
            self.skipTest("pyscf no instalado: comprobación de procedencia omitida")
        mol = gto.M(atom="H 0 0 0; H 0 0 0.735", basis="sto-3g", unit="Angstrom", verbose=0)
        mf = scf.RHF(mol).run()
        e_fci, _ = fci.FCI(mf).kernel()
        e_elec = e_fci - mol.energy_nuc()
        e0 = float(np.linalg.eigvalsh(_hamiltoniano_toy().to_matrix())[0])
        self.assertLess(abs(e0 - e_elec) * 1000.0, 0.5)


if __name__ == "__main__":
    unittest.main(verbosity=2)
