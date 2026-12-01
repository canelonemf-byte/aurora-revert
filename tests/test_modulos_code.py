# SPDX-License-Identifier: MIT
# Autoría: Lázaro López Paz, El Prat de Llobregat, Barcelona, España,
# con asistencia de inteligencia artificial. ORCID 0000-0001-8601-1963.
"""Recoge en pytest las clases unittest que viven dentro de code/*.py.

No duplica la lógica: importa las clases tal cual para que `pytest` ejecute
la suite completa (QUBO, VQE DIDÁCTICO, Carreau-Yasuda, Kedem-Katchalsky y
regla bayesiana T-19) en una sola orden.
"""
from aurora_quantum_hybrid_v4_1 import (  # noqa: F401
    TestEtiquetaDidactica,
    TestQUBOClasico,
    TestVQEToy,
)
from carreau_yasuda import (  # noqa: F401
    TestCarreauYasudaAnalitico,
    TestTAWSS_OSI_EjemploSintetico,
    TestTAWSS_OSI_Vectorial_NoUniforme,
)
from kedem_katchalsky import TestKedemKatchalsky  # noqa: F401
from simulacion_regla_bayesiana_rediseno import TestReglaBayesiana  # noqa: F401
