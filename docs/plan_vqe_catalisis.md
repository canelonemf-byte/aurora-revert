# AURORA-REVERT · Plan VQE de catálisis (línea exploratoria, plan no ejecutado)

**Proyecto:** AURORA-REVERT-TECH-004 (repositorio v4.1; no es una versión nueva).
**Autoría:** Lázaro López Paz, El Prat de Llobregat, Barcelona, España, con asistencia de IA. **Licencia:** CC BY 4.0 (texto).
**Origen:** plan de ORDENADOR HÍBRIDO del 28-11-2026 (T-05), integrado como documento el 01-12-2026. Datos completos en [`data/plan_vqe_catalisis_llp.json`](../data/plan_vqe_catalisis_llp.json).
**Estado:** `plan_no_ejecutado`. **Nivel máximo: E1.**

> Simulación ≠ experimento. Modelo ≠ realidad. No se ha ejecutado ningún cálculo de MnO₂ ni de fosforeno. Todo lo que se plantea es simulación clásica de vector de estado (statevector): no hay hardware cuántico ni se declara ventaja cuántica. El MVP clínico no depende de esta línea. El VQE del repositorio (`code/aurora_quantum_hybrid_v4_1.py`) sigue siendo **DIDÁCTICO** (H₂/STO-3G redondeado) y no modela MnO₂ ni BPQDs.

## Objetivo

Sustituir, en una línea separada, el Hamiltoniano didáctico por Hamiltonianos de espacio activo de modelos de *cluster*, y medir el error de VQE-UCCSD y ADAPT-VQE frente a CASCI con los mismos orbitales. No se extraen conclusiones de catálisis.

## Sistemas planificados (geometrías PENDIENTES DE VERIFICACIÓN)

| Sistema | Variantes | Espín | Espacio activo inicial | Cúbits (JW / paridad) | Geometría |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Mn(IV) en β-MnO₂(110) (alternativa: birnesita), *cluster* pasivado con H | sin adsorbato; con H₂O₂ | d³, S = 3/2 | AVAS → CAS(3,5) | 10 / 8 | **PENDIENTE DE VERIFICACIÓN** (estructura cristalográfica o DFT periódico citado) |
| Mn(IV) ampliado (O–O de H₂O₂) | — | — | CAS(5,6) → CAS(7,8) | 12 / 10 → 16 / 14 | **PENDIENTE** |
| Copo de fosforeno pasivado con H (borde de BPQD) | sin ROS; con ROS en el borde | S = 0 (revisar triplete con O₂) | AVAS → CAS(4,4) | 8 / 6 | **PENDIENTE DE VERIFICACIÓN** |

Bases: def2-SVP para cribado y def2-TZVP como referencia. Referencias clásicas: CASCI (= FCI en el espacio activo), CASSCF y NEVPT2. La reducción por simetrías Z₂ (*tapering*) con qiskit-nature 0.8.0 y qiskit 2.6.2 está **PENDIENTE DE VERIFICACIÓN**.

## Criterio de éxito

|E_VQE − E_CASCI| < 1,6 mHa en el mismo espacio activo y con los mismos orbitales (las integrales salen del propio CASCI). Consistencia entre la diagonalización exacta del Hamiltoniano de cúbits y CASCI < 10⁻⁶ mHa.

## Validación del pipeline ya hecha (E2, fuera de este repositorio)

Semilla 7. H₂ (2e/2o) y LiH (2e/2o y 4e/4o, 6 cúbits) en STO-3G: VQE-UCCSD y ADAPT-VQE reproducen CASCI con error ≤ 0,0143 mHa. Los resultados están en el borrador local de ORDENADOR HÍBRIDO y no se incluyen aquí.

## Coste estimado (orden de magnitud, PENDIENTE DE VERIFICACIÓN)

Extrapolado de LiH 4e/4o: unos 10 cúbits, de decenas de minutos a ~1 h; unos 14 cúbits, de horas a ~1 día con gradientes por diferencias finitas. La memoria del vector de estado no es el cuello de botella hasta 16 cúbits.

## Riesgos

- Sistema multirreferencia de metal de transición: un CASCI pequeño puede ser cualitativamente insuficiente.
- Un *cluster* finito no representa la superficie de MnO₂ ni un BPQD real (borde, carga, soporte, disolvente).
- Sin DFT periódica y experimento no hay ninguna conclusión de catálisis, actividad ni seguridad.
- Para estos tamaños CASCI clásico es exacto y más rápido: no hay ventaja cuántica.

## Decisiones

- Línea exploratoria separada; no se renombra el repositorio a v4.2 ni se crean versiones nuevas.
- El código asociado (`aurora_vqe_catalisis.py`) queda en el borrador local de ORDENADOR HÍBRIDO, desactivado por defecto, y no se integra en este repositorio.
- No se ejecuta ningún cálculo de Mn ni de fosforeno hasta que el responsable apruebe las geometrías y el CAS inicial.

## Literatura verificada en Crossref (01-12-2026)

- Peruzzo et al. 2014, *Nat Commun* 5:4213, DOI `10.1038/ncomms5213` (VQE).
- Grimsley et al. 2019, *Nat Commun* 10:3007, DOI `10.1038/s41467-019-10988-2` (ADAPT-VQE).
- Sayfutyarova et al. 2017, *J Chem Theory Comput* 13:4063-4078, DOI `10.1021/acs.jctc.7b00128` (AVAS).
- Angeli et al. 2001, *J Chem Phys* 114:10252-10264, DOI `10.1063/1.1361246` (NEVPT2).
- Pendiente: Bravyi et al. 2017 (*tapering*, arXiv:1701.08213) y las fuentes de geometría de β-MnO₂(110), birnesita y fósforo negro.

## Próximo paso

Aprobación del responsable de las fuentes de geometría y del CAS inicial: CAS(3,5) para Mn(IV) con S = 3/2 y CAS(4,4) para el fosforeno.
