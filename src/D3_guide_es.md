# PWC — Día 3: Presiones, Kicks, Métodos Convencionales y Kick Tolerance

*Fuente: "08 Well Pressure Overview", "09 Kick Causes, Prevention and Detection", "12 Conventional Well Control Procedures", "11 Casing Setting and Kick Tolerance", más Self Study Day 3: Ballooning Effect, Kick Tolerance Calculation, y Activity "Calculating Pressure in the Wellbore".*

---

## Bloque 1 — El pozo como "Tubo en U" (U-Tube) y cálculo de presiones

**Concepto del Tubo en U:** cuando dos columnas de fluido (lado del Drill Pipe y lado del Anular) están comunicadas por su base, las presiones en el fondo deben ser exactamente iguales — sin importar que las columnas tengan diferentes alturas o densidades de fluido, siempre que estén comunicadas.

**Condiciones estáticas (pozo cerrado):** la suma de presiones ejercidas en la base de una tubería es exactamente igual a la suma de presiones ejercidas en la base de la otra, en un punto o profundidad dado.

**Ejemplo 1 (pozo cerrado tras un kick de gas):**
- Profundidad: 10,000 ft; MW: 10 ppg; densidad del gas: 1.923 ppg (0.1 psi/ft); SICP = 700 psi; SIDPP = 500 psi; altura del gas: 476 ft.
- BHP (lado DP) = SIDPP + 0.052×MW×Profundidad = 500 + 0.052×10×10,000 = **5,700 psi**.
- BHP (lado Anular) = SICP + 0.052×MW×(Profundidad − altura gas) + 0.1×altura gas = 700 + 0.052×10×9,524 + 0.1×476 = **5,700 psi**. Coinciden — verificación del Tubo en U.

**Condiciones dinámicas (circulando):** `CPP = ΔP_superficie + ΔP_DP + ΔP_broca + ΔP_anular + ΔP_choke`; `CDPP = ΔP_superficie + ΔP_DP + ΔP_broca`; `CCP = ΔP_anular + ΔP_choke`.

**Cálculo del Kill Mud Weight (KMW):** dado SICP = 900 psi, SIDPP = 600 psi, MW actual = 10 ppg, profundidad = 6,000 ft:
- Gradiente de lodo (GMW) = 0.052 × 10 = 0.52 psi/ft.
- Presión hidrostática del lodo (HPMW) = 0.52 × 6,000 = 3,120 psi.
- Presión de formación (Pform) = HPMW + SIDPP = 3,120 + 600 = **3,720 psi**.
- Gradiente de formación (Gform) = Pform / Profundidad = 3,720 / 6,000 = 0.62 psi/ft.
- **KMW = Gform / 0.052 = 11.923 ppg → se redondea a 12 ppg** (margen de seguridad adicional, nunca hacia abajo).

**Por qué se usa SIDPP y no SICP para calcular KMW:** el SIDPP refleja la presión en el fondo a través de una columna de lodo conocida (sin gas ni contaminación); el SICP incluye el efecto de la columna de influjo (gas/agua), que distorsiona el cálculo si se usa directamente.

---

## Bloque 2 — Causas, Prevención y Detección de Kicks

**Causa común de todo kick:** la presión ejercida en el pozo se vuelve menor que la presión dentro de la formación.

**Causas más comunes (de más a menos frecuente):** no mantener el hoyo lleno de fluido; fluidos de baja densidad; perforar hacia presión anormal inesperada; pérdida de circulación; descarga de lodo al sacar un BHA embolado; peso de lodo suficiente para perforar pero no para viajar.

### Indicadores de kick mientras se perfora (de más confiable a menos confiable)
**Indicadores positivos y más confiables (2):** 1) Aumento en el retorno de flujo en la línea de flujo. 2) Ganancia de volumen (pit gain) no justificada.
**Otros indicadores (menos confiables por sí solos):** pozo fluyendo con bombas apagadas; aumento de velocidad de bomba + disminución de presión de circulación; drilling break; lodo cortado por agua/gas; altas lecturas de gas en superficie con tendencia creciente.

**Tecnologías de detección confiable:** APWD (Annular Pressure While Drilling), QED, medidor Coriolis, servicio Flag de Geoservices.

**El chequeo de flujo (Flow Check) — cuándo realizarlo como mínimo:** después de cualquier drilling break; al sacar tubería (justo al salir de fondo, en el último casing shoe, antes de sacar drill collars por el BOP).

**Si el pozo sigue fluyendo tras apagar las bombas: CERRAR EL POZO** e investigar otras posibles causas: efecto "Tubo en U", o "Wellbore Breathing".

### Kicks en condiciones especiales
- **Pozos con poco espacio anular:** un anular de 4.75"×2.875" (0.014 bbl/ft) es **18 veces más sensible** que uno convencional de 17.5"×5" (0.273 bbl/ft) para el mismo volumen de influjo.
- **Pozos horizontales:** extrema atención al hacer POOH, ya que el influjo puede provenir de una sección con mucha mayor área expuesta al yacimiento.

---

## Bloque 3 — Métodos Convencionales de Control de Pozo

**Objetivo del cierre:** minimizar el tiempo de respuesta, minimizando el influjo.

### Método del Perforador (Driller's Method) — dos circulaciones
Paso 1: circular con lodo original manteniendo ICP constante hasta evacuar el influjo. Paso 2 (si se requiere sobrebalance): circular con lodo pesado (KMW) manteniendo FCP constante. **ICP = SIDPP + SCR**.
**Ventajas:** simplicidad, inicio inmediato, menos tiempo bajo presión en el shoe. **Desventajas:** circulación más larga en total.

### Método Esperar y Densificar (Wait & Weight Method) — una circulación
Circular con lodo pesado (KMW) desde el inicio. **ICP = SIDPP + SCR**; **FCP = SCR × (MW₂/MW₁)**.
**Ventajas:** una sola circulación, menor presión en el shoe. **Desventajas:** tiempo de espera antes de iniciar (riesgo de migración de gas); requiere cálculos precisos de antemano.

### MAASP (Maximum Allowable Annular Surface Pressure)
`Fracture press = Csg press + (Profundidad × 0.052 × MW)` → `MAASP = Fracture press − (Profundidad × 0.052 × MW nuevo)`. Ejemplo: shoe a 4,000 ft, MW 9.6 ppg, LOT shoe press = 2,600 psi → con MW nuevo de 10.6 ppg, MAASP = **395 psi**.

**⚠️ Mal uso del concepto MAASP (error grave):** abrir el choke para mantener la presión anular por debajo del MAASP calculado *mientras* el influjo está siendo circulado o migrando. **El MAASP es un límite de diseño, no una variable de control activo durante el manejo de un kick en curso.**

---

## Bloque 4 — Asentamiento de Casing y Tolerancia al Kick (Kick Tolerance)

### Procedimiento del LOT (Leak Off Test) — pasos clave
Perforar hoyo estable; sacar broca al shoe; cerrar BOP; bombear a tasa lenta y constante monitoreando presión vs. volumen; el punto de **leak-off** marca la fractura de la formación más débil expuesta; **no continuar bombeando más allá del leak-off**; registrar presión de leak-off y reportar como EMW máxima.

### Definiciones de Kick Tolerance (Estándar IWC-WC-ST-005)
- **Kick Tolerance:** volumen máximo de influjo que puede ser circulado fuera del pozo sin romper la formación más débil expuesta.
- **Kick Detection Threshold:** volumen mínimo de influjo detectable por el sistema del equipo.
- **Kick Intensity:** incremento en densidad de lodo requerido para balancear la presión de formación.

**Reglas del estándar:** toda tolerancia al kick debe ser mayor que el umbral mínimo de detección en al menos 25 bbl. **Pozos exploratorios:** intensidad asumida = **1.0 ppg** sobre presión de poro. **Pozos de desarrollo:** intensidad asumida = **0.5 ppg** sobre presión de poro.

### Presión en el Casing Shoe durante la circulación de un influjo de gas
1) Aumenta mientras el tope del gas no llega al shoe. 2) Es **máxima** cuando el tope del influjo está exactamente en el shoe. 3) Disminuye mientras el gas pasa por el shoe. 4) Permanece constante una vez todo el gas pasó el shoe.

### Modelo de Burbuja Única vs. Modelo Dinámico Multifásico
**Burbuja única:** más simplificado, más conservador (sobreestima el impacto), usado en kick tolerance donde la seguridad es prioritaria. **Multifásico dinámico:** más preciso, menos conservador, usado en monitoreo en tiempo real.

---

## Bloque 5 — Ballooning Effect (Respiración del Pozo)

**Definición:** pérdida y ganancia de lodo, identificado durante conexiones por flujo de retorno (flowback). El ECD excede la presión de fractura local y el lodo se "pierde" en fracturas; al detener la circulación, las fracturas se cierran, expulsando la mayor parte del volumen originalmente admitido.

**Riesgo:** puede diagnosticarse erróneamente como un "pozo que fluye" (kick real).

**Regla de oro:** si el pozo se cierra por flujo anormal, **siempre debe tratarse como un kick**. Si se sospecha wellbore breathing, se debe circular "bottoms up" con el Método del Perforador.

---

## Bloque 6 — Ejercicio resuelto: Cálculo de Presiones en el Pozo

**Datos:** pozo cerrado por un kick de gas de 500 ft; MW = 14 ppg; profundidad total = 15,000 ft; densidad del gas = 0.1 psi/ft; SICP = 704 psi.

1. **BHP del pozo** = 0.052 × 14 × 14,500 + 0.1 × 500 + 704 = **11,310 psi**.
2. **SIDPP** = BHP − (0.052 × 14 × 15,000) = 11,310 − 10,920 = **390 psi**.
3. BHP se mantiene constante (11,310 psi) en todo momento, como exige el principio de control de pozo.
4. **Presión en el tope de la burbuja de gas** (shoe a 10,000 ft, altura de gas 1,768 ft, SICP = 1,500 psi) = 1,500 + 0.052×14×10,000 = **8,780 psi**.

---

*Fuente: Material SLB — "08 Well Pressure Overview", "09 Kick Causes, Prevention and Detection", "12 Conventional Well Control Procedures", "11 Casing Setting and Kick Tolerance", Self Study Day 3, Activity "Calculating Pressure in the Wellbore".*
