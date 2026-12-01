# AURORA-REVERT · Verificación del 28-11-2026

**Proyecto:** AURORA-REVERT-TECH-004 (v4.1 en este repositorio; v4.2.1 citada por el responsable, no presente en local).
**Autoría:** Lázaro López Paz, El Prat de Llobregat, Barcelona, España, con asistencia de IA. **Licencia:** CC BY 4.0 (texto); MIT (código).
**Estado:** integrado el 01-12-2026 en un commit local aprobado por el responsable (t283u, «Realizar todo lo que propones»). Sin push: el push solo se hace cuando el responsable dice «sube».
**Niveles:** escala E0–E6. La simulación de la regla bayesiana (T-19) es **E2 (simulación)**: cálculo exacto y Monte Carlo reproducible de una regla de ensayo, no un experimento ni evidencia clínica. El tope **E1** se aplica a la física acoplada (CFD, transporte, térmica) hasta su calibración en fantoma.

## 1. VERVE-102 (verificado en PubMed, Crossref y la nota de Lilly)

| Dato | Resultado | Fuente | Nivel |
| :--- | :--- | :--- | :--- |
| PMID 42187087, DOI 10.1056/NEJMoa2601283 | Confirmado | PubMed, Crossref | E5 (cita) |
| Primer autor | Confirmado: Scott B. Vafai (31 autores) | Crossref | — |
| Fecha | Publicado en línea el 25-05-2026; número impreso del 13-08-2026, *N Engl J Med* 395(7):648-659 | PubMed | — |
| Fase | **Matiz:** el artículo dice «fase 1» (abierto, dosis única ascendente); la nota de Lilly del 25-05-2026 dice «fase 1b» (Heart-2) | NEJM/PubMed; investor.lilly.com | — |
| n = 35 | Confirmado (≥ 28 días de seguimiento; ≥ 1 año en 15) | PubMed | E5 |
| PCSK9 hasta −88 %, LDL-C hasta −62 % | Confirmado: son reducciones medias en la dosis de 1,0 mg/kg | PubMed | E5 (farmacodinamia) |
| Seguimiento de hasta 18 meses | Confirmado en la nota de Lilly; corte de datos del 27-02-2026 | Lilly | E5 |
| MACE | No hay datos: el ensayo no se diseñó para eventos | PubMed | E0 (MACE) |
| «Davletov» | No aparece en el repositorio v4.1. Solo está en los originales archivados de la v4.0 (`/workspace/aurora-revert-src/`, sin tocar) y en la copia de la v4.0 en Drive, que no se ha podido comprobar porque la lectura salió truncada | `rg` | — |

Corrección propuesta para la v4.0 (en Drive y en el PDF): sustituir «Davletov K, et al.» y «Davletov et al., 2026» por «Vafai SB, et al.» y «Vafai et al., 2026». No se ha editado ningún fichero de Drive.

## 2. EU AI Act (verificado en el texto del DOUE a través del BOE)

- El Reglamento (UE) 2026/1744 existe. Es de 8-07-2026, se publicó en el DO L 2026/1744 del 24-07-2026 (BOE DOUE-L-2026-81147) y entró en vigor tres días después, el 27-07-2026.
- El nuevo art. 113, letra c), del Reglamento (UE) 2024/1689 fija el alto riesgo del **Anexo III a partir del 2-12-2027** y el del **Anexo I a partir del 2-08-2028**. Las fechas pedidas son **correctas** (normativa vigente).
- El art. 50 se aplica desde el 2-08-2026. Para el marcado del art. 50.2, los sistemas comercializados antes de esa fecha tienen de plazo hasta el 2-12-2026 (dato añadido).
- La frase «agosto de 2026» aplicada al alto riesgo **ya no está en la v4.1**. Solo queda en los originales de la v4.0 (archivo de texto, línea «exigibles desde agosto 2026», y referencia 9 del PDF) y en el Google Doc de la v4.0 en Drive, donde se ha confirmado la frase «aplicación plena a sistemas de IA de alto riesgo desde agosto de 2026». Drive no se ha editado. Corrección propuesta para la v4.0: «Anexo III desde el 2-12-2027; Anexo I desde el 2-08-2028 (Reglamento (UE) 2026/1744)».
- T-08 queda cerrada.

## 3. Regla bayesiana (T-19, PRIORITARIA; simulación, no experimento)

- `simulacion_regla_bayesiana_resultados.csv` y su script **no están** en el repositorio, ni en el box, ni en Gmail, ni en Drive. Por eso el valor 0,0412 a θ = 0,25 está **PENDIENTE DE VERIFICACIÓN**.
- Causa estructural del problema: con θ_max igual al valor inaceptable y un umbral de 0,90, la regla solo se dispara cuando la toxicidad real supera con holgura θ_max.
- El script nuevo `code/simulacion_regla_bayesiana_rediseno.py` calcula las curvas de forma exacta, por programación dinámica, y las contrasta con un Monte Carlo (semilla 20261128, 20 000 réplicas).
- Supuestos que **no** proceden del dossier: prior Beta(1, 9); θ aceptable 0,10; θ inaceptable 0,25; monitorización tras cada participante.

| Diseño | N | θ_max | c | Error tipo I = P(parada \| 0,10) | P(parada \| 0,25) | Error tipo II | N esperado (0,10 / 0,25) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| referencia supuesta | 20 | 0,25 | 0,90 | 0,000 | 0,022 | 0,978 | 20,0 / 19,9 |
| solo más N | 40 | 0,25 | 0,90 | 0,000 | 0,056 | 0,944 | 40,0 / 39,1 |
| solo umbral más bajo | 20 | 0,25 | 0,75 | 0,001 | 0,103 | 0,897 | 20,0 / 19,3 |
| solo θ_max más bajo | 20 | 0,15 | 0,90 | 0,013 | 0,337 | 0,663 | 19,9 / 17,2 |
| **propuesto A** | 40 | 0,15 | 0,75 | **0,094** | **0,827** | 0,173 | 37,5 / 19,2 |
| **propuesto B** | 60 | 0,15 | 0,85 | **0,041** | **0,844** | 0,156 | 58,3 / 28,9 |
| A con prior débil Beta(0,2; 1,8) | 40 | 0,15 | 0,75 | 0,251 | 0,910 | 0,090 | 31,8 / 12,3 |

- Curvas completas: `data/simulacion_regla_bayesiana_rediseno_resultados.csv`, con θ = 0,05…0,40, valores exactos y de Monte Carlo.
- Futilidad (opcional, eficacia, ilustrativa): parar si P(p > 0,20 | datos) < 0,05 desde n = 10, con prior Beta(0,5; 0,5) y N = 40. Probabilidad de parar: 0,746 si p = 0,10; 0,206 si p = 0,20; 0,039 si p = 0,30; 0,007 si p = 0,40. Datos en `data/..._futilidad.csv`.
- **El 0,041 del diseño B coincide numéricamente con el 0,0412 de la v4.2.1 por casualidad.** Aquí es el error tipo I a θ = 0,10, no la potencia a θ = 0,25.
- Recomendación: priorizar θ_max entre los valores aceptable e inaceptable; el aumento de N y el umbral más bajo son secundarios. Los parámetros los decide el equipo clínico con el comité.

## 4. VQE (E1 el código; E0 su aplicación a materiales)

- Hamiltoniano etiquetado **DIDÁCTICO** en el código (`ETIQUETA_HAMILTONIANO`, docstrings y test) y en el dossier, la guía de revisores y el README.
- Matiz: los coeficientes no son números al azar. Son los del ejemplo de H₂/STO-3G, escritos a mano y redondeados. Con PySCF se obtuvo E₀ = −1,85720 Ha frente a E_FCI,elec = −1,85728 Ha a 0,735 Å. Respecto al MnO₂ o los BPQDs son **arbitrarios**.
- Se corrigieron frases que daban por implementados VQLS, QKE, QAOA y ADAPT-VQE: solo están formulados.
- Propuesta de espacio activo real (E1): plan de ORDENADOR HÍBRIDO integrado como línea separada y exploratoria en `docs/plan_vqe_catalisis.md` y `data/plan_vqe_catalisis_llp.json` (estado `plan_no_ejecutado`, geometrías PENDIENTES; no se ha calculado nada de Mn ni de fosforeno).

## 5. Física acoplada

| Modelo | Unidades | Parámetros y fuente | Nivel | Observaciones |
| :--- | :--- | :--- | :--- | :--- |
| Carreau-Yasuda | Correctas (Pa·s, s, s⁻¹); 8 tests superados | Cho y Kensey 1991 (DOI confirmado). μ0 = 0,056 y μ∞ = 0,00345 Pa·s leídos en el texto primario (hematocrito 33–45 %); λ = 3,313 s y n = 0,3568 solo en secundarias concordantes. Fila Carreau-Yasuda (1,902 s; 0,22; 1,25) y temperatura de los datos: PENDIENTE DE VERIFICACIÓN (ver § 9) | E1 | Con a = 2 es el modelo de Carreau. La incertidumbre de forma ya está en la UQ (§ 9, E2) |
| Kedem-Katchalsky (tres poros) | Correctas; 4 + 7 tests superados | σ_d (proteínas) y σ_f (LDL) separados; C̄ como media logarítmica. Olgac et al. 2008 (DOI confirmado) para L_p y P_e en función de TAWSS. Ec. 32–35 verificadas el 01-12-2026: LC = 0,307 + 0,805·MC y WSS en Pa (§ 9) | E1 | `code/kedem_katchalsky_tres_poros.py`; LC(MC) de la eq. 34 por defecto |
| Arrhenius (Ω) + Pennes | Correctas y comprobadas con pint; 8 tests superados | A = 5,6·10⁶³ s⁻¹ y E_a = 430 kJ/mol de Agah et al. 1994 (DOI 10.1002/lsm.1900150205, confirmado), calibrados entre 66 y 76 °C (fuera de ese rango es extrapolación). Pennes 1948 (DOI confirmado). Propiedades térmicas y perfusión de pared: IT'IS V5.0 (§ 9); μ_s' a 1470 nm: PENDIENTE | E1 (modelo) / **E0** (umbral Ω = 0,53 y profundidad > 150 µm para arteria) | Ω = 0,53 viene de quemaduras de piel (Henriques y Moritz 1947) y equivale a F = 41,1 %; es una referencia, no un límite de necrosis. Los > 150 µm no tienen fuente |
| Michaelis-Menten (ROS) | Incompleto: faltan las unidades de Φ_M1 | Sin fuente | E0–E1 | k_end·Φ_M1 debe expresarse en mol·m⁻³·s⁻¹ |

- Se añadió la fuente del umbral TAWSS < 0,4 Pa: Malek et al., *JAMA* 1999 (PMID 10591386), confirmada en el resumen de PubMed.
- Umbral OSI > 0,25: sin fuente (Peiffer et al. 2013 no respalda un corte único): **E0**. ρ_b: cerrado el 01-12-2026 en 1050,6 kg/m³ (§ 9); el 1060 queda fuera del IC95 % de la primaria.
- Φ_M1 es coherente si se expresa en células·m⁻³ con k_end en mol·célula⁻¹·s⁻¹ (test dimensional en `tests/`).
- Revisión completa de ORÁCULO MESOSCÓPICO integrada: `data/parametros_mbm_llp.json` (38 parámetros, 21 PENDIENTES sin número), `data/mbm_vvuq_llp.json` (hallazgos H-01 a H-19) y `docs/mbm_ecuaciones.md`.

## 6. Plagio y copyright

- Comparación de secuencias de 6 palabras entre `docs/`, el README y `data/` y los resúmenes de PubMed de Vafai 2026, Rajebahadur 2025, Zhang 2025 y Malek 1999.
- Coincidencias literales encontradas: **solo** títulos y metadatos de las citas (DOI, volumen y páginas), que son un uso legítimo.
- No hay frases del resumen del NEJM copiadas. El dossier está en castellano y parafrasea.
- Límite del método: no detecta traducciones literales. Se recomienda revisión humana de la sección 10.
- Dato útil para T-07: según su declaración de conflictos de interés, cuatro autores de Rajebahadur 2025 trabajan en Terra Quantum AG (PubMed).

## 7. Principio rector

- Explícito en el dossier (línea 6) y en `PLAN_VALIDACION` (V-E1-02).
- Se añadió al README la sección «Principio rector»: evidencia y seguridad primero; ninguna tecnología experimental en humanos fuera de un ensayo autorizado; la computación cuántica es exploratoria y no condiciona el MVP.

## Tests

- 28-11-2026: 20 OK (6 + 6 + 4 + 4) con los scripts `unittest`.
- 01-12-2026: suite completa con `pytest tests/` en `.venv` reconstruido desde `code/requirements.txt` (Python 3.13.5; qiskit 2.6.2, pyscf 2.15.1, pint 0.26.2, scipy 1.18.1): **37 superados, 0 omitidos, 0 fallos**. Incluye los 22 tests `unittest` de `code/` (con el VQE DIDÁCTICO y el test de procedencia con PySCF) y 15 tests nuevos de `pennes_arrhenius.py` y `kedem_katchalsky_tres_poros.py`.
- `pip-audit` 2.10.1: sin vulnerabilidades conocidas (entorno completo y `code/requirements.txt`).
- Corridas registradas en `pruebas.db` de AGs-Core (tipo software, E2).
- 01-12-2026, segunda pasada (§ 9): `pytest tests/` con **49 superados, 1 deseleccionado y 0 fallos**. Se deseleccionó solo el VQE de semilla 42 (`test_vqe_toy_converge_al_exacto`), porque su módulo no cambió desde la corrida anterior de hoy. `pip-audit` 2.10.1: sin vulnerabilidades conocidas. Se consultó `consultar_antes_de_correr` antes de cada corrida y quedaron registradas en `pruebas.db`.

## 8. Integración del 01-12-2026

- **Copias `.bak` eliminadas.** Una sesión anterior dejó 8 copias `*.bak.20261201-003257` a las 00:33. Antes de borrarlas se compararon con los ficheros vigentes. Las copias guardaban el estado del 28-11 (T-19 como «simulación E2»); los ficheros vigentes recatalogaban T-19 a E1 y añadían ORCID, la nota de la unidad de WSS de Olgac 2008, filas del README y detalles de reproducibilidad. Se conservaron esas mejoras y se restauró T-19 como **simulación E2**, según la decisión aprobada. No se perdió contenido válido.
- **DOI y PMID recomprobados en Crossref y PubMed el 01-12-2026.** Resuelven todos los DOI del repositorio, de la revisión de ORÁCULO MESOSCÓPICO y del plan de ORDENADOR HÍBRIDO. Corrección: el DOI `10.1007/978-1-4020-5690-1_4`, citado como secundaria de la fila Carreau-Yasuda, corresponde a Sequeira y Janela, «An Overview of Some Mathematical Models of Blood Rheology», no a «Robertson et al. 2008»; se corrigió la atribución.
- **Aviso sobre Zenodo.** El DOI `10.5281/zenodo.24564988` que citan el README y `CITATION.cff` resuelve ahora a una lápida de Zenodo: el registro se eliminó el 29-11-2026 a las 20:12 (Europe/Madrid), según la API de Zenodo, por la cuenta de usuario 1600209. No se ha cambiado la cita; decide el responsable (nuevo depósito o retirada del DOI).
- **Plan VQE de catálisis** de ORDENADOR HÍBRIDO integrado solo como plan (E1, no ejecutado). No se renombra nada a v4.2 ni se crean versiones nuevas.
- **Correcciones para la v4.0 de Drive** («Davletov» y «agosto de 2026»): `docs/correcciones_drive_v4_0.md`. Drive no se ha tocado.

## 9. Cierre de pendientes del MBM (01-12-2026, segunda pasada)

Fuentes buscadas en PubMed, Crossref, DataCite, Europe PMC y textos abiertos. Todos los DOI citados abajo resuelven. No se copia texto de las fuentes: se citan.

| Parámetro | Resultado | Fuente | Nivel |
| :--- | :--- | :--- | :--- |
| ρ_b (sangre total, 37 °C) | **1050,6 kg/m³**, IC95 % 1047,5–1053,7. Se obtiene de la densidad relativa 1,0506, referida al agua a 4 °C (999,975 kg/m³). El 1060 anterior queda **fuera** del IC95 % | Trudnowski y Rico, *Clin Chem* 1974 (DOI 10.1093/clinchem/20.5.615, resumen primario); Tanaka et al. 2001 (DOI 10.1088/0026-1394/38/4/3). Concordante con IT'IS V5.0, Blood: 1049,75 ± 19,2 (n = 584) | E1 |
| k_t, ρ_t, c_t de pared | 0,462 ± 0,016 W/(m·K); 1101,5 ± 53,3 kg/m³; 3306 ± 158 J/(kg·K) | IT'IS Tissue Properties Database V5.0, «Blood Vessel Wall» (DOI 10.13099/VIP21000-05-0) | E1 (base compilada; sin dependencia térmica) |
| ω_b de pared | 150 ml/(min·kg) ≈ 2,75·10⁻³ s⁻¹ (conversión propia con ρ_t). Es pared vascular genérica, no la media, y viene de un solo estudio | IT'IS V5.0 | E1 (aplicabilidad de Pennes a la media: PENDIENTE) |
| μ_a a 1470 nm | Agua: 2481,5 m⁻¹ (Hale y Querry, interpolado); Segelstein da ≈ 2897. Pared, solo por el agua (71,975 %): **estimación** de 1786 a 2085 m⁻¹, no medida | Hale y Querry 1973 (DOI 10.1364/AO.12.000555); IT'IS V5.0 (agua) | E1 (estimación) |
| μ_s' a 1470 nm | Sin medida localizada: la compilación de aorta de OMLC llega hasta 1320 nm | — | PENDIENTE |
| Olgac 2008, ec. 32–34 | SI = 0,380 e^(−0,790·WSS) + 0,225 e^(−0,043·WSS); MC = 0,003797 e^(14,75·SI); **LC = 0,307 + 0,805·MC** (por 0,64 mm²). La variante «/0,453» no es la eq. 34: el texto usa 0,453 solo para deducir el 0,307 | Texto primario en la página del editor (DOI 10.1152/ajpheart.01082.2007), leído a través del índice de un buscador porque el acceso directo responde 403 | E1 |
| Unidad de WSS de la eq. 32 | **Pa**. Con 1,79 Pa en el punto base, las ec. 32–35 dan φ = 6,24·10⁻⁴, igual al 6,2·10⁻⁴ publicado; con dyn/cm² saldría 3,5·10⁻⁴ | Consistencia interna con Olgac 2008; test nuevo | E1 |
| Fila Carreau-Yasuda de Cho y Kensey | El índice de un buscador la sitúa en la tabla 2 de una copia del texto primario, pero no se pudo leer directamente (IOS Press/SAGE de pago; la copia no es accesible desde la caja) | DOI 10.3233/bir-1991-283-415 | **PENDIENTE** (sin número) |
| Temperatura de Cho y Kensey | El extracto primario no la indica: la Fig. 1 compila ocho trabajos (refs. 11–18) | ídem | **PENDIENTE** |

**UQ de la forma reológica (H-14). Simulación E2: la física sigue en E1.** Script: `code/uq_reologia_h14.py`, con semilla registrada 20261201. Usa índices de Sobol (Saltelli 2010, DOI 10.1016/j.cpc.2009.09.018; Jansen 1999, DOI 10.1016/S0010-4655(98)00154-4), verificados contra la función de Ishigami. La corrida tiene N base 4096 (20 480 evaluaciones) y bootstrap de 200. μ0 y μ∞ quedan fijos. λ, n y a son uniformes en la envolvente entre Carreau y el CY atribuido. Esos rangos son una **hipótesis de exploración**, no una incertidumbre publicada. Resultados en `data/uq_reologia_h14_llp.json` y `data/uq_reologia_h14_resultados.csv`.

| Magnitud | Banda del 95 % frente a Carreau | S1 dominante |
| :--- | :--- | :--- |
| μ a 0,1 s⁻¹ | −6,6 % a +1,5 % | a (0,71) |
| μ a 1 s⁻¹ | −13,3 % a +21,9 % | λ (0,77) |
| μ a 10 s⁻¹ | −20,2 % a +18,1 % | n (0,58); λ (0,45) |
| μ a 100 s⁻¹ | −13,3 % a +6,7 % | n (0,80) |
| μ a 1000 s⁻¹ | −4,8 % a +1,7 % | n (0,89) |
| τ_w de Poiseuille sintético (R = 1,5 mm), con 4Q/(πR³) = 10 / 100 / 1000 s⁻¹ | −19,9 a +18,9 % / −14,3 a +7,7 % / −5,5 a +2,1 % | n (0,54 / 0,78 / 0,88) |

Lectura: la elección de forma pesa sobre todo a cizalla baja e intermedia, que es justo la zona de recirculación donde se evalúa TAWSS < 0,4 Pa. Antes de fijar la forma conviene leer la tabla 2 primaria y propagar esta UQ a la CFD real (MBM-T04). El ejemplo de Poiseuille es estacionario y sintético: no representa una estenosis ni un flujo pulsátil.

**Siguen PENDIENTES**, sin número: fila CY y temperatura de Cho y Kensey; OSI > 0,25; > 150 µm; μ_s' y μ_a medidos de pared a 1470 nm; h_lumen, que depende del flujo; L_p,nj, σ_d, σ_f, P_e y μ_p; parámetros de MnO₂ (k_cat, K_m, Ea,cat); Φ_M1/k_end; umbrales internos de VVUQ. La tabla de parámetros pasa de 21 a **15 PENDIENTES** sobre 41 (`data/parametros_mbm_llp.json`).

Ficheros actualizados en sitio, sin `.bak`: `data/parametros_mbm_llp.json`, `data/mbm_vvuq_llp.json` (H-14, H-17 y H-18 resueltos), `code/kedem_katchalsky_tres_poros.py`, `code/carreau_yasuda.py` (redacción de la atribución CY), `docs/AURORA-REVERT_v4.1.md` (ρ_b y pendientes), `docs/mbm_ecuaciones.md`, `docs/validacion/GUIA_REVISORES.md`, `docs/validacion/REPRODUCIBILIDAD.md`, README y `data/proyecto.json`. Ficheros nuevos: `code/uq_reologia_h14.py`, `tests/test_uq_reologia_h14.py` y los dos ficheros de datos de la UQ.
