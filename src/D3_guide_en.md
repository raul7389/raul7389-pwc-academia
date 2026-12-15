# PWC — Day 3: Pressures, Kicks, Conventional Methods and Kick Tolerance

*Source: "08 Well Pressure Overview", "09 Kick Causes, Prevention and Detection", "12 Conventional Well Control Procedures", "11 Casing Setting and Kick Tolerance", plus Self Study Day 3: Ballooning Effect, Kick Tolerance Calculation, and the "Calculating Pressure in the Wellbore" Activity.*

---

## Block 1 — The well as a "U-Tube" and pressure calculations

**U-Tube concept:** when two fluid columns (Drill Pipe side and Annulus side) are communicated at their base, the pressures at the bottom must be exactly equal — regardless of different column heights or fluid densities, as long as they are communicated.

**Static conditions (well shut in):** the sum of pressures exerted at the base of one pipe is exactly equal to the sum of pressures at the base of the other, at a given point or depth.

**Example 1 (well shut in after a gas kick):**
- Depth: 10,000 ft; MW: 10 ppg; gas density: 1.923 ppg (0.1 psi/ft); SICP = 700 psi; SIDPP = 500 psi; gas height: 476 ft.
- BHP (DP side) = SIDPP + 0.052×MW×Depth = 500 + 0.052×10×10,000 = **5,700 psi**.
- BHP (Annulus side) = SICP + 0.052×MW×(Depth − gas height) + 0.1×gas height = 700 + 0.052×10×9,524 + 0.1×476 = **5,700 psi**. Match — U-Tube verification.

**Dynamic conditions (circulating):** `CPP = ΔP_surface + ΔP_DP + ΔP_bit + ΔP_annulus + ΔP_choke`; `CDPP = ΔP_surface + ΔP_DP + ΔP_bit`; `CCP = ΔP_annulus + ΔP_choke`.

**Kill Mud Weight (KMW) calculation:** given SICP = 900 psi, SIDPP = 600 psi, current MW = 10 ppg, depth = 6,000 ft:
- Mud gradient (GMW) = 0.052 × 10 = 0.52 psi/ft.
- Mud hydrostatic pressure (HPMW) = 0.52 × 6,000 = 3,120 psi.
- Formation pressure (Pform) = HPMW + SIDPP = 3,120 + 600 = **3,720 psi**.
- Formation gradient (Gform) = Pform / Depth = 3,720 / 6,000 = 0.62 psi/ft.
- **KMW = Gform / 0.052 = 11.923 ppg → rounded to 12 ppg** (additional safety margin, never rounded down).

**Why SIDPP, not SICP, is used to calculate KMW:** SIDPP reflects bottom-hole pressure through a known mud column (no gas or contamination); SICP includes the effect of the influx column (gas/water), which distorts the calculation if used directly.

---

## Block 2 — Kick Causes, Prevention and Detection

**Common cause of every kick:** the pressure imposed in the wellbore becomes less than the pressure inside the formation.

**Most common causes (most to least frequent):** failure to keep the hole full of fluid; low-density drilling fluids; drilling into unexpected abnormal formation pressure; lost circulation; unloading mud by pulling a balled-up BHA; mud weight high enough to drill but not to trip.

### Kick indicators while drilling (most to least reliable)
**Positive, most reliable indicators (2):** 1) Increase in return flow at the flow line. 2) Pit gain not justified by other surface actions.
**Other indicators (less reliable on their own):** well flowing with pumps off; increase in pump speed + decrease in circulating pressure; drilling break; water-cut or gas-cut mud; high gas readings at surface with an increasing trend.

**Reliable detection technologies:** APWD (Annular Pressure While Drilling), QED, Coriolis meter, Geoservices' Flag service.

**Flow Check — when to perform it as a minimum:** after any drilling break; when tripping pipe out (just off bottom, at the lowest casing shoe, before pulling drill collars through the BOP).

**If the well continues to flow after shutting off the pumps: SHUT THE WELL IN** and investigate other possible causes: "U"-Tube self-balance effect, or "Wellbore Breathing".

### Kicks in special conditions
- **Wells with low annular clearance:** a 4.75"×2.875" annulus (0.014 bbl/ft) is **18 times more sensitive** than a conventional 17.5"×5" annulus (0.273 bbl/ft) for the same influx volume.
- **Horizontal wells:** extreme caution is required when POOH, since the influx may come from a section with much greater reservoir area exposed.

---

## Block 3 — Conventional Well Control Methods

**Shut-in objective:** minimize the detection-to-shut-in response time, minimizing the influx.

### The Driller's Method — two circulations
Step 1: circulate with the original mud keeping ICP constant until the influx is fully evacuated. Step 2 (if overbalance required): circulate with heavy mud (KMW) keeping FCP constant. **ICP = SIDPP + SCR**.
**Advantages:** simplicity, can start immediately, less time under pressure at the shoe. **Disadvantages:** longer total circulation.

### The Wait and Weight Method — one circulation
Circulate with heavy mud (KMW) from the start. **ICP = SIDPP + SCR**; **FCP = SCR × (MW₂/MW₁)**.
**Advantages:** a single circulation, lower pressure at the shoe. **Disadvantages:** requires waiting time before starting (gas migration risk); requires accurate calculations in advance.

### MAASP (Maximum Allowable Annular Surface Pressure)
`Fracture press = Csg press + (Depth × 0.052 × MW)` → `MAASP = Fracture press − (Depth × 0.052 × new MW)`. Example: shoe at 4,000 ft, MW 9.6 ppg, LOT shoe pressure = 2,600 psi → with new MW 10.6 ppg, MAASP = **395 psi**.

**⚠️ Misuse of the MAASP concept (a serious mistake):** opening the choke to keep annular pressure below the calculated MAASP *while* the influx is being circulated or is migrating. **MAASP is a design limit, not an active control variable during an ongoing kick.**

---

## Block 4 — Casing Setting and Kick Tolerance

### LOT (Leak Off Test) Procedure — key steps
Drill a stable hole; pull the bit to the shoe; close the BOP; pump at a slow, constant rate monitoring pressure vs. volume; the **leak-off** point marks the fracture of the weakest exposed formation; **do not continue pumping past leak-off**; record leak-off pressure and report as the maximum EMW.

### Kick Tolerance Definitions (IWC-WC-ST-005 Standard)
- **Kick Tolerance:** the maximum influx volume that can be circulated out of the well without breaking down the weakest exposed formation.
- **Kick Detection Threshold:** the minimum influx volume detectable by the rig's detection system.
- **Kick Intensity:** the increase in mud density required to balance the formation pressure.

**Standard rules:** every kick tolerance must exceed the rig's minimum kick detection threshold by at least 25 bbl. **Exploration wells:** assumed intensity = **1.0 ppg** above pore pressure. **Development wells:** assumed intensity = **0.5 ppg** above pore pressure.

### Casing Shoe Pressure while circulating a gas influx
1) Keeps increasing while the top of the gas has not reached the shoe. 2) Is **maximum** when the top of the influx is exactly at the shoe. 3) Decreases while the gas passes the shoe. 4) Remains constant once all the gas has passed the shoe.

### Single Bubble vs. Dynamic Multiphase Kick Tolerance Model
**Single Bubble:** simplified, more conservative (overestimates influx impact), used where safety is paramount. **Dynamic Multiphase:** more accurate, less conservative, used for real-time monitoring.

---

## Block 5 — Ballooning Effect (Wellbore Breathing)

**Definition:** a mud loss-and-gain situation, identified during connections via mud flowback. The ECD exceeds the local fracture pressure and mud is "lost" into fractures; once circulation stops, the fractures close, expelling most of the volume originally admitted.

**Risk:** can be incorrectly diagnosed as a flowing well (a real kick).

**Golden rule:** if the well is shut in due to abnormal flow, it should **always be treated as a kick**. If wellbore breathing is suspected, bottoms-up should be circulated with the Driller's Method.

---

## Block 6 — Worked Exercise: Calculating Pressures in the Wellbore

**Given:** well shut in on a 500-ft gas kick; MW = 14 ppg; total depth = 15,000 ft; gas density = 0.1 psi/ft; SICP = 704 psi.

1. **Well BHP** = 0.052 × 14 × 14,500 + 0.1 × 500 + 704 = **11,310 psi**.
2. **SIDPP** = BHP − (0.052 × 14 × 15,000) = 11,310 − 10,920 = **390 psi**.
3. BHP stays constant (11,310 psi) throughout, as required by the well control principle.
4. **Pressure at the top of the gas bubble** (shoe at 10,000 ft, gas height 1,768 ft, SICP = 1,500 psi) = 1,500 + 0.052×14×10,000 = **8,780 psi**.

---

*Source: SLB material — "08 Well Pressure Overview", "09 Kick Causes, Prevention and Detection", "12 Conventional Well Control Procedures", "11 Casing Setting and Kick Tolerance", Self Study Day 3, Activity "Calculating Pressure in the Wellbore".*
