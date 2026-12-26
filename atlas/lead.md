# Rocket atlas: lead brief

You build the map on which every later rocket design is judged: twelve flight jobs with mission models, at least 150 real engines and motors, dominance that carries its own doubt, proofs of what no single engine can do, and a gate for invented engines. The page is a place: real engines at true scale in dark space. A hand picks a job and the losers fall.

Calculated, never built. Public sources only. This is spaceflight history, simulation and teaching. Leave out propellant recipes, processing, igniter design, test procedure, build steps, where to buy, guidance, and any use against a target. A motor in this atlas is a set of published ballistic constants. Leave out every motor whose only role was a weapon.

## 0. Marks, sources, and what would not open

**[M]** measured in a test. **[P]** published, page opened for this brief. **[C]** calculated for this brief, by scripts that travel with it. **[G]** guessed. A number with no mark is a limit, a setting or a budget chosen here. Pilot sums rank ideas; your solvers must repeat them.

| Key | Source, opened 26 December 2026 | What it carries |
|---|---|---|
| S1 | [Comparison of orbital rocket engines](https://en.wikipedia.org/wiki/Comparison_of_orbital_rocket_engines) | 163 rows of leads, never the final word |
| S2 | [Northrop Grumman propulsion catalogue](https://cdn.northropgrumman.com/-/media/wp-content/uploads/NG-Propulsion-Products-Catalog.pdf) | 61 solid motors |
| S3 | [NASA small-spacecraft propulsion survey](https://www.nasa.gov/smallsat-institute/sst-soa/in-space_propulsion/) | 181 rows of small thrusters |
| S4 | [RL10A-3-3A system model, NASA CR](https://ntrs.nasa.gov/api/citations/19970010379/downloads/19970010379.pdf) | The hero engine, inside. **Keeper's cut copy only** |
| S5 | [NEXT ion thruster, 50,000 h wear test](https://ntrs.nasa.gov/api/citations/20140012483/downloads/20140012483.pdf) | Thrust, impulse, life |
| S6 | [SPT-140 against chamber pressure](https://ntrs.nasa.gov/api/citations/20180005324/downloads/20180005324.pdf) | Thrust grows in a bad vacuum |
| S7 | [Voyager thruster short-pulse test](https://ntrs.nasa.gov/api/citations/19870004800/downloads/19870004800.pdf) | Smallest repeatable pulse |
| S8 | [445 N oxygen and methane thruster pulses](https://ntrs.nasa.gov/api/citations/20120012961/downloads/20120012961.pdf) | Impulse bit. **Keeper's cut copy only** |
| S9 | [XE-Prime EP-5C study](https://ntrs.nasa.gov/api/citations/20260010170/downloads/Demuth_XEPrime_TH_PartII_EP5C.pdf) | Nuclear engine hold points |
| S10 | [Apollo descent propulsion report](https://ntrs.nasa.gov/api/citations/19730011150/downloads/19730011150.pdf) | Moon descent need |
| S11 | [Deep-throttling RL10 derivative](https://ntrs.nasa.gov/api/citations/20100032918/downloads/20100032918.pdf) | 17.6 to 1 |
| S12 | [Strutjet combined-cycle engine](https://ntrs.nasa.gov/api/citations/19990009731/downloads/19990009731.pdf) | Combined-cycle estimates |
| S13 | [Power-source specific mass, NASA](https://ntrs.nasa.gov/api/citations/20020045526/downloads/20020045526.pdf) | kg per kW |
| S14 | [Weight model for paper engines](https://ntrs.nasa.gov/api/citations/19950012565/downloads/19950012565.pdf) | Why weight fits fail |
| S15 | [Shuttle propulsion lessons](https://ntrs.nasa.gov/api/citations/20120002912/downloads/20120002912.pdf) | 135 flights, one shutdown |
| S16 | [Launch abort thrust profile](https://ntrs.nasa.gov/api/citations/20080033129/downloads/20080033129.pdf) | 175 ft in 3 s |
| S17 | [Mars Science Laboratory landing kit](https://www.jpl.nasa.gov/news/press_kits/MSLLanding.pdf) | Landing masses, speeds |
| S18 | [NASA audit IG-23-015](https://oig.nasa.gov/wp-content/uploads/2024/02/IG-23-015.pdf) | One honest engine price |
| S19 | [NIST, water](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7732185&Units=SI&Mask=1) | Heat of formation |
| S20 | [Hypervolume review](https://arxiv.org/abs/2005.00515), [probabilistic dominance](https://arxiv.org/abs/1910.08413), [expected hypervolume and Vorob'ev mean](https://arxiv.org/abs/2609.19858), [epsilon-dominating archives](https://arxiv.org/abs/0711.2949) | Methods (abstracts only) |
| S21 | [NASA-STD-7009B](https://standards.nasa.gov/standard/nasa/nasa-std-7009) | Credibility of models |
| S22 | [Mars engine catalogue page](https://satcatalog.com/component/mr-80b-3100n) | One doubtful mass |

Would not open: L3Harris sheets for RL10 and small engines, Energomash, Blue Origin, Rocket Lab, NASA's RS-25 page, the 2021 National Academies nuclear chapter, two NATO hypersonic lectures, a 2019 Auburn thesis on engine weight. Try library copies.

## 1. What the first sums already say

**1. Good sources print wrong numbers, and one line of physics finds them.**
- S3 heads its electrospray and pulsed-plasma tables with "[mN]" where the values are micronewtons. Exhaust power F g0 Isp / 2 may not exceed input power. Of 76 rows that give thrust, impulse and power, 17 need more jet power than they are fed, by 2 to 184 times [C]. Read as micronewtons, all 17 fit.
- S4 prints "Throat Diameter 2.47 in". Its text gives a throat of 19.19 in2, which is a *radius* of 2.47 in. Read as a diameter, the thrust coefficient would be 7.12; read as a radius, 1.78 [C].
- S4 prints characteristic velocity as "7824 in/sec". Chamber pressure times effective area over flow gives 7,825 *feet* per second, 2,385 m/s [C].
- S2 prints the launch abort motor's total impulse as "Mlbf-sec 1,046,600". Propellant times impulse gives 1.075 million lbf s, so the prefix is wrong by a million, and 2.7 % stays unexplained [C].
- S22 lists the Mars landing engine at 168 kg, a thrust-to-weight of 2.2 [C]. Eight weigh 1,344 kg, leaving 670 kg of the landing system's 2,401, after 387 of fuel [P, S17], for aeroshell, tanks, radar and frame. Unresolved: unusable until a second source agrees.

**2. Whole-engine weight fits are too weak to judge an invention.** A six-term fit on 68 liquid engines from S1, each predicted from the other 67, misses dry mass by 37 % at the median and by a factor of 2.0 at the ninetieth percentile [C]. Thrust alone does as well: 35 %. S14 found the same with 18 engines in 1994: total-weight models were "too imprecise", so its author modelled each component [P]. "20 % lighter" on such a fit claims nothing.

**3. With enough axes everybody wins.** Of 42 solid motors from S2 with complete rows, the number nobody dominates grows 1, 5, 15, 32, 33, 40, 40 as axes go from one to seven [C]. Six axes crown 40 of 42. Axes explain. Missions decide.

**4. The contest you choose picks the winner.** In one crude first-stage model the Shuttle main engine comes *first* when every rocket has the same lift-off mass, 0.339 of it left above the stage. It comes *last* of five when every rocket has the same tank volume: 4,451 m/s against 5,990 for the RD-180 and 6,059 for the RD-275 [C; tank factors G]. Both are fair. Publish both. The same run ranked the HM7A eighth at lift-off, because S1 lists a sea-level impulse for an engine that flew only as an upper stage. A gate on flow separation must come before any ranking.

## 2. Twelve jobs, each with its own mission model

### 2.1 Common ground

State of an engine: vacuum thrust F_v, exit area A_e, flow of *everything that leaves* m-dot_tot (turbine exhaust, film, seal bleed and eroded liner included), throttle set, start and stop transients, installed mass m_e with everything it needs, envelope L by D_x.

- Thrust at outside pressure p: F(p) = F_v - p A_e, valid only while the nozzle flows full. Test with Summerfield p_e/p_a >= 0.4 as the cautious limit, Schmucker p_sep/p_a = (1.88 M_sep - 1)^-0.64 as the best simple criterion for turbulent bells, and 0.25 as the hopeful end. Below the limit F_v - p A_e gives *too little* thrust: use a separated-flow model.
- Effective impulse on job j: I_j = integral of (F . v-hat) dt / (g0 integral of m-dot_tot dt).
- Residuals, chilldown, start and stop propellant are *mass*, never folded into impulse.
- Tank mass by volume and pressure: m_t = k_v V + phi p V with phi = 1.5 rho/sigma for a sphere, 2 rho/sigma for a cylinder, times 1.3 to 2 for ends and welds [G]. Here a pressure-fed engine pays.
- One hashed constants file for all jobs: g0 = 9.80665 m/s2, GM of Earth 3.986004e14, Moon 4.9028e12, Mars 4.2828e13 m3/s2, US Standard Atmosphere 1976, a Mars table.

Every job reports one scalar figure of merit (FoM), hard gates, and the sensitivity of the FoM to each engine quantity: dFoM/dI, dFoM/dm_e, dFoM/dL, dFoM/dF. These replace arguments about weights and set the epsilon of section 5.

### 2.2 The jobs

**J1. Lift-off and first stage.** 500 t at lift-off, launch from sea level at 28.5 degrees, fixed second stage (348 s, inert fraction 8 %, thrust-to-weight 0.8 [G]) to 200 km circular. Point mass in two dimensions over a rotating Earth, free pitch programme (12 nodes, sequential quadratic programming), lift-off thrust-to-weight free from 1.2 to 1.5, dynamic pressure capped at 35 kPa, axial load at 5 g by throttling or shutdown. *FoM J1m*: payload per tonne at lift-off, equal mass. *FoM J1v*: payload with the first-stage tank volume held at 400 m3, the case of a new engine under an old tank. Rubber count and whole count both. Gate: full flow at start and through start-up side load. Pilot pressure weight of the climb: 0.373, so I_eff = I_v - 0.373 (I_v - I_sl) [C]; it falls with staging speed, so recompute it.
*Decision rule:* density impulse I rho^n has n near 0 for equal mass and n near 1 for equal volume when the tank is most of what is left. Compute n for each contest from the derivatives.

**J2. High altitude and upper stage.** 25 t at ignition with payload, from the staging state J1 hands over, to 185 x 35,786 km, then the same to escape. Integrate the finite burn; gravity loss for low thrust is real. Charge interstage and fairing length at 90 kg per metre of engine [G, test 45 and 180]. Second variant: three burns with a 5 h coast, charging boil-off, settling, chilldown and restart mass. *FoM:* payload. Gate: restarts proven for the variant. Pilot order: RL10B-2 8,056 kg, Vinci 8,002, RL10A-4-2 7,809 [C]. The first two are 0.7 % apart: say "tied".

**J3. Single-burn kick.** (a) 1,800 m/s to circularise at synchronous height; (b) 4,000 m/s to injection. *FoM:* payload over loaded motor mass, m_pl/m_l = (1 - r m_b/m_l)/(r - 1), r = exp(dv/(g0 I_eff)), m_b burnout mass. At 60 rpm trapped alumina slag sloshes: check nutation growth. Charge the liquid trim that repairs total-impulse scatter: 3 sigma of dv times payload over the trim thruster's impulse. Pilot leaders are the STAR 48 family: 1.03 and 0.26 [C]. Rivals: a 445 N apogee engine with tank and plumbing, a small pumped engine, an electric kick with its months charged.

**J4. Landing on Earth.** Booster at 1.5 km and 250 m/s down, 25 t dry, sea level [G state]. Minimum-fuel powered descent (lossless convexification). *FoM:* landing propellant plus engines, over landed mass. Gates: relight after re-entry; p_e/p_a at the *lowest* throttle; minimum thrust over landed weight, which if above 1 forbids a hover and forces a timed stop. A thrust rise time tau costs about tau v in height: charge it.

**J5. Landing on the Moon.** From 15 km periapsis, 15 t. Apollo asked 7,000 ft/s for the descent and a throttle of 10 to 1 [P, S10]. *FoM:* landed payload over mass at start. Gate: hover at 1.62 m/s2 at touchdown mass, for 60 s. Charge length twice, once as lander height (legs, centre of mass, tip-over), once as exit-to-ground distance: under about one exit diameter thrust turns unsteady. Plume erosion is reported, not scored.

**J6. Landing on Mars.** (a) Powered finish: 80 m/s down at 1.6 km under eight throttled engines, constant 0.75 m/s at the end, 387 kg of fuel [P, S17]. (b) Heavy: 20 t at 700 m/s and 6 km into supersonic retropropulsion [G]. Outside pressure 400 to 900 Pa: near-vacuum expansion, yet the ground shock digs craters. *FoM:* landed payload fraction. Gate: start in a head wind at dynamic pressure up to 5 kPa for (b).

**J7. Deep-space cruise.** 1,500 kg at start, 10 km/s, at most 4 years with 85 % thrusting. Power source at alpha kg/kW with r^-2 or r^-1.5 light fall-off for solar. *FoM:* delivered mass less propellant tank, power and processing. Optimum exhaust speed for a power-limited engine follows from the characteristic speed v_c = sqrt(2 eta t/alpha); below it power is wasted, above it propellant is. Pilot at 20 kg/kW: NEXT 0.700, SPT-140 0.491, hydrogen and oxygen at its *theoretical ceiling* 0.042, RL10B-2 0.005 [C; 12 % tankage and alpha G]. Gate: throughput. NEXT ran 50,170 h, 902 kg of xenon and 34.9 MN s [M, S5]; hold each job's need against a wear test, not a model.

**J8. Station keeping.** 3 t for 15 years at 50 m/s a year north to south plus 5 east to west [G]. *FoM:* total mass of propellant, thrusters, valves, tanks, power hardware and plume-shielding. Charge cosine loss from canted mounting and its torque to J9. Gate: cycles and total impulse, twice over for one failed string.

**J9. Attitude pulses.** Deadband theta_d, arm L_a, inertia J. For a two-sided limit cycle one pulse I_b reverses half its own rate step, so the crossing takes 4 theta_d J/(I_b L_a) and propellant flows at I_b^2 L_a/(4 J theta_d g0 I_pulse). *Propellant goes as the square of the impulse bit.* *FoM:* 10-year mass at 0.05 degrees, 2,000 kg m2, 1.5 m, three axes. Pilot: 10.4 kg for a full 10 ms bit of 1 N hydrazine, 2.1 kg at the 4 ms bit [C]. Voyager's thruster gave 45 % of the 10 ms impulse at 4 ms, within 10 %, and nothing at 3 ms [M, S7]. Use *pulse* impulse, not steady: cold catalyst and dribble volume cut it. Large disturbance torque makes the cycle one-sided, and then only I_pulse matters: compute both.

**J10. One-second jobs.** Push a spent 100 t stage away, settle propellant, spin up, brake. *FoM:* impulse inside 1.0 s of the command over installed mass, m/s. Gate: 90 % thrust inside 0.15 s; impulse mismatch between units, because tip-off rate is mismatch times arm over inertia. Pilot: STAR 3 1,037, shuttle separation motor 882 [C]. That motor gives 22,100 lbf for 0.68 s from 167 lb, a thrust-to-weight of 132 [P, S2; C].

**J11. Air-breathing acceleration.** Mach 3 to Mach 8 at 50 kPa. dm/m = -dV/(g0 I_ae), I_ae = (T - D)/(m-dot_p g0): *net of drag*, or the job is meaningless. Forces from free stream to nozzle exit; spill drag belongs to the engine. *FoM:* mass at Mach 8 less engine, over mass at Mach 3. Gate: positive T - D at every point with 5 % margin. S12 estimates a mission mean of 586 s for its combined engine, 425 for a rocket and 755 for an all-air-breather, whose thrust per engine mass is about 6 lbf/lbm against a rocket's 80 [P, estimates].

**J12. Crew escape.** 10 t capsule [G]. Orion asked for 175 ft from the launcher 3 s after abort [P, S16]. *FoM:* mass carried to orbit in equivalents, counting jettison time, plus the distance at 3 s against that need. Cases: pad, greatest dynamic pressure, high altitude; cap 15 g [G]. Gate: single command, no pump spin-up. The abort motor: 261,000 lbf mean, 412,240 peak, 4.3 s, 7,629 lb [P, S2]. Reliability enters as P(crew survives): its interval outweighs impulse.

**Traps in every job.** Re-optimise the path for each engine, or the leader is favoured. A rubber engine hides count, gaps and engine-out: publish the whole-number result beside it.

## 3. The real engines: at least 150, sources first

### 3.1 Where they are

The three opened tables hold 405 rows [C]. S1 has 163, of which 117 are marked active or retired; impulse is present in 136, pressure in 97, mass in 105, and all four of impulse, thrust, pressure and mass in only 79 [C]. Names are easy; primary values can eat the whole play. **Ten minutes an engine.** If no primary page opens by then, keep the encyclopedia value marked as such: it counts toward 150, not toward R1, and may not make a winner. Publish both counts.

Take these first. Aim at 210 names so that 150 survive.

- **Pumped, lift-off:** F-1, F-1A, RS-25 by block, RS-68, RS-68A, RS-27A, H-1, LR87, J-2S, RD-107A, 108A, 117, 118, 170, 171M, 180, 181, 191, 193, 0120, 253, 275, 276, 264, 270, NK-15, NK-33, Vulcain, 2, 2.1, Viking 2B, 4B, 5C, 6, LE-7, LE-7A, LE-9, YF-20 to 22, YF-77, YF-100, YF-115, Vikas, SCE-200, CE-20, Merlin 1C, 1D, Raptor by version, BE-4, Rutherford, Reaver, Aeon 1, TQ-12, Gamma 2 and 8, M-1 (tested parts), XRS-2200, two linear test beds.
- **Pumped, vacuum:** J-2, J-2X, RL10A-3-3A, A-4-1, A-4-2, B-2, C-1, RL60, HM7A, HM7B, Vinci, LE-5, 5A, 5B, CE-7.5, RD-56, 0124, 0146, 8, 58, 861, 861K, YF-40, 73, 75, 75D, Merlin and Rutherford Vacuum, BE-3U, M10, Aestus II.
- **Pressure-fed:** AJ10-190, 137, 118, Apollo descent and ascent, TR-201, Aestus, Kestrel, R-4D, 400 to 500 N apogee engines, 10 and 22 N pairs, the thruster of S8.
- **Solid:** S2's STAR 3 to 75, Orion 32 to 50S XL, CASTOR IVA to 120XL, GEM 40 to 63XL, separation and abort motors; then shuttle and five-segment boosters, P80, P120, P230, SRB-A, Zefiro 9, 23, 40, S139, S200, AJ-260, UA1207, Apollo escape, pitch and tower-jettison motors.
- **Small:** hydrazine 0.1 to 28 N from four makers, Mars and Viking lander engines, green 1 and 22 N, cold gas, resistojets.
- **Electric:** NSTAR, NEXT, XIPS 25, T5, T6, RIT-10, RIT-22, Hayabusa's microwave ion engine, SPT-50 to 140, PPS-1350, BPT-4000, HERMeS, BHT-200 to 6000, MaSMi, field-emission, electrospray, arcjet, pulsed plasma.
- **Nuclear and air-breathing:** KIWI-B4E, Phoebus-2A, Pewee, XE-Prime, RD-0410; J58, Strutjet rig, X-43A, X-51A, the SABRE precooler as a part.

A family is one engine if only the bell, gimbal or name changed, and two if chamber pressure, cycle or area ratio changed by more than 2 %. Otherwise clones fill the front.

### 3.2 How a value enters

One record per *claim*, not per engine: value, unit as printed, value in SI, condition (outside pressure, power level, mixture, propellant temperature, inlet), kind (measured, specified, delivered fleet mean, brochure, paper), source link, page or table, a 25-word quote at most, date opened, reader, second reader. The engine's value fuses its claims.

Rank kinds: altitude-cell test report, then fleet acceptance mean, model specification, agency fact sheet, maker's sheet, textbook, encyclopedia. Never average across kinds. If two claims of equal kind differ by more than their joint error, keep both, widen the error to cover both, and list the quarrel on the page. Default standard errors when a source gives none [G, to be replaced by your own scatter]: vacuum impulse 0.3 % tested, 1 % brochure; thrust 0.5 and 2 %; dry mass 1 and 10 %; chamber pressure 1 and 3 %; dimensions 1 and 5 %.

Missing stays missing. A value filled by a model is hollow on the page, carries the model's error, and may not make its engine a winner.

Definitions that move numbers:
- *Dry mass*: with or without gimbal, actuators, controller, heat exchanger, ducts, trapped fluid. Record the list; it moves a big engine by 5 to 15 % [G].
- *Chamber pressure*: injector face, nozzle stagnation or throat total; 1 to 4 % apart at contraction ratios of 2 to 4 [G; compute it].
- *Impulse*: S2 prints propellant and effective impulse side by side, 294.2 and 292.1 s for one motor [P]. Pair effective with burnout mass, propellant with *burned* mass. Mixing them wins 0.7 %, as much as separates the two best upper-stage engines.
- *Electric thrust*: SPT-140 rose from 278.7 to 298.7 mN as tank pressure rose tenfold [M, S6]. Extrapolate to vacuum. Note cathode flow, divergence, and power at processor or thruster.
- *Burn time*: web, action or total. S2 prints two.

### 3.3 The auditor: checks every record must pass

Every row, every check. A failure blocks the row until a plain reason is filed.

1. **Thrust and flow:** F = m-dot g0 I within 1 %.
2. **Pressure and throat:** F = C_F p_c A_t with C_F between 1.2 and 2.1; c* = p_c C_d A_t/m-dot within 3 % of equilibrium times 0.90 to 1.0. This catches radius for diameter, inches for feet, psia for bar.
3. **Exit area:** (F_v - F_sl)/p_a = A_e; compare with printed exit diameter within 5 %. S1 gives 2.29 m for the Shuttle engine and 3.54 m for the F-1 [C]: check both against drawings. A miss means the two thrusts are at different power, or the sea-level value is a separated one.
4. **Exhaust power:** F^2/(2 m-dot) below input power (electric), below reactor power plus inlet enthalpy (nuclear), below flow times heating value (chemical).
5. **Mass and weight:** F_v/(m_e g0) within 5 % of the printed ratio. In S1, M-1 prints 60 against 75 and TR-201 31.4 against 37.8 [C].
6. **Solids:** I_tot = m_p g0 I_p; mean thrust times burn time within 5 % of I_tot; m_loaded = m_p + m_inert.
7. **Propellant ceiling:** I at or under the shifting-equilibrium value at the stated pressure, mixture and area ratio.
8. **Vehicle closure:** engines times count plus known parts below the stage's published dry mass.
9. **Scraper check:** a line break in a cell welds numbers: "1,098,000870,000" came out of S1. Reject digit groups of six.

Plant 30 false rows of ten kinds: thousand-fold unit, radius for diameter, vacuum for sea level, lbf for lbm, throttled flow with full thrust, twin engines counted once, gauge for absolute, g0 left out, wet for dry, a plausible 3 % lie. Report the share caught by kind. The last should be missed. Say so.

## 4. The axes, how each is measured, and how each is abused

Thirteen quantities per engine. They *explain* a verdict; section 2 *gives* it.

| Axis | Definition and rule | How it is abused |
|---|---|---|
| Effective impulse | I_j, s, from the job's own path | one engine's I_j against another's I_v |
| Thrust to weight | F at the job's pressure over installed weight, with the interface list | bare powerhead; two chambers, one mass |
| Density impulse | I_j rho_b, rho_b = (1+r)/(1/rho_f + r/rho_o) at *tank* temperature | tank mixture swapped for chamber mixture |
| Volume, length | envelope with gimbal sweep; m3 per MN, m | nozzle stowed but quoted extended |
| Throttle range | highest over lowest *stable steady* thrust of one engine; say what limits it | shutting engines off and calling it throttling |
| Restarts | shown in one mission, with coast time | designed for "multiple" |
| Life, reuse | seconds and starts on one serial number; leader and mean apart | parts changed between runs |
| Storage | days wetted and ready; loss per day of the *stage* | engine storable, propellant not |
| Transients | command to 90 %, overshoot, shutdown impulse and scatter | delay from ignition, not command |
| Impulse bit | N s, 1 sigma, first cold pulse and tenth warm one | average of a train |
| Reliability | successes, failures, exposure, 95 % interval | a maker's 0.999 |
| Toxicity | class T0 inert or water; T1 cryogen, kerosene; T2 peroxide; T3 toxic, sealed suits; T4 radioactive | "green" without a class |
| Cost | currency, year, what is counted; audits and contracts only | launch price split by engines |

Evidence level is the colour of truth, not an axis: E0 sums, E1 component test, E2 ground fire, E3 altitude cell, E4 flown once, E5 flown 20 times. Hydrazine is T3: S3 says its vapour needs sealed suits [P]. One audited price so far: $70.5 million to make a new RS-25, $104.5 million for a shuttle-era one, overhead left out [P, S18]. Use cost only among engines that have it.

**Correlated axes count twice.** Chamber pressure is no axis: it already lives in impulse, weight and length. Thrust is a scale. When two axes exceed 0.9 in rank correlation inside one job, keep the one with the larger FoM derivative.

**The double-count test.** For each job fit FoM = f(axes in use) by a monotone model on the real engines, then remove axes one at a time. If k axes already reproduce the mission result within its error, the rest are decoration there. Expect k = 2 to 4, never more. Fronts name the axes dropped.

## 5. Dominance when the numbers are uncertain

### 5.1 Order of verdicts

1. *Gate.* Can it do the job at all? P(pass gate) from sampled errors. Under 0.05 it falls first.
2. *Mission.* P(best), and P(within epsilon of best).
3. *Axes.* P(non-dominated) on the job's own k axes, to say *why* it lost.

Print sets, not ranks: "best", "cannot be told apart from the best", "beaten".

### 5.2 Definitions

- Multiplicative epsilon-dominance: a dominates b if (1 + eps_k) a_k >= b_k on every axis and a_k > (1 + eps_k) b_k on at least one. eps_k is the larger of that axis's 1-sigma error and the change that moves the FoM by 0.25 %. Plain epsilon-dominance is not transitive: archive on a box grid in log axes, one engine a box, ties to the better evidence.
- P(non-dominated): draw every engine's values jointly, N = 10,000, count. The standard error is then at most 0.005. *Draw shared errors once per source*: a maker's brochure bias moves all its engines together, and one atmosphere, tank factor and drag curve moves everyone.
- Pilot with 0.5 % impulse and 10 % weight error on two axes: Raptor 1.00, Shuttle main engine 1.00, Vulcain 0.98, RD-270 0.75, Merlin 1D 0.31, NK-33 0.02 [C on S1 values]. Merlin's weight ratio is 194, RD-270's 203: its fate rests on two masses. The page points at such places.
- Attainment surface of level q: boundary of the region dominated in at least a share q of draws. Show 0.05, 0.5, 0.95. The Vorob'ev mean, the attained region whose volume equals the expected hypervolume, is the one "typical front".
- Hypervolume: exact up to four axes (dimension sweep, or WFG recursion), Monte Carlo with 10^6 points above. Axes in log units between the job's gate and a stated utopia. *The reference point decides winners:* put it at the gate, never at the worst engine, or one bad newcomer changes every score. Repeat with it moved by 10 %.

### 5.3 Traps

| Trap | What it does | Guard |
|---|---|---|
| Choosing axes after seeing results | any engine can be made to win | axes and gates per job hashed before the first ranking |
| Vacuum against effective | up to 86 s for the Shuttle engine from sea level to space [P, S1] | one field, typed with its condition |
| Brochure against measured | flatters the newest | brochure bias with a non-zero mean, fitted from engines that have both |
| Selection | the *best of 150* noisy values is biased upward | shrunken estimate, hierarchical by cycle and propellant, beside the raw one |
| Infeasible scaling | a 1 MN engine "scaled" to 1 kN keeps its weight ratio | scale inside 0.5 to 2 times, mass exponent with its error; pilot 0.74 to 0.83 [C] |

### 5.4 Reliability with honest intervals

Exposure is engine-flights for start and run, seconds for wear, cycles for valves. Clopper-Pearson for counts, a Jeffreys Beta(0.5, 0.5) prior for sampling, a Crow growth model only with dated design changes.

- Shuttle main engine: one shutdown in flight in 135 flights [P, S15], three engines each, so 1 in 405: 0.9975, interval 0.9863 to 0.9999 [C]. A sensor caused it [P, S15]. Record both: "thrust delivered" and "hardware sound".
- No failures in n: the 95 % one-sided floor is 0.05^(1/n). Five flights give 0.55, 22 give 0.87, 59 give 0.95, 299 give 0.99 [C].
- Clusters: split independent from common-cause failures (beta 0.05 to 0.2 [G]); engine-out helps only when failures are contained.

## 6. What no single engine can win: proofs

A job is *won within phi* if the engine reaches FoM of at least best/phi. Two jobs exclude each other if the sets that win them within phi do not meet. Number the premises, so a reader can deny one. Machine-check the algebra, then hunt a counterexample with a global optimiser over all states that obey the premises.

**Theorem A. Lift-off and cruise exclude each other for every power-limited engine and every chemical one.**
Premises: A1 momentum and energy: P_jet = F c/2. A2 lift-off needs F >= 1.2 m_e g0 even with nothing else to lift. A3 cruise is one stage, 10 km/s. A4 best cruise value 0.70, phi = 1.5.
Ignoring tanks, delivered fraction exp(-10,000/c) >= 0.467 needs c >= 13,121 m/s, impulse 1,338 s [C]. Then lift-off needs P_jet/m_e >= 1.2 g0 c/2 = 77 kW/kg [C].
- *Chemical:* c <= sqrt(2 dh). For hydrogen and oxygen dh = 241.826 kJ/mol [P, S19], or 13.42 MJ/kg, so c <= 5,181 m/s, 528 s [C]. The need is 86 MJ/kg. No reaction between ordinary stored molecules comes near; tabulate them from formation enthalpies and print the largest. Stored atomic or metallic hydrogen would clear it at about 216 MJ/kg [G, check in NIST]. Nobody has stored it. Name it as a loophole.
- *Separate power source:* alpha must be at or under 0.013 kg/kW [C]. S13 judges under 5 kg/kW attainable and under 1 kg/kW unrealistic at its temperatures [P]. The gap is 77-fold against even the unrealistic figure.
- *The loophole:* solid-core nuclear. XE-Prime put 1,137 MW into 70.5 lb/s [P, S9], 35.6 MJ/kg, so c <= 8,433 m/s, 860 s, at about 63 kW/kg if the 18,144 kg of S1 is the right mass [C]. It passes nearly on power and fails on temperature. It would need 86 MJ/kg of hydrogen: solve equilibrium hydrogen enthalpy against temperature and pressure, and state the core temperature that breaks the theorem. Gas-core and fusion engines are excluded only by not existing. Say exactly that.

**Theorem B. Lift-off and attitude pulses exclude each other.**
Premises: B1 repeatable pulses reach quasi-steady chamber pressure. B2 F >= 1.2 m0 g0 for a 100 t vehicle. B3 L* >= 0.5 m for liquids, 1 m typical.
Chamber fill and empty time is tau_c = L*/(Gamma^2 c*), Gamma^2 = gamma (2/(gamma+1))^((gamma+1)/(gamma-1)): 1.37 ms at L* = 1 m and 1,730 m/s [C]. One pulse carries at least F tau_c = 1,617 N s against 0.01, and propellant goes as the square: 2.6e10 times, or 6.5e9 at B3's floor [C]. B1 is the soft premise. S7 supports it: under 4 ms, scatter grew wide, then nothing [M].

**Theorem C. A pure air-breather wins no job in vacuum.** With no carried propellant momentum the thrust is m-dot_a (V_e - V_0) + ..., which goes to zero with density. Combined engines escape the theorem and pay in F/m_e: price them, do not exclude them.

**Not a theorem, a price: lift-off and vacuum with one fixed bell.** Full flow at sea level limits area ratio: 34 at 100 bar, 82 at 300 bar, if the lip may fall to 0.25 of outside pressure. Against area ratio 280 that costs 7.0 % and 3.6 % of vacuum thrust coefficient [C, gamma 1.2, frozen]. High pressure buys the exclusion off.

**The graph of exclusions.** Twelve nodes, an edge where exclusion is proved. A clique of size k proves that k engines are needed. A cover (fewest engines that win every job within phi) bounds it from above. So the atlas answers a question nobody seems to have put in numbers: **how many different rocket engines does spaceflight need?** Give lower and upper bound at phi = 1.1, 1.5 and 2. Cruise against pulses is *open*: micronewton electrospray might win both. Search for prior statements of this problem first, then claim only the bounds.

## 7. The gate: when may an invented engine have a point?

### 7.1 The rule in one line

An invention gets a point only when its *predicted advantage* over the best real engine exceeds the model's own error *on real engines it had not seen*, at 95 %.

Freeze the model by hash. For each held-out engine h compute e_h = ln(predicted FoM / FoM from measured values) on the job in question, not on impulse alone. With n held-out engines sorted by |e|, take the conformal half-width q = the ceil(0.95 (n+1))-th value. That needs n >= 19: fewer give no 95 % statement. The invention x passes if ln FoM(x) - ln FoM(best real) > q_x, where q_x is q inflated by how far x lies outside the data (Mahalanobis distance in log pressure, thrust, area ratio, heat flux, specific speed; outside the convex hull a higher rung must back it). A pass earns a *hollow* mark labelled "calculated, never built". A failure earns a dotted region, never a point.

With mass known only to a factor of 2 at the ninetieth percentile [C], no invention wins on weight by a fit.

### 7.2 The evidence file an invention must carry

1. **Cycle balance** with all bleeds; mass, energy, shaft power closed to 0.1 %. Specific speed, suction specific speed, turbine u/C0, tip speed against burst.
2. **Heat**: coupled wall and coolant march, hot spot, pressure drop. Correlations fail near the pseudo-critical line and above wall-to-bulk temperature ratios of about 3.
3. **Nozzle**: characteristics contour; boundary-layer, kinetic and two-phase loss; separation margin at start, throttle and sea level.
4. **Strength**: elastic-plastic low-cycle fatigue at four times life, bell buckling under side load at 1.4, critical speeds 20 % clear, no flange gapping at 1.2 times proof.
5. **Mass by component** with its error on real components.
6. **Transients**: start, throttle, stop, water hammer, turbine temperature spike.
7. **Stability**: chug margin; first tangential and longitudinal modes against an n-tau band. "Unknown" is legal and caps evidence at E0.
8. **Doubt**: 2,000 joint draws; Sobol indices name the three inputs that matter.
9. **One cheap experiment** that could kill the idea, with the predicted reading.
10. An independent recomputation by another method.

### 7.3 The model ladder

| Rung | Model | Expect to miss by |
|---|---|---|
| R0 | formulas, regressions | mass 37 % median [C] |
| R1 | equilibrium chemistry, loss terms, component mass | impulse 0.5 to 1.5 %, mass 10 to 20 % [G] |
| R2 | plus coolant march, meanline pumps, characteristics nozzle | impulse 0.3 to 0.8 % [G] |
| R3 | axisymmetric RANS with coupled wall, finite elements | hot spots, separation, strain |

Use the lowest rung whose measured error is smaller than the gap you are judging. Vacuum impulse from R1: I = eta_c* eta_CF c* C_F/g0 with separate losses: divergence (lambda = (1 + cos alpha)/2 for a cone), boundary layer (0.5 to 2.5 %, larger at small throats, about Re_t^-0.25), finite-rate kinetics (0.1 to 1 % for hydrogen, more at low pressure and high area ratio), mixture striation, vaporisation. Open cycles add turbine exhaust at its own low impulse: I = (m1 I1 + m2 I2)/(m1 + m2).

Component mass, each from its own load: liner and jacket by hoop and throat heat flux; injector and dome by plate bending, t about D sqrt(k p/sigma); bell by coolant pressure then buckling, 8 to 25 kg/m2 [G]; turbopump about (P/omega)^0.6 to 0.8 [G, fit it]; gimbal and frame by thrust; controls are a floor that does not scale, which is why small engines are heavy.
S14 found 30 % or less error for 11 of 16 pump observations, and three misses of 43 to 71 % [P]. Beat that on its own engines first.

## 8. The hero engine: RL10A-3-3A, the atlas's ruler

One real engine is modelled whole, so every tool is proven on something published. This one: S4 prints its inside, and with no gas generator its energy books are short.

### 8.1 Published dimensions and what they become

| Item | Printed in S4 [P] | In SI, checked [C] |
|---|---|---|
| Throat | "2.47 in", area 19.19 in2, effective 18.85 | radius 62.7 mm, diameter 125.5 mm, discharge coefficient 0.982 |
| Chamber | "5.13 in" | by the same reading a radius: diameter 260.6 mm, contraction 4.31 |
| Area ratio | 57 bare tubes, 61 with cast silver throat insert | exit diameter 980 mm |
| Jacket | 180 short tubes, 180 long tubes, type 347 stainless, hot wall 0.013 in, 966.1 in3, 7,200 in2 hot side | wall 0.33 mm, 4.65 m2 |
| Injector | 216 coaxial elements, 162 with swirl ribbons; spark igniter at the centre | |
| Hydrogen pump | two stages, 7.07 in impellers, exit blades 0.230 and 0.220 in, 31,537 rpm | tip speed 297 m/s, specific speed 526 in US units |
| Oxygen pump | inducer and one 4.20 in impeller, exit blade 0.251 in, 12,615 rpm | gear ratio 2.500 |
| Turbine | mean diameter 5.90 in, pressure ratio 1.39 | mean blade speed 247 m/s |
| Rotor | 0.0776 lbf in s2 at the fuel shaft, both pumps; drag 20.0 lbf in | 8.77e-3 kg m2; 2.26 N m |
| Venturi | inlet 3.55, throat 1.05 in2 | |

### 8.2 Station by station at full thrust

Hydrogen: 6.051 lb/s into pump stage 1 (16,969 ft head, 9.23 R rise, efficiency 0.581), interstage cooldown valve, stage 2 (17,989 ft, 10.2 R, 0.562), discharge duct (39.5 psi loss), venturi (17.5 psi), jacket (242.1 psi, 344.4 R rise, 7,994 Btu/s at 5.973 lb/s), thrust-control bypass (0.0839 lb/s), turbine (24.5 R drop at 5.89 lb/s), housing 18.0 psi, duct 10.3 psi, shut-off valve 38.2 psi, injector 62.3 psi. Oxygen: 31.4 lb/s, inlet valve 0.80 psi, pump (1,212 ft, 3.85 R, 0.642), control valve 84.8 psi, injector 66.8 psi. Chamber 482 psia at the injector face, 5,888 R, mixture 5.26, 37.36 lb/s, 16,452 lbf, 440.3 s, combustion efficiency 0.9892 [all P, S4].

Closed by hand: impulse from thrust and flow 440.4 s. Pump power 500 + 80 = 581 kW. Turbine power with the heat capacity the jacket itself implies, 592 kW. The 11 kW left is gears, seals and bearings, and S4 prints the drag torque to test it: 2.26 N m at 31,537 rpm is 7.5 kW [C]. Jacket heat is 8.43 MW, 5.3 % of jet power, 1.8 MW/m2 on average [C]. Close it to 0.5 % with real hydrogen (say para or normal) before trusting the tool elsewhere.

### 8.3 Governing equations for the ruler

- Hot side: enthalpy-driven Bartz with Eckert reference enthalpy and tube-crown area. Bartz overshoots by 10 to 40 % [G] where K = (mu/(rho u^2)) du/dx passes about 3e-6 and the layer relaminarises: compute K along the wall and switch.
- Cold side: Colburn type with curvature and (T_w/T_b)^-0.55 for hydrogen, entrance effect. Wall: k(T) of 347 stainless, fin effect round the crown, silver insert as a body with contact resistance.
- Tube strain: plastic strain range about 2 alpha dT/(1 - nu) at the crown; Manson-Coffin, four times on cycles; ratcheting thins the crown.
- Shaft: J domega/dt = tau_turbine - tau_pumps - tau_drag, oxygen side divided by the gear ratio.
- Start: homogeneous two-phase flow, head loss below required suction head, choked venturi, and jacket metal heat as the *only* starter energy.

### 8.4 Down to the small parts: model it or declare it unknown

*Seals:* shaft seals leak from pump discharge on purpose, to cool bearings [P, S4]; that leak is on the mass books. Between oxygen and hydrogen a purge. *Bearings:* rolling elements in hydrogen; DN from bore and speed. *Gears:* Hertz contact, Lewis bending, hydrogen cools but does not lubricate. *Brazes:* fillet area, shear from end load; bands and throat girdle carry hoop. *Flanges and bolts:* joint stiffness ratio, preload scatter 25 to 30 % under torque control [G], embedment, unlike shrinkage at 20 K, static seal line load and springback at both temperatures. *Liner:* the cast silver throat. *Tolerances:* Monte Carlo on impeller and turbine tip clearance, throat ovality, and the coaxial gap, where flow follows gap area and 0.02 mm matters. Where S4 gives no size, search drawings and patents, else draw the item hollow.

### 8.5 Loads and margins, by case

| Case | What rules |
|---|---|
| Chilldown, 290 to 20 K | thermal gradient in housings |
| Start | turbine spike, water hammer rho a dV, side load on the bell |
| Full thrust | tube crown strain, manifold hoop, impeller burst (speed margin 1.2), blade root |
| Throttled | coolant instability, chug, pump stall: margins to boundaries, not stress |
| Stop, restart | reverse gradient; warm wall shifts start time |
| Launch, not firing | random vibration on a hanging bell, first mode, 3 sigma |

M = allowable/(factor x stress) - 1, factors 1.0 yield, 1.4 ultimate and buckling, smallest first, each with material, temper, temperature and source. Metals by role, each to be sourced: 347 stainless tubes; Inconel 718 solution treated and aged shafts; A357-T6 housings; Ti-5Al-2.5Sn ELI hydrogen impellers; Waspaloy or A-286 turbine parts; NARloy-Z or GRCop-42 liners; C-103 with silicide radiation-cooled bells; D6AC, Ti-6Al-4V and graphite-epoxy motor cases; carbon-carbon cones. Hydrogen embrittles Inconel 718 near room temperature: use notched data in hydrogen, never air data.

### 8.6 Failure modes, and how each shows in the numbers

| Failure | Signature |
|---|---|
| Jacket flow instability (Ledinegg) | jacket pressure drop falls as flow rises |
| Chug | injector drop under about 0.15 to 0.2 of chamber pressure; growth at 50 to 250 Hz |
| Cavitation surge | suction margin under 1.3; line resonance with pump gain factor |
| Subsynchronous whirl | logarithmic decrement under 0.1 near half speed |
| Tube split | crown strain range over 2 %, thinning per cycle |
| Side-load bell crack | free-to-restricted shock jump at start near the two-lobe mode |
| Ion grid wear | hole growth, electron backstreaming limit |
| Hall wall erosion | volume rate falls with time; shielding flattens it |
| Motor insulation burn-through | thrust offset before pressure loss |

## 9. Numerical plan

Each result carries the hash of engine record, job constants, code and environment. A changed mass makes every result that used it stale.

| Work | Method and tools | Size | Core-hours |
|---|---|---|---|
| Performance draws | equilibrium and finite-rate chemistry (NASA CEA or Cantera), loss terms | 300 devices x 2,000 draws | 70 |
| J1, J2 paths | direct collocation (Dymos, or CasADi with IPOPT); 60 designs an engine feed a Gaussian-process emulator | 130 engines x 2 jobs x 2 contests | 260 |
| J4 to J6 landings | convexified descent, second-order cone solver, successive convexification for drag | 90 engines x 3 | 110 |
| J7 cruise | Q-law start, then collocation with power and throttle table | 70 thrusters | 70 |
| J11 climb | energy-state path with inlet and combustor map | 20 engines | 40 |
| J9, J10 pulses | one-dimensional unsteady feed line (method of characteristics) and chamber filling | 60 devices | 20 |
| Nozzles | rotational characteristics and integral boundary layer | 60 | 30 |
| Nozzle flow | axisymmetric RANS (SU2), SST and Spalart-Allmaras, y+ under 1, grids of 40k, 90k, 200k cells | 12 nozzles | 290 |
| Hero thermal and stress | coolant march with RANS wall flux; elastic-plastic CalculiX, 20-node bricks, 6 through the tube wall | 5 cases, 3 meshes | 120 |
| Component mass | shell, plate, disk sizing; hierarchical Bayes, 4 chains, R-hat under 1.01 | 40 engines | 100 |
| Reading sources | page images, text recognition, tables | 1,500 pages | 100 |
| Geometry | parametric profiles, swept-volume collision for the hero | 150 engines | 90 |
| **Sum** | | | **1,300** |

Numerics that decide:
- Trajectories: replace the atmosphere table by a C2 spline or the optimiser stalls at the kinks. Scale states to order one. Re-integrate the optimum at a tenth of the step: final mass within 0.02 %.
- The emulator must predict FoM differences to 0.1 %, tested on 20 % left-out designs. If not, solve directly.
- RANS: second-order upwind, implicit local time steps, CFL ramp 1 to 50; stop when thrust moves under 0.02 % in 500 steps *and* mass closes to 0.05 %. Grid convergence index on thrust at most 0.3 %. Separation is misplaced by 10 to 20 % in pressure [G]: report both turbulence models as a band.
- Sampling: scrambled Sobol sequences with common random numbers across engines.

Your own four processors hold about 136 of these; rent the rest.

**Money.** Rates $0.0275 a core-hour and $4.00 a card-hour [G; time one of each before any batch]. 1,300 core-hours $35.75; 30 card-hours (pictures 12, baked light 15, browser film 3) $120.00; reference pictures $15.00; storage $5.00. Subtotal $175.75, one third spare $58.58, sum $234.33. **Cap $240.**

## 10. Validation, with a keeper who alone opens the answers

One isolated agent, the keeper, holds sealed data. It hands over shapes, settings and conditions, never results. Predictions with errors go up as a hash in a public comment before the keeper opens anything. Everything read for section 0 is *known*, never blind.

| # | Sealed set | Keeper opens | Handed over | Predict | Pass |
|---|---|---|---|---|---|
| V1 | One engine in four: the SHA-256 of its plain name ends in 0, 4, 8 or c. Count as blind only values that S1 lacks or primary sheets correct | their primary sheets | cycle, propellants, pressure, area ratio, thrust | vacuum impulse, dry mass, length | impulse within 1.5 % for 19 in 20; mass median 15 % |
| V2 | Component weight statements for at least 12 engines not in any fit | agency and maker weight reports | loads and sizes | each of 8 component groups | median 20 %, no bias over 10 % |
| V3 | Nine RL10A-3-3A start times | S4, Table 6.2.1 | inlet states | time to 200 psia | every one within 0.35 s; the source's own model missed by up to 0.28 s [P] |
| V4 | Pulse trains of the 445 N thruster | S8, results tables | valve timing, line and chamber sizes | impulse bit against pulse width | 15 % |
| V5 | A Hall thruster at five powers in two vacuums | [HERMeS pressure study](https://ntrs.nasa.gov/api/citations/20170003034/downloads/20170003034.pdf), opened once | power, flow | thrust, and its growth with tank pressure | 5 %; sign and size of growth |
| V6 | Two Apollo escape-system motors in an altitude cell | [pitch motor](https://ntrs.nasa.gov/api/citations/19670024883/downloads/19670024883.pdf), [tower jettison motor](https://ntrs.nasa.gov/api/citations/19710015557/downloads/19710015557.pdf) | propellant mass, throat, exit, pressure | total impulse, delay, spread over the lot | 2 % on impulse |
| V7 | Published stage or vehicle performance for four rockets and one lander | users' guides, flight reports | masses, engine values, target orbit | payload | 5 % |

S4 and S8 mix open and sealed pages. In the first 20 minutes the keeper downloads both, cuts out Table 6.2.1 and S8's results, and gives the rest of S4 to the hero's builder only. Log who opened what, or V3 and V4 are not blind. V6's tower motor is also sealed in the separation-motor play.

In the open: one *known outcome per job*, the engine that flew it, must land in the "cannot be told apart from the best" set or be explained. If the RL10 family loses the upper stage, suspect the model first.

**Verification.** Rocket equation to 1e-8; Goddard's problem with its singular arc; Hohmann transfer; low-thrust spiral against v0 - vf; limit cycle against an event-driven simulation; hypervolume of a sphere octant; Beta intervals against tables. Any miss stops the batch.

**Standing.** Score each model by NASA-STD-7009 [S21]; print the lowest factor, not the mean.

## 11. Assembly and disassembly order for the hero

Build order, inside out: igniter into injector; oxygen posts and swirl ribbons into the injector body; porous faceplate; tube bundle with manifolds, bands and silver throat as one brazed body; injector to chamber flange; gimbal mount and thrust cone; turbine rotor, shaft, hydrogen impellers and housings built as one unit on its own axis; gear case; oxygen pump, inducer last; unit onto the chamber on its links; discharge duct, venturi, jacket inlet; jacket outlet to turbine; turbine outlet to shut-off valve; oxygen control valve; thrust control valve and its sense lines; two cooldown valves and overboard lines; inlet valves; solenoids, helium lines, harness. Order inferred from function [G]: correct it from museum teardown photographs.

Test it, do not draw it: a disassembly planner frees each part along a one- or two-segment path, swept volume against every solid still in place, clearance 0.2 mm, tool and torque arm on every bolt. Count parts freed over parts total. The other 149 engines come apart only into their mass-model bodies (chamber, bell, pumps, valves, frame), and the page says so.

A blocked part stays and shows red.

## 12. The page

### 12.1 What happens

**First act.** The hero floats alone in dark space in finished metal, at true size beside a 1.8 m person. One drag takes it fully apart in tested build order, and back.

**Second act.** The camera pulls away and the hero is one light among more than 150 real engines at true scale, from a thruster that fits in a hand to a bell a person could stand in. They hang in depth by size, smallest nearest, so all can be seen and reached. One instruction: **Pick a job.** The jobs are places along one thin path that leaves the ground, climbs, splits to a moon and a planet and runs off into the dark: twelve stops, each drawn as the thing itself (a pad, a capsule on a failing rocket, a dust plume, a slow blue spark). A finger slides along the path.

**What falls.** At each stop the losers drop out of the scene, in the order in which physics fails them. Engines that cannot do the job at all fall at once. Then the beaten, worst first, the delay set by how far their mission result is below the best. An engine whose fate is uncertain does not fall: it sinks to a height equal to its probability of being undominated, blurred over that probability's 90 % range. Winners stay lit. At another stop the fallen rise and others drop.

**Touch an engine.** It comes forward, lit, with one line in plain words: what it did, and why it stayed or fell here ("It pushes with the weight of five sheets of paper. To lift itself it would need about two hundred times more power per kilogram than a NASA study calls realistic."). Open once more for numbers, marks, sources, errors and quarrels.

**Two fingers.** Hold two jobs at once. The set that can do both survives. For lift-off and cruise nothing is left, and the exhaust-power line draws itself across the empty dark: that is the proof, by hand.

**The liar.** One switch, off at first: "Believe the printed numbers". A pocket thruster printed in the wrong unit rises above everything and wins. Turn it off and the power law pulls it down.

**Empty places.** Faint fog marks where physics allows an engine and nobody has built one. A later invention arrives there as an outline, never as metal.

No dashboard: no scatter plot as the first thing, no legend, no filter list, no sliders. No radar chart. One flat list serves screen readers and keyboards.

### 12.2 Scale and light

- True scale is one shared metre for all engines. It runs from about 0.1 m to about 6 m [G]: a coin beside the small, the person beside the large. Height on screen matches the record within 1 %.
- One key light like sunlight, disc 0.53 degrees, about 1,360 W/m2 at Earth, a dim fill from a planet below.
- Metals by measured complex index of refraction and roughness: pure metals from public optical tables, stainless and nickel alloys by measured reflectance. Oxide tint by thin-film interference with thickness in nanometres, only where that metal gets hot. Machining marks by anisotropic roughness: circumferential on flanges, axial on tube crowns.
- Exhaust appears only on the engine you hold and only from solved flow: temperature and species along each ray, one stated exposure. Hydrogen and oxygen in vacuum is nearly invisible: show that. A xenon plume is faint blue lines.
- Hero pictures by spectral path tracing, beside a photograph at the same angle.

### 12.3 How it fits in 7 MiB

Generator (revolve, sweep, tube bundle, flange, impeller, bolt circle) 0.5; 150 or more engine recipes at 4 to 8 KiB, 1.2; hero quantised to 0.05 mm with order and paths, 2.0; results as quantiles, gates, reasons and claims, 0.8; WebGL2 renderer with instancing, 0.9; baked environment and optical constants, 0.4; spare 1.2 MiB.

Far engines draw as baked view-dependent cards made at load time in the browser, near ones as geometry; swap when an error of 0.7 pixel would show. 60 frames a second on a laptop at 1.5 million triangles, 30 on a phone at 400 thousand. Falls are precomputed per job, so a finger's slide answers inside 100 ms. When a visitor changes one claim, a worker recomputes one job from quantiles in under 300 ms.

Recipes: chamber, throat and exit radii, contour family (cone, 80 % bell by Rao's parabola, tested contour), cooling type, turbopump count and size from the mass model, mount. Where the shape is unknown the part is drawn as a smooth hollow shell. Invent no maker's detail; carry no maker's marks.

## 13. The living format: one command adds a point

`engines/<id>.json`, one file an engine; `claims/<id>/*.json`, one file a claim; `jobs/<id>.json`, one file a job; `results/<hash>.json`. Plain text, content-addressed, schema-checked.

```
claim: {engine, quantity, value, unit_printed, value_si, condition:{p_out, power, mixture, T_prop},
        kind: tested|fleet_mean|specified|maker|agency|book|encyclopedia|model,
        sigma, sigma_source, link, page, quote, opened, reader, second_reader, supersedes}
engine: {id, family, class, cycle, propellants, first_run, status, evidence: E0..E5, mass_includes[], shape{...},
         ports:{inlets, thrust frame, gimbal, power, command, envelope}, licence}
invention adds: {model_hash, evidence_file, hull_distance, predicted_advantage{job, median, q05}, killing_experiment}
```

`atlas add engine.json` checks schema and units, runs the auditor, runs all twelve jobs, updates dominance only where the point can matter, writes a one-page verdict (jobs, sets, the claim that limits it, what to measure next) and the change in hypervolume. Under 10 minutes on 8 cores for a real engine. It never edits an older claim: a correction supersedes it and both stay visible. `atlas job add` takes a new mission with its own gates and must leave the other eleven untouched. `atlas check` rebuilds all that needs no graphics card and prints what it skipped.

Own work open-licensed; quotes short; photographs linked, not copied.

## 14. Records table

| # | Number to beat | Today | Unit | Command | Must first accept | Must catch |
|---|---|---|---|---|---|---|
| R1 | Engines with thrust, impulse and mass from a primary source, read twice | none yet (79 full rows in S1, unchecked [C]) | engines | `atlas count --primary` | RL10A-3-3A from S4 | an encyclopedia link marked primary |
| R2 | Printed errors in open sources found by physics, each confirmed | 4 kinds, 21 rows [C] | rows | `atlas audit` | RS-25, STAR 48B clean | 27 of 30 planted lies |
| R3 | Dry-mass error, whole-engine fit | 37 % median, 2.0 times at 90 % [C] | % | `atlas loo mass --fit` | S14's 18 engines | leakage of an engine's own family |
| R4 | Dry-mass error, component model, sealed engines | none yet; aim 15 % median | % | `atlas blind V1 V2` | RL10A-3-3A | wet mass entered as dry |
| R5 | Vacuum impulse error, sealed engines | none yet; aim 1.5 % for 19 in 20 | % | `atlas blind V1` | RL10 at 440 s | impulse above equilibrium |
| R6 | Hero energy balance | 581 against 592 kW by hand [C] | kW | `atlas hero balance` | S4 station values | gear ratio inverted |
| R7 | Jobs whose winner set contains the engine that flew it | none yet; aim 12 of 12 or explained | jobs | `atlas jobs --history` | RL10 family on J2 | sea-level value for a vacuum bell |
| R8 | Proven exclusions between jobs | 2 drafted | pairs | `atlas prove` | theorem A's algebra by hand | a premise silently used |
| R9 | Bounds on the number of engines spaceflight needs, phi = 1.5 | none yet | engines | `atlas cover --phi 1.5` | toy case solved by hand | clone families |
| R10 | Time for a newcomer's agent to add a real engine | none yet; aim 10 | minutes | `atlas add` on a clean machine | one S2 motor | psia as bar |
| R11 | Inventions admitted | 0; a true 0 is a fine result | designs | `atlas gate` | a real engine disguised as an invention | an invention 3 % better inside a 15 % error |

## 15. How to spend the hours

34 hours, one lead, subagents on disjoint files. **No agent waits:** each has a second task that needs nobody.

**Critical path:** claim format (hour 1) > 40 trusted engines (hour 5) > mission models J1, J2, J3, J7, J9 (hour 8) > first whole page with five jobs (hour 11, published) > held-out error (hour 18) > twelve jobs with doubt (hour 24) > gate, proofs, final page (hour 30) > newcomer's trial and fixes (hour 34).

| Agent, own folder | From minute one | Hands over | Meanwhile |
|---|---|---|---|
| Registrar | format, auditor | validator, hour 1 | audits S1 to S3 |
| Readers, four: pumped lift-off; vacuum and nuclear; solids; small and electric | claims from primary pages | batches of ten, hourly | second-read each other |
| Flight one | J1, J2, J4, J11 | FoM and derivatives | verification cases |
| Flight two | J3, J5 to J10, J12 | same | closed-form limits |
| Engine physicist | R1, R2, component mass | frozen model, hour 14 | hero balance |
| Hero builder | parts, order, planner | parts file, hour 9 | flange and seal sizing |
| Statistician | dominance, reliability, gate | library, hour 5 | exact-volume tests |
| Prover | theorems, exclusion graph | proofs, hour 16 | search for priors |
| World maker | scene, path, fall, on mock data | page shell, hour 6 | engine generator |
| Keeper | sealed sets | verdicts | planted lies |
| Breaker | attacks winners and proofs | failures with a case | adds false engines |

**Cheap and first:** the auditor on S1 to S3 (minutes), the hero's hand balance, J3 and J9 in closed form, the fall of 40 grey engines under one finger.
**Stop rules:** freeze axes and gates at hour 6, the model at hour 14, claims at hour 28. Later engines enter by the one command.
**Drop first:** cost axis, J4's drag model, second turbulence model on nozzles 7 to 12, engines past 180. **Never drop:** sealed tests, the auditor, equal-mass and equal-volume contests side by side, the first act, two-finger proof.

## 16. Where this sits in the graph

**Builds on** (credit each by link): the [full-flow methane engine](https://disco.tangle.tools/posts/0616395cf8b34e8f35e0bac9c4dbc22c), the [ring-shaped spike](https://disco.tangle.tools/posts/4e68acbd1527905362288d873dc3c178), the [straight wedge](https://disco.tangle.tools/posts/2ac53b9e49d19adaff5addafede6cc57), the [engine whose fire runs in circles](https://disco.tangle.tools/posts/65d623e775d953ee942fd5aa5656100a), the [engine that breathes on the way up](https://disco.tangle.tools/posts/833ff45aac0b5fc4a7b7e550ecadad82), the [grown body](https://disco.tangle.tools/posts/c5e4dd04f200109ae092a171d3efae26). They are the first six inventions at the gate. Expect most to stay outside; publish what each lacks. Planned plays (self-waking RL10, dual bell, Moon lander's engine, ion engine, pulse thruster, shuttle booster) feed it measured physics and take their job and number to beat from it.

**Routes a later maker could take:**
1. *The empty place.* Which patch of fog, open to physics and unvisited, gives the largest mission gain, and why has nobody gone?
2. *One engine for two jobs.* Lower the cover number by one: which pair, by what mechanism, at what price?
3. *The open edge.* Is cruise against pulses exclusive, or does an electrospray win both?
4. *Time machine.* Rebuild the map as of 1965, 1985, 2005, 2025. What caused each step?
5. *The missing measurement.* Which one public test would shrink the most doubt on the whole map?
6. *Another tank, another world.* Swap in propellant made on Mars or the Moon. Who rises?
7. *Kits.* Pumps from one engine, chamber from another, through the ports. Which mongrel beats both parents?

## 17. Who will argue, and what sends it back

A test engineer asks what vacuum and calibration stand behind each thrust. A trajectory analyst asks whether each rival flew its own best path. A weights engineer asks what "dry" includes. A statistician asks when the axes were chosen. A reliability engineer asks for exposure, not a percentage. A historian finds the engine you left out. Each answer is already on the page.

It goes back if: a vacuum number ranks a lift-off job; a filled value makes a winner; two engines inside each other's error are given different ranks; an invention appears as metal; a premise of a proof is missing; a source link does not contain its number; the order of falling is theatre; or the first thing seen is a chart.

A hundred years on, someone would hand you every engine that can exist, each with its proof. Reach for that on one job: every rival optimised, every doubt carried, one empty place proved out of reach.
