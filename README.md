# PROYECTO AURORA-REVERT v4.1

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24564988.svg)](https://doi.org/10.5281/zenodo.24564988)

Dossier técnico y código de referencia del programa de investigación traslacional **AURORA-REVERT** (`AURORA-REVERT-TECH-004 v4.1`) sobre estabilización y regresión parcial de placa aterosclerótica.

**Autoría:** Lázaro López Paz, El Prat de Llobregat, Barcelona, España, con asistencia de inteligencia artificial. ORCID [0000-0001-8601-1963](https://orcid.org/0000-0001-8601-1963).

Este repositorio es una **propuesta de investigación**. No constituye un protocolo clínico autorizado, una guía terapéutica ni un producto sanitario aprobado. No prescribe fármacos, pautas de dosificación, parámetros operativos de láser, recetas de síntesis de nanomateriales ni decisiones médicas individuales.

## Contenido

| Ruta | Contenido | Licencia |
| :--- | :--- | :--- |
| `docs/AURORA-REVERT_v4.1.md` | Dossier técnico v4.1 (correcciones sobre la base v4.0) | [CC BY 4.0](LICENSE-docs) |
| `docs/validacion/` | Plan de validación, guía de revisores y nota de reproducibilidad | [CC BY 4.0](LICENSE-docs) |
| `data/proyecto.json` | Ficha del proyecto (esquema `llp.proyecto.v1`) | [CC BY 4.0](LICENSE-docs) |
| `code/aurora_quantum_hybrid_v4_1.py` | Solver QUBO clásico y VQE con Hamiltoniano **DIDÁCTICO** (H₂/STO-3G; no modela MnO₂ ni BPQDs) | [MIT](LICENSE) |
| `code/simulacion_regla_bayesiana_rediseno.py` | Curvas de operación de la regla bayesiana de parada (T-19). Simulación E2, no experimento | [MIT](LICENSE) |
| `docs/verificacion_2026-11-28.md` | Verificación de fuentes y propuestas de mejora del 28-11-2026 | [CC BY 4.0](LICENSE-docs) |
| `code/carreau_yasuda.py` | Viscosidad Carreau-Yasuda y métricas TAWSS/OSI | [MIT](LICENSE) |
| `code/kedem_katchalsky.py` | Identidades y unidades SI de Kedem-Katchalsky | [MIT](LICENSE) |
| `code/kedem_katchalsky_tres_poros.py` | Modelo de tres poros (Olgac 2008, ec. 32–35 verificadas; WSS en Pa) | [MIT](LICENSE) |
| `code/uq_reologia_h14.py` | UQ de la forma reológica (λ, n, a), índices de Sobol; simulación E2, semilla 20261201 | [MIT](LICENSE) |
| `code/pennes_arrhenius.py` | Pennes 1D + Arrhenius con control dimensional (pint); máx. E1; sin parámetros de láser | [MIT](LICENSE) |
| `code/requirements.txt` | Dependencias de Python (`numpy`, `qiskit`, `pint`, `scipy`, `pyscf`, `pytest`) | — |
| `tests/` | Suite `pytest` completa: recoge los tests `unittest` de `code/` y añade los de `pennes_arrhenius.py`, `kedem_katchalsky_tres_poros.py` y `uq_reologia_h14.py` | [MIT](LICENSE) |
| `docs/mbm_ecuaciones.md` | Ecuaciones, unidades, validez y VVUQ del motor biofísico (revisión de ORÁCULO MESOSCÓPICO); máx. E1 | [CC BY 4.0](LICENSE-docs) |
| `data/parametros_mbm_llp.json` | Tabla de 38 parámetros del motor biofísico con fuente o PENDIENTE (21 sin número) | [CC BY 4.0](LICENSE-docs) |
| `data/mbm_vvuq_llp.json` | Hallazgos VVUQ H-01 a H-19 y su resolución | [CC BY 4.0](LICENSE-docs) |
| `docs/plan_vqe_catalisis.md`, `data/plan_vqe_catalisis_llp.json` | Plan VQE de catálisis (Mn(IV), fosforeno) **no ejecutado**, línea exploratoria separada, E1; geometrías PENDIENTES | [CC BY 4.0](LICENSE-docs) |
| `docs/correcciones_drive_v4_0.md` | Correcciones exactas para el Google Doc y el PDF v4.0 de Drive | [CC BY 4.0](LICENSE-docs) |
| `CITATION.cff` | Metadatos de citación (CFF 1.2.0) | — |

Repositorio Git con remoto `canelonemf-byte/aurora-revert` (rama `master`). DOI de Zenodo: 10.5281/zenodo.24564988.

## Cómo ejecutar las pruebas

Desde la raíz del repositorio (se recomienda el entorno virtual `.venv`, no versionado):

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r code/requirements.txt
python3 -m pytest tests          # suite completa (37 tests)
```

Cada módulo de `code/` con tests propios también se puede ejecutar por separado (`python3 code/carreau_yasuda.py`, etc.).

Los comandos exactos, semillas y el listado `pip freeze` del entorno en el que se verificaron las pruebas están en [`docs/validacion/REPRODUCIBILIDAD.md`](docs/validacion/REPRODUCIBILIDAD.md).

El test VQE requiere Qiskit y el de procedencia del Hamiltoniano DIDÁCTICO requiere PySCF; con `code/requirements.txt` instalado se ejecutan de verdad y la suite no omite ningún test. El módulo térmico `code/pennes_arrhenius.py` y sus tests requieren `pint`.

## Principio rector

Primero la evidencia y la seguridad. Ninguna tecnología experimental se aplicará en seres humanos fuera de un ensayo autorizado. La computación cuántica es una línea exploratoria sin dependencia del MVP: el MVP se apoya solo en herramientas clásicas, y el VQE del repositorio usa un Hamiltoniano didáctico que se ejecuta en un simulador clásico, no en hardware cuántico.

## Viabilidad con tecnología actual

Esta sección distingue lo que un laboratorio o un equipo de software puede realizar hoy de lo que exige autorización ética o regulatoria. No se incluyen aquí recetas de síntesis, dosis, parámetros operativos de láser ni protocolos de uso en pacientes.

### Realizable hoy (software, simulación, estudio observacional)

- **Software y pruebas unitarias** de este repositorio: solver QUBO, demostración VQE sobre el Hamiltoniano didáctico de H₂/STO-3G, viscosidad de Carreau-Yasuda, TAWSS/OSI sobre series sintéticas de ejemplo, e identidades dimensionales de Kedem-Katchalsky.
- **Simulación hemodinámica clásica** (p. ej. OpenFOAM/SimVascular u otros solvers abiertos) y verificación numérica (convergencia de malla, conservación de masa) en un laboratorio de CFD/HPC, sin intervención en pacientes.
- **Validación frente a fantoma** microfluídico o arterial impreso, con velocimetría (PIV) y sensores de presión, en un laboratorio de ingeniería biomédica, conforme a un plan de VVUQ (véase `docs/validacion/PLAN_VALIDACION.md`).
- **Revisión documental, análisis de libertad de operación (FTO) y preparación regulatoria** (CTR, MDR, IVDR, Reglamento (UE) 2024/1689 modificado por 2026/1744).
- **Estudio observacional de fenotipado de imagen** (cohorte de Etapa A del dossier), únicamente con aprobación del comité ético correspondiente, sin administrar terapias experimentales.

### Requiere ensayos o procedimientos autorizados

Queda **a definir por el laboratorio con aprobación del comité ético o regulatorio**, y no se especifica en este repositorio:

- Cualquier uso en pacientes de edición génica o silenciamiento epigenético (p. ej. VERVE-102, STX-1150), fuera de un ensayo clínico formalmente autorizado.
- Síntesis, formulación, dosificación o administración de nanomateriales (BPQDs, nanoestructuras de manganeso u otras).
- Parámetros operativos de un dispositivo láser y cualquier procedimiento *in vivo* o clínico de modificación de placa.
- Toxicología GLP, estudios en animalario acreditado y ensayos clínicos intervencionales.

El programa se estructura como una cartera de plataformas independientes con puertas *Go/No-Go*. Ninguna tecnología experimental se aplicará en seres humanos fuera de un ensayo autorizado.

## Licencias

- Código (`code/`): [MIT](LICENSE), © 2026 Lázaro López Paz.
- Documentos (`docs/`, `README.md`, `data/`): [CC BY 4.0](LICENSE-docs). Texto oficial: <https://creativecommons.org/licenses/by/4.0/>.

## Cómo citar

Véase `CITATION.cff` (versión 4.1, fecha 2026-11-26).
