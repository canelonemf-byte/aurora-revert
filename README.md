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
| `code/aurora_quantum_hybrid_v4_1.py` | Solver QUBO clásico y VQE didáctico (H₂/STO-3G) | [MIT](LICENSE) |
| `code/carreau_yasuda.py` | Viscosidad Carreau-Yasuda y métricas TAWSS/OSI | [MIT](LICENSE) |
| `code/kedem_katchalsky.py` | Identidades y unidades SI de Kedem-Katchalsky | [MIT](LICENSE) |
| `code/requirements.txt` | Dependencias de Python | — |
| `CITATION.cff` | Metadatos de citación (CFF 1.2.0) | — |

Repositorio Git **local**, sin remoto configurado.

## Cómo ejecutar las pruebas

Desde la raíz del repositorio (se recomienda el entorno virtual `.venv`, no versionado):

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r code/requirements.txt
python3 code/aurora_quantum_hybrid_v4_1.py
python3 code/carreau_yasuda.py
python3 code/kedem_katchalsky.py
```

Los comandos exactos, semillas y el listado `pip freeze` del entorno en el que se verificaron las pruebas están en [`docs/validacion/REPRODUCIBILIDAD.md`](docs/validacion/REPRODUCIBILIDAD.md).

El test VQE requiere Qiskit y se ejecuta de verdad en ese entorno. Sin Qiskit, ese test se omite y el resto (QUBO, reología, transporte) sigue siendo ejecutable solo con NumPy.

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
