# AURORA-REVERT v4.0 · Correcciones para el Google Doc y el PDF de Drive

**Proyecto:** AURORA-REVERT-TECH-004, edición v4.0 (corte 26-11-2026). El repositorio ya está en v4.1 y no contiene estos errores.
**Autoría:** Lázaro López Paz, El Prat de Llobregat, Barcelona, España, con asistencia de IA. **Licencia:** CC BY 4.0.
**Fecha:** 01-12-2026 (Europe/Madrid). **Estado:** propuesta. **No se ha editado nada en Drive**; la edición la hace el responsable o se hace con su aprobación expresa.

## Fuentes que justifican las correcciones

- **VERVE-102:** el primer autor es **Scott B. Vafai**, no «Davletov». *N Engl J Med* 2026;395(7):648-659, DOI `10.1056/NEJMoa2601283`, PMID 42187087 (comprobado en PubMed y Crossref el 01-12-2026). El artículo dice «phase 1»; «fase 1b» es la denominación de la nota de Lilly del 25-05-2026.
- **EU AI Act:** el Reglamento (UE) 2026/1744 (Ómnibus digital sobre IA, DO L del 24-07-2026, en vigor el 27-07-2026) modifica el art. 113 del Reglamento (UE) 2024/1689. Las obligaciones de alto riesgo del **Anexo III** se aplican desde el **2-12-2027** y las del **Anexo I** (productos sanitarios, entre otros) desde el **2-08-2028**. La fecha «agosto de 2026» para el alto riesgo es incorrecta.

## Cómo se localizaron

- **Google Doc v4.0:** el texto se cotejó con el original archivado `dossier_v4_0_original.md` (`/workspace/aurora-revert-src/`). En el Doc se confirmó por lectura la frase de la referencia 9 («aplicación plena a sistemas de IA de alto riesgo desde agosto de 2026»). La lectura del Doc salió truncada, así que el resto de las ubicaciones se dan según el original archivado: **conviene buscar cada texto con Ctrl+F antes de reemplazarlo**.
- **PDF v4.0 (34 páginas):** ubicaciones según la extracción de texto `dossier_v4_0_pdf_texto.txt`. El PDF no se edita a mano: se corrige el documento fuente y se vuelve a exportar.

## A. Google Doc v4.0

| # | Dónde | Texto actual | Texto corregido |
| :--- | :--- | :--- | :--- |
| D1 | Resumen ejecutivo, punto 5 («Blindaje regulatorio europeo 2026») | «…para sistemas de inteligencia artificial de alto riesgo en salud (exigible desde agosto de 2026), articulado con…» | «…modificado por el Reglamento (UE) 2026/1744, para sistemas de inteligencia artificial de alto riesgo en salud (Anexo III desde el 2 de diciembre de 2027; Anexo I, incluidos los productos sanitarios, desde el 2 de agosto de 2028), articulado con…» |
| D2 | §7.5 «IA Predictiva, Calibración y Cumplimiento del Reglamento (UE) 2024/1689», primer párrafo | «(aplicable a sistemas de IA de alto riesgo en productos sanitarios desde agosto de 2026)» | «(modificado por el Reglamento (UE) 2026/1744; aplicable a sistemas de IA de alto riesgo en productos sanitarios, Anexo I, desde el 2 de agosto de 2028)» |
| D3 | §13.1 «Matriz Normativa Europea Actualizada», fila «Sistemas de IA Clínica y Gemelo Digital», columna de plazos | «Obligaciones para sistemas de IA de Alto Riesgo plenamente exigibles desde agosto de 2026.» | «Obligaciones de alto riesgo del Anexo III desde el 2 de diciembre de 2027; del Anexo I (incluidos los productos sanitarios) desde el 2 de agosto de 2028 (Reglamento (UE) 2026/1744).» |
| D4 | §18.1 «Referencias Primarias y Regulatorias Verificadas», referencia 1 | «Davletov K, et al. *In Vivo Base Editing of PCSK9 with VERVE-102 for Hypercholesterolemia.* New England Journal of Medicine, publicado el 25 de mayo de 2026.» | «Vafai SB, et al. *In Vivo Base Editing of PCSK9 with VERVE-102 for Hypercholesterolemia.* N Engl J Med 2026;395(7):648-659 (publicado en línea el 25 de mayo de 2026).» El DOI y el PMID no cambian. |
| D5 | §18.1, referencia 9 | «Diario Oficial de la Unión Europea (aplicación plena a sistemas de IA de alto riesgo desde agosto de 2026).» | «Diario Oficial de la Unión Europea. Modificado por el Reglamento (UE) 2026/1744 (DO L de 24-07-2026): alto riesgo del Anexo III desde el 2-12-2027 y del Anexo I desde el 2-08-2028.» |
| D6 | Todo el documento (si aparece) | «Davletov et al., 2026» | «Vafai et al., 2026» |

## B. PDF v4.0

| # | Página y sección | Texto actual | Texto corregido |
| :--- | :--- | :--- | :--- |
| P1 | Pág. 2, «Resumen Ejecutivo y Evolución Arquitectónica» | «…manteniéndose como fármaco investigacional (Davletov et al., 2026)…» | «…manteniéndose como fármaco investigacional (Vafai et al., 2026)…» |
| P2 | Pág. 6, §2 «Auditoría Crítica Acumulada», tabla (VERVE-102) | «No demuestra regresión de placa ni reducción de MACE (Davletov et al., 2026).» | «No demuestra regresión de placa ni reducción de MACE (Vafai et al., 2026).» |
| P3 | Pág. 7, §2 «Auditoría Crítica Acumulada» | «…con la publicación fase 1b de 35 participantes de mayo de 2026 (Davletov et al., 2026).» | «…con la publicación de fase 1 (fase 1b según el promotor) de 35 participantes de mayo de 2026 (Vafai et al., 2026).» |
| P4 | Pág. 8, §3 «Estado del Arte y Matriz Epistémica», tabla (VERVE-102) | «…tras infusión única en fase 1b (n = 35, hasta 18 meses) (Davletov et al., 2026).» | «…tras infusión única en fase 1 (n = 35, hasta 18 meses) (Vafai et al., 2026).» |
| P5 | Pág. 23, §10.1 «VERVE-102 y STX-1150» | «(Davletov et al., 2026; Eli Lilly, 2026)» | «(Vafai et al., 2026; Eli Lilly, 2026)» |
| P6 | Pág. 27, §13.1 «Mapa Normativo Europeo Consolidado», fila del EU AI Act | «Reglamento (UE) 2024/1689 (EU AI Act, obligaciones Alto Riesgo exigibles desde agosto 2026) (UE, 2024)» | «Reglamento (UE) 2024/1689 (EU AI Act), modificado por el Reglamento (UE) 2026/1744: alto riesgo del Anexo III desde el 2-12-2027 y del Anexo I desde el 2-08-2028 (UE, 2024; UE, 2026)» |
| P7 | Pág. 31, §18.1 «Fuentes Primarias y Regulatorias Verificadas», referencia 1 | «Davletov K, et al. In Vivo Base Editing of PCSK9 with VERVE-102 for Hypercholesterolemia. New England Journal of Medicine, publicado el 25 de mayo de 2026.» | «Vafai SB, et al. In Vivo Base Editing of PCSK9 with VERVE-102 for Hypercholesterolemia. N Engl J Med 2026;395(7):648-659 (publicado en línea el 25 de mayo de 2026).» |
| P8 | Pág. 32, §18.1, referencia 14 | «…(Ley de Inteligencia Artificial / EU AI Act); obligaciones para sistemas de alto riesgo aplicables desde agosto de 2026.» | «…(Ley de Inteligencia Artificial / EU AI Act), modificado por el Reglamento (UE) 2026/1744; obligaciones de alto riesgo del Anexo III desde el 2-12-2027 y del Anexo I desde el 2-08-2028.» Añadir a la bibliografía el Reglamento (UE) 2026/1744. |

## Nota

Si la v4.0 deja de estar publicada y se sustituye por la v4.1, basta con una nota en la v4.0 que remita a la v4.1. La decisión es del responsable.
