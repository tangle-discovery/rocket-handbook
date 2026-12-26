# Handbook, part two: metal, motion and light

For the lead of any rocket play. Part one covers gas, fire and heat. This part covers what turns, what carries load, what it is made of, how it goes together, how it is drawn and how the work is run.

**Marks.** One mark covers every number in its sentence, or in the table whose heading carries it. **A working threshold with no mark is ours: treat it as [G].** **[M]** measured, in the source linked. **[P]** published, in the source linked. **[C]** calculated for this handbook: `metal_sums.py` holds sums 1 to 13, `metal_sums3.py` 14 to 23, `metal_optics.py` the optics sums, all in the folder `sums`. **[G]** a guess or a textbook value recalled without opening the page: replace it before it reaches a visitor. In [P 5] the 5 is a source at the end; in [C 6] the 6 is a sum. Everything invented here is calculated, never built. No company or agency has reviewed or approved it.

**First twelve sums, before any model.** Each can kill or redirect the work in minutes: (1) hydrogen, oxygen or methane pump head and stage count; (2) NPSH and speed limit; (3) shaft power balance with leakage; (4) axial thrust band; (5) bearing DN and seal speed; (6) first critical with and without seal stiffness; (7) wall ΔT and ligament bending at the throat; (8) hot-to-cold strain and the shutdown reversal; (9) contraction of every cold fit; (10) buckling with γ and no internal pressure; (11) side load carried to the actuator; (12) mass roll-up against a published engine.

**Scope.** History, simulation and teaching from public sources. Propellant is a set of published ballistic constants. Nothing here says how to make, load, light, test or fly anything.

---

## 1. Size the coupled group first

These parts set each other's size. Solve them as one Newton system before anyone draws a bolt: cycle balance, shaft speeds, impeller and turbine diameters, bearing bore, seal diameters, axial thrust, critical speeds, chamber wall and channel, throat, nozzle, thrust structure, gimbal.

Order of limits for a turbopump speed N. Compute each N_max, take the lowest, then ask which limit you can remove:
1. Suction: N = Ω_ss (g NPSH)^¾ / √Q. Removed by a boost pump.
2. Bearing DN. Removed by an outboard turbine bearing (smaller shaft, sized on torsion instead of bending) or a fluid film.
3. Seal rubbing speed. Removed by a lift-off or damping seal.
4. Rotor criticals. Moved by bearing span, bearing stiffness and seal stiffness.
5. Impeller tip speed, turbine A N², disk burst. Moved by material and stage count.

Existing overhung-turbine machines follow N = (DN)^(4/3) / (K HP^(1/3)), with DN in mm rev/min, HP in horsepower, K = 325 for one hydrogen pump, 374 for one dense pump, 478 for two dense pumps on the shaft [P 1]. Use it as a sanity check on shaft diameter. If yours beats it, name the reason.

Bearings and seals do not scale with thrust, so small engines carry relatively long shafts and worse criticals [P 1]. Never scale a large pump down geometrically and keep its critical-speed margin.

---

## 2. Turbopumps

### 2.1 Specific speed, diameter, stages

- Ω_s = ω √Q / (gH)^¾, D_s = D (gH)^¼ / √Q, Ω_ss = ω √Q / (g NPSH)^¾, NPSH = (p_total,in − p_v)/(ρ g). American N_s (rpm, gpm, ft) = 2,733 Ω_s [C 1]. State which one you use beside every value; mixed units are the commonest error in this field.
- Per stage: N_s below about 500 is the friction and leakage regime (partial emission, drag); 700 to 2,500 is centrifugal; 2,500 to 6,000 is mixed flow [G]. Axial stages hold efficiency from N_s 2,000 to 10,000 and lose it below 2,000, because blades become short against their clearance [P 1].
- Head coefficient ψ = gH/u₂². Usual 0.4 to 0.6 [P 1]; the full range is 0.35 to above 0.70, low with 3 to 5 blades, high with 20 to 60 [P 2]. Low ψ gives a steeper, more stable head curve. **If the engine throttles below half thrust, choose ψ near 0.4 and pay in diameter, because a flat or positive slope dH/dQ makes the feed system surge.**
- Tip speed limits: titanium 853 m/s open, 610 m/s shrouded, 457 m/s for inducers and axial rotors [P 1]. Cast shrouded alloy 718 in hydrogen: 427 m/s [P 2]. Hydrogen pumps reach these, and so can a single methane stage at very high pressure (458 m/s in the example below). Oxygen pumps are limited by suction, blade loading and thrust.
- **Stage rule.** Add a stage when single-stage Ω_s < 0.35 [G] or u₂ exceeds the limit for the material and form. A stage costs length, so recheck the second critical at once.

Worked scale, calculated, never built: 100 kg/s methane to 45 MPa at 30,000 rpm in one stage gives Ω_s 0.26, u₂ 458 m/s, D₂ 292 mm, 14 MW; split in two, Ω_s 0.44, u₂ 324 m/s, D₂ 206 mm. Oxygen, 330 kg/s to 38 MPa at 22,000 rpm: Ω_s 0.51, u₂ 256 m/s, D₂ 223 mm, 14.5 MW [C 4]. **Two methane stages against one oxygen stage is the visible signature of a methane staged-combustion engine. If your picture shows equal pumps, the density ratio was forgotten.**

### 2.2 Inducer and cavitation

- Brumfield optimum: with blade cavitation number K, φ_opt = √(K / (2(1+K))) and S′_ss,max = 5,055 / ((1+K)^¼ K^½) [P 3]. That gives φ 0.099 and 35,600 at K = 0.02; φ 0.070 and 50,400 at K = 0.01 [C 3]. Demonstrated K is 0.006 to 0.01, only with very thin blades at about 5° [P 3].
- Correct for the hub: S_ss = S′_ss √(1−ν²). Hub ratio ν is 0.2 to 0.4 driven from behind, 0.5 to 0.6 driven through the inlet [P 3].
- Keep the tip cylindrical, and the duct constant, for one axial blade spacing upstream and downstream of the leading edge [P 3]. A cone starting at the leading edge is a drafting error.
- Blade tip angle: arctan(1.10 φ) plus the wedge, so the blade stays inside its own cavity up to 110 % flow [P 3]. Set incidence-to-angle ratio i/β 0.35 to 0.5 [G].
- Life: derate S_ss for anything run longer than an hour [P 1]. Cavities that collapse on metal erode it; cavities that collapse in the passage do not. Show where the closure line lands.

**Thermodynamic suppression head (TSH).** Vapour formation chills the liquid at the cavity wall, which lowers p_v there. With B the ratio of vapour to liquid volume in the cavity, ΔT = B (ρ_v/ρ_l)(L/c_p). Head gained per unit B, from NIST saturation tables: hydrogen 37 m at 20 K, 83 m at 22 K, 164 m at 24 K; oxygen 0.5 m at 90 K; methane 1.4 m at 110 K and 4.9 m at 120 K [C 2].
- Decision: count TSH for hydrogen, using a reference inducer. Give oxygen and methane none; report it as hidden margin. Methane behaves like oxygen here, not like hydrogen.
- NASA's own allowances were 76 m for the J-2 hydrogen pump at 21 K and 3.4 m for the F-1 oxygen pump at 91 K, and it warned that no theory predicts them for a new inducer without test data [P 3].
- Hydrogen can be pumped with up to 20 % vapour by volume at design φ. The limit is choking: when the passage area falls below the upstream area [P 3].
- Trap: cavitation models calibrated in water (Zwart, Schnerr-Sauer, Kunz) have no energy equation. In hydrogen they predict head breakdown far too early.

**Rotating cavitation and surge.** On the Fastrac oxygen pump a one-cell disturbance ran in the direction of rotation at 1.1 to 1.25 times shaft speed, slowing as suction pressure fell, then locked to shaft speed near S_ss 16,000, where head dropped about 2 %. A surge at three times the difference frequency appeared with it, in water and in oxygen alike [M 4].
- The rotor feels (f_rc − N), 0.1 to 0.25 N: a low-frequency bending load on inducer blades that a Campbell plot in engine orders does not show. Draw this line on it.
- A single-passage steady model cannot contain it. Needs full annulus, unsteady, at least 10 revolutions after transients [G].
- Countermeasure to show in geometry: a larger casing bore just upstream of the tip, or shallow axial grooves [G].
- Surge and vehicle coupling (POGO) need two numbers for the pump, not one: compliance K_c = −∂V_c/∂p and mass-flow gain M_c = −∂V_c/∂Q. Put both in the lumped feed-line model. Compliance alone gets the damping sign wrong.

### 2.3 Impeller, diffuser and turbine

- Euler: gH = η_h (u₂ c_θ2 − u₁ c_θ1). Slip (Wiesner): σ = 1 − √(sin β₂)/Z^0.7. Leave slip out and head is 10 to 20 % high [G].
- Diffusion limit w₂/w₁ above about 0.7 [G]. Volute cutwater gap 5 to 10 % of D₂ [G]: smaller raises blade-passing pressure and cracks shrouds.
- Turbine: choose by velocity ratio U/C₀, where C₀ = √(2Δh_is). Below 0.2, two-row velocity-compounded; 0.2 to 0.34, two-stage impulse; above 0.34, reaction. At 0.3, stage counts of 1, 2, 3 and 4 give 68, 80, 85 and 88 % [P 1].
- **So the cycle fixes the turbine's look.** Gas generator: high pressure ratio, little flow, U/C₀ under 0.25, impulse blades, often partial admission. Full-flow and staged combustion: pressure ratio 1.5 to 2, huge flow, reaction blading, one stage. Expander: cold light gas, tiny blades at high speed, clearance decides it.
- Place the stage on a Smith chart: loading Δh/U² against flow coefficient c_x/U. Aim for 1.2 to 1.6 and 0.4 to 0.6 with reaction 0.3 to 0.5 [G]. Zweifel 0.8 to 1.0 sets blade count [G].
- Tip clearance: aim for 1 % of blade height. Production J-2 and F-1 turbines ran at 0.7 to 0.8 % [P 5]. Loss sensitivity for unshrouded reaction blades is 1.5 to 2 points of efficiency per 1 % of height [G]. A shroud replaces that with a labyrinth and adds a rim load.
- Impeller front seal: clearance of 0.0005 of tip diameter gave about 95 % of the zero-clearance efficiency at N_s 1,500 [P 2].
- Axial gap between rows: best near 0.25 of the upstream chord; 0.15 to 0.35 is production practice [P 5].
- Disk friction: P = ½ C_m ρ ω³ r⁵. With the Daily and Nece turbulent coefficient, both faces of the methane impeller above cost 0.70 MW of 14 MW, the oxygen impeller 0.21 MW [C 5; coefficient G]. It heats the back-cavity fluid and can boil it. Track that enthalpy; it feeds the balance piston and the bearing coolant.

### 2.4 Axial thrust

F = Σ ∫ p dA + Σ ṁ c_x over every wetted face. In cavities, dp/dr = ρ (k ω)² r with core swirl k near 0.5 without leakage; inward leakage raises k, outward leakage lowers it [G].

The oxygen impeller above with no rear seal ring would push with 726 kN. An error of 0.25 mm on a 160 mm ring diameter moves the thrust by 2.4 kN [C 14]. **Thrust is a small difference of large numbers: publish its Monte Carlo band, never a single value. The band sizes the balance device.**

Ladder, cheapest first: bearing alone; back ribs; rear ring vented to the inlet; self-compensating balance piston [P 1]. Move up when the band plus the off-design swing exceeds bearing capacity.

Balance piston: two orifices in series whose gaps trade as the rotor moves. Size for three things: static range (at least twice the band), stiffness (axial mode clear of shaft speed), and phase. The cavity stores compressible hydrogen, so pressure lags motion; when the lag passes the damping, the rotor hammers axially. Model it as a one-degree oscillator with cavity volume V/β.
- It has no force until the pump makes pressure. Something else must carry start and stop: springs, bearings or a rub stop.
- In hydrogen the orifice lips may serve as stops. In oxygen put the stop elsewhere, at low rubbing speed [P 1].
- Rub rings of glass-filled PTFE delaminated and carbon cracked on J-2 family pumps; lead-filled porous bronze cured both [P 2].

### 2.5 Seals and barriers

| Type | Limit or behaviour | Use |
|---|---|---|
| Labyrinth | most reliable; leaks about five times a floating ring, ten times an arch-bound segmented ring [P 6] | hot gas, first drop |
| Rubbing face | up to 34 bar or 152 m/s, not both, about 4 h [P 6] | low pressure |
| Floating ring | best compromise at high pressure and speed [P 6] | main drop, pump end |
| Lift-off, hydrodynamic face | film 2.5 to 10 µm [P 6] | zero static leak, reuse |
| Damping (smooth rotor, rough stator) | leaks like a labyrinth; a smooth annulus leaks 1.6 times more; whirl ratio under ¼ against ½ [P 7] | where the rotor needs damping |

- Rubbing speed in liquid oxygen is held below 61 m/s; hydrogen and hot gas reach 137 m/s [P 6].
- **Barrier between fuel and oxidiser:** primary seal, drain, intermediate seal purged with inert gas, drain, primary seal. Purge pressure must exceed the highest back pressure either drain reaches with one primary seal failed [P 6]. Draw all five elements and both drains. A single line labelled "seal" between methane and oxygen is a fatal drawing.
- A full-flow engine removes that barrier: oxygen-rich gas drives oxygen, fuel-rich gas drives fuel. Say so, because it is the best argument for the cycle. A single-shaft engine needs the barrier plus purge gas mass for the whole burn; charge it to the vehicle.
- Ring clearance changes with temperature. A 152 mm carbon ring loses 0.38 mm of pilot clearance in its steel housing at 77 K [P 6]. Compute seal gaps at chill, start, full power and hot restart.

### 2.6 Rotordynamics

M q̈ + (C + ΩG) q̇ + (K + K_xy) q = F. Timoshenko beam elements, disks with polar and transverse inertia, bearings and seals as speed-dependent 2 × 2 matrices. Under 200 degrees of freedom: milliseconds. Run it inside the sizing loop, not after it.

- Cross-coupled stiffness k_xy pushes at right angles to displacement, in the direction of whirl. Stable while c ω_n > k_xy. For a 60 kg rotor on 150 MN/m with 2 % damping, neutral at k_xy = 6 MN/m, only 4 % of the direct stiffness [C 6]. **Small wrong terms decide stability; direct stiffness does not.**
- Sources: annular seals, k_xy ≈ c × WFR × Ω, with whirl-frequency ratio WFR near ½ for smooth seals; turbine tips (Alford), k_xy = βT/(D H), β 1 to 1.5 [G]; impeller shroud; internal friction in splines and loose fits.
- Onset speed is ω_n/WFR. A smooth seal can drive any mode below half speed; a damping seal, below a quarter [P 7]. A swirl brake at the seal inlet does the same work and is visible.
- Lomakin: K = (π/4) Δp D L/c × Aσ/(A+σ)², A = 1 + entrance loss, σ = λL/2c, no more than 0.196 Δp D L/c [C 7, derived]. An independent handbook rule gives 0.2 for short plain seals and says grooves cut it 2 to 10 times [P 8]. Example: 30 MPa across 80 × 20 mm at 0.1 mm radial clearance gives 92 MN/m, and 45 MN/m when worn to 0.2 mm [C 7]. That rivals the ball bearings, so criticals depend on pressure and wear.
- Therefore plot damped criticals against speed **along the start transient**, with Δp(N), at new and at double clearance. A flat bearing-stiffness map is the first thing a specialist will reject.
- Logarithmic decrement δ = 2πζ/√(1−ζ²). Calculated δ above 0.1 is the usual pump rule [P 8]. Ask 0.2 when seal coefficients are not test-anchored [G]. Report δ for every forward mode below running speed.
- Margins: no steady running within ±20 % of a critical [P 2]; subcritical turbines below 80 % of the first [P 5]. API machinery rules scale the margin with the amplification factor Q ≈ 1/(2ζ): a mode with Q below 2.5 may be crossed freely [G, standard not opened].
- Practice: dense-propellant pumps run below the first critical; hydrogen pumps between two [P 2]. The Shuttle hydrogen pump had calculated criticals near 9,000, 17,500 and 48,000 rpm on design supports, and its story is subsynchronous whirl cured by seals [P 9].
- Trap: damping measured on a stationary rotor. Seal damping exists only with flow.

### 2.7 Blade and disk vibration

- Campbell: frequency against speed with lines to at least 4N, three multiples of every upstream and downstream vane count, and the rotating cavitation line. Suggested margin is 10 to 15 % by component and confidence; rotor criticals clear steady speeds by 20 %, and a rotor above its first critical needs a positive log decrement in every mode [P 56]. Modes you cannot detune need forced response with bounded damping.
- SAFE diagram: a crossing matters only if shapes match. With V vanes and B blades, harmonic k excites nodal diameter |kV − mB|. 31 vanes and 43 blades: 31 → 12, 62 → 19, 93 → 7, 124 → 5 diameters; at 27,000 rpm vane passing is 13.95 kHz [C 15]. Show the matched points only; ten crossings become one or two.
- Choose V and B without a common factor, and so that the lowest harmonics land on high diameters.
- f² = f₀² + BΩ² for spin stiffening. Correct E(T). In dense liquid add fluid mass: impeller modes drop 20 to 40 % [G]. A dry impeller mode is wrong for an oxygen pump.
- Disks: burst at least 120 % and yield at least 105 % of maximum design speed; speed below 85 % of the lowest critical of modes with two or more diameters [P 5].
- Root stress ≈ ρ_b ω² A/(2π) × taper factor, so A N² is the size limit at each metal temperature.

### 2.8 Bearings

- Ball: DN 1.5 million was a design ceiling in the 1970s [P 1]. The Shuttle oxygen pump ran 57 mm bearings at 1.7 million and about 2 GPa contact stress; silicon nitride balls on steel rings were the greatest improvement found, and rotors on them must be earthed [M 11].
- Cryogens carry no film. The lubricant is PTFE transferred from the cage, so life is wear and heat, not classical fatigue. Track coolant quality: vapour at the inner race starts the failure.
- Heat: ½ friction moment × ω, plus ball spin, plus churning. Coolant flow is often 1 to 3 % of pump flow [G]; charge it in the cycle.
- Hydrostatic: best stiffness at pocket pressure ratio 0.55, best load per flow at 0.2; measured stiffness was 1.5 times the prediction, and one bearing survived 337 start-stop cycles in hydrogen [M 12]. Check pneumatic hammer in compressible fluid and the start-up rub.
- Foil: more damping than balls, low load capacity, few published coefficients [P 13]. Reasonable for small hydrogen expander rotors. In oxygen, start-stop rubbing makes it a materials question first.
- Fretting at splines is an ignition source in oxygen pumps [P 14]. Use piloted interference fits, curvic couplings or polygon drives, and draw the pilot.

### 2.9 What it costs

| Model | Answers | Cost [G] |
|---|---|---|
| Meanline with losses, thrust, disk friction | size, speed, stages | under 1 s |
| Rotor beam model on start transient | criticals, δ | seconds |
| Bulk-flow seal code (Hirs) | K, C, k_xy, leakage | seconds |
| Single passage RANS, 3 to 5 million cells | head, loss, loading | 50 to 200 core-hours a point |
| Stage, unsteady, reduced count | blade forcing | 1,000 to 5,000 |
| Full annulus, cavitating, unsteady | rotating cavitation | 20,000 to 100,000 |

Never buy the last row to size a pump. Buy it once, to answer one question the others cannot.

---

## 3. Structures

### 3.1 Load cases and factors

Minimum case list, each with its own temperature field and pressures: proof, chill, start transient, side load, full power, throttle floor, maximum mixture-ratio excursion, shutdown, soak-back, hot restart, transport and handling, ascent vibration, gimbal slam. Combine simultaneous limit loads; do not add maxima from different instants, and do not omit thermal load because it is "self-limiting" when it drives strain, gaps or buckling.

Margin of safety MS = allowable / (factor × applied) − 1. State case, mode, location, temperature and allowable basis with every margin.

| Item | Factor |
|---|---|
| Engine metal, net section, mechanical load only | yield 1.10, ultimate 1.40 [P 56] |
| Stability (buckling) | ultimate 1.40, proof 1.20 [P 56] |
| Pressure or rotation, net section | ultimate 1.50, proof 1.20, never below 1.05 after the temperature correction [P 56] |
| Peak strain at a point | 2.0 on strain at limit load [P 56] |
| Joint separation | 1.20; safety critical 1.40 [P 56] |
| Composite: uniform, stress concentration, bond | ultimate 1.40, 2.00, 2.00 [P 56] |
| Ablative, at end of life | 1.70 [P 56] |
| Fatigue analysis factor, before entering the curve | 1.25 rotating, 1.15 not rotating [P 56] |
| Life factor | 10 high cycle, 4 low cycle, 10 creep with 1.15 on stress or strain [P 56] |
| Lines under 38 mm diameter, second standard | proof 1.5, ultimate 4.0 [P 10] |
| Solid motor case, late 1960s | 1.1 on yield unmanned to 1.5 on ultimate manned [P 19] |

The first nine rows are NASA-STD-5012C, the current NASA engine standard. Hold to it and name it. The Shuttle engine began with fatigue factor 1.0 and life factor 4 and needed heavy repair of fatigue cracks; pumps redesigned to 1.15 and 10 cracked less [P 15]. A second 2023 engine set asks 1.24 on yield where NASA asks 1.10 [P 10]: never mix rows from both. **How to combine:** in a linear net-section check, thermal and other displacement-driven loads take factor 1.0, and are left out when they relieve the mechanical load. In an elastic-plastic run include them, scale only the mechanical loads, and show the part survives [P 56]. Scaling temperature by 1.4 is the common error.

What the factors cost: 1.15 on strain range divides low-cycle life by 1.26 with exponent −0.6; 1.25 on stress divides high-cycle life by 12 with slope −0.09 [C 22]. High-cycle margin is bought with stress, not with cycles.

### 3.2 The cooled wall: strain, not stress

- ΔT = q t/k. At 120 MW/m² through 0.7 mm of copper alloy, 280 K. Elastic stress EαΔT/(2(1−ν)) would be 360 to 410 MPa, beyond yield of every copper alloy in section 4 [C 8]. **Stop quoting stress there. Quote strain range, thinning per cycle and cycles to failure.**
- The hot face wants to grow against a cold jacket: α ΔT = 1.17 % for 800 K against 150 K [C 8]. NASA puts typical liner strain at 1 % or more [P 16].
- Coolant pressure bends the ligament: σ_b = p w²/(2t²), shear p w/(2t). At 20 MPa across and 0.7 mm thick: 20 MPa for a 1.0 mm channel, 46 at 1.5, 82 at 2.0 [C 8].
- **The dog-house.** Sustained bending from pressure, with a plastic in-plane cycle on top, ratchets the ligament toward the gas and thins its middle each firing. It fails by tensile rupture of a thinned roof, not by a classical fatigue crack. NASA cycled 22 chambers; 21 failed and every failure showed this thinning. Isothermal bar data did not predict life [M 17].
- Closed form for screening: yield surface m + n² = 1 in normalised moment and membrane force; the strain increment is normal to it, so a held moment m gives a deflection increment on every reversal [P 18]. Cost: microseconds, so put it in the channel optimiser.
- Decision rule: compute (a) fatigue life from strain range and (b) cycles to rupture from accumulated thinning. Life is the smaller. If (b) governs, narrow the channel before thinning the wall, because increments grow with (w/t)² while ΔT grows only with t.
- Finite element: half channel and half rib, generalised plane strain, temperature history from chill to soak. Chaboche viscoplasticity with 2 or 3 back stresses, static recovery, ageing. Cycle at least 30 times, then extrapolate the increment [G]. Two traps: linear kinematic hardening shakes down and predicts no ratchet; Armstrong-Frederick over-predicts it several times.
- The damaging tensile half cycle comes at **shutdown**, when the thin wall chills before the jacket. A steady-state plot cannot show it. Sequence the coolant valve in the model.
- Environmental loss: cyclic oxidation and reduction of copper (blanching) roughens the wall, raises h_g and starts a hot spot. Treat it as roughness growth with cycles.

### 3.3 Fatigue, creep, notch

- Δε/2 = (σ_f′/E)(2N)^b + ε_f′(2N)^c, b ≈ −0.09 to −0.12, c ≈ −0.6 [G]. Mean stress by Smith-Watson-Topper for ductile metals, Morrow when compressive.
- Neuber: σε = (K_t S)²/E. For nickel-alloy numbers, S 600 MPa and K_t 2.5: 1.21 % notch strain against 0.83 % elastic [C 19]. Use it only while the net section is elastic. Under net-section yield or thermal strain control it is wrong; run elastic-plastic.
- Creep-fatigue: linear damage Σn/N + Σt/t_r ≤ 1 for screening. Strain-range partitioning splits the loop into PP, PC, CP and CC parts; hold in tension at temperature gives CP, usually the shortest life. Rupture by Larson-Miller T(C + log t), C fitted, not assumed 20.
- Ablative or radiative skirts and turbine manifolds are creep cases at minutes to hours, not at 100,000 h. Do not take allowables from a power-station table without extrapolating downward.

### 3.4 Fracture control

- K_I = Yσ√(πa). The starting flaw is what inspection can miss at 90 % probability and 95 % confidence, not the smallest it can see. Show four lives from that flaw [P 59].
- A proof test proves only that no flaw larger than a_c(proof) exists. If a_c at proof exceeds the wall, the part leaks before burst, which is the behaviour you want.
- In hydrogen replace K_Ic with the threshold K_TH and use growth data taken in hydrogen.
- Welds: treat the peaking and mismatch as added bending 3e/t of membrane stress.

### 3.5 Buckling

σ_cr = γ × 0.605 E t/r, γ = 1 − 0.901(1 − e^−φ), φ = √(r/t)/16, valid to r/t 1,500 and checked by test only to L/r 5; bending uses 0.731 in place of 0.901 [P 37].

| r/t | 50 | 100 | 200 | 400 | 800 | 1,500 |
|---|---|---|---|---|---|---|
| γ axial [C 9] | 0.68 | 0.58 | 0.47 | 0.36 | 0.25 | 0.18 |
| γ bending [C 9] | 0.74 | 0.66 | 0.57 | 0.48 | 0.39 | 0.33 |

- A linear eigenvalue is not a capacity. Either apply γ, or run geometric and material nonlinearity with measured or first-mode imperfection.
- A load that relieves buckling enters **unfactored** while the others carry their factors [P 58]. Internal pressure is one. **So check cases without it:** transport, engine-out thrust on an unlit case, and the bell during separated start, when outside air crushes the lip. Bells fail by 2-lobe or 3-lobe ovalling; the stiffening ring near the exit exists for this.
- Liners: a thin copper liner can buckle inward under coolant pressure at shutdown, when chamber pressure has gone and the jacket has not vented.

### 3.6 Composite cases

- Netting (fibre carries all): helical share pR/(2σ_f cos²α), hoop share (pR/2σ_f)(2 − tan²α). At 54.74° the hoop need is zero; at 20° helical 0.57 and hoop 0.93 of pR/σ_f [C 10].
- Geodesic path: sin α = r₀/R. A polar opening of 0.2 R gives 11.5° on the cylinder, 0.5 R gives 30° [C 10]. Unequal openings need a non-geodesic path whose slip coefficient stays under about 0.2 [G].
- Dome: the fibre angle rises to 90° at the opening and thickness as cos α_R/cos α × R/r, infinite at r₀ in theory. Real domes cap it over about two band widths. Draw that ridge; it is what makes a wound dome look wound.
- Netting ignores matrix, bending and edges. Failures start at the tangent line, the metal boss shoulder and the skirt Y-joint. Use layered shell or solid elements with progressive damage there.
- Design so that hoop fibre fails before helical: a cylinder burst is predictable, a dome burst is not.
- Pressure growth is large: about 1 % strain [G]. It loads the propellant bore and the insulation; a rigid-case bore strain is a serious error.

### 3.7 Joints

- Flange: per bolt, F_b = F_i + C F_ext, C = k_b/(k_b+k_j); gapping when (1−C)F_ext > F_i. Pressure to the seal line, not to the bolt circle, sets F_ext. Worked: 20 MPa inside 300 mm, 36 bolts, 39 kN each. Scatter is ±35 % for dry torque, ±25 % for lubricated torque or turn angle, ±10 % for measured stretch, and embedment takes 5 % of minimum preload [P 57]. Nominal preload for 1.40 on separation is then 89, 77 or 64 kN before thermal loss [C 13]. **The tightening method sizes the bolt.** For a joint that must not part, as every hot-gas flange, those percentages are not enough: the scatter must come from tests on the same hardware [P 57].
- Torque T = K D F. K near 0.15 is more realistic than the habitual 0.2, and friction runs from 0.04 to 1.10 with material and lubricant [P 21].
- Relaxation, embedment, and thermal loss: a nickel-alloy bolt in a copper or aluminium flange loosens when hot-to-cold order reverses. Compute preload at every case in 3.1.
- Flanges rotate. Pressure-energised seals can follow up to 0.25 mm a leg [P 20]. Compute gap at the seal under load, not at the bolt.
- Hot nozzle joints: let the skirt grow. Radial slots, a flexible cone or radial pins carry thrust and shear while hoop growth is free. A rigid bolted ring between a 400 K jacket and a 1,300 K skirt yields on the first firing.

### 3.8 Vibration and side load

- Miles: g_rms = √(π f_n Q PSD/2), design to three times it. One mode, flat spectrum only. For lines, brackets and turbopumps on struts, run modal random response and keep cross-correlation.
- Side load sequence at start: free-shock separation, jump to restricted-shock separation, then the reattached ring pulses across the lip. NASA's full Shuttle nozzle model matched the measured peak and frequency only with the cooled wall; the adiabatic wall gave half the peak [P 22].
- **So a side-load claim needs the real wall temperature and the real ramp rate.** Two-dimensional flow has no side load at all.
- Load path: 200 kN at the lip, 2.5 m from the gimbal, is 500 kN m, or 833 kN in an actuator on a 0.6 m arm, before any dynamic factor [C 21]. J-2 broke gimbal bolts in tension this way [P 23]. Couple bell, gimbal, actuators and mount as one modal model; the bell's rocking mode often sits near the pulsation.
- Symmetry matters: the J-2 throat was held to ±0.76 mm on 373 mm because asymmetry was suspected of feeding side loads [P 20].

### 3.9 What it costs

| Model | Answers | Cost, core-hours [G] |
|---|---|---|
| Closed forms of 3.2, 3.5, 3.6, 3.7 | feasible or not | none |
| Half channel, viscoplastic, 50 cycles | thinning, life | 10 to 50 |
| Bell and jacket, nonlinear buckling with imperfection | capacity | 50 to 200 |
| Whole-engine modal and random | loads at every mount | 10 to 100 |
| Start transient, full annulus, reacting, cooled wall | side load | 50,000 and up |

Run the last only if side load is the question of the play. Otherwise take a published band and carry it through the load path.

---

## 4. Materials

Allowables: A-basis (99 % exceed, 95 % confidence) for single load path, B-basis (90/95) for redundant. A datasheet "typical" is neither. Printed metal needs its own allowables, by direction, thickness and heat treatment.

Hydrogen column: notched strength in hydrogen over helium near 24 °C at 34 to 69 MPa. Classes: above 0.97 negligible, 0.90 to 0.96 small, 0.70 to 0.89 high, 0.50 to 0.69 severe, below 0.50 extreme [P 24]. Oxygen column: lowest pressure at which a 3.2 mm rod, lit at the bottom, kept burning [P 25]. Blank means we found no value; blank is not safe.

| Metal, form, state | Values | Hydrogen | Oxygen | Use and trap |
|---|---|---|---|---|
| GRCop-42, laser powder bed, development lots | best lot 419 MPa ultimate, 218 yield, 28 %; worst lot 234 and 7 % [P 16] | | | Liners. 85 % IACS at room temperature against 75 % for GRCop-84 [P 16]. Powder lot decides ductility. GRCop-84 is little changed by a braze cycle [P 27] |
| GRCop-84, extruded | | 1.03 | | About double the creep stress of brazed AMZIRC at 500 °C [P 27] |
| NARloy-Z, solution treated and aged | 314 ultimate, 192 yield, 31 %, E 127 GPa, k 295 W/m K, α 17.2e-6/K, 9,134 kg/m³ [P 26] | 1.10 | | Shuttle liner. Loses to GRCop in creep [P 27] |
| Cu-Cr-Zr (C18150), peak aged | | | | Strong until a braze or closeout weld over-ages it; then below GRCop-84 [P 27]. Never use peak-aged data after a braze |
| Pure copper | | 1.00 | over 55 MPa | Heat sinks, hydrogen barrier flash |
| Electroformed nickel | | 0.31 | | Closeouts. Hydrogen side needs a copper barrier layer first |
| Alloy 718, forged, 982 °C solution, double aged | yield 1,144 MPa at room, 1,344 at 20 K, ultimate 1,635 at 20 K [P 28]; α 15.1e-6/K to 650 °C [P 28] | 0.46 to 0.53 solutioned at 954 °C; 0.92 at 1,038 °C | 6.9 MPa | Jackets, disks, bolts. The heat treatment, not the alloy name, sets hydrogen behaviour |
| Alloy 625, annealed | | 0.76 | 20.7 MPa | Skirts, manifolds, small tubes |
| Haynes 230, plate | yield 365, ultimate 827 [P 24]; α 14.1e-6/K to 600 °C [P 29] | 0.76 | | Hot skirts, low expansion, stable for long holds |
| Haynes 282, aged | yield 612 to 628 MPa at 760 °C [P 30] | | | Hot manifolds, turbine housings. No hydrogen value found |
| Monel K-500, aged sheet | yield 671 MPa at room, 938 at 20 K [P 31] | 0.45 at 69 MPa | over 68.9 MPa | Oxygen turbines and impellers. Never on the hydrogen side |
| A-286 | yield 847, ultimate 1,089 [P 24] | 0.97 as listed; 0.51 aged and thermally charged | | Bolts, hydrogen jackets. The source calls the 847 MPa bar solution treated, but that is an aged strength; do not claim immunity from it |
| Ti-6Al-4V, annealed; ELI for cryogenic | yield 909 to 1,006 [P 24] | 0.79 to 0.89 annealed; 0.58 aged | below 0.007 MPa | Hydrogen impellers, skirts, domes. Forbidden in oxygen |
| D6AC, tempered | design yield 1,240 to 1,650 MPa by temper [P 19] | 0.30 hard; 0.98 soft, at only 2 MPa | | Solid cases. Toughness falls as strength rises |
| 300M | not opened | | | Actuators, gear. Assume hydrogen sensitive |
| 2219-T87, 7075-T73 | 7075: yield 372 [P 24] | 7075: 0.98 | 2219: 0.2 MPa | 2219 welds, 7075 does not. Tanks and cold structure; never where metal rubs in oxygen |
| C-103 (Nb-10Hf-1Ti), printed, relieved | 411 ultimate, 335 yield [P 32, corrected] | | | Radiative skirts, silicide coated. The coating's life is the part's life |

**Correction.** Table 3 of the printed C-103 paper [32] heads the larger number "yield" and the smaller "ultimate", which cannot be. We read the headings as swapped.

**Non-metals.**
- Carbon-carbon: strength holds with temperature; expansion is near zero in plane; it oxidises. Properties differ tenfold between plies and across them. Attach with compliant or conical joints, because the metal grows away from it.
- Carbon-cloth phenolic: throat approach and exit liners. Ply angle to the flow decides char lift and pocketing. Model pyrolysis gas pressure as well as conduction.
- Silica phenolic: melts and flows; for cooler regions and backing insulation. It is not erosion resistant.
- EPDM with fibre filler: case insulation. Size by exposure time station by station, since the bore uncovers the wall progressively.
- Throat inserts: isotropic graphite or 3D or 4D carbon-carbon. Erosion is set by diffusion of H₂O, CO₂ and OH to the wall at high pressure and by reaction rate at low. **The throat first shrinks by thermal expansion, then opens** [P 33], so early pressure rises against a constant-area model.

**Oxygen rules.**
1. Threshold falls with temperature, thinness and flow; the table is for thick, cold, still. At 40 to 60 MPa and 800 K no public threshold was found. Say "unknown", and design with margin in more than one variable.
2. Particles above about 30 m/s hitting at 45 to 90° light metal; aluminium and titanium can be lit even by inert ones [P 34]. So no blind drilled ends facing the flow, no sharp thin lips, filters upstream.
3. Thin gaps feed fire. A 1 mm ring of 304 steel left bare beside copper sleeves let a test chamber made of 114 mm pipe with a 17 mm wall burn through in oxygen at 61 m/s [M 35].
4. Rubs: keep hard-to-ignite metal or silver at every possible contact, large gaps where a rub would light, and no titanium anywhere wet.

**Hydrogen rules.** The effect peaks near room temperature [P 24]. The pump at 25 K is safer than the jacket outlet at 300 K. Expander jackets sit exactly at the worst temperature. Protect with copper, gold or a tolerant weld overlay, and show it.

**Expansion pairs, room to 90 K:** Ti-6Al-4V −1.57e-3, copper −2.93e-3 [C 11 from NIST fits]; 718 −2.3e-3 to 77 K [C from P 28]. On a 100 mm radius a copper ring closes 136 µm on titanium. Every cold fit in the machine needs this sum.

---

## 5. Manufacture, only where the eye can see it

| Process | What the picture must show | Geometric limit |
|---|---|---|
| Slotted liner | square channel ends with cutter run-out radius; constant rib or constant channel, not both, as diameter changes | bifurcate when the rib exceeds about twice the channel [G] |
| Electroformed closeout | smooth, slightly nodular skin 1 to 3 mm thick, then turned bands where rings seat [G] | bond line is a structural part; section it |
| Laser wire closeout | fine circumferential bead under 1 mm pitch bridging each slot; two-metal line visible in section [P 36] | |
| Laser powder bed | layer lines, 45° self-supporting roofs, teardrop or diamond channels, machined seal faces against grey as-built skin. Best internal finish in GRCop-42 about 9 µm [P 16] | overhang 45° from vertical [P 38]; every cavity needs two ways out for powder, and the path must not dead-end |
| Blown powder | coarse weave, thicker wall | channels at least 1.5 mm; overhang 30° to 35° [P 38] |
| Tube-wall bell | hundreds of tapered tubes, round outside, braze fillets, hat bands, turnaround manifold | bend radius at least twice tube diameter [P 20] |
| Spin-formed cone or bell | helical tool track; t = t₀ sin(half angle) | |
| Filament winding | rhombic crossover pattern, band edges, polar ridge, hoop plies ending in steps | angle from sin α = r₀/R |
| Welds | electron beam: narrow, flat, fine ripple. Arc: wider crown, chevron ripple, heat-tint bands. Both sit on thickened lands | |

- The Shuttle chamber used channels to area ratio 5 and tubes from 5 to 77.5 [P 20]. Mixed construction is normal.
- Powder escape is a design gate for grown engines: flood-fill each internal volume from its ports with a sphere of 5 to 10 times the largest particle [G]; flag anything unreached.
- Roughness is also physics. Colebrook friction and the matching heat-transfer rise belong in the cooling model with the same value the shader uses.
- For solids, draw liners, joints, inhibitors and propellant shape as published. State nothing on how energetic material is formed.

---

## 6. Definition: from picture to part

- Every functional gap gets a dimension chain, a distribution for each link, and a Monte Carlo result. Worked wear ring, 0.100 mm nominal, seven links: worst case leaves 0.017 mm, root-sum-square claims 0.067, Monte Carlo puts the 1-in-740 case at 0.049 and the mean at 0.087 [C 12; tolerances G]. **Root-sum-square is optimistic whenever a link has one sign only**, as runout and misalignment do.
- Add the physics links: thermal shrink, centrifugal growth ρω²r³/E × shape factor, pressure dilation, bearing play, rotor whirl. Hot running gap is the answer; cold drawing gap is an input.
- Datums: the rotor axis is defined by the bearing journals, not by centres. Chamber datum is the injector face and throat axis; thrust vector error follows from throat position and lip squareness.
- Tolerance by function: profile 0.1 to 0.25 mm on hot-gas walls, 0.05 on channel depth, total runout 0.01 to 0.02 on seal lands, position at maximum material on bolt circles [G].
- Fits: H7/g6 sliding, H7/p6 light press, thermal shrink for impellers and disks, chosen so contact pressure survives at overspeed and at both temperature extremes.
- Finish: seal faces Ra 0.1 to 0.4 µm, journals 0.2 to 0.4, coolant channel milled 0.8 to 1.6, printed 5 to 15 [G].
- Threads: rolled UNJ or MJ with controlled root radius, class 3 for aerospace [P 21]; engagement 1 to 1.5 D in steel, 2 D with inserts in aluminium [G]. Draw the helix, runout and chamfer when closer than 0.05 mm per pixel; below that, a normal map.
- Lockwire runs so that loosening tightens it, twisted, between pairs. Wrong hand is visible to every mechanic. In fluid cavities use deformed-thread, cup-washer or tab locks, because a broken wire end is debris.
- Every part record: name, count, material and state, mass, finish, process, tolerance class, margin and case, source of allowable, hash of the geometry it was computed on. Sum the masses and compare with a published engine of the same thrust. Over 20 % off either way, find the reason.

---

## 7. Assembly planning

- Work by disassembly: removal reversed is assembly, when no part deforms permanently.
- **Blocking graph.** For direction d, draw i → j when sweeping i along d hits j. A sink can leave. A strongly connected component must leave together or needs another direction. Contacts split the direction sphere into cells with one graph each. Sources: the candidate directions are contact normals, symmetry axes and thread axes.
- Then test real paths, not infinitesimal ones. Physics-based search solves 80-part assemblies in several minutes and handles screws [P 39]; a later planner adds gravity stability and held parts [P 40]. Use rigid-body search only on what straight sweeps leave blocked.
- Scale by structure: solve subassemblies, then stack them; solve one member of each symmetric set, and prove symmetry by hash. Bounding-volume tree for broad phase, exact distance for narrow. 10,000 parts with 20 neighbours each is 200,000 pair tests a pass, minutes on one machine [G].
- **Proof for 100 % means** a table with, for every part: direction or path, minimum clearance, tool, tool swing or stroke, holding method, predecessor list, result. Declared interference fits are listed with their overlap. Publish the blocked list. "Shown apart" is not "comes apart".
- Tool envelopes are solids: socket plus extension plus ratchet head swept 30° or more, tensioner over the stud, orbital weld head round a tube (clear radius about 40 mm [G]), a gloved hand.
- One-way steps: braze, weld, electroform, diffusion bond, staking. The reverse animation must stop at a cut line there, and say so.
- Order that real engines obey: furnace steps before final machining; proof and leak check after each closure; rotor stacked, balanced, unstacked, restacked to marks; bearing shims measured, not assumed; turbopumps go on after chamber and gimbal; harness and small lines last.

---

## 8. Geometry

| Kernel | Use for | Breaks when |
|---|---|---|
| B-rep with a feature graph | turned and milled parts, STEP, tolerances | fillet chains, near-tangent Booleans, topological names after an edit |
| Implicit (signed distance, function representation) | grown bodies, lattices, blends, wear, burn-back | blends stop being true distance, so sphere tracing oversteps: divide by the Lipschitz bound |
| Swept or procedural | tubes, windings, threads, weld beads, channels | curvature radius below profile radius self-intersects |

- One parameter file drives CAD, mesh for physics and mesh for the page. If a hand edits any output, the next change loses it.
- **Contouring.** Marching cubes chamfers every sharp edge. Dual contouring places one vertex per cell from edge crossings and exact normals by minimising a quadratic error, and keeps edges and corners [P 41]. Use exact gradients, truncate small singular values, clamp the vertex to its cell, and switch to a manifold variant where two sheets share a cell. Cell size at most a third of the smallest feature, so refine by octree near channels.
- **Section caps.** Stencil-parity caps lie when solids overlap or leak. Intersect each solid with the plane, triangulate its own polygons with holes, or evaluate the implicit on the plane. Colour by material. Channels, bond lines, bead cross-sections and thread profiles must appear in the cap because they exist in the solid.
- Gates, run on every build: each edge shared by exactly two faces; no degenerate triangles; signed volume equals CAD volume within 0.1 %; no undeclared overlap; each fluid volume closed except at its ports; mass and centroid logged.
- Facets: a 1.8 m ring at 1 mm a pixel needs 95 segments for half-pixel sagitta, a 12 mm bolt at 0.05 mm a pixel needs 35 [C optics 5]. Silhouette and highlight have different needs: carry analytic normals, or highlights crawl at segment boundaries.
- Micro-geometry that sells scale: turned feed lines, cusp height f²/8R on milled walls, edge breaks 0.2 to 0.5 mm, weld start-stop, witness marks, part numbers without a maker's name. An edge with zero radius never catches light and reads as plastic.
- Ship generators for repeated parts: one bolt, 3,000 transforms; a tube wall is one spline law.

---

## 9. Reduced models for the page

- **Name what the hand changes**, then sample only that space. Two or three inputs: tables or Gaussian process. A shape or a curve as input: operator network. Time response: linear state space from balanced truncation or DMD.
- POD plus Gaussian processes on the coefficients is the default for smooth fields. Moving shocks and flame fronts defeat linear subspaces: singular values fall slowly and the picture shows ghost shocks. Align snapshots to the shock, or store front position plus fields in front-fixed coordinates.
- DMD for limit cycles and acoustic modes; check that its eigenvalues lie on the unit circle to the decay you believe.
- Gaussian process: Matérn 5/2, one length scale per input, nugget from grid error. Exact solve at 2,700 points takes 58 MB and about 7 billion operations; at 100,000 it takes 80 GB [C 17], so go sparse or local. Multi-fidelity: cheap solver plus a second process on the difference; worth it only if the correlation exceeds about 0.9 [G].
- DeepONet [43] and Fourier neural operators [44]: use when at least about 1,000 solved cases exist [G] and geometry varies as a function. The Fourier form wants regular grids. Neither conserves mass: project, or show the residual.
- **Bands.** Leave out whole geometries, not random points. Split conformal: with 19 held-out cases you can state 95 %, with 99 you can state 99 % [C 18]. The cover is on average over cases like those held out, not at this point [method P 42]. Say so beside the value.
- Print each live value as value ± band, unit, source mark. Outside the sampled hull (Mahalanobis distance beyond the largest training value) grey it out and stop the control.
- Budget: 7 MiB is 5.5 MB of binary behind base64. Sixteen modes at 256 × 128 with four fields in 16 bit is 4.2 MB [C 16]. Quantise each mode to 8 bits with its own scale, order by energy, deflate, and unpack in a worker.
- In the shipped page a self-test replays ten saved solver cases and reports the worst error.

---

## 10. Light

### 10.1 Metal

Normal-incidence reflectance from measured n and k [data 48], linear RGB [C optics 1]:

| | Copper | Nickel | Iron | Chromium | Titanium |
|---|---|---|---|---|---|
| R | 0.93 | 0.70 | 0.53 | 0.55 | 0.62 |
| G | 0.63 | 0.64 | 0.51 | 0.56 | 0.58 |
| B | 0.52 | 0.56 | 0.49 | 0.55 | 0.54 |

Alloys differ: use nickel for 718 as a first guess and say so. These are pure, clean, room-temperature metals.

- Microfacet GGX with height-correlated masking, conductor Fresnel, multiple-scattering energy return. Without the last, rough metal loses light and looks like grey paint.
- Roughness α comes from slope, α ≈ √2 × rms slope, not from Ra. Two surfaces with one Ra can look nothing alike. Turned and milled faces: anisotropic, α along the lay 0.05 to 0.15, across it 0.2 to 0.5 [G], tangent field taken from the tool path. Blasted, printed and cast skins: isotropic 0.4 to 0.7 [G].
- Filter: as the camera backs off, fold normal-map variance into α, or bolts sparkle.
- **Heat tint is an instrument.** Thickness from parabolic growth x² = ∫k₀e^(−Q/RT)dt, using the solved wall temperature and hold time, then thin-film interference integrated over at least 40 wavelengths. Calculated 8-bit colours, normal view [C optics 2; bulk oxide constants for a thermal film are a guess]:

| nm | TiO₂ on titanium | Cu₂O on copper | Fe₂O₃ on iron |
|---|---|---|---|
| 0 | 206 200 194 | 247 207 191 | 192 190 186 |
| 20 | 179 155 98 | 235 157 102 | 109 104 126 |
| 30 | 149 98 35 | 221 114 68 | 19 99 136 |
| 40 | 96 50 132 | 204 112 129 | 96 135 151 |
| 50 | 51 112 183 | 204 153 172 | 154 161 159 |
| 80 | 183 203 203 | 235 211 204 | 203 165 148 |
| 120 | 221 184 75 | 246 201 85 | 91 136 155 |

- Straw means thinner and cooler than blue. A painted rainbow running the wrong way is caught at once. Steels carry mixed oxides and nickel alloys chromia, so fit those two against photographs. Above roughly 100 to 200 nm films scatter and go matt [G].
- Copper inside a fired hydrogen or methane chamber is reduced and dull pink to brown, with streaks behind injector elements. Bright copper is an unfired part. Carbon-carbon is black with weave sheen; char is black, rough and cracked along plies.

### 10.2 Hot things and gas

Luminance of a black surface, cd/m² [C optics 3]: 1,100 K 23; 1,300 K 650; 1,500 K 7,800; 1,800 K 120,000; 2,320 K 2.6 million; 3,000 K 30 million. Sunlit white paper is 25,500. **So a nickel skirt at 1,100 K is ten stops below sunlit paper: invisible by day.** A carbon skirt at 2,000 K is four stops above it. Decide time of day and exposure first; they decide what glows.

- Radiative transfer along each ray: dI_λ/ds = κ_λ(I_b,λ(T) − I_λ) + scattering. Emission and absorption from one κ. Emission alone makes thick gas infinitely bright.
- Build κ offline line by line from HITEMP, reduce to correlated-k or narrow bands, then bake emission and absorption in display primaries as tables over (T, p, x). March in the page.
- **What is visible.** CO₂ (2.7 and 4.3 µm [P 52]), H₂O and CO radiate in the infrared: draw them only in a labelled infrared view. The eye sees: the blue continuum of hydrogen flames, 250 to 600 nm, flat maximum near 440, whose origin is still argued [P 50]; CH* at 431 to 436 nm [P 50, 51]; a broad CO₂* continuum near 450 in methane flames [P 51]; C₂ Swan bands near 516 [G]; soot as a grey body when rich; sodium and calcium lines from contamination. OH* at 306 to 310 nm is ultraviolet: false colour, labelled. Above about 2,700 K OH* is thermal rather than chemical [P 51], so it marks temperature, not reaction.
- Methane at full mixture ratio is pale blue-violet with bright shock disks; film cooling and turbine exhaust make orange soot edges.
- Shock disks brighten because T and p both jump. If the solver has them, they appear without art. Afterburning with air adds a second, softer layer; include it at sea level, drop it in vacuum.
- **Solid plumes** glow by alumina. Liquid alumina: log₁₀k = −2.19 + 0.089λ^0.95 − 0.00056(3200 − T)λ^−0.45, λ in µm [P 49]. At 0.55 µm half the light is absorbed in 4 µm at 3,200 K and 16 µm at 2,400 K [C optics 4]. So large hot droplets in the core shine, and fine frozen smoke mostly scatters: bright white core, white sunlit cloud. Needs size classes, particle temperature lag, freezing near 2,320 K, and multiple scattering. AlO bands mark burning metal at 2,800 to 3,200 K in one open-air study [M 53]. Published k varies widely with purity; carry a factor of 3 either way [G].
- One exposure for the whole frame, stated. No bloom except the measured or computed glare of a lens at that luminance. A second exposure is a separate, labelled frame.

### 10.3 Real time

- WebGPU default limits: 128 MiB per storage binding, 256 MiB per buffer, 2D textures 8,192, 3D 2,048, 256 invocations per workgroup (4,096 and 128 in compatibility mode) [P 45]. Ask for more, run without. No mesh shaders and no 64-bit atomics to rely on: pack depth and identity in 32 bits or use two passes.
- Clustered detail: 128-triangle clusters, grouped, simplified with shared borders locked, chosen by projected error under a pixel, two-pass occlusion [P 46]. Target one triangle per four pixels: 920,000 at 1440p, 320,000 on a phone at two-thirds scale [C optics 5].
- WebGL2 path: instancing, vertex texture fetch, prebuilt discrete levels. Test it as the main path on one phone.
- Transparency: weighted blended order-independent [P 47] for thin haze only; it cannot keep the order of two opaque-ish layers. Ghosted casings: depth-peel two to four layers, or cut the casing instead.
- Volume: half resolution, blue-noise jitter, temporal reuse, composite with depth-aware upsampling. Step no longer than a third of the shock thickness on screen, or disks shimmer.
- Temporal stability: motion vectors for exploding parts, history rejected on cut-plane edges. Record ten seconds of slow orbit and difference consecutive frames; thin tubes and bolts fail first.
- Phone: cap pixel ratio near 1.5, 16-bit float textures (32-bit filtering is optional), total graphics memory under about 300 MB [G], 30 frames a second after ten minutes warm.
- An agent that can see grades pictures beside a photograph: wide, 5 cm close, section, night, phone.

---

## 11. Teaching by the hand

- One object, one instruction, one variable under the finger. The instruction is a verb and a noun: "Open the gap." Consequence in the physics within 100 ms, on the part itself, not in a readout across the screen.
- Prediction before reveal: ask for a mark on the machine ("where will it be hottest?"), hold it on screen, then run. Score the distance.
- Choose questions whose right answer surprises a specialist, or whose usual answer is wrong. Show the misconception's own prediction beside the result.
- Order: feel it, see it fail, get the equation. Each number opens to equation, inputs, source, band and measured counterpart.
- No panel of sliders. If two variables matter, let the second appear when the first has been understood.
- Magnify honestly: print the factor on every exaggerated displacement, gap or slowed clock.

---

## 12. Running the play

- **Critical path first.** Contract → coupled sizing → geometry generator → page skeleton → one solved field in it → everything else. With 5 % of the work serial, 8 agents give 5.9 times [C 23]: shorten the serial part first.
- **Your own computer is small**: 4 processors, 16 GB, 100 GB; about 136 core-hours in 34 hours. Sums, characteristics, 40,000-cell flow, parts and page fit. Rent the rest in hour one, after one timed run of each kind.
- **A line of arithmetic before every run**: cells × steps × time per cell-step, against its share of the money. Over it, coarsen or drop cases first.
- Rented machines: 1 to 2 GB per million cells, implicit [G]; direct matrix solves need far more. Bring home integrals, cut planes and page frames, not fields. Copy results every 30 minutes, renew the lease from the job, stop the machine when it ends.
- Prove a packaged solver on a lid-driven cavity turned three ways. The conda-forge OpenFOAM 2412 (h946d6a9_1) gave wrong wall friction in any flow with a z direction [M, our own test].
- **One parameter file**: SI units, symbol, value, range, source mark, owner. Canonical JSON, sorted keys, SHA-256. Every result, mesh and picture carries that hash. A loader refuses a mismatch. Changes go through the owner and bump the hash; dependents rerun by dependency, not by memory.
- **Disjoint files.** Each agent owns a directory and the interfaces it exports. No two agents edit one file.
- **Cheap discriminating test first.** Rank tests by (chance it kills the idea × work it would save) / cost. Hand sum, then 1D, then a coarse 2D, then the expensive run. Time one of each before launching a batch.
- **Independent checker** has not seen the derivation, uses another method, and writes its number before reading yours. Agreement within the stated band, or stop.
- **Forecasts.** Commit value, band and hash; only then does the keeper open the source. Never tune after opening. Report every miss, largest first.
- **Stopping rules.** Stop refining when grid error is a third of the band that decides. Stop searching when the best of the last 10 % of samples gains less than solver noise. After two failures of one kind, change the method, not the setting. A dead end with its reason is a result.
- **Publish a small whole version in the first third**: true shape, one solved field, one action, its largest error.
- `records.json`, one row per gate: name, value, unit, band, method, command, commit, parameter hash, source, date, status (met, missed, not tested). `ports.json`, one row per interface: name, type, frame, geometry, state variables with units and allowed range, tolerance, mating constraint, owner. Test it with an agent new to the work: change one value, run one command, get a rebuilt, rechecked machine.
- Keep the failed branches, one line each: idea, test, number, why it died. The graph of routes is drawn from them.

---

## 13. Where each engine deserves its effort

| Engine | Spend on | The trap particular to it |
|---|---|---|
| Full-flow methane | two shafts closed with band on turbine temperature; oxygen-side metal; no inter-fluid seal | hot oxygen data do not exist in public at this pressure: say so |
| Grown one-piece chamber | manifold flow split, roughness, powder escape, printed allowables by direction | smooth-wall friction flatters both cooling and pressure drop |
| Linear aerospike | flat panel bending under chamber pressure, cell-to-cell joints, end losses | round-chamber hoop sums do not apply to flat walls |
| Annular aerospike | centre-body support, throat gap stack-up, thermal growth of a large ring | 0.1 mm on a 7 mm gap is 1.4 % of local flow [C]: a thrust-vector error |
| Rotating detonation | peak heat flux and pressure cycling at kilohertz: high-cycle fatigue of the wall | averaging the wave hides the load that breaks it |
| Mach 5 precooled | thin-tube creep, header stress, frost, leak rate per joint times tens of thousands | one tube's life is not the bundle's: use weakest-link statistics |
| Solid motor | case, joint rotation, insulation exposure time, throat erosion, two-phase loss | joint gap opens dynamically at start; static fit proves nothing |
| Dual bell | side load at the jump both ways, inflection hoop stiffness, wall heat behind the kink | the jump up and the jump down happen at different heights |
| Upper-stage expander | wall heat pickup, start on stored wall heat, hydrogen at room-temperature walls, foil or ball bearing choice | clearance loss on tiny turbines is larger than any cycle gain |

---

## 14. Symptom, likely cause, first check

| Symptom | Likely cause | First check |
|---|---|---|
| Pump efficiency above 85 % at N_s 700 | leakage and disk friction left out | add seal flow and ½C_mρω³r⁵ |
| Impeller head 15 % high | no slip factor | Wiesner σ |
| Speed limited by suction at every design | no boost pump; low tank pressure | NPSH budget with line loss |
| Methane inducer looks superb | hydrogen TSH applied to methane | head per unit B |
| CFD head breakdown far too early in hydrogen | isothermal cavitation model | energy equation on? |
| Unexplained 1.1 to 1.25 N line | rotating cavitation | phase between two inlet sensors |
| Low-frequency inlet surge with it | compliance and mass-flow gain | lumped feed-line model |
| Rotor unstable at double its first critical | WFR near ½ in smooth seals | swirl ratio at seal inlet |
| Log decrement falls as power rises | k_xy grows with Δp and torque | δ against N with Δp(N) |
| Critical moves between builds | seal clearance, bearing preload | double-clearance run |
| Synchronous vibration grows with time | thermal bow, shifted stack, rub | pilot fits at temperature |
| Axial thrust reverses at throttle | cavity swirl and exit pressure changed | thrust band at five powers |
| Balance piston chatters | cavity gas lag | axial mode and phase |
| Blade crack with a clean Campbell plot | (f_rc − N) or stator potential field missing | add both lines, then SAFE |
| Turbine power short by 5 % | tip gap at temperature, moisture, leakage | hot running clearance |
| Turbine work right, exit temperature wrong | ideal gas used near dew or critical point | real-gas enthalpy |
| Purge gas use enormous | barrier clearance hot, not cold | ring gap at full power |
| Liner life millions of cycles | elastic stress or no shutdown | strain range over whole cycle |
| No ratcheting in 30 cycles | linear kinematic hardening | swap to Chaboche |
| Ratchet far too fast | single Armstrong-Frederick term | recovery constant against test |
| Hot spot under one injector element | mixture streak or roughness | local film and h_g map |
| Copper margin good, jacket fails | thermal mismatch load omitted | generalised plane strain |
| Buckling margin huge | γ = 1 | section 3.5 table |
| Bell fine at altitude, crushed at sea level | external pressure and separation | lip ovalling mode |
| Side load zero | axisymmetric or symmetric run | full annulus, seeded |
| Side load half the test value | adiabatic wall | cooled wall temperature |
| Actuator load small | static load, no dynamic factor | bell rocking mode |
| Flange leaks only on second firing | bolt relaxation or yielding | preload after first cycle |
| Gapping appears at chill | bolt and flange expansion pair | preload at each case |
| Wound case bursts at dome | hoop over-strong, boss bending | failure order, Y-joint model |
| Wound pattern looks flat | constant thickness dome | cos α rule |
| Oxygen part "safe" by alloy name | threshold at wrong section and temperature | rod data limits |
| Alloy 718 passes in hydrogen | wrong solution treatment | 954 or 982 against 1,038 °C data |
| Closeout peels | nickel in contact with hydrogen; bond line ignored | copper flash, bond stress |
| Printed channel starved | trapped powder, roof sag | flood-fill; print-angle map |
| Pressure drop double | smooth-wall friction | Colebrook with measured finish |
| Mass 30 % under real engines | no lines, valves, harness, brackets | mass roll-up by class |
| Thrust off by a constant share | unit or reference pressure mix | hand check c* and C_F |
| Residual flat, answer drifts | steady solver on unsteady flow | integral quantities over time |
| Grid index small, answers disagree | not in asymptotic range | three grids, observed order |
| Live value jumps under the finger | table edge or mode switch | hull test, continuity test |
| Page value differs from solver | quantisation, stale hash | ten-case self-test |
| Section shows hollow metal | parity cap on leaky solid | edge-pair test |
| Edges look like plastic | zero-radius edges, isotropic gloss | edge break, tangent field |
| Bolts sparkle in orbit | no normal variance filtering | fold variance into α |
| Tint colours in wrong order | painted gradient | thickness from T and time |
| Plume is a glowing tube | emission without absorption | optical depth per ray |
| Skirt glows in daylight at 1,100 K | exposure cheated | luminance table |
| Solid plume looks like steam or like fire | one particle size | size classes, scattering |
| Phone fine, then stutters | heat throttling | ten-minute run |
| Disassembly works, assembly cannot | flexible or one-way step | irreversible-step list |
| Everything late, all agents busy | serial contract churn | critical path, hash log |

---

## 15. Thirty mistakes that make a specialist close the page

1. No seal package between fuel and oxidiser on one shaft.
2. Titanium or aluminium rubbing in oxygen.
3. Monel K-500 or bare electroformed nickel in warm hydrogen.
4. Equal-sized methane and oxygen pumps, or a hydrogen pump with one stage and low speed.
5. Impeller blades leaning the wrong way for the drawn rotation; turbine and pump turning against each other on one shaft.
6. Bearings with no coolant path, or a shaft with nothing taking axial thrust.
7. Impellers floating on a plain shaft: no pilot, no torque path, no nut.
8. Critical speeds quoted without seal stiffness or damping.
9. "Margin of safety 1.4" with no case, mode or allowable.
10. Elastic stress on a wall that yields every firing.
11. Life of a liner given without a shutdown transient.
12. Typical properties used as allowables; wrought data on a printed part.
13. An alloy named without temper or heat treatment.
14. Classical buckling load with no knockdown.
15. A bell that separates smoothly all round and pushes nowhere.
16. Rigid bolted joint between a cooled jacket and a red-hot skirt.
17. Wall thickness drawn ten times too thick because it did not render; no note.
18. Coolant channels that do not turn, bifurcate or reach a manifold.
19. Manifold of constant area all the way round.
20. Printed part with sealed internal voids or no machined seal faces.
21. Wound case with uniform dome and no polar ridge.
22. Bolts no tool can reach; lockwire that loosens.
23. "Every part comes apart" with parts passing through each other.
24. Blue paint for hydrogen, orange paint for methane, a stock flame texture.
25. OH* or CO₂ drawn as visible light without saying false colour.
26. Mach disks in the wrong place for the pressure ratio, or fixed while altitude changes.
27. Two exposures in one frame.
28. Measured and calculated values printed alike; no band on a live number.
29. A result computed on an older geometry.
30. A claim of "first" or "best" without the named rival, metric and equal constraints.

---

## 16. Sealed tests the keeper can hold

The lead sees geometry and operating conditions only. One isolated keeper opens the result after the forecast is hashed.
- Liner life: cycles to failure of each cooled cylinder, Table I of [17]. Forecast the ranking and life within a factor of 2.
- Seal dynamics: direct stiffness and damping of labyrinth, damping and smooth seals, Table 2 of [7]; inputs are its Table 1. Section 2 already gives the leakage and whirl ratios, so those two are spent.
- Side load: measured bands and pulsation frequency in [22]. The effect of wall cooling is told in 3.8; the values are not.
- Throat history: size and timing of erosion in [33]. Section 4 tells the order of events only.
- Panel fatigue: cycles for cooled copper panels in the 2025 DLR thesis ([record](https://elib.dlr.de/213982/)). We opened the record, not the thesis, so check first that it tabulates what is needed.

## 17. What we could not check

- API 617 and 684 did not open: any log decrement or amplification limit quoted from them is a guess here.
- NASA's bearing criteria (SP-8048) and solid nozzle criteria (SP-8115) opened as page images; no numbers were taken.
- No public ignition thresholds found for oxygen at 40 to 60 MPa and 800 K. No hydrogen value found for Haynes 282 or 300M.
- Oxide optical constants are for bulk crystals; tint colours need comparison with real coupons.
- No values for carbon phenolic, silica phenolic, EPDM, graphite or carbon-carbon were verified. The lead must source them before any thermal claim.

## 18. Sources, all opened for this handbook

NASA report numbers open as `https://ntrs.nasa.gov/api/citations/NUMBER/downloads/NUMBER.pdf`.
1 Turbopump systems, SP-8107, 19750012398. 2 Centrifugal pumps, SP-8109, 19740020848. 3 Inducers, SP-8052, 19710025474. 4 Fastrac cavitation, 20000067660. 5 Turbines, SP-8110, 19740026132. 6 Shaft seals, SP-8121, 19780022641. 7 Damping seals, 19850018583. 9 Shuttle pump rotordynamics, 19760009087. 11 Shuttle bearing tests, 20100023061. 12 Hybrid hydrostatic bearing, 19860022177. 13 Foil bearings, 19940019942. 14 Shafts and couplings, SP-8101, 19740006328. 15 Engine structural requirements, 20060007807. 16 GRCop-42, 20190030433. 17 Cylindrical chamber fatigue, 19770024295. 18 Simplified life method, 19820013379. 19 Solid motor cases, SP-8025, 19700020430. 20 Nozzles, SP-8120, 19770009165. 21 Fastener manual, RP-1228, 19900009424. 22 Cooled-nozzle side load, 20080033098. 23 Side-load structural model, 20070031864. 24 Hydrogen embrittlement, 20160005654. 25 Oxygen safety standard, 19960021046. 26 Copper alloy properties, 19750021165. 27 GRCop-84 comparison, 20070026245. 33 Eroding graphite nozzle, 20170005288. 34 Oxygen compatibility guide, 20070016582. 35 Flowing-oxygen fire, 20010067281. 38 Blown-powder nozzles, 20190030432. 52 Infrared radiation handbook, 19730019075.

Others:

- 8 [Pump rotordynamics guide](https://rotorlab.tamu.edu/me459/y%20support%20material/2018%20TPS%20End%20User%20guide%20to%20Pump%20RDs%20MARSCHER.pdf)
- 10 [Engine evaluation and test requirements](https://aerospace.org/sites/default/files/2025-04/TR-RS-2023-00026%20-%20Evaluation%20and%20Test%20Requirements%20for%20Liquid%20Rocket%20Engines.pdf)
- 28 [718](https://www.specialmetals.com/documents/technical-bulletins/inconel/inconel-alloy-718.pdf)
- 29 [Haynes 230](https://haynesintl.com/wp-content/uploads/2024/08/230-brochure.pdf)
- 30 [Haynes 282](https://haynesintl.com/wp-content/uploads/2024/08/282-brochure.pdf)
- 31 [K-500](https://www.specialmetals.com/documents/technical-bulletins/monel-alloy-k-500.pdf)
- 32 [Printed C-103](https://ntrs.nasa.gov/api/citations/20205003679/downloads/AM_C103_%28AIAA%29_26May2020.pdf)
- 36 [Channel wall nozzles](https://ntrs.nasa.gov/api/citations/20205002297/downloads/Gradl_Protz_CWN_Manufacturing_Acta-Astronautica_May2020.pdf)
- 37 [Cylinder buckling, SP-8007](https://ntrs.nasa.gov/api/citations/20205011530/downloads/20205011530%20Rev%202FINALa%201-2023.pdf)
- 39 [Assembly by disassembly](https://arxiv.org/pdf/2211.03977)
- 40 [ASAP](https://arxiv.org/pdf/2309.16909)
- 41 [Dual contouring](https://www.cs.rice.edu/~jwarren/papers/dualcontour.pdf)
- 42 [Conformal prediction](https://arxiv.org/pdf/2107.07511)
- 43 [DeepONet](https://arxiv.org/pdf/1910.03193)
- 44 [Fourier operator](https://arxiv.org/pdf/2010.08895)
- 45 [WebGPU](https://www.w3.org/TR/webgpu/)
- 46 [Nanite](https://advances.realtimerendering.com/s2021/Karis_Nanite_SIGGRAPH_Advances_2021_final.pdf)
- 47 [Blended transparency](https://jcgt.org/published/0002/02/09/paper.pdf)
- 48 [Refractive index database](https://cdn.jsdelivr.net/gh/polyanskiy/refractiveindex.info-database@main/database/data/main/Cu/nk/Johnson.yml)
- 49 [Alumina plume radiation](https://www.mdpi.com/2226-4310/12/8/743/pdf)
- 50 [Hydrogen flame radiation](https://www.epc.ed.tum.de/fileadmin/w00cgc/td/Forschung/Dissertationen/fiala15.pdf)
- 51 [Methane flame imaging](https://elib.dlr.de/191714/1/Martin2022_Aerospace_BKN_LOXCNG_TCD.pdf)
- 53 [Burning aluminium spectra](https://www.osti.gov/servlets/purl/1315686)
- 54 [NIST fluids](https://webbook.nist.gov/chemistry/fluid/)
- 56 [NASA-STD-5012C, engine strength and life](https://standards.nasa.gov/sites/default/files/standards/NASA/C/1/Final-NASA-STD-5012C-11-20-2026-Change-1-Version.pdf)
- 57 [NASA-STD-5020B, threaded fasteners](https://standards.nasa.gov/standard/NASA/NASA-STD-5020)
- 58 [NASA-STD-5001B, structural factors](https://standards.nasa.gov/standard/NASA/NASA-STD-5001)
- 59 [NASA-STD-5019A, fracture control](https://standards.nasa.gov/standard/NASA/NASA-STD-5019)
- 55 [NIST cryogenic materials](https://trc.nist.gov/cryogenics/materials/OFHC%20Copper/OFHC_Copper_rev1.htm)
