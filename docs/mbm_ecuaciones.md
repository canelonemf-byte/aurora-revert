# AURORA-REVERT · MBM (Motor Biofísico Mesoscópico): ecuaciones, unidades, validez y VVUQ

**Revisión de ORÁCULO MESOSCÓPICO, 28-11-2026 (Europe/Madrid), integrada en el repositorio el 01-12-2026** tras la revisión del Jefe de gabinete («aplicar con ajustes»). Sin publicación ni envío.
**Autoría:** Lázaro López Paz, El Prat de Llobregat, Barcelona, España, con asistencia de inteligencia artificial. ORCID 0000-0001-8601-1963.
**Licencias:** este documento, CC BY 4.0; el código (`code/`, `tests/`), MIT.
**Repositorio revisado:** github.com/canelonemf-byte/aurora-revert, rama `master`, commit `a3ed59c` (contenido de `f7e8e51`).

> **El modelo no es la realidad y la simulación no es un experimento.** Todo lo que sigue es *in silico*. El nivel máximo es **E1** hasta que haya calibración en fantoma (E2). Las constantes sin cita verificada aparecen como **PENDIENTE DE VERIFICACIÓN** y no llevan número (véase `data/parametros_mbm_llp.json`).

## A. Navier-Stokes y reología de Carreau-Yasuda

$$\nabla\cdot\mathbf u=0,\qquad \rho_b\left(\partial_t\mathbf u+(\mathbf u\cdot\nabla)\mathbf u\right)=-\nabla p+\nabla\cdot\left[2\mu_{\text{eff}}(\dot\gamma)\,\mathbf D\right],\qquad \mathbf D=\tfrac12\left(\nabla\mathbf u+\nabla\mathbf u^{\top}\right)$$

$$\dot\gamma=\sqrt{2\,\mathbf D:\mathbf D}\;[\text{s}^{-1}],\qquad \mu_{\text{eff}}(\dot\gamma)=\mu_\infty+(\mu_0-\mu_\infty)\left[1+(\lambda\dot\gamma)^a\right]^{\frac{n-1}{a}}\;[\text{Pa·s}]$$

- **Límites verificados:** $\mu(0)=\mu_0$; $\mu(\infty)=\mu_\infty$; con $n=1$ el fluido es newtoniano; $\mu$ es monótona decreciente si $n<1$; $\dot\gamma=|G|$ en cizalla simple (sympy).
- **Parámetros de Carreau ($a=2$):** $\mu_0=0.056$ Pa·s, $\mu_\infty=0.00345$ Pa·s, $\lambda=3.313$ s y $n=0.3568$, de Cho y Kensey 1991 (DOI 10.3233/bir-1991-283-415). El extracto del texto primario confirma $\mu_0=0.56$ P y $\mu_\infty=0.0345$ P (constante por encima de 200 s⁻¹) y datos de sangre total con hematocrito del **33–45 %**. La **temperatura** de los datos no aparece en el extracto (PENDIENTE). Las filas de $\lambda$ y $n$ se leyeron en fuentes secundarias que concuerdan entre sí.
- **Ajuste de Carreau-Yasuda (1.902 s, 0.22, 1.25):** atribuido a Cho y Kensey (tabla 2). El 01-12-2026 el índice de un buscador lo situaba en la tabla 2 de una copia del texto primario, pero la tabla no se pudo leer de forma directa, así que sigue **PENDIENTE**.
- **Incertidumbre de la forma del modelo:** entre Carreau y CY hay de −8.1 % a +6.0 % para $\dot\gamma\in[0.1,1000]$ s⁻¹. Incluida en la UQ el 01-12-2026: `code/uq_reologia_h14.py` (Sobol, semilla 20261201, simulación E2); banda del 95 % frente a Carreau de ≈ −20 % a +18 % a 10 s⁻¹ y de ≈ −5 % a +2 % a 1000 s⁻¹, con $n$ como parámetro dominante por encima de 10 s⁻¹.
- **Validez:** modelo inelástico (sin viscoelasticidad, tixotropía ni tensión de fluencia) válido en el rango de hematocrito de los datos. $\rho_b=1050.6$ kg/m³ a 37 °C (IC95 % 1047.5–1053.7; Trudnowski y Rico 1974, DOI 10.1093/clinchem/20.5.615); el 1060 anterior queda fuera del intervalo.

## B. Métricas parietales TAWSS y OSI

$$\boldsymbol\tau_w=(\mathbf I-\mathbf n\mathbf n^{\top})\,2\mu_{\text{eff}}\mathbf D\,\mathbf n\big|_{\text{pared}},\qquad \text{TAWSS}=\frac1T\int_0^T|\boldsymbol\tau_w|\,dt\;[\text{Pa}],\qquad \text{OSI}=\frac12\left(1-\frac{\left|\int_0^T\boldsymbol\tau_w\,dt\right|}{\int_0^T|\boldsymbol\tau_w|\,dt}\right)\in[0,\tfrac12]$$

- Definición de He y Ku 1996 (DOI 10.1115/1.2795948). En pared rígida con no deslizamiento la componente normal de la tracción viscosa es nula (verificado), pero en FSI hace falta la proyección.
- Hay que integrar con el $t$ real (trapecio) y con $\boldsymbol\tau_w$ **vectorial**. El código del repo usa media aritmética y $\tau_w$ escalar (H-05).
- **Umbrales:** TAWSS < 0.4 Pa (= 4 dyn/cm², Malek et al. 1999, DOI 10.1001/jama.282.21.2035) es **E1**. OSI > 0.25 no tiene fuente (**E0**), y la revisión de Peiffer et al. 2013 (DOI 10.1093/cvr/cvt044) no respalda un corte fijo.

## C. Transporte transmural de Kedem-Katchalsky, con los solutos separados

Convención: $\Delta X=X_{\text{lumen}}-X_{\text{pared}}$, y $J>0$ en el sentido lumen → pared.

$$J_v=L_p(\text{TAWSS})\left(\Delta P-\sigma_d^{\text{prot}}\,\Delta\Pi_{\text{prot}}\right)\;[\text{m·s}^{-1}],\qquad J_s^{\text{LDL}}=P_e^{\text{LDL}}(\text{TAWSS})\,\Delta C_{\text{LDL}}+(1-\sigma_f^{\text{LDL}})\,J_v\,\bar C_{\text{LDL}}\;[\text{mol·m}^{-2}\text{·s}^{-1}]$$

$$\bar C=\frac{C_l-C_w}{\ln(C_l/C_w)}\;\;(\text{media logarítmica; tiende a la aritmética cuando }C_l\to C_w)$$

- $\sigma_d$ es el coeficiente de reflexión de las **proteínas plasmáticas** (albúmina), que generan $\Delta\Pi$. $\sigma_f$ es el coeficiente de reflexión de las **LDL**.
- **Límites verificados:** con $\sigma=1$, $J_v=L_p(\Delta P-\Delta\Pi)$ (filtración osmótica pura, sin arrastre de soluto). Con $\sigma=0$, $J_v=L_p\Delta P$. La forma lineal coincide con Patlak (DOI 10.1016/0022-5193(63)90088-2) cuando $\text{Pe}\to0$.
- **Validez:** el error de la forma lineal frente a Patlak es del 1.2 % con Pe = 0.5, del 3.2 % con Pe = 1 y del 15.3 % con Pe = 5, donde $\text{Pe}=J_v(1-\sigma_f)/P_e$.
- **Forma funcional candidata para $L_p$ y $P_e$ (modelo de tres poros, Olgac et al. 2008, DOI 10.1152/ajpheart.01082.2007):**

$$L_p=L_{p,nj}+L_{p,lj},\qquad L_{p,lj}=\frac{A_p}{S}\,\frac{w^2}{3\mu_p\,l_{lj}},\qquad \frac{A_p}{S}=\frac{4w}{R_{\text{cell}}}\,\phi,\qquad P_{lj}=\frac{A_p}{S}\,\Phi_{lj}\,P_{slj}$$

$$\phi=\frac{\text{LC}\,\pi R_{\text{cell}}^2}{A_{\text{unit}}},\quad \text{LC}=f(\text{MC}),\quad \text{MC}=c\,e^{d\,\text{SI}},\quad \text{SI}=a_1e^{-b_1\text{WSS}}+a_2e^{-b_2\text{WSS}}$$

  - Leído en el texto primario (extracto): ecuaciones 23, 24 y 28–30, y $R_{\text{cell}}=15$ µm, $w=20$ nm, $l_{lj}=2$ µm.
  - Leído en el texto primario el 01-12-2026 (página del editor, vía índice de buscador): ec. 32–35, $\text{SI}=0.380e^{-0.790\,\text{WSS}}+0.225e^{-0.043\,\text{WSS}}$, $\text{MC}=0.003797e^{14.75\,\text{SI}}$, $\text{LC}=0.307+0.805\,\text{MC}$ (por 0.64 mm²). La variante con $/0.453$ de algunas secundarias no es la eq. 34.
  - WSS en **Pa**: con 1.79 Pa las ec. 32–35 dan $\phi=6.24\cdot10^{-4}$, igual al $6.2\cdot10^{-4}$ publicado (con dyn/cm² saldría $3.5\cdot10^{-4}$).
  - $L_{p,nj}$, $\sigma$, $P_e$ y $\mu_p$: PENDIENTE.
  - Implementación: `code/kedem_katchalsky_tres_poros.py` (tests en `tests/test_kedem_katchalsky_tres_poros.py`).

## D. Cinética de Michaelis-Menten para ROS/MnO₂

$$\frac{d[\text{H}_2\text{O}_2]}{dt}=-\frac{k_{\text{cat}}(\text{pH},T)\,[\text{NP}]\,[\text{H}_2\text{O}_2]}{K_m+[\text{H}_2\text{O}_2]}+k_{\text{end}}\Phi_{\text{M1}}\qquad[\text{mol·m}^{-3}\text{·s}^{-1}]$$

- **Unidades de $\Phi_{\text{M1}}$ (verificadas con pint):** si $\Phi_{\text{M1}}$ es una densidad celular en células·m⁻³, entonces $k_{\text{end}}$ va en mol·célula⁻¹·s⁻¹. Si es adimensional, $k_{\text{end}}$ va en mol·m⁻³·s⁻¹. El dossier no fija ninguna de las dos (H-08).
- **Límites verificados:** la velocidad se satura en $V_{\max}=k_{\text{cat}}[\text{NP}]$, vale $V_{\max}/2$ en $[S]=K_m$ y es lineal cuando $[S]\ll K_m$. La solución sin producción coincide con la cerrada de Lambert W (Schnell y Mendoza 1997, DOI 10.1006/jtbi.1997.0425). El **estado estacionario** $S^*=K_mP/(V_{\max}-P)$ solo existe si $P=k_{\text{end}}\Phi_{\text{M1}}<V_{\max}$.
- **Validez:** la aproximación cuasiestacionaria exige catalizador en defecto. Si el MnO₂ se consume (se reduce a Mn²⁺ en medio ácido), $[\text{NP}]$ deja de ser constante y no se trata de catálisis pura. La estequiometría está PENDIENTE.
- **Acoplamiento térmico:** $k_{\text{cat}}(T)=k_{\text{ref}}\exp[-E_{a,\text{cat}}/R\,(1/T-1/T_{\text{ref}})]$, con $E_{a,\text{cat}}$ PENDIENTE. Nivel **E0**.

## E. Biocalor de Pennes y daño de Arrhenius

$$\rho_tc_t\,\partial_tT=\nabla\cdot(k_t\nabla T)+\omega_b\rho_bc_b(T_a-T)+Q_{\text{láser}},\qquad -k_t\,\partial_nT\big|_{\text{lumen}}=h\,(T_{\text{lumen}}-T)$$

$$\Omega(\mathbf r,t)=\int_0^tA\,e^{-E_a/(R\,T(\mathbf r,\tau))}\,d\tau,\qquad F=1-e^{-\Omega},\qquad \frac{\partial\ln\Omega}{\partial T}\Big|_{\text{isotermo}}=\frac{E_a}{RT^2}$$

- Pennes 1948 (DOI 10.1152/jappl.1948.1.2.93). La convección luminal (condición Robin) y el modelo óptico de $Q$ faltan en el dossier, y la aplicabilidad de $\omega_b$ en la media es dudosa (H-09).
- **Constantes arteriales:** $A=5.6\times10^{63}$ s⁻¹ y $E_a=430$ kJ/mol, de Agah et al. 1994 (DOI 10.1002/lsm.1900150205), calibradas entre 66 y 76 °C. De ellas sale $T_{\text{crit}}=79.2$ °C. A 70 °C, $\partial\ln\Omega/\partial T=0.439$ K⁻¹, es decir, **Ω se multiplica por 1.55 por cada K**.
- **Ω = 0.53:** procede de **quemaduras cutáneas** (inicio de eritema en piel porcina, Henriques y Moritz 1947, según Pearce, notas EMBC 2015). Corresponde a $F=41.1$ %, mientras que Ω = 1 corresponde a $F=63.2$ %. En isotermo a 70 °C, pasar de 0.53 a 1 equivale a solo **1.45 K**, menos que el error típico de la termometría. **Es una referencia, no un límite absoluto de necrosis.**
- **> 150 µm:** no se encontró de dónde sale. En quemaduras, Ω = 0.53 se evalúa en la capa basal (~0.1 mm), y no hay un vínculo verificado con 150 µm (**E0**).
- Propiedades térmicas, perfusión, $h$, $\mu_a$ y $\mu_s'$: PENDIENTE. Implementación con unidades: `code/pennes_arrhenius.py` (tests en `tests/test_pennes_arrhenius.py`).

## Verificación numérica (suite compañera de la revisión: 37/37 tests superados el 28-11-2026, fuera del repositorio; en el repositorio, `tests/`)

| Prueba | Resultado |
|---|---|
| Pennes 1D (CN) frente a la solución analítica estacionaria | orden observado 2.0; GCI$_{\text{fino}}$ = 0.0046 %; $\phi_{\text{ext}}$ coincide con la solución analítica hasta 1e-8 |
| Pennes, modo propio transitorio | error < 1e-4 |
| Pennes dimensional (pint) frente a la solución analítica | error < 0.1 % |
| Ω isotermo frente a la solución analítica, monotonía en T, rechazo de unidades erróneas | OK |
| OSI en [0, 0.5] (200 casos aleatorios); OSI = 0.5 con un vector que gira | OK |
| Sobol (9216 evaluaciones, rangos de **exploración**, no publicados) de la profundidad con Ω ≥ 0.53 | $\Delta T_{\text{pico}}$: S1 = 0.72, ST = 0.87; $T_{\text{crit}}\pm2$ K: ST = 0.11; $E_a\pm5\%$ con compensación: ST = 0.014 |

> La incertidumbre de la **temperatura pico** domina el daño predicho. Por eso, antes de discutir 0.53 frente a 1, el plan de calibración debe asegurar una termometría con incertidumbre ≤ 1 K. Los rangos del análisis de Sobol son hipótesis y no son parámetros operativos de láser.

## Umbrales unificados (propuesta, véase el parche)

| Umbral | Tipo | Valor único propuesto |
|---|---|---|
| GCI | verificación | GCI$_{\text{fino}}$ < 3 % en presión y TAWSS, con 3 mallas y razón declarada (Celik 2008) |
| Error de TAWSS frente a fantoma | validación | < 10 % (no 15 %) y $|E|\le u_{\text{val}}$ (V&V 20) |
| FFR | validación | MAE < 0.05 |
| Ω | seguridad, referencia | Ω ≥ 0.53 a > 150 µm de la interfaz placa-media, en todos los sitios del dossier; origen cutáneo declarado |
| ICC | fiabilidad entre lectores | ICC(2,1) de acuerdo absoluto, con límite inferior del IC95 % > 0.90 (Koo y Li 2016) |

## Plan de calibración en fantoma

1. **Reología:** análogo de sangre de xantana y glicerina (Brookshier y Tarbell 1993, DOI 10.3233/bir-1993-30202; Gijsen et al. 1999). Se mide en reómetro a temperatura controlada, se ajusta Carreau-Yasuda con IC por bootstrap y se compara con Cho y Kensey. La receta del análogo la define el laboratorio.
2. **Hemodinámica:** fantoma de estenosis en PVA o silicona, con PIV y catéter de presión. Se comparan TAWSS cerca de la pared y ΔP con la métrica de V&V 20.
3. **Térmica:** fantoma multicapa de PVA o agar con absorbentes y dispersores (receta PENDIENTE). Se usan termopares finos (corrigiendo el artefacto de absorción directa) y termografía IR. Con inversión bayesiana se obtienen $k$, $\rho c$, $\mu_a$, $\mu_s'$ y $h$. La fuente térmica y sus parámetros los define el laboratorio con aprobación ética.
4. **Daño:** tejido arterial *ex vivo* con histología (pérdida de birrefringencia del colágeno) para recalibrar A, Ea y el umbral en el contexto del proyecto, con aprobación del comité.
5. **Transporte:** chip microfluídico endotelial con escalones de ΔP para medir $J_v$ y $L_p$, y LDL fluorescente para medir $P_e$, ambos frente a TAWSS.
6. **ROS:** ensayo de descomposición de H₂O₂ con MnO₂ a pH 6.2–7.4, midiendo Mn²⁺ por ICP-MS para separar catálisis de consumo.

## Plan VVUQ (ASME V&V 40-2018 y V&V 20-2009)

- **Contexto de uso y riesgo (V&V 40):** influencia del modelo × consecuencia de la decisión, de donde salen las metas de credibilidad. Está pendiente de que Lázaro lo defina.
- **Verificación de código:** soluciones analíticas y manufacturadas, y orden observado (aquí hecho en 1D).
- **Verificación de la solución:** residuos con al menos 3 órdenes de reducción; GCI de Celik con 3 mallas; Δt/2; periodicidad entre ciclos (pruebas separadas).
- **Validación (V&V 20):** $E=S-D$ y $u_{\text{val}}=\sqrt{u_{\text{num}}^2+u_{\text{input}}^2+u_D^2}$. Si $|E|\le u_{\text{val}}$, el error del modelo no se distingue del ruido de la comparación.
- **UQ:** se propagan las distribuciones posteriores de la calibración por Monte Carlo o PCE, y se calculan los índices de Sobol S1 y ST. La forma del modelo (Carreau frente a CY, KK lineal frente a Patlak) cuenta como una fuente de incertidumbre más.
- **Aplicabilidad:** hay que justificar el salto de fantoma a tejido. Sin ese paso, el nivel no puede pasar de E2.

## Comparativa cuántica

Es solo una comparativa opcional: **el MBM no depende de ella**. Todo el MBM y el MVP funcionan únicamente con herramientas clásicas. Cualquier resultado cuántico (VQE, VQLS) se contrasta contra el solver clásico y no se usa como entrada.

## Niveles de evidencia (E0–E6, máximo E1)

| Componente | Nivel |
|---|---|
| Navier-Stokes + Carreau-Yasuda (parámetros de Carreau) | E1 |
| Ajuste CY (λ, n, a) | E0 (PENDIENTE) |
| Definiciones de TAWSS y OSI | E1 |
| TAWSS < 0.4 Pa | E1 |
| OSI > 0.25 | E0 |
| Estructura de KK | E1 |
| φ(WSS) de Olgac (ec. 32–35) | E1 |
| L_p,nj, P_e y σ | E0 |
| Michaelis-Menten ROS/MnO₂ | E0 |
| Pennes 1D (solver) | E1 |
| Propiedades térmicas y perfusión de pared (IT'IS V5.0) | E1 |
| Q_láser y μ_s' a 1470 nm | E0 |
| Ω con A y Ea de Agah 1994 | E1 |
| Ω = 0.53 y > 150 µm en arteria | E0 |
| Umbrales internos de VVUQ | E0 |
| Gemelo digital acoplado | E1 (el dossier dice E2–E3: error) |
| Comparativa cuántica | E1, exploratoria |
