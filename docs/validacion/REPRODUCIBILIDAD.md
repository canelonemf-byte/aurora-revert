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
python3 code/aurora_quantum_hybrid_v4_1.py
python3 code/carreau_yasuda.py
python3 code/kedem_katchalsky.py
```

En sistemas sin `source` (p. ej. algunos entornos Windows) se activa el entorno con `.venv\Scripts\activate`. Este repositorio se verificó en Linux x86_64.

Resultado esperado: las tres suites terminan con `OK` (código de salida 0).

- `aurora_quantum_hybrid_v4_1.py`: 3 tests QUBO + 1 test VQE.
- `carreau_yasuda.py`: 6 tests (límite $\mu(0)$, límite $\mu(\infty)$, monotonía, OSI/TAWSS sintéticos).
- `kedem_katchalsky.py`: 4 tests (unidades SI e identidades).

## Semillas

| Componente | Semilla o muestreo | Notas |
| :--- | :--- | :--- |
| `qubo_recocido` (por defecto) | `seed=7`, `n_pasos=1500` | Recocido de una sola trayectoria |
| `test_recocido_multiarranque_iguala_fuerza_bruta` | semillas `0..4` (`range(5)`) | Se toma el mínimo de las cinco energías |
| `test_matriz_simetrica_aleatoria_n8` | `np.random.default_rng(123)`; recocido con `n_pasos=4000` y semillas `0..9` | Matriz simétrica 8×8 de ejemplo, no es un panel clínico |
| `ejecutar_vqe_toy` / `test_vqe_toy_converge_al_exacto` | `seed=42`, `reps=2`, `patience=80`, `max_iter=1000`, seguido de pulido local coordenado (`pasos=80`, `step=0.2`) | El recocido aislado, con esta semilla, se estancaba en ≈ 8,44 mHa; el pulido alcanza la energía exacta dentro del ruido de coma flotante |
| `carreau_yasuda.py` | Sin generador aleatorio | Tests analíticos y series sintéticas deterministas |
| `kedem_katchalsky.py` | Sin generador aleatorio | Tests analíticos y dimensionales; los números son valores de ejemplo |

## Entorno verificado (`pip freeze`)

Python 3.13.5, pip del entorno `.venv`, 26 de noviembre de 2026:

```
dill==0.4.1
numpy==2.5.5
packaging==26.4
qiskit==2.6.2
rustworkx==0.18.1
scipy==1.18.1
setuptools==84.2.1
stevedore==5.10.0
typing_extensions==4.16.0
wheel==0.48.0
```

`packaging`, `setuptools` y `wheel` proceden de la preparación del entorno virtual. La dependencia directa declarada en `code/requirements.txt` es `numpy>=1.24` y `qiskit>=1.0`. `scipy` entra como dependencia de Qiskit; los módulos `carreau_yasuda.py` y `kedem_katchalsky.py` no la importan.

## Resultado de la verificación del VQE (seed 42)

Tras el pulido local:

- $E_{\mathrm{VQE}} = -1.857201985048\ \mathrm{Ha}$
- $E_{\mathrm{exacta}} = -1.857201985048\ \mathrm{Ha}$ (autovalor mínimo del Hamiltoniano didáctico H₂/STO-3G de 2 cúbits)
- error absoluto $\approx 6.7\times 10^{-13}\ \mathrm{mHa}$ (nulo a efectos prácticos; umbral del test: $< 1.6\ \mathrm{mHa}$)

Estas energías **no** se interpretan como energía de un sitio catalítico de $\mathrm{MnO}_2$ ni de BPQDs.
