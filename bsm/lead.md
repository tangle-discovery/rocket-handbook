# One second of fire: the Space Shuttle Booster Separation Motor

Calculated is not built. Everything here comes from public reports on a flown and retired spacecraft. Nothing here, and nothing you publish, says how to make, load, light or fire a motor.

## 0. The whole job in thirteen lines

1. The machine: a solid motor 12.88 in across and 34.6 in long at most, about 150 lb, eight on each Shuttle booster. Sixteen lit together and pushed two spent boosters off the tank at Mach 4 to 4.5 and about 140,000 ft.
2. The subject is time. Nothing here reaches a steady state. The fire is out before heat has crossed the graphite.
3. The hand: **hold the second**. One finger drags the clock from the first flame to the last, and the fuel, gas, metal, tiles and the 45 m booster all follow the same clock.
4. The second hand, given later: **silence one of the sixteen**. The path changes and the page prints the smallest gap left, with its band.
5. Correct the usual story. It is not a tight port with strong erosive burning. Our sums put port-to-throat area at 5.8 to 6.8 [C], so erosion is a small effect with a measurable upper bound. Prove or disprove that.
6. Correct the usual number. Public burn times run from 0.55 to 1.2 s; section 2 sorts them.
7. Known surprise, worth the first minute: about a fifth of the push arrives after the official end of burning [M, C]. The tail is long because fuel slivers keep burning, not because gas drains slowly.
8. New result 1: recover the hidden fuel shape from two public pressure traces, with its uncertainty, then predict eighteen other firings blind.
9. New result 2: an upper bound on erosive burning in a flight motor from the height of one early bump.
10. New result 3: all sixteen motors, dead or late, ranked by the gap each leaves.
11. Validation is unusually strong: two full traces and eight sealed records (sections 1 and 18).
12. The loop: shape sets pressure, pressure heat, heat erosion and stress, thrust the path, the path what the plume touches.
13. Money: computers $444, a quarter spare, cap $560 (section 17).

**Marks.** [M] measured, [P] published, link opened by the writer of this brief, [C] calculated here by `sums/bsm_sums.py` or `sums/bsm_more.py`, [G] guessed. A traced plot read by eye is good to about 1.5 % of full scale and is still marked [M]. Textbook constants, closure limits and rules of thumb that carry no mark count as [G]: open a source before you lean on one.

## 1. Sources, and which ones are sealed

Open to you now:

| Tag | What it holds | Link |
|---|---|---|
| R1 | Maker's final report, 1981: configuration drawings with the fuel cross-section, materials, programme history | https://ntrs.nasa.gov/api/citations/19820014433/downloads/19820014433.pdf |
| R2 | Delta qualification 2, volume 1, 1994: two complete pressure and thrust traces, time definitions, drawings of both joints. **Pages after 5-7 are sealed** | https://ntrs.nasa.gov/api/citations/19950018020/downloads/19950018020.pdf |
| R3 | Debris control paper, 1985: requirements table, ballistic constants, the hinged cover | https://ntrs.nasa.gov/api/citations/19850008633/downloads/19850008633.pdf |
| R4 | Throat crack thermal study, 2001: throat diameter, boundary-condition method. **Figures 14 to 18 are sealed** | https://ntrs.nasa.gov/api/citations/20020016724/downloads/20020016724.pdf |
| R5 | Booster separation study, 1975: motor places and angles, sequence. **Results section, tables 3 to 5 and figures 6 to 23 are sealed** | https://ntrs.nasa.gov/api/citations/19760006102/downloads/19760006102.pdf |
| R6 | CFD of forward-motor ignition overpressure, 2012: nozzle inlet state, meshes, true cost. **Sections X and XI are sealed** | https://ntrs.nasa.gov/api/citations/20120011570/downloads/20120011570.pdf |
| R7 | Separation dynamics of the current heavy launcher that reuses this motor, 2025 | https://ntrs.nasa.gov/api/citations/20240016417/downloads/AAS_GNC_2025_SLS_Booster_Separation_1.pdf |
| R8 | Bolt torque and stress-corrosion tests on real motor cases, 1986 | https://ntrs.nasa.gov/api/citations/19860012479/downloads/19860012479.pdf |
| R9 | Combustion stability of this propellant in a T-burner, 1976 | https://archive.org/details/DTIC_ADA063465 |
| R10 | Erosive burning law scaled by a blowing wall, 2014 | https://ntrs.nasa.gov/api/citations/20140012534/downloads/20140012534.pdf |
| R11 | Booster overview for mission controllers, 2003 | https://ibiblio.org/apollo/Shuttle/Reference/SRB%20Overview.pdf |
| R12 | Structural and mechanical design of booster separation, 1985 | https://ntrs.nasa.gov/api/citations/19850008608/downloads/19850008608.pdf |
| R13 | NASA Historical Data Book table 1-38: booster empty mass and size | https://www.nasa.gov/wp-content/uploads/static/history/SP-4012/vol3/table1.38.htm |
| R14 | Compendium of flown solid motors, a technical university | https://repository.tudelft.nl/file/File_6c78225f-4ce7-4472-b36e-4d1b697fadc8?preview=1 |
| R15 | Flight report on both big motors of STS-29: mass, balance and inertia by event. **Table 3.14 only**: the rest is sealed for a planned large-booster play | https://ntrs.nasa.gov/api/citations/19900003335/downloads/19900003335.pdf |

Sealed. One **keeper** agent opens these, nobody else, until the forecast hash is public. **R2, R4, R5 and R6 mix open and sealed pages in one file.** In the first 20 minutes the keeper alone downloads them, cuts the sealed pages out and puts the rest in `open/`; all others read that and never follow those four links.

| Seal | Source and place | What you forecast |
|---|---|---|
| K1 | R2 pages 5-8 to 5-25: eighteen lot-acceptance firings, nine near 30 F, nine near 120 F | six ballistic numbers per firing |
| K2 | R2 figure 6.3-24: insulator thickness after firing at six stations, two motors plus a set of earlier ones | recession at each station |
| K3 | https://ntrs.nasa.gov/api/citations/19950018434/downloads/19950018434.pdf report pages 559 to 563 | throat bore temperature and hoop strain near tail-off |
| K4 | R4 figures 14 to 18 | thermocouple and expansion histories in a laser-heated two-thirds throat |
| K5 | R5 results, table 5 and figures 7 to 15 | which place hurts most when silent; eight smallest gaps and when |
| K6 | R6 sections X and XI | ignition pressure pulse at the tank ramp; ground pulse at three distances |
| K7 | https://ntrs.nasa.gov/api/citations/19760009081/downloads/19760009081.pdf | solid particle size in a simulated separation-motor plume, and which surfaces it marks |
| K8 | https://ntrs.nasa.gov/api/citations/19710015557/downloads/19710015557.pdf table III and figures 11 to 23 | the Apollo tower jettison motor at three temperatures; the engine atlas seals it too, so share one keeper copy |

Would not open: the maker's two conference papers (AIAA 1976 and 1978), the DTIC copy of R9, any catalogue sheet by the later manufacturer. The two papers describe the grain; if you obtain them lawfully, section 5 becomes a blind test and the keeper takes them first.

## 2. Identity and every published dimension

| Quantity | Value | Mark and source |
|---|---|---|
| Count | 8 per booster, 4 in the nose frustum, 4 outside the aft skirt; 16 per flight | [P] R3 |
| Outside diameter, maximum | 12.88 in (327 mm); 12.85 in quoted in R11 | [P] R3, R11 |
| Length, maximum | 34.6 in (879 mm); 31.1 in quoted in R11; drawing: 31.00 in from the case front face to the cover plus 1.89 in of starter fittings ahead | [P] R3, R11, R2 fig 3.1-2 |
| Mass, maximum | 154 lb (70 kg); 152 lb expected | [P] R3, R11 |
| Propellant mass, weighed | 76.7 lbm (hot motor), 77.3 lbm (cold motor); 70.6 lb in R11 | [M] R2 |
| Throat diameter | 3.13 in (79.5 mm), area 7.694 in2 (49.6 cm2) | [P] R4, [C] |
| Nozzle cant | 20 degrees between motor axis and nozzle axis | [P] R3 |
| Exit inside diameter | 7.75 in scaled from R1 fig 2-4, so area ratio about 6.1 | [C], +-0.3 in |
| Case | one piece, cylinder with integral front dome; length 23.4 in, wall 0.50 in scaled from the drawing | [C], +-0.05 in |
| Case and aft closure alloy | 7075-T7351 on the 1981 drawing; the bolt tests say 7075-T73 forging | [P] R1, R8 |
| Throat insert | ATJ bulk graphite, slurry-moulded, later isostatically moulded | [P] R2 |
| Exit cone | 1018 to 1025 carbon steel, threaded into the closure | [P] R1 |
| Closure insulation | silica-loaded nitrile rubber | [P] R1 |
| Closure insulation before firing, mean at stations 1, 1A, 2, 3, 4, 5 | 0.236, 0.234, 0.190, 0.198, 0.183, 0.232 in | [M] R2, given to you as input |
| Case liner | UTL-0040B | [P] R1 |
| Seals | redundant Viton O-rings at every pressure joint | [P] R1 |
| Starter adapter and starter case | 303 stainless steel | [P] R1 |
| Adapter-to-case bolts | A286 stainless, installation torque 50 in-lb | [P] R8 |
| Aft motor outer insulation | cork, 0.25 in | [P] R1 |
| Nose-motor cover | 321 stainless plate and back, 304L torsion hinge pin | [P] R3 |
| Propellant | named UTP-19,048 in public reports; about 2 % aluminium; treat as the constants below and nothing more | [P] R3 |
| Burning rate | 0.8 in/s at 1,500 psia and 70 F; exponent 0.45 | [P] R3 |
| Density | 0.0614 lb/in3 (1,700 kg/m3) | [P] R3 |
| Theoretical specific impulse | 250 s | [P] R3 |
| Propellant strength and stretch at 70 F | 200 psi, 40 % | [P] R3 |
| Maximum expected pressure | 2,220 psi | [P] volume 3 of the 1994 report |
| Bulk temperature limits | 30 to 120 F in R3; 20 to 120 F in the 1993 test plan | [P] |
| Outside case temperature limit | 290 F after heat soak | [P] volume 3 of the 1994 report |

7075-T7351 is a stress-relieved plate and bar temper. A forging in the overaged condition is T73, or T7352 if compression-relieved. R8 calls the case a forging, so carry T73 and say why. Overageing gives up some 10 to 15 % of T6 strength [G] to stop stress-corrosion cracking across the short-transverse grain, where the bolt holes load it.

### The burn-time quarrel, settled

The report defines its times on the pressure trace (R2 fig 5.1-1). Web action time runs between tangent-bisector points at the start and the end of the plateau. Total time ends when pressure has fallen to half its value at the end of web action. Action time runs further down the tail.

| Published figure | What it is | Verdict |
|---|---|---|
| 0.8 s, 0.805 s (R3, R2) | the **maximum allowed** web action time | a limit, never a measurement |
| 0.612 s at 129.5 F, 0.736 s at 22.2 F (R2) | **measured** web action time | use these [M] |
| 0.678 s at 70 F | log interpolation between the two | [C] |
| 0.781 s and 0.937 s (R2) | measured total time, hot and cold; limit 1.050 s | [M] |
| 0.7 s (R12) | rounded nominal web time | consistent |
| 1.02 s (R6 and a 1988 reference manual) | close to the total-time limit, not to any measured web time | quote only as "allowed end of useful push" [C] |
| 0.55 s with 22,505 lbf (R11) | 12,378 lbf.s, below the required 14,000 | cannot be web action time with that thrust; 0.655 s would close the books [C] |
| 1.2 s (an encyclopaedia page only) | on both traces pressure is still 100 to 180 psia at 1.2 s | end of visible flame, not of useful push [M trace, C reading] |

Thrust too: 18,500 lbf is the **minimum** web-average, 29,000 lbf the **maximum** ever allowed, 22,505 lbf a 70 F average. Measured web averages are 23,874 lbf hot and 20,211 lbf cold [M]. A 2012 simulation tuned its nozzle to 18,500 lbf (R6), so its plume is 8 % (cold) to 23 % (hot) too weak for a measured motor [C].

## 3. The two firings that anchor everything

| Quantity | Hot, 129.5 F | Cold, 22.2 F |
|---|---|---|
| Web action time, s | 0.612 | 0.736 |
| Web-average thrust, lbf | 23,874 | 20,211 |
| Greatest thrust, lbf | 24,199 | 20,608 |
| Web action impulse, lbf.s | 14,600 | 14,866 |
| Action impulse, lbf.s | 18,455 | 18,415 |
| Pressure at end of web action, psia | 1,886 | 1,617 |
| Start interval, s | 0.034 | 0.054 |

All [M], R2 fig 5.2-1. The maker's own row checks: average thrust times web time returns the impulse to 0.07 % [C].

What the sums already say [C]:
- Area under the pressure traces: 1,551 and 1,553 psia.s. Characteristic velocity c* = (integral P dt) At g0 / W = 1,525 and 1,516 m/s. They agree to 0.6 %.
- Delivered specific impulse at sea level 240.6 and 238.2 s.
- Thrust coefficient over the web 1.606 and 1.597. One-dimensional theory at area ratio 6 and sea level gives 1.62 to 1.64. So the stand reports the resultant along the nozzle, not its component along the motor axis: that component would be 6 % lower. Fix this before comparing side loads.
- In flight the ambient pressure is nearly nil, which adds pa x Ae = 674 lbf, 2.8 %.
- Temperature sensitivity of pressure: 0.15 % per F, 0.27 % per K. With exponent 0.45, sensitivity of burning rate at fixed pressure is 0.082 % per F.
- **Hot and cold motors deliver the same total push to 0.2 %. They differ in when** (section 13).
- 20.9 % (hot) and 19.3 % (cold) of the push arrives after the end of web action.

Digitise both transducers again, with error bars. Your integral must return the printed impulse through one thrust coefficient to 0.5 %.

Explain: a bump at 0.10 s about 1 to 2 % above the dip that follows; a hot plateau that sags and a cold one that rises by about 4 %; the knee; the fast fall; a foot that is still near 100 psia at 1.2 s hot. The saw-tooth on the thrust trace between 0.05 and 0.2 s is the test stand ringing after a step load: pressure does not show it. Model the stand as one damped oscillator and convolve; never fit the motor to it.

## 4. State points, station by station

One-dimensional, gamma 1.22, area ratio 6.0, c* as measured [C]. Temperatures assume molar mass 25 [G]; only the ratio of temperature to molar mass is fixed by c*.

| Station | Mach | Pressure hot / cold, psia | Temperature hot, K | Speed, m/s | Density hot, kg/m3 |
|---|---|---|---|---|---|
| Head end, transducer | 0 | 1,932 / 1,645 | 2,976 | 0 | 13.5 |
| Aft end of the port, first flow | 0.099 | 1,920 / 1,635 | 2,973 | 109 | 13.4 |
| Throat | 1.000 | 1,083 / 922 | 2,681 | 1,043 | 8.4 |
| Exit | 2.96 | 45.9 / 39.1 | 1,516 | 2,321 | 0.63 |

- Mass flow hot 99 lbm/s (45 kg/s); port mass flux at the aft end 2.2 lbm/(s.in2), 1,570 kg/(m2.s), at the first instant.
- Exit pressure over ambient at 140,000 ft (0.03 psia [G]; take the 1976 standard atmosphere): about 1,500. The jet turns 60 to 77 degrees at the lip for gamma 1.30 to 1.18 [C]. Gamma in the cold expanding plume rises, so freeze-out changes the edge by ten degrees and more: a constant-gamma plume is wrong exactly where it touches the tiles.
- R6's nozzle inlet, 6,267.6 degrees with molar mass 28.7, returns c* 1,540 m/s if the degrees are Rankine [C]: good for thrust. But 3,482 K is some 500 K above what c* suggests at molar mass 25, so never feed it to a radiation sum.
- Use an equilibrium composition with condensed alumina from a public code (Cantera with NASA polynomial data, or NASA CEA). Freeze it a little after the throat, then finite-rate CO, H2, OH, HCl. Show frozen, finite-rate and shifting on one chart: shifting to exit is the upper bound, frozen from the chamber the lower.

## 5. The fuel shape: an inverse problem with a weighed answer

### What is public
R1 figure 2-4 shows the section: a case-bonded grain with **sixteen parallel-sided radial slots** opening into a round bore. Four and a bit slots show in a quarter circle at 22.5 degree pitch, so N = 16 [C]. Slot roots are rounded, vane tips slightly rounded, slots run out in the front dome, the aft face is free and bevelled. Scaled by the 12.85 in outside diameter: bore radius 3.32 in, slot tip radius 5.35 in, slot width 0.60 in, bonded radius 5.91 in, length 19.4 in [C].

The drawing is not to scale. Its volume gives 66 lbm; the scale said 76.7 [C, M]. So the shape is unknown and the mass is known: solve for it.

### Why the shape makes a flat trace
Side walls of a slot burn away from each other. Their length stays, so they are neutral. The slot root and tips grow. The vane tips at the bore shrink. The vane is a wedge, thin at the bore: it burns through there first and its edge retreats outward. Neutral plateau, then a quick fall as vanes vanish, then slivers between the roots along the wall. A straight-slot grain with one web thickness ends abruptly in theory. Slivers make the foot.

Our two-dimensional fit (minimum-distance burnback, one-volume ballistics, both motors at once, weight held) gives bore 3.37 in, slot 0.36 in, tip radius 5.18 in, outer web 0.70 in, and an rms error of 102 psi hot and 116 psi cold [C]. It is about 15 % high at the bump, falls when the real trace is level, and lands within 10 % at the knee. **A constant-section slot grain is refuted as the whole story.** Candidates for the missing piece: dome run-out, aft face, taper, larger root fillets, two depths of slot, erosion. Find which the data demand.

### The method to use
1. **Forward model.** Level-set burnback in three dimensions on one of 32 sectors: d(phi)/dt + r |grad phi| = 0. Fifth-order WENO in space, third-order TVD Runge-Kutta in time, spacing 0.25 mm (vane tips are ~18 mm across), re-distancing with a subcell fix, narrow band. Case wall and liner as an inhibited boundary by ghost values, never by clipping, or slivers get the wrong area. Burning area from the delta-function integral and again from marching cubes; they must agree to 0.3 %.
2. **Fast twin.** The minimum-distance function of the starting surface gives burnt distance at once when r is uniform. Cost: seconds. Use it for inference, the level set for proof and for non-uniform r.
3. **Unknowns.** Bore radius, slot width, tip radius, root fillet, tip fillet, axial taper, dome run-out radius, aft bevel, burning-rate coefficient at two temperatures, exponent (prior 0.45 +- 0.03), c* efficiency, throat change with time, erosive constant. Hold density and weight as strong evidence.
4. **Evidence.** Both pressure traces, both weights, the ballistic table, the scaled drawing with 8 % error on every proportion, and one manufacturing fact: a test plan refuses any void that leaves less than 0.3 in of web, so the design web is well above that [P].
5. **Inference.** Bayesian: Gaussian-process discrepancy with a 30 ms length scale, NUTS or an affine-invariant ensemble on the fast twin, then importance re-weighting on 200 level-set runs. Report the posterior of the **shape**, not one best shape. Expect a ridge: slot width trades against burning rate, erosion trades against fillet radius. Break it with the two temperatures: geometry is common to both, rate is not.
6. **Decision rule.** If the posterior keeps two families of shapes, carry both to the page's error band and to every blind forecast.

Traps: separate shapes for the two traces; a free exponent, with which pressure and time fit any web; calling this fit a validation. The eighteen sealed firings are the validation.

## 6. Interior ballistics

### Zero-dimensional core
Mass: d(rho_g V)/dt = rho_p A_b r - P A_t / c*.
With RT = Gamma^2 c*^2: dP/dt = (RT/V) [(rho_p - rho_g) A_b r - P A_t/c*] while temperature is steady.
Rate: r = a(T_b) (P/P_ref)^n; a(T_b) = a_ref exp(sigma_p (T_b - T_ref)).
Equilibrium: P = (rho_p a K_n c*)^(1/(1-n)) in consistent units, K_n = A_b/A_t about 210 to 230 at the start [C]. The exponent 1/(1-n) = 1.82: **a 1 % error in burning area is a 1.8 % error in pressure**. That is why the trace is such a good ruler of shape.

### Clocks
| Process | Time | Consequence |
|---|---|---|
| Sound, head to aft and back | 1.0 ms [C] | pressure is nearly uniform |
| Emptying the free volume, V/(A_t c* Gamma^2) | 6 ms at start, 12 ms at burnout [C] | quasi-steady on the plateau; needed at rise and knee |
| Gas crossing the port | about 10 ms [C] | aluminium burns inside, mostly |
| Pressure rise | 34 to 54 ms [M] | seals and cover see this one |
| Tail, from knee to 10 % | 200 to 300 ms [M] | twenty times the emptying time, so it is **fuel**, not storage |
| Heat through 25 mm of graphite | L^2/alpha, tens of seconds | the metal never knows |

Transient flame response matters only at rise and knee (Zeldovich-Novozhilov, or dr/dt = (r_qs - r)/tau, tau = alpha_p/r^2, below 1 ms here [C]). Drop it if it moves nothing by 0.5 %.

### Start
Impose the measured rise. The starter is a sealed black body to you and to the page: give it an inflow history that reproduces the first 50 ms, label it "boundary condition from the trace", show and explain nothing inside it. Its outline may follow the published drawing.

### Low-pressure tail
Below about 500 psia the exponent need not be 0.45, and heat loss matters. Fit a second exponent only if both motors demand the same one. There is no dp/dt extinction here: fuel mass must close to the weighed value, and it does within the reading error.

### One-dimensional and three-dimensional flow
Head-end pressure is what the gauge reads; aft stagnation pressure is what the nozzle feels. Difference about gamma M^2 = 1.2 % at the start [C], falling as the port opens. Solve quasi-one-dimensional Euler along the port with mass addition; keep the axial momentum of blown gas at zero. Then steady three-dimensional RANS on a sector at six burnt distances: static drop, wall shear on vanes, recirculation round the submerged nozzle lip, gas angle into the canted throat.

## 7. Erosive burning: measure how small it is

The usual fear applies below a ratio of about 2 to 3, above Mach 0.2 to 0.3. Here the ratio is 5.8 (fitted shape) to 6.8 (drawing), aft port Mach 0.09 to 0.10, dynamic head 12 psi [C]. The base rate is high, near 25 mm/s, and strong blowing lifts the boundary layer off the wall. Both argue for little erosion. Two laws disagree, so run both:

**Lenoir-Robillard**: r_e = alpha G^0.8 D_h^-0.2 exp(-beta r rho_p / G). With alpha 2.86e-5 (SI), beta 53 and D_h 56 mm it adds 4.4 mm/s, 18 %, at the aft end at time zero; beta 70 gives 11 % [C, constants G]. That would lift head pressure by a visible hump: length-average added rate x 1.82.

**Blowing-wall law (R10)**: base friction Cf0/2 = (1.325/8)/[ln(k_s/(3.7 D))]^2; blowing Bf = (v_w/U)/(Cf/2); Cf/Cf0 = 1/(1+Bf)^(1/2); New McDonald number N = sqrt[(Cf/2)(U/v_w)]; added rate = 0.03076 N - 0.01516 in/s for N >= 0.4928, else none [P]. It has a threshold. With v_w = rho_p r/rho_g near 3 m/s and U at most 109 m/s, evaluate N along the port at each instant.

**The measurement.** The traces show a bump of 1 to 2 % at 0.1 s [M]. Whatever part is erosive cannot exceed it, after subtracting the starter's leftover gas and the geometric change of area in the first millimetre. Turn that into a one-sided 95 % bound on the added rate at the aft end, marginal over the shape posterior. We found none published for this motor. Search JANNAF abstracts before claiming.

Decision rule: if N stays under its threshold everywhere after 50 ms, drop erosion from the page and say so. If the bound excludes Lenoir-Robillard with textbook constants, publish that, with the reason (blowing).

Erosion also leaves a taper along the grain, so a softer knee and a longer tail: check both.

## 8. Clean smoke: two per cent aluminium and why not zero

Aluminium raises flame temperature and specific impulse. Large boosters of the same era carry 14 to 19 % [P, R14]. Here it is capped at 2 % because alumina droplets scour the tiles and fog the windows [P, R3]. Full oxidation of 2 % gives 3.78 % alumina: 2.9 lbm per motor, 47 lbm for sixteen [C].

Why any at all: clean gas rings. Droplets drag against the sound and damp it. Damping is greatest when omega tau = 1, tau = rho_d d^2/(18 mu): droplet size 9.9 um at 900 Hz, 6.5 um at 2,100 Hz, 5.3 um at 3,200 Hz [C]. R9 gives those as the motor's first axial and first two tangential tones [P]. Our check: sound speed 1,083 m/s gives 985 Hz axial and, in the emptied case, 2,125 Hz tangential [C]. In the fresh 85 mm radius bore the tangential tone sits near 3,700 Hz and slides down as the slots open: compute the eigenvalues of the true cavity at ten burnt distances with a Helmholtz solver (FEniCSx or Gmsh plus SLEPc), complex impedance at the throat.

Balance for each mode: growth = pressure coupling + velocity coupling - nozzle - droplets - flow turning - wall. Nozzle damping for a short nozzle scales as (a/L) M (gamma+1)/2, about 200 per second for the axial mode [C]. R9 gives a measured response of the fuel at 2,200 Hz; use its whole fit, with its scatter. Show the margin as a band and the pulse tests as the check: motors were pulsed by 5 % at 200 and 400 ms and rang down [P, R3]. No advice on additives.

Droplets for the flow: Eulerian size classes at 1, 2, 4, 8, 16 um, drag by Schiller-Naumann with a rarefaction correction (Knudsen number exceeds 0.1 beyond the exit for the small ones), heat by Ranz-Marshall, mean size from Hermsen's correlation on throat diameter and pressure. State that size as a forecast against seal K7.
- Stokes number in the throat, tau U_t/R_t: 0.19 at 2 um, so droplets nearly follow; 4.7 at 10 um, so they lag, lose thrust and overshoot the turn [C]. In the cant they cross streamlines and strike one side of the cone. 
- Expect two-phase loss of a few tenths of a per cent, against several for metal-rich fuel [G]. Compute both, same nozzle.
- Phase change of alumina at 2,327 K happens inside the exit cone: droplets hold their temperature on a plateau, which feeds light. Allow supercooling of a few hundred kelvin as a band.

## 9. Nozzle, canted 20 degrees

Shape: a re-entrant graphite inlet standing about an inch and a half proud of the closure, a 3.13 in throat, a short straight steel cone, area ratio near 6.1. The bend is all upstream of the throat: gas leaves a round port and turns 20 degrees into a tilted hole.

Solve and show:
- **The sonic surface is tilted and warped.** A one-dimensional throat misses it. Three-dimensional RANS, k-omega SST with a compressibility correction and a rough wall, y+ below 1 on the graphite, 4, 8 and 16 million cells, half model. Repeat with Spalart-Allmaras; the spread is model error.
- **Side load on the closure.** F sin 20 = 8,280 lbf (36.8 kN) at full thrust [C], in bending through the closure joint, plus the off-axis part from the uneven inlet. Wall-pressure integral and momentum balance must agree to 1 % of it.
- **Discharge coefficient** at throat Reynolds number near 7 million [C-order]: expect 0.985 to 0.99 from throat curvature. Without it your c* absorbs the error.
- **Separation on the sea-level stand:** exit 46 psia against 14.7. None on the plateau. In the tail, exit pressure crosses the usual separation limit (0.3 to 0.4 of ambient) once chamber pressure drops to about 200 psia [C]. Thrust below that is not flight thrust, so correct the last tenth of a second of the stand trace before you use it at altitude.

Throat change: graphite loses carbon to H2O, CO2 and OH. With a bore this cool for most of the burn, loss is kinetic, not diffusion-limited. Expect microns to tens of microns [G]: c* and Cf stay level through the web. Above 0.2 mm, suspect your heat transfer.

## 10. Heat: the motor that ends before its nozzle knows

Penetration depth sqrt(alpha t) at 0.7 s: 4.7 mm in graphite, 0.28 mm in rubber [C].

**Throat.** Bartz in the original form with the sigma property factor, then corrected by the RANS wall flux. h near 29 kW/(m2.K) at the throat, hot motor [C]. Conduct in two dimensions, with conductivity falling from about 110 to 35 W/(m.K) and heat capacity rising from 0.7 to 2.1 kJ/(kg.K) between room and 3,000 K, grain direction kept (with-grain and across-grain differ by about 20 to 30 % [G; use a public graphite database]). A constant-property sum is 300 to 700 K wrong at the bore. Forecast bore temperature at the end of web action, at the end of total time and at 2 s, and store it against seal K3 before anyone opens it. Our own rough sums span 1,000 K with the choice of h and k [C], so they are no answer.

**The laser twin.** R4 heated a two-thirds-size throat with a carbon-dioxide laser for one second. The report states the flux as 2,100 W/cm2 and also as 16.57 BTU/(in2.s). Those differ by 29 %: 2,100 W/cm2 is 12.84 BTU/(in2.s) [C]. Run both and let the sealed thermocouples say which was applied. That settles a printed contradiction and validates conduction and expansion with no combustion doubt.

**Insulator.** Silica-loaded nitrile rubber on the closure, 0.18 to 0.24 in. In-depth pyrolysis (Arrhenius, two reactions), gas blowing, char with silica melt, surface recession by chemistry and by shear. Solver: PATO or your own one-dimensional charring code, verified against the Stefan solution and a published code comparison. Let your own flow field say which station loses most. Forecast remaining thickness at the six stations, hot and cold, against seal K2. Required: 1.25 on thickness [P]. Trap: char is not virgin rubber. State which thickness you compare, and let heat go on after flame-out.

**Case wall.** Bonded fuel is the insulation until the web is gone. Flame touches the liner only in the tail, at falling pressure. Long after, heat from slag, rubber and graphite soaks out. The limit outside is 290 F [P]. Solve ten minutes of soak, still air on the stand and near vacuum in flight.

**Exit cone.** Bare carbon steel, no cooling, no liner. It survives by time alone. Compute wall temperature along it at 0.7, 1.2 and 5 s, and its glow or lack of it.

## 11. Structure

### The numbers that size it
Blow-off load on the closure at 2,220 psi over the bore: 241,000 lbf (1.07 MN) [C]. Hoop stress p r/t at 0.50 in wall: 26 ksi; at 0.45 in 30 ksi; at 0.35 in 38 ksi [C]. The barrel is lightly stressed. The weak places are the thread, the front-boss bolts, the mounting holes and the bond.

The closure screws into the case. The drawing (R2 fig 3.1-4) shows threads between two O-ring grooves on a stepped plug. Model them as real helices in the solid, as an axisymmetric elastic-plastic contact in the sums. The first engaged thread carries 25 to 35 % of the load unless the plug and case share strain well [G]; report your own share per thread. Average shear over one inch of engagement: about 13 ksi [C].

Factors: use 1.4 on ultimate and 1.1 to 1.25 on yield for a flight case unless you find the motor's own figures. Margin of safety MS = allowable/(factor x stress) - 1. Allowables from a public metals handbook, by product form, grain direction and soaked wall temperature.

### Fuel grain
Nearly incompressible, viscoelastic: Prony series with a WLF shift, bulk modulus 1 to 2 GPa [G], mixed-pressure elements (Q2/P1) or the solution locks. Stress-free temperature is unknown: sample it and say so. Cases: cool-down to 20 F, then fast pressurisation in 35 to 55 ms. Peak strain sits at the slot roots. Compare with 40 % at 70 F and slow rate [P], shifted to temperature and rate, never raw. Bond line: peel stress at the ends of the grain, energy release rate by virtual crack closure for an assumed debond of 5, 10, 20 mm.

Pressure stretches the bore: fuel, being nearly incompressible, follows the case. Case strain at 26 ksi is 0.25 %; the slot width change is larger. Feed the deformed port back to ballistics once: expect about 0.5 % [G].

### Throat insert
At first heat the bore wants to grow and the cold ring outside holds it: hoop compression at the bore, tension at the back later if heating goes on. Say from your own solution which phase the fire ends in, and at which moment back-face tension would first exceed the tensile strain limit had the fire gone on. Show that clock. A real one did crack in a lot test in December 2000 [P, R4]; examine fit in the taper, handling, and cooling after the fire as well as the flame. Graphite needs a Weibull statement (modulus 8 to 12 [G]), not a yield check, and separate limits in tension and compression.

### Load cases, each with a margin for every loaded part
| Case | Conditions | Governs |
|---|---|---|
| 1 | 2,220 psi, 120 F fuel, warm case | thread, closure, front bolts, case barrel |
| 2 | rapid rise, 20 F | grain slot roots, bond, seals |
| 3 | thrust 29,000 lbf at 20 degrees, one motor's mounting | mounting holes, case skirt, bending at the closure joint |
| 4 | lift-off and boost random vibration; levels in the 1994 report, volume 2 | cover hinge, frangible link, starter tube as a cantilever, grain |
| 5 | separation shock from the vehicle's release bolts | graphite, bond lines, transducer |
| 6 | aerodynamic heating to 1,600 F on the nose cover [P, R3] | cover seal, link, spot welds |
| 7 | hot-cold cycles over the storage life | bond, slot roots, insulation cracks |
| 8 | sea impact of a spent booster [P, R4] | aft motors |
| 9 | soak-out | O-rings, adhesive, case strength |

Bolts at the front boss: A286 into 7075-T73, installed at 50 in-lb. R8 turned them 90 degrees past that and yielded the aluminium threads, not the bolts. Rebuild the torque-tension line with friction 0.10 to 0.20 and preload scatter +-30 % [G]. The joint must not gap at 2,220 psi.

### Seals: ask the question the accident board taught
Pressure is up in 35 to 55 ms, the joint opens as the case swells, and a Viton ring at 20 F is sluggish. Compute: gap opening against time from case 2; ring rebound against time from a rubber relaxation law at 20, 70 and 120 F; ratio of the two. Criterion: ring stays in contact with at least 5 % squeeze [G] while the gap opens. Two grooves on each joint, primary and secondary, with a leak-check path between. Publish the closest approach. Predict jet heating at the primary only if gas can reach it.

### Tolerances
Monte Carlo of 100,000 draws on: throat diameter, closure thread pitch and lead, O-ring groove depth and ring diameter, insert taper to closure taper and its adhesive film, cone-to-insert gap (held on purpose: heat closes it), nozzle clocking against mounting holes. Outputs: squeeze, insert-to-closure film, thrust-vector angle. The 1975 study allowed 1 degree on the 20 degree angle and 2 degrees on the 40 degree angle [P, R5]; your motor stack must fit inside that. We found no printed tolerances: every one you choose is [G].

## 12. The door that stops itself

The four nose motors point up and in toward the spacecraft. Nothing solid may leave. Each wears a hinged steel cover that motor pressure throws open and that never comes off [P, R3]. A frangible stainless link breaks, the cover swings, and its own hinge pin twists plastically and eats the energy. At 151 degrees a ratchet catches; at 155 a secondary stop bends; it rests near 166. It must pass 145 degrees to clear the jet and never reach 180, where it would strike the skin. A pin takes about 1,000 degrees of twist before it breaks.

Solve it: rigid cover, moment from the emerging jet against angle (three CFD angles, then a fit), torsion of a solid 304L bar with rate-dependent hardening (Johnson-Cook), secondary stop as a plastic cantilever, ratchet as a one-way constraint. The surplus shows as stop angle. Test: predicted rest angle against the published 166 degrees, with cover mass and pin diameter taken from drawing and stated as [C]. Aft covers are thrown clear, behind the ship.

## 13. The push: sixteen motors and one gap

Geometry [P, R5 fig 1]: nose cluster of four in a box about vehicle stations 287.5 and 299.5; aft four at station 1884.5 on a 106 in radius, three in a row 12 in apart and one beyond a post, 16 to 18 degrees further round (the figure is blurred). Thrust lines sit 20 degrees round from the line of centres and 40 degrees in the fore-aft plane. The drawing is small. We read the 40 degrees as measured from the sideways direction, so 77 % of the thrust pushes outward [C]. **Confirm that first**: read from the long axis instead, it would be 64 %. Rebuild from R5, R12 and R7 and prove the signs with the known outcome, down and out from the pilot's view.

Conditions for the study [P, R5 inputs]: separation is commanded 2.5 s after both big motors fall below 50 psi; the boosters still push about 30,000 lbf, fading; the ship accelerates at 0.9 g. Two starting states: design (75 psf, attack 15 degrees, slip 15, roll 5, pitch -2, yaw -2 degrees per second) and worst without a fault (70.1 psf, 3.3, -8.8, 5.0, 0.7, -0.6). The study used the minimum motor: 74,667 lbf for four, 0.75 s, 0.125 s late.

Equations: two boosters and the ship as three rigid bodies, quaternion attitude, mass and inertia with time. m dv/dt = thrust + aero + residual big-motor thrust; I domega/dt + omega x I omega = sum of moments. Sixteen measured thrust histories, each with its own fuel temperature, start delay (30 to 100 ms allowed [P]) and strength. Integrate with a fixed 0.5 ms step or an 8th-order Runge-Kutta; energy and momentum books to 1e-6.

Mass and balance: empty booster 79,406 kg [P, R13]. Motor alone at separation 144,009 lb, balance point at station 1,314.8, pitch inertia 6,542.6, read as thousand slug.ft2 [P, R15 table 3.14]. Nose parts and aft skirt are the rest; with 35 to 55 % of it forward, the whole balances at station 1,270 to 1,320 with yaw inertia 1.3 to 1.5e7 kg.m2 [C, split G]. Find the real split.

Scale of things [C]: all eight give 6.3 m/s sideways and about 3 m in the first second, from a starting gap of one inch at the forward fitting. The nose is further from the balance point than the tail, so equal clusters swing the nose out at roughly 7 to 10 degrees per second. One silent motor changes that by 3 to 6. Step and swing compete at each fitting: **the ranking of the sixteen cannot be guessed from the push alone**.

Aerodynamics: Mach 4 to 4.5, so shocks from each body strike the other and jets block the stream. Two tables, jets on and jets off. Make them from 60 inviscid runs (Euler with adjoint-adapted cut cells, Cart3D-class or SU2) over gap, yaw, slip, thrust level 100, 50, 10, 0 %, then correct with six viscous runs. Gaussian process with leave-one-out error. Quasi-steady is fair: a body moves 3 m while flow crosses it in 35 ms, reduced frequency below 0.05.

Bodies: NASA's free shapes (https://github.com/nasa/NASA-3D-Resources, `Space Shuttle Parts` and `Space Shuttle (C)`), in inches: booster 1,781 by 146, tank 1,880 with fittings, orbiter 1,471 [M]. Booster and tank have 237 and 22 open edges [M]: close them before any run.

Gap: exact distance between watertight meshes (GJK on convex parts, bounding-volume tree), eight named pairs, at every 2 ms.

Then the map: sixteen motors x {silent, 50 ms late, 100 ms late, cold among hot} x both states x 2,000 draws. The present launcher asks 99.865 % success at 90 % confidence for normal flight and 99.725 % with a failure [P, R7]. Zero failures in 1,705 and 837 draws meet those [C]; 2,000 and 1,000 leave room.

Sobol indices for the smallest gap over: slip angle, balance point, residual thrust mismatch, start scatter, fuel temperature, motor silent, table error. If table error leads, say the ranking is not settled and what would settle it.

Check against history before trusting the map: rerun the 1975 cases with their motor and their states, forecast stored, then open seal K5.

## 14. The plume and what it touches

- At 140,000 ft the jet balloons. Barrel shock and Mach disc tens of metres out; four jets merge with shock sheets between them; the Mach 4 stream bends them. The nose jets cross in front of the ship's windows. On flights the ship fired its own nose thrusters at the same moment to push the smoke off the glass [P, R6]. Post-flight inspectors still found motor residue on the windows [P, https://ntrs.nasa.gov/api/citations/19900016724/downloads/19900016724.pdf].
- Continuum or not: gradient-length Knudsen number Kn = (lambda/rho)|grad rho|; above 0.05, continuum fails. It fails in the backflow round the lip and in the far jet. There use a collisionless expansion from the breakdown surface, or DSMC (SPARTA) on one plane only. State the area affected.
- Mesh: overset or adaptive Cartesian, 5, 14 and 35 million cells for a cluster of four, cells of 2 mm at the lip, frozen multi-species gas with droplets one-way. R6 used 50 million points and 836,200 processor hours for the unsteady pulse. Run the steady plume at 100, 50 and 10 % thrust, and the pulse once in axisymmetric form with a blast-wave law outward.
- Loads: pressure from the normal momentum of the jet (modified Newtonian as a check, 2 q sin^2), convective heat by reference enthalpy, droplet hits by mass flux times cos theta times size and speed. Tile harm scales with particle energy flux; map kinetic energy per area, in J/m2, and residue in mg/m2. No claim about broken tiles without an open test law.
- Compare the 2 % motor with a **calculated** 16 % jet of the same thrust. Label it calculated, never built.
- One motor silent: its closed door now faces three jets. We found no published case. Does the door stay shut?

## 15. Temperature, age, and everything that can go wrong

Temperature: carry 22, 70 and 129.5 F through every section. On the vehicle, sun and cold tank make the sixteen differ: the plateau ends 124 ms apart between extremes [M]. Fold that into the map.

Age: fuel hardens by oxidation and cross-linking, bonds creep, rubber cracks where bent. The maker planned accelerated ageing at two temperatures with pulls to twelve months and fired motors after five years [P, R1]; eleven-year-old motors were fired later as overtests [P, R2]. Model strain capacity and modulus as first-order Arrhenius, 80 to 100 kJ/mol [G], storage history as input. Output: slot-root strain margin against years, as a widening band. No life claim.

| Failure | Cause | First sign in your solution | What the page shows |
|---|---|---|---|
| Silent motor | no start | no pressure; door shut | the gap closing |
| Late motor | start lag above 100 ms | yaw rate kick, then recovery | two dots out of step |
| Crack in the fuel | cold, age, slot-root strain | step up in burning area, pressure x (area)^1.82 | trace climbs past 2,220 psi line |
| Debond at the wall | peel at grain end | extra area late; case wall hot early | glow behind the wall |
| Gas past a seal | cold ring, gap opens | ring loses contact in the rise | jet at the joint, temperature only |
| Cracked throat | fit, residual stress, cooling | tension limit reached at the back face | clock to cracking |
| Cone loosens | thread heating | thread preload gone after soak | cone temperature |
| Door fails | link too strong or pin breaks | angle under 145 or over 180 | door in the jet or on the skin |
| Tone | droplet damping lost | growth rate above zero | ring on the trace |

Each is a run. No run, no row on the page.

## 16. Numerical plan

| Job | Tool | Size | Cost [C] | Stops when |
|---|---|---|---|---|
| Shape inference | own code, distance-function twin | 200,000 ballistic runs | 60 core-h | posterior stable to 2 % |
| Level-set burnback | own code, compiled | 1/32 sector at 1.0, 0.5, 0.25 mm | 40 | area GCI below 0.3 % |
| Heat and charring | PATO or own 1D, 2D graphite | 200 to 1e5 cells | 60 | bore within 10 K between grids |
| Structure | CalculiX or Code_Aster | 2D axisymmetric all cases, 3D joint and bolts 2M nodes | 300 | thread load share within 2 % |
| Modes, chemistry, scatter, separation draws | SLEPc, Cantera, own code | | 500 | |
| Port flow | OpenFOAM or SU2, sector | 3M at six burnt depths; 1 and 9M at one | 400 | port drop GCI below 5 % |
| Full second, moving wall, droplets | same, axisymmetric plus one 3D sector | dt 1e-6 s, 1.4 s in 2D; 3D windows of 5 ms | 900 | mass closes to 0.1 % |
| Canted nozzle | same, half model | 4, 8, 16M | 1,000 | side load GCI below 1 % |
| Cluster plume | adaptive or overset, 4 jets | 35M once at full thrust; 14M at three thrusts, one silent, second closure; 5M at three | 4,000 | plate pressure within 10 % between two grids |
| Separation tables | Euler, adapted | 60 x 5M, six viscous | 1,600 | leave-one-out below 5 % of the restoring force |
| Pictures and film | path tracer on a card | | 24 card-h | |

Costs assume 20 us per cell per implicit step, 10 for Euler, 2,500 to 5,000 steps [G]. Time a small run of each first. Any mesh with fewer than eight cells across the flow at the lip is a picture, not a result.

Code checks first: level set on a burning cylinder, an exact star, a cone tip; one-volume code on power-law equilibrium; conduction on the half-space error function; charring on Stefan; lip turn on Prandtl-Meyer; droplet relaxation on the exponential; Lame thick cylinder; torque-free precession; sphere-pair distance.

## 17. Money

| Block | Sum |
|---|---|
| Light work | 960 core-h x $0.0275 = $26 |
| Sector and nozzle flow | 2,300 x $0.0375 = $86 |
| Cluster plume | 4,000 x $0.0375 = $150 |
| Separation tables | 1,600 x $0.0375 = $60 |
| Card time | 24 h x $4 = $96 |
| Generated picture targets | $25 |
| **Sum** | **$444**; with a quarter spare $555; **cap $560** |

Prices are planning values [G]: read the live price first and rescale hours, not scope. Order of cuts: the third plume level, then the second closure in the plume, then late-motor runs beyond the nose cluster. Never: shape inference, the eighteen firings, the laser twin, symmetry tests, the full disassembly test, the hand.

## 18. Validation: what, how, and in which order

One keeper opens sealed pages and hands out only inputs: fuel weight, test temperature, place of a measuring station. Forecast files carry value, 95 % band, geometry hash, code commit. Post the hash publicly; then the keeper opens the seal and scores. A result file made on an older shape is void. No refit after opening: a changed model is a new entry beside the old one.

| Seal | Forecast | Pass |
|---|---|---|
| K1 | web time, web impulse, action impulse, end pressure, mean and peak thrust for 9 cold and 9 hot firings | mean error under 1.5 % on impulse, 3 % on time and pressure; 17 of 18 inside each band |
| K2 | insulation left at six stations | 20 % of recession, order of stations right |
| K3 | bore temperature, hoop strain | 10 %, 15 % |
| K4 | laser throat: in-depth and bond-line temperature, growth of the free ring | 10 % of rise; names which flux was applied |
| K5 | worst silent place; eight gaps and times | rank right; 1 in or 25 %; 0.1 s |
| K6 | pulse at the ramp and at three ground distances | factor 1.5 |
| K7 | droplet size peak and spread | factor 1.5 |
| K8 | second motor, section 23 | 3 % impulse, 5 % pressure and time |

Baselines that must lose: K1 against a straight line in temperature through the two known firings. **It may win.** On a family this uniform a two-point line is a strong rival. If physics only ties, say so on the page. Physics earns its place on the unseen: a crack, another motor (K8).

Independent recomputation: an agent new to the work gets the parameter file and returns impulse and end pressure by another method (analytic slot area, spreadsheet ballistics) within 2 %.

## 19. Taking it apart

Order apart, whole motor floating, no hands and no tools; energetic parts are finished sealed bodies:
1. nose cover: link, hinge pin, secondary stop, ratchet, plate; or, on an aft motor, heat seal and cork;
2. pressure plug or transducer;
3. adapter bolts, eight to a ring in the drawing, then adapter with its two rings (count them on R2 fig 3.1-5);
4. starter as one closed body, withdrawn forward;
5. closure unscrewed aft, bringing steel cone, graphite, insulation: helical path, true pitch;
6. from the closure: cone unscrewed; insert out of its taper toward the chamber side; insulation shown lifted, though in life it is bonded for good;
7. O-rings out of grooves;
8. the case opens along a cut plane to show liner and fuel. Say that in life the fuel never leaves the case: this step is a cut.

Prove each move by swept volume against every remaining solid at 0.05 mm, screw motions as helices. Back together in exact reverse. Publish the precedence graph with bond, bolt, thread and seal as different edges. No process settings.

## 20. The page

**First act.** The whole motor floats alone in dark space in finished metal, true size, a hand's width shown once by a person standing beside it. One drag takes it fully apart in the order above, and back. Then one line: **Hold the second.**

**The hand.** The finger is the clock: left edge 0, right edge 1.4 s. Slide: flame walks down sixteen slots, walls retreat, vanes thin to blades and wink out, slivers glow on the wall, the graphite skin brightens while its back stays cold, the door slams open and stops itself in the first tenth. Slide back: the fuel returns. Let go: it runs once at true speed.

Live under the finger, from stored runs: pressure and thrust drawn against the two measured traces; how much push has been spent; how deep heat has gone. Nothing else on screen.

**Second act.** Pull back. The motor is one of sixteen on two 45 m boosters. Same clock, same finger. Then: **silence one.** Touch any of the sixteen. It stays dark, its door shut. The path changes. The smallest gap prints in inches with its band, and the ranking of all sixteen fills as the visitor tries them. The visitor names the worst place first, then finds out.

**Third act.** Five questions, each a run with a prediction first: Why does a fifth of the push come after the end? Which arrives with more push, the cold motor or the hot one? How much longer could it burn before the throat cracks? Why put metal in fuel meant to be clean? What does a hairline crack do?

Data: 1/32 sector at 90 burnt depths, 8-bit distance bricks, about 1.2 MB compressed [G]; port flow as coefficients on 12 modes; wall temperatures as one-dimensional profiles; paths as splines for 33 cases x 2 states with bands. Aerodynamic tables stay in the repository. Sum under 7 MiB. The burning surface is one isosurface of one volume at the finger's time: sharp at any zoom, no stored meshes. WebGL2, WebGPU when present. 60 frames a second on a laptop, 30 on a phone, answer to the hand inside 100 ms. Phone: portrait, thumb below.

Never: a slider panel, a slowed clock without its factor, painted flame, a hint of approval.

**No design tool.** The page plays published motors and their faults. It does not size a new motor, take a wanted thrust, or export a fuel shape for manufacture.

## 21. Light and matter

| Surface | What to render |
|---|---|
| 7075 case | brushed forging with turned bands, conversion-coat tint, white paint on flown cases; aluminium n and k from an open table; roughness 0.25 along, 0.35 across |
| ATJ graphite | dark grey, fine grain near 25 um, sheen at grazing angle; after firing a dull, slightly pitted bore |
| Carbon steel cone | turned, faint blue-brown temper colours only where the solution passes 220 to 320 C long enough to grow oxide |
| 303 and 321 stainless | brighter, spot welds as real dimples on the cover back |
| Nitrile, cork, fuel | matte black, glassy silica-char skin after firing; granular 0.25 in cork on aft motors; dull rubbery fuel, colour [G], say so |

Fire: emission from solved temperature, pressure, H2O, CO2, CO, HCl by a band model, plus alumina droplets by Mie theory with measured absorption index, which jumps at melting. Clean fuel gives a pale, thin jet; in space it is large and faint. Show it at one stated exposure beside sunlit white paint. If it nearly vanishes there, that is the picture. Put a flight photograph of separation beside yours at the same exposure ratio.

Inside the port gas is optically thick within centimetres. Remove the gas, show fuel under its sheet of flame, and label the cut.

## 22. Open records

| Record | Today | Unit | Command | Real thing it must accept first | Faults it must catch |
|---|---|---|---|---|---|
| Trace error, both motors, one shape | 102 and 116 [C] | psi rms | `make trace` | two 1993 firings | separate shapes, wrong weight |
| Blind firings inside the band | none yet | of 18 | `make k1` | one known firing held out | time definition swapped |
| Shape posterior, slot width | 0.36 to 0.60, unresolved [C] | in | `make shape` | synthetic trace with known shape | exponent absorbing geometry |
| Erosive rate bound at the aft end | none found | mm/s at 95 % | `make erosion` | a published port test in R10 | bump blamed on starter gas |
| Insulation loss, six stations | none yet | % error | `make char` | Stefan solution | char counted as virgin |
| Laser throat temperature | none yet | % of rise | `make laser` | half-space solution | flux unit slip of 29 % |
| Thread load share, first turn | none yet | % | `make thread` | two-plate textbook joint | rigid plug, coarse first turn |
| Cover rest angle | 166 published | degrees | `make door` | twisted-bar energy | pin rate effect off |
| Ring contact in the rise | none found | % squeeze | `make seal` | slow squeeze-relax test | room-temperature rubber at 20 F |
| Smallest gap, any one silent | none yet | in, with band | `make gap` | 1975 cases | sign of cant, balance point shift 100 in |
| Ranking of sixteen | none found | order, % settled | `make rank` | mirror pairs agree | left-right swap |
| Droplet energy on the glass | none yet | J/m2 | `make grit` | one-way drag exact case | 16 % case used by mistake |
| Second motor blind | none yet | % | `make family` | its hot firing from its cold | wrong throat of two |
| Page size, frame time | none yet | MiB, ms | `make page` | a blank scene | missing data masked by a default |

A row whose check has not caught its planted faults reads "not proven".

## 23. The family: same code, other small motors

**A. Shape and trace both public.** Apollo tower jettison motor (seal K8): 26 in across, 55.6 in long with its stage, 205 lbm of another fuel, ten-point double-web star, two nozzles submerged and canted 30 degrees, one throat about 16 % larger than the other to pitch the tower away [P]. Twenty qualification firings at three temperatures. Two throats share one pressure, so thrust direction falls out of throat areas alone. Take only burning constants and density as inputs.

**B. Data without shape.** Orion jettison motor: 32 in across, four nozzles at 35 degrees, one throat small to steer, 46,000 lbf expected (https://ntrs.nasa.gov/api/citations/20150016522/downloads/20150016522.pdf) [P]. No pressure trace is public there; the tower's separation distance in flight is, in its figure 9. Forecast that curve.

**C. Averages only.** Can check books, not shapes:

| Motor | Published | What the books say [C] |
|---|---|---|
| Saturn V first-stage retro | 8, 75,800 lbf, 0.541 s, 278 lb fuel | 148 s specific impulse: far too low, so a fifth or more of the push must lie outside the quoted time |
| Second-stage ullage | 4, 23,000 lbf, 3.75 s, 336 lb | 257 s: closes |
| Second-stage retro | 4, 34,810 lbf, 1.52 s, 268.2 lb | 197 s: does not close |
| Third-stage ullage | 2, 3,390 lbf, 3.87 s, 58.8 lb | 223 s: nearly |
| Ariane 4 separation A, B, C | 25, 6.5, 3.0 kN; 1, 4.8, 9 s; 242, 227, 220 s | total push over mean thrust gives 1.06, 4.74, 9.33 s: closes |

Saturn rows: https://ntrs.nasa.gov/api/citations/19750063889/downloads/19750063889.pdf. Ariane: R14. Worth a chart: **very fast motors hide much of their push after their official burn time**. Test it on all.

**Landing rockets.** The 2003 Mars rovers each carried three solids lit about 160 m up, with 70 % more impulse than those of Mars Pathfinder (https://ntrs.nasa.gov/api/citations/20040085793/downloads/20040085793.pdf) [P]. No motor report opened: leave the slot empty.

Apollo escape and pitch motors have published size, thrust and star shape (https://ntrs.nasa.gov/api/citations/19730010175/downloads/19730010175.pdf). Only after A passes.

## 24. How to spend the hours

Thirty working hours inside a limit of 34; about 450 rented cores for the middle twenty [C]. Your own four hold about 136 core-hours: shape, traces, heat, door, page. **Critical path:** digitised traces -> shape posterior -> burnt-depth library -> page clock. Everything else feeds it and can run on the drawn shape first, tagged provisional.

| From minute one | Files it owns | Hands to | Uses until the real thing arrives |
|---|---|---|---|
| Keeper | `seals/` | score to all | writes the input sheets first |
| Ballistics | `traces/`, `grain/`, `ballistics/` | thrust, pressure, burnt depth | - |
| Heat | `heat/` | wall temperature, char | laser twin needs no motor: start there |
| Structure | `structure/` | margins, seal gap, thread | 2,220 psi static case |
| Mechanism | `door/` | door angle in time | trace start as given |
| Nozzle and port flow | `flow/` | wall flux, side load | drawn shape, hot plateau |
| Separation | `path/` | gaps, ranking | 1975 thrust model |
| Plume | `plume/` | loads on tiles and door | 1D exit state, section 4 |
| Solids and assembly | `solids/`, `order/` | one watertight model, moves | drawing scale |
| Page | `page/` | the post | fake library with the right format |
| Sceptic | `attack/` | faults planted in every check | R1 to R15 |

Hour 0 to 3: units, traces, parameter file, first whole page with a two-dimensional grain and the finger clock. Hour 3 to 8: K4 and K3 forecast, then opened: cheap and hard, so first. Hour 8 to 14: shape posterior; K1, K2, K5 forecasts sealed together. **Publish a small whole version by hour 12.** Hour 14 to 24: plume, tables, map, K8. Hour 24 to 28: pictures, sceptic, newcomer's rebuild. Last two: post and records.

Nobody waits: whoever is blocked takes the next open row in section 22 or attacks a neighbour's check. One agent writes the parameter file; others ask by a line in `changes.md`.

## 25. Where this sits in the graph

Builds on: the published round-spike engine (https://disco.tangle.tools/posts/4e68acbd1527905362288d873dc3c178), for its solids and page code; planned large-booster play, "the hole that flies the ship", which shares the burnback and droplet code; planned descent-engine play, which shares plume-on-surface code. Give back: a burnback library, a charring wall, a gap finder, a finger-clock player.

| Route | Question it answers |
|---|---|
| Turn one cluster to the other side | The current launcher moved the line of its aft motors to reverse the booster's roll [P, R7]. How much gap did that buy, and what is the best angle? |
| The door alone | What is the lightest cover that stops itself at any temperature? |
| Fire that ends in time | For how long could each wall material stand bare in this flame? A map of heat clocks. |
| The ringing port | Move the droplet size: when does this motor start to sing? Hear the solved tone. |
| Sixteen at once | Ten thousand flights with real scatter: how often does the least lucky one come close? |
| Tower away | The Apollo tower: two unequal throats, one shared pressure. Can it miss the capsule? |
| Stop at the ground | Three small solids under a falling lander: which one, lit a tenth of a second late, tips it most? |
| Smoke on glass | Where does each droplet land, and does the ship's own nose jet save the window? |

Ports for others: start pulse, port gas state, throat, thrust line, case mounting ring, plume source plane, heat into the ship. Units, limits and hash on each.

## 26. Traps that catch good people

- Quoting a limit as a measurement: 0.8 s, 18,500 lbf, 29,000 lbf.
- Mixing web, action and total time in one impulse sum.
- Mixing gauge and absolute pressure: R2 prints psia, the limits psi.
- A silent motor modelled as thrust zero but mass burnt: it keeps its 77 lb of fuel and a closed door.
- Mirror errors: left and right boosters are mirror images; the slip angle is not.
- Calling 0.05 rad/s of yaw small: at 23 m of arm it is 1.2 m/s at the nose.

## 27. What this brief could not settle

True grain section and length; printed tolerances; wall thickness; closure thread form; how booster mass splits between nose and skirt; exit diameter as built; the makers' conference papers; the later manufacturer's changes; any public trace from a flown motor. List each on the page with its effect on the result.

Say once on the page: calculated from public records of a flown motor; this model was never built or fired, and it is not for making one.
