# Dual bell: the nozzle that jumps

Technical brief for the lead. One fixed bell with a corner in its wall. Low down, the exhaust lets go at the corner and fills the small bell. Higher up it jumps to the lip and fills the large one. Nothing moves. Everything invented here is **calculated, never built**. No engine maker or agency has approved this work.

Outside this brief: propellant recipes, ignition, test-stand or firing procedure, build instructions, guidance, anything about a target. The propellant is a name with published constants.

**Marks.** [M] measured, read in the linked paper. [P] published, link opened while writing. [C] calculated here, script named, in `sums/`. [G] guessed. An unmarked number is a requirement or a definition. **NPR** is chamber stagnation pressure over ambient static pressure. `Rt` is throat radius, `eps` area ratio, `Lb` base length from the throat, `Le` extension length, `L' = Le/(Lb + Le)`, `alpha` the wall turn at the inflection ("kink"), `NPR_tr` the up-jump, `NPR_re` the return jump, hysteresis `H = (NPR_tr - NPR_re)/NPR_tr`.

**Sources, all opened.**

| Short name | What it gives | Link |
|---|---|---|
| DLR-07 | cold axisymmetric nozzle: geometry, ramp rates | https://elib.dlr.de/63529/1/EUCASS2007_167_N%C3%BCrnberger-G%C3%A9nin.pdf |
| DLR-11i | planar nozzle, five kink shapes | https://elib.dlr.de/70896/1/jpc_inflection-geo.pdf |
| DLR-11h | wall heat, planar and axisymmetric | https://elib.dlr.de/70895/1/jpc_heat-flux.pdf |
| DLR-12 | design limits, flight extensions, payload | https://elib.dlr.de/77678/1/ICMAR-2012-Ralf-Stark.pdf |
| TUR-22 | flight optimum, film control, launcher table | https://iris.polito.it/bitstream/11583/2948812/2/preprint.pdf |
| DDES-20, DDES-21 | detached-eddy run of the DLR nozzle | https://arxiv.org/pdf/2005.00037 and https://iris.polito.it/bitstream/11583/2979812/1/s10494-021-00243-4.pdf |
| ROC-94 | Rocketdyne cold tests, four extension shapes | https://ntrs.nasa.gov/api/citations/19940018584/downloads/19940018584.pdf |
| NASA-13 | flight-test case, readiness level | https://ntrs.nasa.gov/api/citations/20130014511/downloads/20130014511.pdf |
| OST-04 | side load and aeroelastic coupling | https://www.mech.kth.se/thesis/2004/phd/phd_2004_jan_ostlund.pdf |
| SP-8007 | shell buckling, 2020 revision | https://ntrs.nasa.gov/api/citations/20205011530/downloads/20205011530%20Rev%202FINALa%201-2023.pdf |
| H230 | sheet and plate properties | https://haynesintl.com/en/alloys/alloy-portfolio/high-temperature-alloys/haynes-230/ |
| TAN | thrust augmentation inside the bell | https://archive.org/stream/DTIC_ADA454615/DTIC_ADA454615_djvu.txt |

**You do not open** DLR-12 figures 3 to 5, DLR-07 results, ROC-94 figures 7 and 8, DLR-11h figures 14 and 15. **Those four links mix open and sealed pages: do not follow them.** In the first 20 minutes the keeper cuts the sealed pages out and hands you the rest (section 11).

## 1. What is still open, and what you will add

Cold models have jumped cleanly since the 1990s [P, ROC-94]. Subscale hot firings were stable at every film flow tried [P, abstract, https://elib.dlr.de/192629/]. In 2013 NASA put readiness near level 3, never tested in a relevant flight environment [P, NASA-13]. Six things are not settled. They are your work, in this order.

1. **Is it worth 150 kg or 1,500 kg?** On one launcher, one group reports +145 and +240 kg of payload for two extensions [P, DLR-12]. Another reports +1,457 to +1,556 kg [P, TUR-22]. Find which assumption carries the gap (section 6).
2. **Which angle did the reference nozzle have?** DLR-07 and both DDES papers say 9 degrees. Later DLR papers give 7.2 for the contour named DB1. A constant-pressure extension of the published length reaches the published 27.1:1 at 7.2 degrees (we get 27.3) and 30.7:1 at 9 [C, `dlr.py`]. **Build at 7.2.** Repeat the check first.
3. **Can the jump be predicted before the answer is seen?** Forecast NPR up and down, duration, peak side force and heat for twelve cold contours and one independent family, hashed first.
4. **Can a kink be shaped so the sneak dies?** Before the jump, the separation line creeps through a short stretch past the kink where viscosity leaves the pressure still falling. That creep is where the bell is shaken. Remove it without paying in thrust.
5. **How long does flight dwell there?** A test-stand ramp crosses the creep fast; a climbing rocket takes 5 to 8 s at 200 m/s [C, section 4.3]. No paper we opened scores a contour by seconds of creep times side force. Do that.
6. **Does the hot wall move the kink?** By our sum the thermal growth of the skin turns the wall outward by 1 to 2 degrees near the flange, worth roughly 10 % of NPR_tr (section 7.3). No paper we opened corrects for it. Confirm or kill this in the first six hours.

**The surprise a visitor should leave with:** when the engine jumps to its big bell, thrust first *falls*, by about a fifth. And coming back down, it does not jump back at the same height.

## 2. Identity: three nozzles, one method

### 2.1 Nozzle A, cold: the DLR family (validation, sealed answers)

| | DB1 | DB2 | DB3 | State |
|---|---|---|---|---|
| Gas | dry nitrogen, gamma 1.4 | same | same | [P, DLR-07] |
| Rt | 10 mm | 10 mm | 10 mm | [P] |
| Lb / Rt | 6.2 | 6.2 | 5.2 | [P, DLR-12] |
| eps at kink | 11.3 | 11.3 | 9.4 if the same ideal contour is cut shorter: **ask the keeper** | [P], [P], [C] |
| alpha | 7.2 deg | 5 deg | 7.2 deg | [P, DLR-12] |
| Wall Mach at kink | 3.71 | 3.71 | 3.53 | [C] |
| Extension wall Mach; p/p0 | 4.25; 0.00476 | 4.07; 0.00599 | from your code | [C] |
| Tested L' | 0.41, 0.49, 0.53, 0.57 | 0.39, 0.48, 0.57 | 0.30, 0.41, 0.49, 0.56, 0.61 | [P] |
| Le / Rt for those | 4.31, 5.96, 6.99, 8.22 | 3.96, 5.72, 8.22 | 2.23, 3.61, 5.00, 6.62, 8.13 | [C, `trades.py`] |
| eps at exit | 22.0, 24.8, 26.1, 27.3 | 19.7, 21.9, 23.4 | -, 18.5, 21.0, 23.1, 24.2 | [C] |

Base: truncated ideal contour of design Mach 5.85, maximum wall angle 20.4 deg, wall angle at the kink 16.1 deg [C]. Published ends for DB1 and DB2: 27.1 and 24 [P]; ours 27.3 and 23.5. Hand tool: inviscid, constant gamma, exit radius good to 1 %. Chamber pressure ramps of 0.7, 1.2, 1.7 and 2.2 bar/s into a fixed back pressure [P, DLR-07].

### 2.2 Nozzle A2, planar: the kink-shape set (open, calibration)

Throat half-height 8 mm, Lb 16.25 and Le 15 (in throat half-heights), eps 3.95 and 7.97, alpha 15 deg, design Mach 2.8, air with 5 % water at 600 to 1,000 K for the warm runs [P, DLR-11i]. Five kinks: (1) sharp edge; (2) 15 mm radius; (3) 30 mm radius; (4) edge, then 30 mm radius; (5) 30 mm radius, then edge.

| Kink | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Length of the creep region, in throat half-heights | 1 | 1 | 1.5 | 1 | 1.25 |
| NPR width of the creep | faulty model | 5.2 | 7 | 4.2 | 5.8 |

[M, DLR-11i table 3.] Model 1 had a manufacturing fault. Shape 4 is the best sound result: seed your search from it. Simulations of these nozzles put the creep region at 1.8 to 4, against 1 to 1.5 measured [P]. **RANS gets the one thing you want to optimise wrong by a factor of two.** Rank by model spread, never one closure.

### 2.3 Nozzle B, cold: the Rocketdyne family (second validation, sealed answers)

Base 16:1, Rao contour; four extensions, all to 40:1; kink at 9 Rt where the radius is 4.1 Rt; exit at 17.1 Rt [P, ROC-94].

| Extension | Conical | Rao-type | Constant pressure | Overturned (rising pressure) |
|---|---|---|---|---|
| Turn at kink | 14.5 deg | 18.5 | 22.5 | 26.5 |
| Jump | unsteady, creeping | unsteady, creeping | under 30 ms (camera limit) | under 30 ms |

[P.] The authors chose constant pressure: overturned costs thrust at altitude. One-dimensional vacuum CF at gamma 1.4: 1.678 at 16:1, 1.721 at 40:1 [C].

### 2.4 Nozzle C, hot: the machine on the page

A published gas-generator hydrogen core engine of the 1.36 MN class, with its bell cut and an extension added. Reference engine: 58.2:1, 1,359 kN and 429 s in vacuum, 3.44 m tall, 2.09 m exit, about 1,800 kg [P, https://en.wikipedia.org/wiki/Vulcain_(rocket_engine)]. Papers use 115.5 bar, mixture 7.2 in the main chamber, dump coolant entering at 30:1, turbine gas at 32.3:1 [P, DLR-12]. Throat radius from exit area 3.42 m2 and 58.2:1: **0.1368 m** [C]. From flow, c* 2,230 to 2,290 m/s and a 97 % chamber share: 0.1388 to 0.1406 m [C]. Use 0.1368, state the other, keep everything in Rt.

| | Reference bell | DLR extension 1 | DLR extension 2 | Turin optimum | **Start here** |
|---|---|---|---|---|---|
| Kink eps | none | 47.5 | 61 | 50 | 50 |
| Lb / Rt | 19 | 13.2 | 19 | 14 [G, not published] | 14.0 |
| alpha | none | 17 deg | 12.8 | 11.46 | 11.5 |
| Le / Rt | none | 12.2 | 6.0 | 65.5 % of full length | 17.0 |
| L' | none | 0.48 | 0.24 | 0.55 [C] | 0.55 |
| Exit eps, published | 61 | 147 | 92 | not stated | |
| Exit eps, ours [C] | 61 | 150 | 99 | 136 | 136 |
| Exit wall angle, ours [C] | 10.2 deg | 16.5 | 16.5 (published 9) | 6.1 | 6.1 |
| Exit diameter [C] | 2.14 m | 3.35 | 2.72 | 3.19 | 3.19 |
| Extension length, wet area [C] | none | 1.67 m, 15.0 m2 | 0.82, 6.6 | 2.33, 19.4 | 2.33, 19.4 |
| Vacuum thrust gain over reference, ours [C] | 0 | +1.9 % | +1.5 % | +3.4 % | +3.4 % |
| Same, published | 0 | +1.35 % | +2.19 % | not stated | |

Published columns [P, DLR-12, TUR-22]. **Extension 2 is not a constant-pressure contour from our base** (92:1 at 9 deg does not come out), so our two gains bracket theirs in the wrong order. The hand tool's thrust moves by up to 0.6 % with its grid. Close that first: one code, one gas, both extensions.

Design limits that DLR set for this engine: kink eps at most 50, exit eps at most 150, alpha 5 to 20 deg, total length at most 4.5 m, exit wall angle at most 20 deg, H at least 20 % so chamber-pressure swings of 10 % cannot bounce it, and a jump above 10 km or below 7 km to stay clear of transonic buffet [P, DLR-12]. Keep them. If you break one, say what it bought.

## 3. State points, station by station

Reference gas: p0 115.5 bar, rho0 5.67 kg/m3 [P, DLR-12], gamma 1.14 [P, TUR-22], 14.9 kg/kmol [G], T0 3,651 K, a0 1,524 m/s, c* 2,242 m/s [C, `stations.py`].

| Station | r, m | Mach | p, bar | T, K | u, m/s | rho u, kg/m2s |
|---|---|---|---|---|---|---|
| Throat | 0.137 | 1.00 | 66.6 | 3,412 | 1,473 | 5,152 |
| Turbine gas entry, 32.3:1, mean | 0.777 | 3.79 | 0.397 | 1,819 | 4,080 | 159 |
| Kink plane 50:1, mean | 0.967 | 4.04 | 0.233 | 1,704 | 4,206 | 103 |
| **Wall just before the kink** | 0.967 | 3.82 | 0.375 | 1,806 | 4,094 | 152 |
| **Wall after the fan, to the lip** | 0.967 to 1.594 | 4.26 | 0.145 | 1,607 | 4,310 | 70 |
| Lip plane 136:1, mean | 1.594 | 4.61 | 0.070 | 1,469 | 4,452 | 38 |

[C.] Three readings. **Wall and mean differ by 1.6 times at the kink and 2 times at the lip.** Separation or heat taken from the one-dimensional state is wrong by that much. Static temperature stays above the condensation line for water at these partial pressures, but the ground film is 300 K to 700 K: check it. 

Wall Reynolds number per metre: 2.4e6 before the kink, 1.2e6 after; boundary layer roughly 33 to 38 mm thick there by a flat-plate rule [C]. Throat Reynolds number `rho0 a0 Rt/mu0`: 1.1e7 hot [C, viscosity G] against 1.03e7 cold [P, DDES-20]. **The small cold model already runs at the flight Reynolds number.** What does not transfer is gamma, cooled wall, film and chemistry. Spend there.

## 4. Physics particular to this nozzle

The handbook owns the general nozzle, heat and turbulence rules. This is what it does not carry.

### 4.1 Two modes, one thrust book

With `CF_v(eps)` vacuum thrust coefficient, `k = p_ext/p_a` mean extension wall pressure over ambient in low mode, `A_t` throat area:

    low mode   CF = CF_v(eps_b) - eps_b/NPR - (eps_e - eps_b)(1 - k)/NPR
    high mode  CF = CF_v(eps_e) - eps_e/NPR
    crossover  NPR_x = k (eps_e - eps_b)/(CF_v(eps_e) - CF_v(eps_b))

For the starting contour, CF_v 1.9552 and 2.0628: the curves cross at NPR 758 (13.5 km) with k 0.95 [C, `sums.py`]. The natural jump is far below that. Published RANS puts it between NPR 170 and 175 [P, TUR-22].

| Jump at | height | CF before, after | Thrust step |
|---|---|---|---|
| NPR 172 | 3.3 km | 1.640, 1.273 | -22 %, -249 kN |
| 187 | 4.0 | 1.665, 1.337 | -20 %, -222 kN |
| 200 | 4.5 | 1.684, 1.384 | -18 %, -204 kN |
| DLR extension 1, 267 | 6.6 | 1.749, 1.472 | -16 %, -188 kN |

[C, inviscid.] Upper bounds: just after the jump ambient pressure feeds up the last few per cent of wall. Report the viscous step. After a jump at 187 the old thrust returns only near NPR 340, about 8 km [C].

**Decision.** Early jump costs little on this launcher. Jumping at 3.3 km instead of 13.5 km loses 7.9 m/s, about 32 kg of payload [C]. So chase vacuum thrust, mass, side force and creep time, not a late jump. On a single-stick first stage this may reverse: redo the sum.

### 4.2 The rule for the jump, and why it is only a null

    NPR_tr = (1/M_e) [1 + (gamma - 1)/2 M_e^2]^(gamma/(gamma - 1))        [P, DLR-12]

`M_e` is wall Mach on the extension: separation at `p_sep/p_a = 1/M`, applied to the whole constant-pressure wall. It is blind to length, kink shape, wall temperature and direction. Values: DB1 49.5, DB2 41.0, DB3 39.3 [C]; starting contour 187, DLR extension 1 267 [C]. A second formula, Schmucker's, gives 222 for the Turin contour, where their RANS gives 170 to 175 [P, TUR-22]. The rule was fitted by the group that measured these nozzles. **Reproducing it is not a prediction. Beating it on slope against length, on return and on width is.**

How sharp is the input? 0.1 deg of alpha moves the rule by 0.88 % cold and 0.78 % hot. gamma 1.14, 1.18, 1.22 at one area ratio: NPR 257, 309, 375 [C]. A gamma error of 0.04 outweighs two degrees of alpha. Never quote a hot NPR_tr without its gas model.

### 4.3 The creep ("sneak transition")

Inviscid theory drops wall pressure to its plateau at a point. The subsonic sublayer spreads that drop over about one throat radius. Along it `dp/dx < 0`, so the separation point has stable stands and creeps with NPR. On the plateau `dp/dx = 0`: no stable stand, so it runs to the lip. A rising wall pressure (`dp/dx > 0`) is actively unstable, and faster.

Three consequences.
- **Design quantity:** `Pi_i = (NPR_end - NPR_start)/NPR_tr` over the creep. Planar models: 14 to 22 % [C from M].
- **In flight** NPR grows by 1.9, 2.5 and 3.1 % a second at 150, 200 and 250 m/s [C, scale height 8 km], so the creep lasts 7 to 11 s, 5 to 8 s, 4 to 6 s. Test ramps are 1.5 to 5 % a second. Same order, so cold data are fair on this.
- **Score:** `J_s = integral of F_side,rms(t) dt` over the climb, in kN s, not peak force alone. Fatigue and gimbal work follow it.

Mechanism to test for idea 4: turn the wall *more* than needed for the first 0.3 to 0.5 Rt, then recover. The inviscid pressure undershoots, so the viscous pressure reaches its plateau sooner and slightly rising. Limits: the recovery must not gather its compression waves into a shock (plot the characteristics; reject if they cross within 3 boundary-layer thicknesses of the wall), and local wall pressure must not fall below the plateau by more than 10 %, or low-mode reattachment starts there.

### 4.4 The jump

The front runs from kink to lip at a small fraction of sound speed, because the gas trapped outside the jet must be moved and recompressed. A front between 0.02 and 0.2 `a0` [G] crosses 8 to 17 `Rt` in 40 to 850 `Rt/a0`: 1 to 12 ms on a 10 mm throat, 7 to 75 ms in flight [C from G]. The measured duration is sealed, so forecast it. It is fast against flight and slow against sound: several acoustic crossings of the extension fit inside. So one side can run ahead. That lag is the side load.

    trapped gas     V = integral over Le of pi (r_wall^2 - r_jet^2) dx
    drain time      t_d ~ V/(A_gap a_a),  A_gap the lip annulus open to outside
    asymmetry       d(x_left - x_right)/dt grows if the leading side raises pressure on the lagging side

Fit front position against time in three parts, near the kink, middle, near the lip; one duration hides where the shaking is. Report time as `t a0/Rt`. A start or shutdown crosses the jump under a moving chamber pressure, flight crosses it under a moving ambient. **In the solver ramp what flight ramps.**

### 4.5 Hysteresis

On the way down the extension is attached. The boundary layer reaching the lip has grown along a flat pressure, and separation must start at the lip against *no* favourable gradient, so end effects at the lip and not the kink set `NPR_re`. Two parameter sets:
- `NPR_tr`: M_e, kink profile, displacement thickness at kink, film momentum, outside pressure and its noise.
- `NPR_re`: Le, lip wall pressure and slope, boundary-layer shape factor at the lip, lip thickness, outer flow.

**Trap:** a steady solver started from a uniform guess lands on either branch at random. Never report one NPR from a cold start. Continue each branch from its neighbour, both ways, steps no larger than 1 % of NPR near the ends.

### 4.6 Side load

    bound:  F_max = (k p_a - p_ext,high) x projected area of half the extension, full on one side, separated on the other

Bound: 508 N for DB1 at 27.3:1 and NPR 49.5; 294 kN for the starting contour at NPR 172, acting 3.19 m from the throat, 938 kN m; 137 kN and 374 kN m for DLR extension 1 [C]. For sizing before cold runs, use 25 % [G]: 73 kN, 235 kN m. Components are near Gaussian, so magnitude is near Rayleigh [P, DDES-21]. Peak of a jump is an extreme value: **one simulated jump gives one sample**. Four give the mean peak to about 25 % at best. Use a Gumbel fit over many cheap models and calibrate its level with the few dear ones.

Known, therefore calibration, at NPR 45.7 in low mode: mean side load 3.26 N computed against 3.42 N measured; the first azimuthal mode holds at most 1.8 % of energy, where an ordinary truncated-ideal bell shows 30 % and side loads ten times larger [P, DDES-21]. The kink holds the separation line round the whole ring. That, not adaptation, may be the best reason to fit a kink. Test the rival: **a kink with almost no extension**.

### 4.7 The tone

In low mode the space between jet and extension is a pipe open at the lip: `f = a/(4 (Le + e))`, end correction `e` 0 to 0.5 Le. Cold DB1: 693 to 1,039 Hz [C], measured near 775 [M via P, DDES-21; their run 833]. The starting contour: **24 to 37 Hz**; DLR extension 1: 34 to 51 Hz [C]. The asymmetric tone in the cold run is 2,330 Hz, Strouhal 0.16 [P].

A 24 to 37 Hz axial push of a few tenths of a per cent of thrust sits where long launchers have structural and feed-line modes. Hand its amplitude to the structure as a fraction of thrust. Cold thrust ripple: 0.74 % standard deviation, 1.37 % maximum [P, DDES-21]. Shorter Le raises the tone: you may move it by contour.

### 4.8 Aspiration, base pressure, buffet

In low mode the jet pumps the annulus below ambient. Cold: 92 to 98 % of ambient [M, DLR-07]. With outside flow at 4 to 10 km it falls to 75 % [P, DLR-12 computation]. Each 0.01 of k costs 0.51 % of ground thrust on the starting contour [C]. k 0.95, 0.85, 0.75: 2.5, 8.0, 14.2 % of ground thrust [C]. Published: about 3 % [P, DLR-12]. **The largest loss here.** Rules:
- The base of the vehicle sets the pressure the nozzle feels. Run at least one case with an outer stream and a base plate: 0 km 0 m/s; 2 km 785 mbar 180 m/s; 4 km 609, 265; 6 km 466, 320; 8 km 352, 368; 10 km 262, 417 [P, DLR-12 table].
- Low base pressure raises effective NPR, so the jump comes early, and unsteady base pressure can flip it both ways when its swing exceeds H.
- Quote effective NPR on base pressure beside nominal NPR.
- Bleed holes past the kink raise k and cost vacuum thrust. Price them: 0.1 % is 25 kg.

### 4.9 Heat at the kink, and film

Heating rises just upstream of the kink in both modes [P, DLR-11h]: the layer accelerates and thins. By Bartz scaling at 1,100 K wall: 1.81 MW/m2 before, 0.97 after the fan [C]. In low mode the shear layer leaves there and the ring under it sees recirculating outside gas; during creep the reattaching patch moves. That thermal cycling, seconds before the jump, is the ring's fatigue case.

A radiating skin (emissivity 0.85, both faces) settles where film and radiation balance [C, `sums.py`]:

| Film effectiveness | 0 | 0.5 | 0.7 | 0.85 |
|---|---|---|---|---|
| Skin before kink, K | 1,867 | 1,460 | 1,217 | 979 |
| Skin after kink, K | 1,652 | 1,321 | 1,123 | 925 |

Haynes 230 sheet keeps 236 MPa yield at 871 C, 123 at 982, 69 at 1,093 [P, H230]. **Require effectiveness at least 0.7 over the first half of the extension.** The inner face sees the opposite wall, not space: use view factors, expect 60 to 130 K more [G].

Film changes the jump. More film lowers `NPR_tr`; so does higher mixture ratio [P, URANS abstract, https://elib.dlr.de/131275/]. A radial slot of 3.15 % of flow, 300 K, Mach 2, at 16 Rt held a flight contour in low mode to NPR 205 to 210 instead of 170 to 175, for 70 kg of gas [P, TUR-22]. Low-momentum film cools and invites separation; high-momentum film energises the layer. For cooling, match film to core velocity (0.8 to 1.2 [G]) and inject upstream; a radial jet is a valve, not coolant. Decision: turbine gas upstream of the kink is the baseline; a control jet is a priced option that must earn back its gas and valves against the 32 kg an early jump costs. By that sum it does not.

### 4.10 Gas model

Three closures, always all three on the final contour: equilibrium, finite-rate (9 species, H2/O2), frozen from the throat. Frozen lowers wall pressure at a given area and shifts `M_e`: it moves NPR_tr more than turbulence models do. After the jump the extension wall sits at 1,607 K core static: recombination is still active in the layer. Decision: optimise on finite-rate if one state costs under 15 core-hours, else on an equilibrium table and re-rank the best ten.

**Condensation.** In warm air with 5 % water, condensation at 600 K lowered `NPR_tr` [P, DLR-11i]. In hydrogen turbine gas at wall film temperature, test `p_H2O` against saturation cell by cell; if exceeded anywhere in the film, state sign and size.

### 4.11 Frost, noise and history

In one cold test series at sea level, the jump fell by 15 to 17 % in later cycles of one run, from frost on the cold wall; in an altitude chamber it did not [P, abstract, https://elib.dlr.de/62382/]. So a measured `NPR_tr` without its place in the run is worth plus or minus 15 %. Ask the keeper for cycle order with every value.

### 4.12 Groups that must match, and which cannot

| Group | Cold A | Hot C | Consequence |
|---|---|---|---|
| Re on throat | 1.0e7 | 1.1e7 | matched |
| gamma | 1.4 | 1.14 to 1.22 | not matched: rule NPR 50 against 190 |
| Wall T / recovery T | near 1 | 0.28 to 0.37 | thinner layer hot, shorter creep, stronger heating |
| Turn, degrees | 7.2 | 11.5 | compare `Delta nu/nu_b` |
| L' | 0.3 to 0.6 | 0.55 | matched |
| Ramp, `(Rt/a0) dlnNPR/dt` | 4e-7 to 1.3e-6 | 2.2e-6 | both quasi-steady [C] |
| Shell: `F_side/(k_theta theta)`, `Omega/omega` | rigid | flexible | cold data say nothing on aeroelastics |

## 5. The contour

### 5.1 Baseline by characteristics

The handbook gives compatibility relations. Here is what is special.

1. **Base.** Truncated ideal contour, downstream throat arc 0.5 Rt, start line by Sauer or Hall at M about 1.02. Search design Mach until the cut passes through `(Lb, eps_b)`. For the hot gas at 14 Rt and 50:1 the design Mach is 4.59, angle at the kink 14.9 deg, wall Mach 3.82 [C]. TIC, not parabola: an internal shock from the throat arc would strike the extension and ruin the flat pressure.
2. **Last characteristic.** Interpolate the falling (C-) line that leaves the kink from the solved field. Do not march it backwards; that collapses near the wall.
3. **Fan.** At the kink set `theta = theta_b + alpha`, `nu = nu_b + alpha`, in at least 14 centred rays, each a C- line into the core.
4. **Extension, constant pressure.** On the new wall `nu_w = nu_b + alpha` everywhere. For each step the incoming rising (C+) line gives `theta_w` from its compatibility relation; place the point where that line meets the wall tangent. End when `theta_w` reaches zero: that is full length. Cut to the wanted fraction.
5. **Extension, prescribed pressure.** The same march with `nu_w(s)` from a target `p_w(s)`: this is your design variable. Five to seven B-spline coefficients on `p_w/p_plateau`, two of them in the first 1.5 Rt.
6. **Gates.** Mass flow through every C- line within 0.1 %; exit area of the full ideal contour within 0.5 % of one-dimensional; no same-family crossing; thrust by wall integral against momentum at the exit within 0.05 %. **Trap we fell into:** a coarse net gives a smooth, believable, wrong contour for high design Mach at gamma 1.14. Ours passed the eye and was 16 % low in exit area. Automate the area gate.
7. **Viscous step.** Run RANS, take `delta*(s)`, push the wall out along its normal, repeat twice. Across the kink `delta*` changes fast: smooth the offset, never the inviscid corner.

### 5.2 What the trades say before any solver

Same base, exit area and length, inviscid [C, `trades.py`]:

| Wall pressure change along the extension | alpha | Exit angle | Vacuum CF | Rule NPR |
|---|---|---|---|---|
| -15 % | 10.55 deg | 7.1 | +0.045 % | 174 |
| 0 | 11.46 | 6.1 | 0 | 187 |
| +5 % | 11.74 | 5.8 | -0.015 | 191 |
| +15 % | 12.27 | 5.2 | -0.047 | 199 |
| +30 % | 13.01 | 4.5 | -0.094 | 211 |

**A rising wall pressure is nearly free.** 15 % of rise costs 0.05 % of thrust, about 12 kg. If it removes the creep it pays at once. ROC-94 rejected its overturned contour for lost thrust, but it turned 4 deg more than constant pressure; +30 % here needs 1.6. Search between 0 and +20 %.

A single ideal bell through the same exit has CF 2.0796 against 2.0628: the kink costs 0.8 % [C]. That is the price of altitude adaptation, about 200 kg. The best kink cannot recover it; a gentler alpha with a longer extension can recover part.

Payload surface, no side load or control mass, 35 kg/m2 [C, `sweep.py`]:

| kink eps 50, alpha | Le 13 Rt | Le 16 | Le 18.9 |
|---|---|---|---|
| 8 deg | 513 kg | 567 | 563 |
| 10 | 521 | 608 | 644 |
| 12 | 503 | 614 | **678** |
| 14 | 465 | 590 | 675 |
| 16 | 411 | 543 | 642 |

From 10 to 14 deg the surface is flat within 35 kg while rule NPR runs from 167 to 229. **So alpha is free to be set by jump quality.** Kink at 40:1 peaks lower, 607 kg. Length pays up to the 4.5 m limit; then mass per area decides.

### 5.3 The search

Variables, ten: `eps_b` (40 to 50), `Lb`, `alpha` (9 to 15 deg), `Le`, first-patch depth and length, plateau slope, edge radius `R_k/Rt` (0 to 0.5), film flow (0 to 4 %) and film Mach. Fix gas, wall temperature map and outside pressure law.

Objectives, all on the same solver and grid:

| Measure | How | Wanted |
|---|---|---|
| Vacuum CF | wall integral, finite-rate gas | not below the baseline by more than 0.03 % |
| Creep width `Pi_i` | up sweep, separation front from first to last stand | down by half |
| Creep impulse `J_s` | climb history times side-force model | down by half |
| Hysteresis H | both sweeps | at least 20 % |
| Side-force peak | hybrid runs on the finalists only | not above baseline |
| Extension pressure k at ground | low mode with and without outside stream | not below |
| Peak heat at the kink ring | conjugate wall | not above |
| Length, mass | geometry, rings sized by section 7.4 | not above by more than 1 % |

**Baselines to beat, same code:** Turin geometry, DLR extension 1, and your constant-pressure contour with a sharp edge. Say "better than published" only if the published geometry ran on the same mesh rules.

Method: 60 points by Latin hypercube, inviscid tool plus integral layer; Gaussian process on each objective, expected hypervolume; 60 more by RANS up and down sweep; re-rank the best 10 with three turbulence models and two gas models; send the best 2 and the baseline to three dimensions. A contour that wins with one turbulence model and loses with another has not won. Report rank correlation (Kendall tau) between models: below 0.6, the ranking is not knowledge, say so.

Adjoint: usable in attached high mode for CF. **Not across the jump**: `NPR_tr` is a fold, its derivative is undefined there. Bisect in NPR, then difference in shape.

**Rules.**
- If `Pi_i` falls but H falls below 20 %, change the lip (Le, end pressure slope) the way your own sweeps point, before touching the kink.
- If a sharp edge and `R_k = 0.1 Rt` give the same creep, choose the radius: heat and stress at the ring fall.
- If the winning patch is shorter than 0.5 boundary-layer thickness, drop it: hot-wall growth and tolerance erase it.
- If the best contour differs from constant pressure by less than model spread, publish "constant pressure is good enough".

## 6. What it is worth

### 6.1 Launcher and partials

Stack from TUR-22 [P]: two boosters, 480.4 t propellant, 80.6 t dry, 274.0 s, 129 s; core 1,359 kN, 429.0 s, 532 s, 16.0 t dry; upper stage 14.54 t propellant, 3.42 t dry, 445.5 s, 945 s; fairing 3.03 t; transfer orbit 250 by 35,943 km at 6 deg.

Our ideal-velocity partials: 1 % of core Isp is 61 m/s, **249 kg of payload**; engine mass costs 0.32 kg per kg (published 0.35 to 0.40, so the method is sane) [C, P]. DLR's own figures give 107 to 110 kg per 1 % [C from P]. A factor of 2.3 between slopes, before any nozzle enters.

| | CF gain | Gross | Skin mass at 35 kg/m2 | Net | Published |
|---|---|---|---|---|---|
| DLR extension 1 | 1.9 % | 477 kg | 394 kg | **350** | 145 |
| DLR extension 2 | 1.5 % | 377 | 233 | **300** | 240 |
| Turin optimum | 3.4 % | 846 | 547 | **670** before control mass | 1,457 to 1,556 |

[C, `sums.py`.] Working back, Turin's 1,556 kg after 500 kg of control mass needs about 7.1 % of Isp at our slope. The contour yields 3.4 % over a like bell. **Hypothesis [G]: their dual bell is ideal and inviscid, and is compared with a real engine's delivered 429 s.** An ideal one-dimensional or inviscid nozzle beats a real one by several per cent before the wall is changed.

### 6.2 How to close it

One table, eight rows, change one assumption per row and carry the payload: (1) reference bell ideal or delivered; (2) gas frozen, equilibrium, finite-rate; (3) friction; (4) film and dump flow at their own temperature; (5) low-mode suction; (6) skin mass per area, rings and gimbal growth; (7) slope, by integrated trajectory with thrust, drag, gravity and pitch re-optimised for each case, not ideal velocity; (8) booster-phase thrust loss at the jump. Trajectory: point mass, planar, zero-lift ascent, standard atmosphere, direct collocation on 60 nodes; fuel burn fixed. Reproduce both published pairs with their own assumptions **before** stating yours. If one will not come out, say which number in which paper fails to follow.

Give a 90 % interval by sampling assumptions, ranked by total Sobol index on the trajectory surrogate.

### 6.3 Rivals, same ruler

| Rival | What we know | Do |
|---|---|---|
| Longer single bell | separates at ground; full-flowing 139:1 has the higher CF by 0.8 % [C] | give its cold separated side load; if a stiff ring survives it, the dual bell loses |
| Bell allowed to separate without shaking | in our wider survey 1.5 to 2.7 % short of a perfect adapter, 3.4 % for a plain 19:1 bell, methane at 80 to 300 bar [C, sister study, script not here] | redo on this engine |
| Kinked bell with a stub extension | the kink pins the line, first mode at most 1.8 % of energy [P, DDES-21] | price: how short may Le be? |
| Higher chamber pressure, same exit and lip pressure | 150, 200, 250 bar: CF +1.25, +2.5, +3.5 %; gas-generator Isp -0.45, -1.1, -1.75 % [C, turbine part G] | about +0.8 to +1.8 % net: rivals the dual bell with no jump at all |
| Thrust augmentation inside the bell | 28 tests, over 206 s, 2,000 lbf size, up to 77 % more thrust with a 500 psia primary chamber [P, TAN] | adds ground thrust where the dual bell loses it; ask what both together do |

**Rule for the verdict.** Net payload of best dual bell minus best rival, with interval. If the interval contains zero, the headline is "a wash", and the page says so.

## 7. Hardware, down to the weld

Size in this order, all on one parameter file: contour, wall temperature, kink ring, rings and skin, flange, gimbal. No bolts until skin and ring masses close within 2 %.

### 7.1 Base bell and exhaust manifold

Regenerative chamber to a cooled bell of spiral-welded tubes, dump-cooled exit near 30:1, turbine exhaust collected in a tapered torus and injected through a full-circumference film slot near 32:1 [P for both area ratios, DLR-12]. From there to the kink the wall is film-cooled sheet. Torus section shrinks with angle so slot flow is even within 3 %. **A film streak is a side load**: film changes separation, so 10 % more film on one side tilts the jump. Give the sensitivity `d(F_side)/d(film nonuniformity)`.

A flight of this engine class failed in 2002 with nozzle loads higher than expected [P, Wikipedia page above]. Include that case: inside pressure low, outside falling, wall hot, buffet on.

### 7.2 Kink ring

One machined ring, forged or ring-rolled Haynes 230, holding the last 60 mm of base contour, the edge, and the first 80 mm of extension. No joint, weld or thickness step inside plus or minus 100 mm (three boundary-layer thicknesses) of the edge. Hub 6 mm at the edge, tapering 1:8 to skin thickness. Edge form is the design variable: sharp means radius under 0.3 mm; else `R_k` from section 5.

| Feature | Value | Why |
|---|---|---|
| alpha, hot, measured over the first 1 Rt | +/- 0.05 deg = 0.12 mm in 137 mm | 0.4 % of NPR [C] |
| Edge circularity | 0.5 mm over 1.93 m, lobes 2 and 3 under 0.3 mm | out-of-round leads the jump on one side |
| Edge runout to throat axis | 0.4 mm | thrust vector 0.2 mrad |
| Forward-facing step at any joint | none; aft-facing at most 0.3 mm | forward step trips separation |
| Surface | Ra 1.6 um before, 3.2 after | rough wall moves separation |

[G for tolerances except the first; derive each by perturbing the contour and publish the slope.] Run 2,000 Monte Carlo samples through the surrogate for `NPR_tr` and jump-side bias.

### 7.3 Thermal growth: the hidden kink

A skin that rises 500 K along 300 mm next to a cool flange grows 7.7 mm in radius and **turns outward by 1.5 deg**, worth up to 12 % of NPR at 0.78 % per 0.1 deg [C, `hardware.py`; expansion 16e-6/K is G]. Where the skin stops heating it turns back. So the heat itself builds an overturn-and-recover patch like the one in 4.3: it may help or hurt, but it is there. Spread over 500 mm: 0.9 deg, 7 %. If growth is stopped at a rigid cold flange, the bending stress `1.82 E alpha_T dT` is 2,400 MPa: the skin yields or folds. With the rise spread over length L, stress is about `0.7 E alpha_T dT sqrt(R t)/L`: 153 MPa at 300 mm, 458 at 100 mm [C].

Decisions:
1. Define the contour **hot**. Export the cold shape by subtracting the solved displacement at NPR_tr, iterate twice.
2. Put the flange 250 mm upstream of the edge, in the film-cooled base, and let film temperature rise slowly past it. No heat sink within 5 `sqrt(R t)` (245 mm) of the edge.
3. The skin is cold at start and hot at the jump, about 40 s after lift-off [G]. It passes several alphas. Show NPR_tr against time since start.
4. Metal creep life is one flight, 540 s: hold ring-crown strain under 0.2 %.

### 7.4 Extension skin and rings

Sizing case is not ground and not vacuum. **It is the instant after the jump**: inside falls to 14.5 kPa while outside is still 67 kPa. Crush 53 kPa, against 5 kPa in low mode at k 0.95 and 25 at k 0.75 [C]. A later jump relieves it: at NPR 187 it is 47 kPa, for DLR extension 1 at 267 it is 34.

    p_cr = 0.926 E gamma_k / [ (r/t)^2.5 (L/r) ],   gamma_k = 0.75        [P, SP-8007 eq. 25]
    ring:  I_req = p L r^3/(3 E) x factor       general ovalling, n = 2

At 900 C, E 150 GPa [P, H230], rings at 300 mm, factor 1.4: **2.5 mm skin for 53 kPa**, 1.9 mm for 25 kPa [C]. Skin alone 22.6 kg/m2; with rings 26 to 32: compare the published 35. Taper: 2.5 mm near the kink, 1.6 mm at mid-length if the ring pitch shortens to 200 mm. Trade pitch against skin with ring mass included; expect a shallow optimum near 150 to 220 mm [G].

Rings: hat section, 1.5 mm sheet, 45 to 60 mm high, resistance seam-welded or laser-welded both feet, vented by two 4 mm holes so trapped air cannot balloon them. They run cooler than the skin, so scallop the feet or slot them every 30 deg, else hoop mismatch wrinkles the skin (150 K across a hat gives about 400 MPa if fully restrained [C, expansion G]). Lip: closed box ring, 40 by 60 mm, set back 15 mm from the edge so its wake does not feed the return jump.

Free ovalling of the lip ring, two lobes: 4, 8, 11 Hz for hats 30, 45, 60 mm; three lobes 2.8 times higher, 31 Hz for the 60 mm hat [C, `stations.py`, hand estimate]. **That lands on the 24 to 37 Hz tone.** The tone is axisymmetric and does not drive three lobes on a round shell, but it does on one with three supports or uneven film. Keep n = 2 and n = 3 clear of tone and of gimbal mode by 20 %, both modes, cold and hot modulus.

Alternatives to price: columbium C-103 with silicide coating, carbon-fibre silicon-carbide composite, cooled channel sandwich. Decide by mass per area at 53 kPa and skin temperature, not by melting point. Above film effectiveness 0.7 the nickel sheet wins; below 0.5 it is out.

### 7.5 Flange, bolts, seal

Diameter 1.86 m at 250 mm upstream of the kink. Loads: extension push in vacuum 73 kN; side load at 25 % of bound, 94 kN m, 32 kN/m of line load, 2.7 kN on the worst of 72 bolts; 10.8 kN at the full bound [C, `hardware.py`]. 72 bolts M8 in A-286 at about 82 mm pitch, 15 kN preload (410 MPa on 36.6 mm2), 1,080 kN clamp [C]: separation factor above 1.4 at the bound. **Leak sizes the joint, not strength**: with 0.4 bar inside, outside air leaks *in* at ground level and becomes an unplanned film jet. Seal: silver-plated nickel-alloy C-ring in a facing groove, 0.10 to 0.15 of section squeeze, 0.05 mm flatness between adjacent bolts. 60 mm sleeves under heads for thermal set. Slotted radial keys, six, carry shear and let the ring grow; bolts carry none.

### 7.6 Welds and making, as far as the eye sees

Skin in 6 gores of spun sheet, longitudinal laser or tungsten-arc welds dressed flush inside. Six seams at even pitch would force m = 6, harmless; **never three or four**, and never in line with film-slot vanes. Weld factor 0.9 [G].

### 7.7 Gimbal and what the side load does to the vehicle

Side force acts 3.2 m from the throat, while the original bell's acted near 2 m. At 25 % of bound: 235 kN m; on an actuator arm of 1.0 m [G], 235 kN, several times a trim load. Neck stress with a 12 mm equivalent wall is 281 MPa static, 480 with a dynamic factor of 1.7; at 18 mm, 180 and 306 [C, `stations.py`]. **Gimbal and neck mass go on the dual bell's bill**: 100 to 250 kg [G] until sized. Pendulum mode 5 to 10 Hz [G]: a pulse much shorter than its half period loads it as an impulse, `J = integral F dt`; one near it as up to 2 times static [P for the factor, OST-04]. So the jump's *duration* sets what the gimbal feels.

## 8. Load cases, transients, failures

| Case | Inside | Outside | Side load | Governs |
|---|---|---|---|---|
| Start, sea level | filling, line runs up the base | 1 bar | base separation, low | kink ring, neck |
| Low mode, ground | 0.75 to 0.95 bar | 1 bar | tone | aspiration, tone |
| Max outside buffet, Mach 0.8 to 1.2 | unsteady | 0.3 to 0.5 bar | outside pumping | lip, gimbal |
| Creep, 5 to 10 s | moving patch | 0.7 bar | `J_s` | ring fatigue, gimbal wear |
| **Jump** | 0.145 bar | 0.67 bar | peak | skin crush, neck, actuator |
| High mode, still low | 0.145 | 0.6 down to 0 | small | lip ring |
| Engine cut in vacuum | 0 | 0 | none | hot skin, thermal set |

Factors: 1.25 ultimate, 1.1 yield, 1.4 buckling, plus the handbook's fitting factors. Jump side load enters as the 99 % quantile of the fitted peak distribution, never its mean. Margins as a table, load case by part, minimum first.

Aeroelastic check: `(Omega/omega)^2 = 1 - M_a(theta)/k_theta` [P, OST-04], `M_a` the aerodynamic moment per radian of bell deflection, `Omega` the frequency with flow, `omega` without. In low mode a deflected extension barely feels the jet. In high mode it does. **In between, `M_a` is largest and of either sign.** Tilt the wall 0.2 deg and 0.4 deg in three dimensions at three stands in the creep and take the slope. If the ratio falls under 0.7, a rigid side load is a lie and the shell must move.

| Failure | Seen in the solution as | First check |
|---|---|---|
| Jump in transonic buffet | base-pressure swing above H | effective NPR history |
| Flip-flop | both branches visited within 1 s | H against pressure noise |
| Jump on one side first | first-mode phase locked to one azimuth | film streak, ovality |
| Kink crack | hoop strain range over 0.5 % at the edge | film slot flow, heat at creep |
| Skin buckle | 2 to 3 lobes, then 8 to 14 between rings | ring pitch, late temperature |
| Early return at throttle-down | NPR below return line | chamber swing over H |

## 9. Numerical plan

### 9.1 Two-dimensional workhorse

SU2 (https://su2code.github.io/docs_v7/Theory/) or an equal finite-volume code; a second independent code on three cases. Compressible RANS, implicit, Roe or AUSM-family flux with MUSCL and a differentiable limiter, second order.

- **Closures:** Spalart-Allmaras with a compressibility correction in the shear layer (as TUR-22), k-omega SST at `a_1` 0.31 and 0.355, and one Reynolds-stress model. Publish `NPR_tr`, `Pi_i` and H for each. SA is known to shift the jump against test [P, DLR-11h].
- **Mesh, axisymmetric:** all sweeps on 45,000 cells; 180,000 for finalists both ways; 720,000 at the two branch ends only. `y+` under 1 on both sides of the kink; growth 1.15; 80 points across the layer; streamwise 0.02 Rt within 1 Rt of the kink, 0.05 Rt on the extension, 0.01 Rt at the lip. The shear layer from kink to 3 Rt past the lip: 25 cells across its local width. Domain 150 Rt downstream, 80 Rt out.
- **Wall:** cold models adiabatic at run temperature, hot case from the coupled skin.
- **Boundary:** hold chamber state, ramp outside pressure. For the cold set repeat one ramp with chamber pressure to show the difference.
- **Sweep:** start from ground, step 5 % far from an end, 1 % near it, each step restarted: about 16 stands each way, 3,000 iterations each, so 24 core-h a contour both ways at 20 us per cell-step [C; speed G]; 96 on 180,000 cells, which the money does not hold. A branch end is a pair of steady solutions, one each side, and a residual that stalls: then go time-accurate.
- **Converged** when the front moves less than 0.01 Rt in 2,000 iterations; the residual alone lies.
- **Time-accurate:** dual time, step 0.05 `Rt/a0` (1.4 us cold, 4.3 us hot), 15 to 30 inner iterations, second order. NPR stepped 1 % past the branch end, then held.

Hot skin: shell conduction with film and radiation exchange, coupled every 50 flow iterations. Heat takes seconds, the jump milliseconds: freeze the wall during a jump.

### 9.2 Three-dimensional jump

Delayed detached-eddy, full 360 deg; a slice cannot make a side load. Reference: 196 million cells, 4.65e-8 s, 17.2 ms, constant 0.20 [P, DDES-20]. Affordable: 20 to 30 million, 0.10 to 0.12 us cold, wall treated by RANS, 160 to 200 azimuthal planes.

- **Grey area.** The layer leaving the kink stays RANS-like too long and the shear layer wakes late: tone too strong, side force too weak. Use a shear-layer-adapted length scale and compare with the known low-mode run first (tone 775 Hz, first mode under 1.8 %, side load 3.42 N).
- **Do not report `NPR_tr` from these runs.** You can afford 12 ms, not 30 s: any NPR ramp here is a thousand times too fast. Take `NPR_tr` from sweeps, step just past it, and measure path, duration and force.
- **Ensemble.** Restart four jumps from low-mode instants at least three tone periods (4 ms) apart.
- **Solver choice.** A card-based compressible code must reproduce low mode within 6 hours of start; else the low mode and two jumps on processors with SU2's SA_DDES or SA_EDDES: 5 million cells, 96 azimuthal planes, 8 inner iterations, 1,900 core-h and $71 each [C], side force published as a bound. On cards, time PyFR first (https://github.com/PyFR/PyFR): it has an entropy filter for shocks; check what it offers at walls. Speed used here, 1e8 cell-steps per second per card, is **[G]: time it in the first hour**. Public STREAmS-2 covers canonical flows only.
- **Output:** wall pressure at 32 azimuths by 60 stations at 100 kHz, force vector, front by azimuth, Fourier modes 0 to 4; full fields for 40 page frames only.

### 9.3 Structure and coupling

Shell elements, 40,000, geometric nonlinearity, temperature-dependent modulus. Linear buckling, then nonlinear with first-mode imperfection at one skin thickness. Modes free, gimballed, cold and hot. Side-force histories from 9.2 onto the modes with 1 % damping, one way. Two-way only if section 8's ratio says so.

### 9.4 Numerical traps

1. Limiter freezes the front: rerun one point without freezing.
2. Local time steps can pick the branch: check with global steps.
3. Outer boundary pressure reflects the tone: sponge 30 Rt.
4. A lip of zero thickness gives a wrong return. Mesh the true 1.6 to 2.5 mm.
5. Outside gas as combustion gas: the trapped ring is air. Use at least two species in the hot case. SU2's compressible RANS has one gas: handbook part one, 10.3 names another code.
6. Averaging jumps in time before aligning by the front's passage smears peak force to half.

## 10. Computers and money

Prices: small jobs $0.0275 per core-hour, large $0.0375, graphics card $4 per hour. **Read today's list first and redo this table.** Speeds [G]; sums [C, `hardware.py`].

| Job | Amount | $ |
|---|---|---|
| Characteristics, integral layer, seeds | 300 core-h | 8.25 |
| Cold nozzles: 20 contours, 2 closures, both sweeps | 900 | 24.75 |
| Cold time-accurate jumps, 40 at 40 | 1,600 | 44.00 |
| Finer grids, 3 contours | 400 | 11.00 |
| Flight search, 120 at 25 | 3,000 | 82.50 |
| Film, hot wall, chemistry closures | 400 | 11.00 |
| Shell, modes, coupling | 500 | 18.75 |
| Trajectory, tolerances | 40 | 1.10 |
| Low mode in 3-D, known case, 30 M cells, 15 ms | 12.5 card-h | 50.00 |
| Cold jumps, 4 up and 1 down, 20 M | 27.8 card-h | 111.11 |
| Flight jumps, 2 up and 1 down | 16.7 card-h | 66.67 |
| Film and stills | 10 card-h | 40.00 |
| Reference and surface pictures | | 30.00 |
| **Sum** | 7,140 core-h, 67 card-h | **499.13** |
| A third spare | | 166.38 |
| **Cap** | 665.50, rounded up | **670** |

Time one unit of each row before buying the rest. Nothing three-dimensional is bought until both sweeps of one cold contour close. Stop idle machines from inside the job.

## 11. Validation and the blind protocol

**Open cases, use to develop.** (a) Characteristics: DB1 exit area and DB2 exit area within 2 %. (b) Planar set of 2.2: creep length within 30 % and the *order* of shapes 2 to 5. (c) Low mode at NPR 45.7: tone, first-mode share, side force. (d) Shell: one cylinder of SP-8007 at `gamma_k` 1 within 3 %. (e) Partials: 0.35 to 0.40 kg per kg.

**Sealed cases.** A keeper, with its own storage, opens the pages, writes values with reading error and cycle order, seals the file by SHA-256, and gives you gas, geometry and ramp only.

| Set | Where the keeper looks | You forecast |
|---|---|---|
| S1 | DLR-12 figures 3 and 4, twelve nozzles or more | `NPR_tr` for each, **slope against L'**, H for each, duration |
| S2 | DLR-12 figure 5 | side-force peak against L' for DB1, newtons |
| S3 | DLR-07 results | jump and return for the first model, front speed in three parts |
| S4 | ROC-94 figures 7 and 8 | constant-pressure jump NPR, thrust ratio before and after, wall pressures; over what width the conical and Rao-type creep |
| S5 | DLR-11h figures 14 and 15 | wall over total temperature in both modes; heat just before and after the kink over its peak |

Rules. (0) Already spent: k of 0.92 to 0.98 (DLR-07), heat rising just before the kink (DLR-11h). (1) Forecast is a value, an 80 % interval and the closure that made it; hash and date first. (2) Tune on nothing in S1 to S5. (3) **Nulls to beat:** `1/M` rule for `NPR_tr` (49.5, 41.0, 39.3, no slope in L'); H of 20 % for all; side force at 25 % of bound; unit heat ratio. (4) Score interval score and Spearman rank per set. (5) S1 to S3 share a laboratory; S4 does not: weight it equally with all three. (6) Open all sets once, at the hour in section 16. (7) Anyone who recalls a value from training says so in writing first; that item becomes calibration. (8) A miss stays on the page at the same size as a hit.

If S1's slope comes out with the wrong sign, the flight contour claims are withdrawn and the page says "we could not forecast the jump".

**Planted faults** must each turn a check red: alpha 9 for 7.2; gamma 1.4 in the hot case; vacuum outside; first-order flux; limiter off at the kink; one branch copied to the other; mean wall state for wall Mach; k set to 1; film as core gas; half the azimuth.

## 12. Assembly order

Part count: expect about 220 named solids with mass, alloy and state; add none to reach a count. Build order, every step collision-free with a real straight or screw path:

1. Kink ring on a turntable, edge up. 2. Six skin gores to ring, tack, longitudinal seams, girth seam. 3. Hat rings, **largest first, slid on over the kink end**: each seats where the widening skin meets it. 4. Lip box ring. 5. Base spool and flange, 72 holes match-drilled after welding, keys fitted. 6. Exhaust torus, slot vanes, bellows, on the base bell. 7. Chamber, injector, valves, two turbopumps, gas generator, gimbal, actuators: envelope and interfaces from published pictures, marked assumed. 8. Seal, extension lifted from below, keys engage first, bolts tightened evenly.

Disassembly for the visitor runs it backwards. Check a 25 mm socket and 60 mm swing at all 72 bolts.

## 13. The page

One self-contained file, at most 7 MiB, no network, wide and phone, under 120 words outside figures.

**First act.** The whole engine floats alone in dark space in finished metal, true size against a standing person that fades. One drag takes it fully apart in build order and back.

**The one hand.** The shell turns to glass on one side. One line: **"Lift the engine until it jumps. Then bring it down."** One finger, up and down. Outside air thins with height: a faint haze and a small height number. Low: a narrow jet, a dark ring of trapped air round it. In the creep the jet's edge frays and the bell shivers in its solved mode shape (exaggeration stated). At the jump the flame slaps the wall, a push arrow drops by the solved step, and a low hum stops. Going down, the visitor waits for it to jump back at the same height. It does not. If H is 20 %, the return comes about 1.8 km lower [C]. A mark stays at each jump height; the gap between marks *is* the lesson.

- State machine with two solved branches; which branch depends only on history. Never blend them.
- The true jump lasts a few screen frames at most: snap it live. Holding still at the jump replays it at 1/200 speed, labelled.
- Response within 50 ms; 60 frames a second on a three-year-old phone; reduced-motion and keyboard paths.
- Second discovery, no instruction: slide the kink itself. The two marks move. Values from the surrogate, clamped to where it was checked.
- Sound: the solved pressure at the lip, pitch true (24 to 37 Hz is barely audible: play it three octaves up and say so).
- Data: 24 pressure ratios by 2 branches, 256 by 128 fields, pressure and temperature, 12 modes each at 8 bits: about 1.5 MB. Jump: 40 frames, 15 modes: 1 MB. Mesh, compressed: 2.5 MB. Textures: 1 MB. Reserve 1 MB.

**At most four figures below.** Thrust against height for three nozzles, both ways, with the loop shaded. Blind forecasts with misses. Payload dispute as a staircase of assumptions, 145 kg to 1,556 kg. New contour against published ones, one row per measure with model spread.

## 14. Light and materials

Beyond the handbook:
- **Skin glow.** Oxidised nickel alloy, emissivity 0.85: 2.3 cd/m2 at 1,000 K, 20 at 1,100, 119 at 1,200, 550 at 1,300 [C, `hardware.py`]. Against sunlit metal at thousands it is invisible; in dark space at long exposure it is a dull red band. Fix one exposure and accept what it shows.
- **The band moves.** Low mode: extension dark. High mode: the glow walks down over tens of seconds, ring shadows remain.
- **Heat tint**: straw, brown, blue-grey bands by peak temperature, darker at seams. Cold base bell: bright spiral tubes, frost where hydrogen runs.
- **The flame is nearly clear.** Faint blue, the rest infrared. Do not paint orange. Show flow as a labelled false-colour slice, glass mode only.
- The kink must read as a crisp highlight break: true normals, no smoothing across it.

## 15. Records to beat

Each row: one command that reruns it and refuses a worse value.

| # | Number | Today | Unit | Command | Must first accept | Faults caught |
|---|---|---|---|---|---|---|
| 1 | Blind error of `NPR_tr`, S1 and S4 | none yet | % rms | `check jump` | open cases a, b | alpha 9; gamma |
| 2 | Slope of `NPR_tr` with L', sign and size | none yet | per unit L' | `check slope` | two grids | rule used as model |
| 3 | Blind error of H | none yet | points | `check loop` | both branches from neighbours | branch copied |
| 4 | Blind side-force peak | none yet | N | `check side` | low mode 3.42 N | half azimuth |
| 5 | Creep width, best contour | 14 to 22 [C from M], planar | % NPR | `check creep` | planar shapes 2 to 5 in order | coarse kink |
| 6 | Creep impulse in climb | none yet | kN s | `check dwell` | climb table | ramp of test stand |
| 7 | Vacuum CF at 136:1, 31 Rt | 2.0628 inviscid [C] | - | `check thrust` | wall against momentum | first-order flux |
| 8 | Kink loss against one ideal bell | 0.8 [C] | % | `check kink` | exit area gate | coarse net |
| 9 | Suction loss at ground | 2.5 at k 0.95 [C] | % thrust | `check suction` | cold k 0.92 to 0.98 | k = 1 |
| 10 | Net payload over best rival | none yet; published 145 to 1,556 | kg | `check payload` | both published pairs with their assumptions | ideal against delivered |
| 11 | Skin peak temperature | 1,123 at film 0.7 [C] | K | `check skin` | S5 | film as core |
| 12 | Extension mass per area at factor 1.4 | 26 to 32 [C, G]; published 35 | kg/m2 | `check shell` | SP-8007 cylinder | ground case only |
| 13 | Hot minus cold kink angle | 1.5 at 300 mm rise [C] | deg | `check hotshape` | bimetal or heated-ring closed form | cold contour used |
| 14 | Parts out without touching | none yet | of all | `check apart` | bolt in hole | ring loaded from the lip |
| 15 | Strangers who say it falls back lower | none yet | of 10 | `check readers` | page with loop closed as control | control says yes |

## 16. How to spend the hours

**34 hours, set by solver wall time.** 7,140 core-hours on 384 cores is 19 h; 57 card-hours of flow on 4 cards is 14 h.

**Critical path:** characteristics gate (hour 2), one cold contour swept both ways on three grids (5), low mode in 3-D accepted (9), all cold sweeps (12), **forecasts hashed, all sets opened (16)**, flight search, from 5, ends (22), best two contours in 3-D (28), verdict and page locked (31), independent check, publish (34).

**Nine agents start in the first minute, each in its own folder.**

| Agent | First work, needing nobody | Hands over | To |
|---|---|---|---|
| Keeper | seal S1 to S5; geometry sheet by hour 1 | gas, sizes, ramps | cold flow |
| Contour | rebuild DB1 and DB2; settle 7.2 against 9; then inverse march | `contour.json`, hour 2 | all |
| Cold flow | mesh rule and sweep driver on a plain truncated bell | branch tables | referee, page |
| 3-D flow | time a card in hour 1; low mode at 45.7 | side force, 40 frames | structure, page |
| Search | surrogate on inviscid tool, then RANS queue | best ten, then two | 3-D, hardware |
| Heat and film | radiating skin, film slot, hot shape | wall temperature, `cold_shape.json` | search, structure |
| Structure and hardware | shell and rings at 53 kPa, flange, gimbal, CAD from section 2.4 | masses, `ports.json` | payload, page |
| Payload | rebuild both published studies | staircase | verdict |
| Page and light | the hand on fake branches marked fake; one finished render by hour 6 | running page at hour 4 | everyone looks |

At hour 12 the first free agent becomes referee: it checks only what it did not build and tries to break the verdict.

**Nobody waits.** Every handoff has a stand-in from minute one: published sizes for contour, `1/M` rule for branches, 25 % of bound for side load, 1,100 K for the wall, 35 kg/m2 for mass. When blocked, take the next planted fault, grid, contour or part from your own list.

**Cheap proofs first.** Hour 1: angle dispute by hand tool. Hour 2: hot-shape rotation by one shell run. Hour 3: kink pressure patch length for three closures on one cold contour, under $2. Hour 4: payload slope, 107 or 249 kg per 1 %.

**Drop in this order:** outer-stream cases beyond two; Reynolds-stress closure on the search; columbium and composite variants; third gas model on all but the final; flight return jump in 3-D; engine powerhead detail. **Never drop:** both sweeps, S4, the rival table, hot shape, the hand, the take-apart check.

**Stop rules.** A solver that fails its simple case in 3 hours is replaced. If low mode in 3-D is not within 20 % of 3.42 N by hour 12, cut 3-D to one pair and publish side load as a bound. If no contour beats model spread by hour 22, stop searching and spend the rest on the payload verdict.

## 17. Where this sits in the graph

**Builds on.** The round spike post https://disco.tangle.tools/posts/4e68acbd1527905362288d873dc3c178 and the straight wedge https://disco.tangle.tools/posts/2ac53b9e49d19adaff5addafede6cc57: two other answers to thin air. Use the same atmosphere, same thrust book, so three curves lie on one plot.

**Routes a later maker can take**

1. *Kink without a big bell.* How short an extension still pins the separation ring and calms a plain bell?
2. *Two kinks.* Does a triple bell gain more than it shakes? The surrogate already covers the first.
3. *Methane or kerosene gas.* Does soot film or higher gamma move the jump out of reach?
4. *Dual bell plus thrust augmentation.* Burn in the trapped ring at ground level, coast through the jump: does augmentation cancel suction loss?
5. *A cluster.* Nine dual bells under one base: do neighbours jump together or in a wave, and what turns the vehicle?
6. *A jump on command.* The least gas, or the smallest tab, that fires the jump early, at once and evenly.
7. *Landing.* Coming down engine first, does the bell jump back cleanly against the wind?
8. *The other gas.* Which kink works at gamma 1.4 and 1.14 alike, so a cold model tests the real shape?

Leave for them: `contour.json`, `cold_shape.json`, branch tables, the surrogate with its valid box, force histories, `ports.json` (flange circle, keys, throat, gimbal, axes), `records.json`, licences, failed runs.

## 18. What this brief could not settle

Unopened, so no numbers taken: the 2010 to 2015 journal papers on film-cooled and hot dual bells, the collected-volume chapters on launcher studies, and the external-flow wind-tunnel series. **Look for them first**; one may already hold a hot blind set better than S5. Turin's base length is not in the paper we read. DB3's base area is inferred. Side-load fraction, gimbal arm, neck wall, alloy expansion and every tolerance but alpha are guesses. The hot-kink rotation of 7.3 and the overturn-and-recover patch of 4.3 are ours, unreviewed. **Try to break both on day one.**
