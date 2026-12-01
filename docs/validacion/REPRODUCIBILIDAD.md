# Reproducibilidad de las pruebas AURORA-REVERT v4.1

Instrucciones exactas para que un laboratorio o un revisor ejecute todos los tests y las simulaciones incluidas en este repositorio. No cubre ensayos *ex vivo*, animales ni clínicos: esos quedan a definir por el laboratorio con aprobación del comité ético o regulatorio (véase `PLAN_VALIDACION.md`).

**Fecha de la verificación registrada en este archivo:** 26 de noviembre de 2026, 16:28 Europe/Madrid (CET, UTC+1).

## Requisitos

- Python 3.13 (verificado: Python 3.13.5). Otras versiones 3.10+ no se han comprobado en esta edición.
- Entorno virtual local `.venv` (está en `.gitignore`; no se versiona).
- Sin GPU. El VQE de demostración usa un simulador de vector de estado de 2 cúbits; la memoria del entorno de verificación fue suficiente (orden de 15 GB RAM disponibles en la máquina de construcción, muy por encima de lo que exige este test).

## Comandos exactos

Desde la raíz del repositorio:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -U pip setuptools wheel
pip install -r code/requirements.txt
python3 -m pytest tests                                      # suite completa: 37 tests
python3 code/simulacion_regla_bayesiana_rediseno.py --csv    # regenera data/simulacion_regla_bayesiana_rediseno_*.csv
```

En sistemas sin `source` (p. ej. algunos entornos Windows) se activa el entorno con `.venv\Scripts\activate`. Este repositorio se verificó en Linux x86_64.

Resultado esperado: `37 passed` sin omisiones ni fallos (código de salida 0). Verificado el 01-12-2026 (Europe/Madrid). Los módulos con `unittest` propio se pueden ejecutar también por separado (`python3 code/<módulo>.py`).

- `aurora_quantum_hybrid_v4_1.py`: 3 tests QUBO, 1 test de etiqueta didáctica, 1 test VQE y 1 test de procedencia con PySCF (`pyscf` está en `requirements.txt`; sin PySCF ese test se omitiría).
- `simulacion_regla_bayesiana_rediseno.py`: 4 tests (cálculo exacto frente a Monte Carlo, monotonía, caso trivial y objetivos del rediseño). Simulación **E2**, no experimento.
- `carreau_yasuda.py`: 8 tests (límite $\mu(0)$, límite $\mu(\infty)$, monotonía, OSI/TAWSS sintéticos, más vectorial y muestreo no uniforme).
- `kedem_katchalsky.py`: 4 tests (unidades SI e identidades).
- `pennes_arrhenius.py`: 8 tests en `tests/test_pennes_arrhenius.py` (constantes de Agah 1994 y rango 66–76 °C, Ω = 0,53 ↔ F = 41,1 %, rechazo de unidades erróneas, Ω isotermo analítico, monotonía, número de perfusión, Pennes estacionario frente a la solución analítica, condición de Robin). Valores de prueba, no propiedades de tejido ni parámetros de láser. Máx. E1.
- `kedem_katchalsky_tres_poros.py`: 9 tests en `tests/test_kedem_katchalsky_tres_poros.py` (media logarítmica, solutos separados σ_d/σ_f, monotonía en WSS, unidades de L_p y Φ_M1, constantes geométricas de Olgac 2008, punto base φ = 6.2e-4 con WSS en Pa y término 0.307 de la eq. 34). Máx. E1.
- `uq_reologia_h14.py`: tests en `tests/test_uq_reologia_h14.py` (Sobol frente a Ishigami analítico, Poiseuille newtoniano, cotas de τ_w, diferencias Carreau/CY de H-14, reproducibilidad del resultado registrado, LLP sin null y contador de PENDIENTES). Simulación **E2**, semilla 20261201.
- `tests/test_modulos_code.py` recoge en `pytest` los 22 tests `unittest` de `code/`.

## Semillas

| Componente | Semilla o muestreo | Notas |
| :--- | :--- | :--- |
| `qubo_recocido` (por defecto) | `seed=7`, `n_pasos=1500` | Recocido de una sola trayectoria |
| `test_recocido_multiarranque_iguala_fuerza_bruta` | semillas `0..4` (`range(5)`) | Se toma el mínimo de las cinco energías |
| `test_matriz_simetrica_aleatoria_n8` | `np.random.default_rng(123)`; recocido con `n_pasos=4000` y semillas `0..9` | Matriz simétrica 8×8 de ejemplo, no es un panel clínico |
| `ejecutar_vqe_toy` / `test_vqe_toy_converge_al_exacto` | `seed=42`, `reps=2`, `patience=80`, `max_iter=1000`, seguido de pulido local coordenado (`pasos=80`, `step=0.2`) | El recocido aislado, con esta semilla, se estancaba en ≈ 8,44 mHa; el pulido alcanza la energía exacta dentro del ruido de coma flotante |
| `simulacion_regla_bayesiana_rediseno.py` | `SEMILLA = 20261128` (`np.random.default_rng`), 20 000 réplicas Monte Carlo por diseño y θ | El cálculo principal es exacto (programación dinámica); Monte Carlo solo contrasta |
| `carreau_yasuda.py` | Sin generador aleatorio | Tests analíticos y series sintéticas deterministas |
| `kedem_katchalsky.py` | Sin generador aleatorio | Tests analíticos y dimensionales; los números son valores de ejemplo |
| `uq_reologia_h14.py` | `SEMILLA = 20261201` (`np.random.default_rng`), N base 4096 (20 480 evaluaciones), bootstrap 200 | Sensibilidad de forma reológica; rangos de hipótesis; simulación E2. Registrada en `pruebas.db` |

## Entorno verificado (`pip freeze`)

Python 3.13.5, entorno `.venv` reconstruido desde `code/requirements.txt` el 1 de diciembre de 2026 (Europe/Madrid). Lista obtenida en un entorno limpio con solo `code/requirements.txt` (sin `pip-audit`, que se instaló aparte para la auditoría):

```
dill==0.4.1
flexcache==0.3
flexparser==0.4
h5py==3.16.0
iniconfig==2.3.1
numpy==2.5.5
packaging==26.4
Pint==0.26.2
platformdirs==4.14.9
pluggy==1.7.0
Pygments==2.21.0
pyscf==2.15.1
pytest==9.2.0
qiskit==2.6.2
rustworkx==0.18.1
scipy==1.18.1
setuptools==84.2.1
stevedore==5.10.0
typing_extensions==4.16.0
wheel==0.48.0
```

Dependencias directas declaradas en `code/requirements.txt`: `numpy>=1.24`, `qiskit>=1.0`, `pint>=0.24`, `scipy>=1.11`, `pyscf>=2.5` y `pytest>=8.0`. El resto son dependencias transitivas o de la preparación del entorno.

**Auditoría de seguridad (01-12-2026):** `pip-audit` 2.10.1 sobre el entorno y sobre `code/requirements.txt`: sin vulnerabilidades conocidas.

## Resultado de la verificación del VQE (seed 42)

Tras el pulido local:

- $E_{\mathrm{VQE}} = -1.857201985048\ \mathrm{Ha}$
- $E_{\mathrm{exacta}} = -1.857201985048\ \mathrm{Ha}$ (autovalor mínimo del Hamiltoniano didáctico H₂/STO-3G de 2 cúbits)
- error absoluto $\approx 6.7\times 10^{-13}\ \mathrm{mHa}$ (nulo a efectos prácticos; umbral del test: $< 1.6\ \mathrm{mHa}$)

Estas energías **no** se interpretan como energía de un sitio catalítico de $\mathrm{MnO}_2$ ni de BPQDs.
