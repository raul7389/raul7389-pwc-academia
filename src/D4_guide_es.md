# PWC — Día 4: Equipo, Shut-in, Migración de Gas y Métodos No Convencionales

*Fuente: "12 Well Control Equipment", "14 First Action on Well Event", "15 Migration of Gas Kicks", "18 Unconventional Well Control Procedures", más Self Study Day 4: Shallow Gas, WC in OBM, y la actividad "Mud-Gas Separator Exercise". Nota: "20 PWC Predictive Analytics" queda excluido por ser material opcional, solo para awareness.*

---

## Bloque 1 — Equipo de Control de Pozo

**Equipo mínimo de detección de kick:** sondas de nivel de tina, indicador de retorno de flujo (Delta Flow), trip tank con indicador de volumen, PVT (Pit Volume Totalizer), indicadores visuales/audibles. **El contratista de perforación es responsable de mantener este equipo en buen estado en todo momento.**

**Equipo mínimo de detección de gas:** terrestre 3 puntos (bell nipple, shaker, cuarto de tinas); marino/offshore 5 puntos + alarmas H₂S. Alarmas de oxígeno: deficiencia a 19.5%. Alarmas de gas explosivo (LEL): 10% y 20%. Alarmas de H₂S: 10/20 ppm (bajo), 20/50 ppm (alto) — probadas al menos una vez al día.

**Válvulas flotadoras (Float Valves):** previenen el flujo de retorno repentino del influjo dentro de la sarta al cerrar el anular o un ram. Tipos: spring-loaded piston, plain flapper, ported flapper (permite lectura de SIDPP en superficie). Si se usa una válvula no perforada, el SIDPP debe determinarse por método indirecto.

**Separador de Lodo-Gas (MGS):** usa un tubo en "U" (altura D) para controlar el nivel de fluido; **sin válvulas** en las líneas de drenaje ni de venteo — deben permanecer siempre abiertas.

**Requisitos de prueba:** función al menos una vez por semana (BOP superficial y subsea); BSR al menos cada 21 días. Tiempos de cierre máximos (API RP 16E): BOP de superficie annular 18¾" = 30s, rams = 30s. Prueba de baja presión (250-350 psi, 5 min) antes de la de alta presión (10 min). Toda prueba debe documentarse y firmarse por el operador de bomba, el tool pusher y el WSL.

---

## Bloque 2 — Primera Acción ante un Evento de Pozo (Shut-in)

### Cierre Duro vs. Cierre Suave
**Cierre Duro (Hard Shut-in):** el choke permanece cerrado — se cierra el BOP y luego se abre el HCR. Ventaja: detiene el influjo en el menor tiempo posible. Desventaja: se cree que induce un efecto "water hammer" que puede fracturar una formación débil expuesta.
**Cierre Suave (Soft Shut-in):** el choke permanece abierto — se abre el HCR, se cierra el BOP y luego se cierra el choke. Ventaja: evita el water hammer. Desventaja: influjo mayor por el retraso.

### Procedimiento mientras se hace trip
Si no es posible cerrar en la sarta: cerrar shear rams o soltar la sarta y cerrar blind rams. La acción preferida es **regresar la tubería lo más cerca posible de fondo** para matar el pozo con métodos convencionales.

### Simulacros de Control de Pozo
Semanales como mínimo. Un simulacro completo debe incluir: simular reconocimiento de kick y acciones de cierre por posición; familiarizar al personal con procedimientos de desvío; simular preparar equipo pesado y mover personal no esencial al punto de reunión.

---

## Bloque 3 — Migración de Influjos de Gas (Gas Migration)

### Caso A — Pozo abierto en superficie
El gas migra **y se expande** (Ley de Boyle). Ejemplo con 1 bbl de kick a 10,000 ft: en el fondo 5,000 psi/1 bbl → a 5,000 ft, 2 bbl → a 2,500 ft, 4 bbl → a 1,250 ft, 8 bbl → a 500 ft, 20 bbl → a 100 ft, 100 bbl → **en superficie (14.7 psi): 341 bbl**.

### Caso B — Pozo cerrado en superficie ("No Expansion")
El gas migra **sin expandirse** (volumen constante), pero la **presión de casing en superficie aumenta continuamente**. El riesgo aquí es la fractura de formación en el casing shoe por exceso de presión, no la pérdida de control por expansión.

**Conclusiones clave:** el gas debe poder expandirse mientras migra, para mantener la BHP constante y menor que la presión de fractura — principio detrás del Método del Perforador y Esperar y Densificar. El Método del Perforador es preferido para kicks con migración de gas.

---

## Bloque 4 — Métodos No Convencionales de Control de Pozo

1. **Stripping** — llevar la tubería de regreso a fondo a través del BOP cerrado.
2. **Volumetric Method** (estático) — purgar fluido en superficie sin circulación desde el fondo, solo si hay migración de gas detectada. **No puede aplicarse en lodo base aceite (OBM)**, ya que el gas se disuelve/mezcla con el fluido y no migra como burbuja libre.
3. **Lubricate & Bleed** (2ª etapa del Volumetric) — bombear lodo y purgar gas de forma secuencial cuando no hay comunicación DP/anular.
4. **Bullheading** — bombear fluido hacia abajo para empujar el influjo de regreso a la formación. **No mantiene la BHP constante.** Desventajas: riesgo de fracturar la formación más débil; alta probabilidad de que el influjo no regrese completamente a su formación de origen.

**Regla del Volumetric sin comunicación DP/anular:** mantener la presión de casing constante permitiendo que suba un incremento fijo; calcular el volumen a purgar = incremento de SICP / gradiente de lodo × capacidad del anular; **nunca purgar gas directamente**.

---

## Bloque 5 — Gas Somero y Control de Pozo en Lodo Base Aceite (OBM)

En OBM, el gas se disuelve en el lodo bajo presión (a diferencia del WBM, donde asciende como burbuja libre), por lo que la **ganancia de tina en superficie aparece más tarde y de forma más súbita** que en WBM — el gas permanece en solución hasta que la presión cae por debajo del punto de burbuja, saliendo de solución de golpe, haciendo el kick mucho más difícil de detectar tempranamente en OBM.

---

## Bloque 6 — Ejercicio resuelto: Separador de Lodo-Gas (Mud-Gas Separator)

**Datos:** altura de sello "D" = 5 ft; lodo de 9.6 ppg; tasa de flujo genera 15 psi dentro del recipiente.

1. **Presión de sello (Pseal)** = 0.052 × 9.6 × 5 = **2.47 psi**.
2. **¿El MGS cumplirá su función?** **NO** — 15 psi supera la presión de sello de 2.47 psi; fluido con gas pasará hacia los shakers.
3. **¿Qué tan grave es esto?** Muy grave — gas libre alrededor de los shakers, riesgo de ignición.
4. **Diámetro de línea de venteo requerido:** con una tasa promedio de ~2,462 MCF/D, una línea de **4" de diámetro interno** es suficiente para manejar hasta 3 MMSCF/D a 15 psi de pérdida de presión admisible.

---

*Fuente: Material SLB — "12 Well Control Equipment", "14 First Action on Well Event", "15 Migration of Gas Kicks", "18 Unconventional Well Control Procedures", Self Study Day 4, Activity "Mud-Gas Separator Exercise".*
