# PWC — Day 4: Equipment, Shut-in, Gas Migration and Unconventional Methods

*Source: "12 Well Control Equipment", "14 First Action on Well Event", "15 Migration of Gas Kicks", "18 Unconventional Well Control Procedures", plus Self Study Day 4: Shallow Gas, WC in OBM, and the "Mud-Gas Separator Exercise" activity. Note: "20 PWC Predictive Analytics" is excluded as optional, awareness-only material.*

---

## Block 1 — Well Control Equipment

**Minimum kick detection equipment:** pit level probes, flow return indicator (Delta Flow), trip tank with volume indicator, PVT (Pit Volume Totalizer), visual/audible indicators. **The drilling contractor is responsible for maintaining this equipment in good working order at all times.**

**Minimum gas detection equipment:** land rigs 3 points (bell nipple, shaker, mud tank room); offshore 5 points + H₂S alarms. Oxygen alarms: deficiency at 19.5%. Explosive gas (LEL) alarms: 10% and 20%. H₂S alarms: 10/20 ppm (low), 20/50 ppm (high) — tested at least once daily.

**Float Valves:** prevent sudden backflow of influx into the string when closing the annular or a ram. Types: spring-loaded piston, plain flapper, ported flapper (allows surface SIDPP reading). With a non-ported valve, SIDPP must be determined by an indirect method.

**Mud-Gas Separator (MGS):** uses a "U"-tube (height D) to control fluid level; **no valves** on the drain or vent lines — they must always remain open.

**Testing requirements:** function tests at least once a week (surface and subsea BOP); BSR at least every 21 days. Maximum closing times (API RP 16E): surface BOP 18¾" annular = 30s, rams = 30s. Low-pressure test (250-350 psi, 5 min) before the high-pressure test (10 min). Every test must be documented and signed by the pump operator, tool pusher and WSL.

---

## Block 2 — First Action on a Well Control Event (Shut-in)

### Hard Shut-in vs. Soft Shut-in
**Hard Shut-in:** choke remains closed — close the BOP, then open the HCR. Advantage: stops the influx in the shortest possible time. Disadvantage: believed to induce a "water hammer" effect that may fracture a weak exposed formation.
**Soft Shut-in:** choke remains open — open the HCR, close the BOP, then close the choke. Advantage: avoids water hammer. Disadvantage: a larger influx results from the delay.

### Procedure while tripping
If unable to shut in the string: close shear rams, or drop the string and close blind rams. The preferred action is to **return the pipe as close as possible to bottom** to kill the well with conventional methods.

### Well Control Drills
At least weekly. A complete drill should include: simulating kick recognition and position-specific shut-in actions; familiarizing personnel with diverting procedures; simulating preparing heavy equipment and moving non-essential personnel to the muster point.

---

## Block 3 — Migration of Gas Kicks

### Case A — Well open at surface
Gas migrates **and expands** (Boyle's Law). Example with a 1-bbl kick at 10,000 ft: at bottom 5,000 psi/1 bbl → at 5,000 ft, 2 bbl → at 2,500 ft, 4 bbl → at 1,250 ft, 8 bbl → at 500 ft, 20 bbl → at 100 ft, 100 bbl → **at surface (14.7 psi): 341 bbl**.

### Case B — Well closed at surface ("No Expansion")
Gas migrates **without expanding** (constant volume), but **surface casing pressure rises continuously**. The risk here is formation fracture at the casing shoe from excess pressure, not loss of control from expansion.

**Key conclusions:** gas must be allowed to expand as it migrates, to keep BHP constant and below fracture pressure — the principle behind the Driller's Method and Wait & Weight. The Driller's Method is preferred for kicks with gas migration.

---

## Block 4 — Unconventional Well Control Methods

1. **Stripping** — bringing pipe back to bottom through a closed BOP.
2. **Volumetric Method** (static) — bleeding fluid at surface without circulation from bottom, only when gas migration is detected. **Cannot be applied in Oil Base Mud (OBM)**, since the gas dissolves/mixes with the fluid and does not migrate as a free bubble.
3. **Lubricate & Bleed** (2nd stage of Volumetric) — sequentially pumping mud and bleeding gas when there is no DP/annulus communication.
4. **Bullheading** — pumping fluid down to push the influx back into the formation. **Does not keep BHP constant.** Disadvantages: risk of fracturing the weakest formation; high likelihood the influx is not fully pushed back into its origin formation.

**Volumetric bleeding rule without DP/annulus communication:** keep casing pressure constant, allowing it to rise by a fixed increment; calculate the volume to bleed = SICP increase / mud gradient × annular capacity; **never bleed gas directly**.

---

## Block 5 — Shallow Gas and Well Control in Oil Base Mud (OBM)

In OBM, gas dissolves into the mud under pressure (unlike WBM, where it rises as a free bubble), so the **surface pit gain appears later and more suddenly** than in WBM — gas stays in solution until pressure drops below the bubble point, coming out of solution abruptly, making the kick much harder to detect early in OBM.

---

## Block 6 — Worked Exercise: Mud-Gas Separator

**Given:** seal height "D" = 5 ft; 9.6 ppg mud; flow rate generates 15 psi inside the vessel.

1. **Seal pressure (Pseal)** = 0.052 × 9.6 × 5 = **2.47 psi**.
2. **Will the MGS do its job?** **NO** — 15 psi exceeds the 2.47 psi seal pressure; fluid with gas will pass to the shakers.
3. **How serious is this?** Very serious — free gas around the shakers, ignition risk.
4. **Required vent-line diameter:** with an average rate of ~2,462 MCF/D, a **4" ID vent line** is sufficient to handle up to 3 MMSCF/D at 15 psi allowable pressure loss.

---

*Source: SLB material — "12 Well Control Equipment", "14 First Action on Well Event", "15 Migration of Gas Kicks", "18 Unconventional Well Control Procedures", Self Study Day 4, Activity "Mud-Gas Separator Exercise".*
