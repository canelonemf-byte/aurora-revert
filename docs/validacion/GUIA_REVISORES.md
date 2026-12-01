# Guía para revisores AURORA-REVERT v4.1

Resumen de las afirmaciones principales del dossier, su nivel epistémico, la referencia con DOI cuando existe, y el estado de verificación. Destinado a revisión por pares. No es una auditoría independiente: la asistencia de inteligencia artificial se declara en la autoría y en `CITATION.cff`.

**Autoría del trabajo:** Lázaro López Paz, El Prat de Llobregat, Barcelona, España, con asistencia de inteligencia artificial. ORCID [0000-0001-8601-1963](https://orcid.org/0000-0001-8601-1963).

**Corte documental:** 26 de noviembre de 2026 (Europe/Madrid).

## Cómo leer los niveles

Los niveles E0–E6 son los del dossier. En esta guía, **verificado** significa que la cita o el resultado de código se comprobó en la edición v4.1 (página o DOI abiertos, o test ejecutado). **Pendiente** significa que no se verificó o que falta una fuente.

## Afirmaciones principales

| Afirmación | Nivel | Referencia (DOI u otra) | Verificado | Pendiente o matiz |
| :--- | :--- | :--- | :--- | :--- |
| VERVE-102, ensayo de fase 1, $n=35$: reducciones de PCSK9 hasta $-88\%$ y de LDL-C hasta $-62\%$, seguimiento de hasta 18 meses (15 participantes $\ge 1$ año) | E5 (farmacodinamia) / E0 (MACE) | Vafai SB, et al. *N Engl J Med* 2026;395(7):648-659. DOI [10.1056/NEJMoa2601283](https://doi.org/10.1056/NEJMoa2601283). PMID 42187087 | Sí: primer autor, fase 1 (no 1b), volumen, páginas, DOI y PMID | No demuestra regresión de placa ni reducción de eventos. El comunicado corporativo de abril de 2025 ($n=14$) debe mantenerse separado |
| STX-1150: ensayo de fase 1 iniciado en 2026; datos iniciales previstos en el 1.er semestre de 2027 | E3 (dato corporativo) / E5-pendiente | Scribe Therapeutics, Form 10-Q ante la SEC, 30 de septiembre de 2026 (sin DOI de artículo) | La ficha y el dossier conservan esta fuente corporativa ya citada en v4.0; el formulario no se reabrió en esta edición | Eficacia humana no publicada. La cifra de reducción $>50\%$ de LDL-C durante 18–22 meses en primates (E-006) permanece retirada (E0): no se localizó fuente primaria |
| Láser fibrocalcífico *ex vivo*: hasta $+28\%$ de área luminal y $2.4\times$ *compliance* en arterias femorales humanas, $1470\text{ nm}$ | E2 (*ex vivo*) | Rajebahadur S, et al. *Front Cardiovasc Med* 2025;12:1652529. DOI [10.3389/fcvm.2025.1652529](https://doi.org/10.3389/fcvm.2025.1652529) | Sí: revista, DOI, *ex vivo*, longitud de onda, magnitudes y afiliación Terra Quantum / Baylor | No es evidencia clínica. Los parámetros operativos de un dispositivo o procedimiento quedan a definir por el laboratorio con aprobación del comité ético o regulatorio |
| BPQDs: $-45{,}3\%$ del área de placa en ratones $\text{ApoE}^{-/-}$ | E3 (modelo murino único) | Zhang S, et al. *Aging (Albany NY)* 2025;17(2):563-587. DOI [10.18632/aging.206205](https://doi.org/10.18632/aging.206205). PMC11892921. PMID 39998897 | Sí: revista, DOI, PMCID, magnitud y modelo animal | No extrapolable a humanos. El dossier exige replicación en $\text{LDLR}^{-/-}$ y en un segundo modelo no murino. Dosis y diseño de esa replicación: a definir por el laboratorio con aprobación del comité ético o regulatorio |
| Contrapunto de seguridad de los BPQDs: disfunción endotelial y alteración transcriptómica en aorta de ratón | Contexto de seguridad (no es un resultado de eficacia del programa) | Chen J, et al. *Nanoscale* 2021;13(19):9018-9030. DOI [10.1039/d1nr01965a](https://doi.org/10.1039/d1nr01965a) | Sí: DOI, revista, año y primer autor | No sustituye un programa completo de toxicología |
| Guías ESC/EAS 2025 de dislipidemias (terapias hipolipemiantes actualizadas) | E6 (guía) | Mach F, et al. *Eur Heart J* 2025. DOI [10.1093/eurheartj/ehaf190](https://doi.org/10.1093/eurheartj/ehaf190) | Sí: DOI y título de la actualización focalizada 2025 | Una búsqueda en el texto de esa guía no localizó «colchicine». **No se afirma** que dicha actualización contemple la colchicina. La colchicina se menciona en el dossier de forma cualitativa, sin pauta |
| Calendario del EU AI Act: alto riesgo Anexo III desde el 2-12-2027; Anexo I (incluye productos sanitarios con IA) desde el 2-08-2028; transparencia del art. 50 desde el 2-08-2026 | Normativa vigente | Reglamento (UE) 2024/1689, modificado por el Reglamento (UE) 2026/1744 (Ómnibus digital sobre IA). ELI: [http://data.europa.eu/eli/reg/2026/1744/oj](http://data.europa.eu/eli/reg/2026/1744/oj) | Sí: considerandos del 2026/1744 sobre las nuevas fechas de aplicación del capítulo III, secciones 1–3 | Publicación confirmada el 28-11-2026: DO L 2026/1744 de 24-07-2026 (BOE DOUE-L-2026-81147), en vigor el 27-07-2026; nuevo art. 113, letra c), incisos i) y ii). T-08 cerrada |
| Parámetros de viscosidad $\mu_0=0.056\text{ Pa}\cdot\text{s}$, $\mu_\infty=0.00345\text{ Pa}\cdot\text{s}$, $\lambda=3.313\text{ s}$, $n=0.3568$, $a=2$ | E1 (modelo físico) | Cho YI, Kensey KR. *Biorheology* 1991;28(3-4):241-262. DOI [10.3233/bir-1991-283-415](https://doi.org/10.3233/bir-1991-283-415) | Sí, con matiz: son las constantes del **modelo de Carreau** (equivalente a Carreau-Yasuda con $a=2$), confirmadas en fuentes secundarias que tabulan a Cho y Kensey (p. ej. Bessonov et al., 2016). El mismo trabajo de 1991 reporta un ajuste Carreau-Yasuda con $\lambda=1.902\text{ s}$, $n=0.22$, $a=1.25$ | El dossier emplea explícitamente el juego de Carreau ($a=2$), no el ajuste Yasuda alternativo |
| El Hamiltoniano de 2 cúbits del código de referencia es **DIDÁCTICO**: ejemplo estándar de H₂ en base STO-3G con coeficientes escritos a mano, no un modelo de $\text{MnO}_2$/BPQDs | E1 (demostración de código) | Coeficientes del propio módulo `code/aurora_quantum_hybrid_v4_1.py` (II $-1.0523$, ZI $0.3979$, IZ $-0.3979$, ZZ $-0.0112$, XX $0.1809$) | Sí: test VQE ejecutado con Qiskit 2.6.2, seed 42. $E_{\mathrm{VQE}}=E_{\mathrm{exacta}}=-1.857201985048\ \mathrm{Ha}$ | Procedencia comprobada el 28-11-2026 con PySCF: $E_0$ del Hamiltoniano $= -1{,}85720$ Ha frente a $E_{\mathrm{FCI,elec}}(\text{H}_2, 0{,}735\,\text{Å}) = -1{,}85728$ Ha (0,07 mHa, redondeo). T-05 (espacio activo calculado de materiales) sigue pendiente. No hay ventaja cuántica demostrada |
| Umbrales de VVUQ del gemelo digital: $\text{GCI}_{\text{fino}}<3\%$; masa $<10^{-6}$; $\text{MAE}(\text{FFR})<0.05$; error de $\text{TAWSS}<10\%$; estabilidad temporal $<1{,}5\%$ | E1 (criterios preespecificados del dossier) | Criterios internos del dossier, sección 7.4 | Los tests de `code/carreau_yasuda.py` y `code/kedem_katchalsky.py` verifican identidades analíticas y unidades, **no** estos umbrales de fantoma | Validación experimental frente a PIV / fantoma: pendiente. Unificación de umbrales (T-06): pendiente |
| Seguridad térmica $\Omega<0.53$ a $>150\,\mu\text{m}$ de la interfaz placa-media, y exclusión de émbolos $>50\,\mu\text{m}$ | Criterio de parada del dossier (WP6) | Figuraban ya en v4.0, sin cita primaria añadida en v4.1 | No se inventó una cita | Origen bibliográfico de $\Omega$, $A$, $E_a$ y del umbral de $50\,\mu\text{m}$: **pendiente**. Parámetros operativos del láser: no se prescriben |
| Densidad sanguínea $\rho_b=1050.6\text{ kg}\cdot\text{m}^{-3}$ (37 °C); umbrales $\text{TAWSS}<0.4\text{ Pa}$ y $\text{OSI}>0.25$ | Parámetros del modelo / etiquetas de fenotipo | $\text{TAWSS}<0.4\text{ Pa}$: Malek AM, et al. *JAMA* 1999;282(21):2035-42, DOI [10.1001/jama.282.21.2035](https://doi.org/10.1001/jama.282.21.2035), PMID 10591386 (cortante bajo $<4\text{ dyn/cm}^2$) | Sí, para el umbral de 0,4 Pa (resumen PubMed, 28-11-2026) | $\rho_b$: Trudnowski RJ, Rico RC. *Clin Chem* 1974;20(5):615-616, DOI [10.1093/clinchem/20.5.615](https://doi.org/10.1093/clinchem/20.5.615) (IC95 % 1047.5–1053.7; verificado 01-12-2026). $\text{OSI}>0.25$: fuente primaria **pendiente** |
| Ecuación de Pennes y constantes de la integral de Arrhenius | Modelo térmico del dossier | Pennes HH. *J Appl Physiol* 1948;1(2):93-122, DOI [10.1152/jappl.1948.1.2.93](https://doi.org/10.1152/jappl.1948.1.2.93) | Sí, para la ecuación de Pennes (Crossref, 28-11-2026) | Valores de $A$, $E_a$ para pared arterial y origen de $\Omega<0.53$: **pendiente** |

## Qué está verificado en el código de este repositorio

Ejecutar los comandos de `REPRODUCIBILIDAD.md`. En la verificación del 26 de noviembre de 2026 (Europe/Madrid):

- Tres tests QUBO: OK.
- Test VQE didáctico (con Qiskit, no omitido): OK, error $\ll 1.6\ \mathrm{mHa}$.
- Seis tests de Carreau-Yasuda / TAWSS / OSI: OK.
- Cuatro tests de Kedem-Katchalsky (unidades e identidades): OK.

## Qué no pide un revisor a este repositorio

- Recetas de síntesis, dosis, parámetros operativos de láser o protocolos en pacientes. Si aparecen como necesidad científica, el dossier y el plan de validación remiten a: **a definir por el laboratorio con aprobación del comité ético o regulatorio**.
- Que el VQE didáctico se lea como validación química de materiales.
- Que las obligaciones de alto riesgo del EU AI Act se sitúen en 2026: en v4.1, el 2-08-2026 corresponde a las obligaciones de transparencia del artículo 50.

## Documentos de acompañamiento

- Dossier: `docs/AURORA-REVERT_v4.1.md` (incl. «Registro de cambios v4.1»).
- Plan de validación por hipótesis E1–E3: `docs/validacion/PLAN_VALIDACION.md`.
- Comandos, semillas y `pip freeze`: `docs/validacion/REPRODUCIBILIDAD.md`.
- Ficha: `data/proyecto.json`.
