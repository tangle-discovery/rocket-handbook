# Handbook for the rocket plays, part one: flow and fire

Shared by every engine play. Everything a play invents is **calculated, never built**. This is history, simulation and teaching: a propellant is a name with published constants, and nothing here covers making, loading, igniting or firing anything.

## 0. How to use it

**Marks.** [M] measured. [P] published, link opened on 26 December 2026. [C] calculated here by [flow_sums.py](sums/flow_sums.py) or [small_sums.py](sums/small_sums.py). [G] engineering range or named correlation whose original was **not** opened: legal for choosing a method, illegal in a published result until you open its source and re-mark it. **A number or equation with no mark is [G]**, except identities you can derive. SI units, absolute pressure, `p_r = p/p_c,fluid`, `T_r = T/T_c,fluid`, `g0 = 9.80665 m/s2`.

**Order of decisions.** Thrust and mass books (1); gas and fluid state (2, 3), inherited by every later number; cycle closure (4), since an engine that does not close is a drawing; contour and separation margin (7); wall heat, both sides coupled (8, 9); injector and stability (5, 6); field solutions (10) only where a one-dimensional model has a named failure. Verification (14) starts on day one.

**Sealed answers.** Section 14.6 lists sources that hold measured answers for blind forecasts. The lead does not open them. One separate keeper opens them, hands over geometry and operating conditions only, and records the forecast's hash before comparison. Where this handbook states a measured result, that result is **spoiled** and may only calibrate.

**Budget.** One- and two-dimensional work decides; three-dimensional work confirms one or two points. Part two, section 12: computers.

## 1. Performance bookkeeping

**Definitions to fix in the parameter file, once.**
- `F_vac = mdot u_e + p_e A_e` (integral over the real exit plane), `F(p_a) = F_vac - p_a A_e`, valid only while the wall flows full.
- `c* = p_0,ns A_t / mdot`, `C_F = F/(p_0,ns A_t)`, `Isp = c* C_F / g0`, `Isp(p_a) = Isp,vac - (p_a/p_0) eps c*/g0`.
- `p_0,ns` is **nozzle-stagnation** pressure, not the injector-face tap. For gamma 1.13 the face static pressure exceeds it by 8.2 % at contraction ratio 1.6, 5.2 % at 2, 2.3 % at 3, 1.3 % at 4 [C small A]. The station alone is worth more than most injector improvements.
- `A_t` hot, with thermal growth and erosion, and `C_d` separately. `C_d` is 0.98 to 0.995 for throat approach radii of 1 to 2 `R_t` [G].

**Back pressure is not a detail** [C small H]: 42.8 s lost at sea level for 80 bar and eps 18; 21.5 s for 300 bar and eps 34. Altitude compensation competes for this budget only, and it falls as `1/p_0`. For an aerospike compare against a bell of the same envelope and pressure with its own best area ratio, never against a bell of the plug's area ratio.

**Loss tree (JANNAF form).** Start at one-dimensional equilibrium (ODE) at the *delivered* enthalpy: propellants at tank state plus heat returned by regenerative cooling, minus heat lost. Subtract in this order and keep each term:

| Term | Equation or tool | Typical size | When it governs |
|---|---|---|---|
| Energy release | streamtube mixing plus vaporisation; `eta_c*` | 0.5 to 4 % c* [G] | coarse injectors, throttled |
| Mixture maldistribution | mass-weighted sum over streamtubes of `Isp(O/F_i)`; loss `~ 0.5 abs(d2Isp/d(O/F)2) var(O/F)` | 0.2 to 2 % [G] | film-cooled barrels |
| Finite rate | ODK minus ODE, section 2 | 0.1 to 5 % [G] | `p_c^2 R_t` small |
| Divergence and profile | 2-D MOC or Euler against 1-D; cone `(1+cos a)/2` | cone 15 deg 1.70 %, 8 deg 0.49 % [C]; good bell 0.5 to 1.5 % [G] | short bells |
| Boundary layer | `dF = 2 pi r_e theta rho_e u_e^2 cos(phi)[1 - (delta*/theta) p_e/(rho_e u_e^2)]` | 0.5 to 2.5 % [G] | small engines, high eps |
| Film and dump coolant | separate streamtube expanded from its own total state | see 8.3 | all film-cooled walls |
| Two-phase | section 13.6 | 1 to 6 % [G] | aluminised solids |
| Turbine exhaust | `x (Isp_main - Isp_exhaust)`, x = flow fraction | 1 to 4 % [G] | gas generator, tap-off, bleed |

**Rules.** (a) Never multiply efficiencies that share a mechanism: run the boundary layer on the kinetic core. (b) Regenerative heat is not a loss: it returns through the injector; charging it twice is a common one-percent error. (c) Compute thrust twice, by control volume on the exit plane and by wall pressure plus shear plus injector momentum. If they differ by more than 0.1 %, fix the mesh or the integration before any comparison.

Quote boundary-layer drag with two closures, because programs disagree through their empirical coefficients [P, [SP-8120](https://ntrs.nasa.gov/api/citations/19770009165/downloads/19770009165.pdf)]. Displace the wall when the layer is thick.

## 2. Expansion chemistry: equilibrium, frozen, finite rate

**Tool chain.** Equilibrium: CEA, by Gibbs-energy minimisation, infinite-area and finite-area chamber models [P, [RP-1311 part I](https://ntrs.nasa.gov/api/citations/19950013764/downloads/19950013764.pdf), [part II](https://ntrs.nasa.gov/api/citations/19960044559/downloads/19960044559.pdf)]. Open equivalents: Cantera; [Combustion Toolbox](https://arxiv.org/pdf/2409.15086), which reports agreement with CEA [P]. Kinetic lineage: ODE, ODK, TDE and TDK with a method-of-characteristics core and a boundary-layer module, later given shocks [P, [TDK report](https://ntrs.nasa.gov/api/citations/19850011050/downloads/19850011050.pdf)]. TDK is not openly distributed [G], so write ODK yourself: a stiff ODE system in x with `dY_k/dx = omega_k W_k/(rho u)`, prescribed `p(x)` or `A(x)`; integrate `p(x)`-prescribed through the throat to avoid the saddle point at M = 1.

**What it is worth** (liquid reactants at their boiling points, vacuum Isp in seconds) [C flow 1]:

| Case | T_c, K | c* eq / frozen, m/s | eps 35 eq / frozen | eps 100 eq / frozen |
|---|---|---|---|---|
| CH4/O2, 3.6, 20 bar | 3397 | 1798 / 1753 | 361.8 / 331.2 | 382.0 / 343.3 |
| CH4/O2, 3.6, 80 bar | 3585 | 1826 / 1787 | 365.5 / 339.2 | 384.9 / 352.1 |
| CH4/O2, 3.6, 300 bar | 3766 | 1852 / 1819 | 368.5 / 346.5 | 387.1 / 360.1 |
| H2/O2, 6.0, 20 bar | 3346 | 2280 / 2231 | 447.2 / 420.4 | 466.8 / 435.1 |
| H2/O2, 6.0, 200 bar | 3600 | 2323 / 2291 | 450.1 / 434.5 | 468.8 / 450.6 |

Ideal gas, polynomials extrapolated above 3500 K. Reproduce them in CEA to 0.5 %; if you cannot, suspect reactant enthalpy (gas for liquid is worth several seconds) first.

**Decision.** The 16 to 39 s gap exceeds any design difference you will claim: neither limit is an answer. Large high-pressure engines follow equilibrium through the throat and freeze downstream; small low-pressure ones freeze before it.
- **Bray criterion:** the composition freezes where the equilibrium rate of change demanded by the expansion, `|u d(alpha_eq)/dx|`, first equals the available recombination rate `k_r rho^2 alpha^n`. Radical recombination (`H+H+M`, `H+OH+M`, `CO+O+M`) is three-body, so the rate goes as `p^2` while residence goes as `R_t`: rank cases by `p_c^2 R_t`.
- If `p_c^2 R_t` is above roughly 100 bar^2 m with hydrogen or methane, finite-rate and equilibrium Isp lie within about 1 % [G]: use equilibrium and carry the ODK correction as uncertainty. Below about 5 bar^2 m run finite rate in the field solution. A 300 bar, 0.13 m throat sits at 11,700; a 5 bar, 1 cm thruster at 0.25.
- Sudden freezing fits data: a NASA test at 3.7 atm was matched by a freezing plane at area ratio 1.04 to 1.06 *upstream* of the throat [P, [NASA 1968](https://ntrs.nasa.gov/api/citations/19680024524/downloads/19680024524.pdf)].
- Contour couples to chemistry. For very hot propellants NASA quotes 5 to 10 % loss unless the wall just past the throat expands slowly enough to stay near equilibrium to an area ratio of 2 to 5 [P, SP-8120]. An aerospike's lip does the opposite: expansion over a few throat gaps. **The length in Bray's criterion for a 7 mm slit is the slit, not the engine**, so an annular or linear spike freezes earlier than a bell of equal thrust. This plug penalty is usually omitted: compute it.

**Mechanisms.** Third-body efficiencies of H2O and CO2 dominate recombination: a mechanism that omits them freezes too early. For CH4/O2 ignition at 10 to 100 atm, five current mechanisms differ by up to a factor of twenty in delay, and those lacking CH3O2 chemistry, including two in common use, miss the data below about 1150 K [P, [UCLA 2026](https://arxiv.org/pdf/2611.28404)]. GRI-Mech 3.0 and FFCM-1 are used there outside their validated range. For nozzle recombination a CO/H2/O2 subset with good third-body data is enough.

**Traps.** Using chamber gamma 1.13 in a nozzle relation out to exit where gamma is 1.25: thrust errs 1 to 3 % [G]. Reporting `gamma = cp/cv` where the isentropic exponent `gamma_s = (d ln p/d ln rho)_s` belongs. Freezing in the chamber by default. Trusting equilibrium for fuel-rich methane (4.4).

## 3. Real fluids

**Critical points** [P, CoolProp fluid pages]: [methane](http://www.coolprop.org/fluid_properties/fluids/Methane.html) 190.564 K, 45.99 bar, 162.7 kg/m3; [oxygen](http://www.coolprop.org/fluid_properties/fluids/Oxygen.html) 154.60 K, 50.46 bar; [parahydrogen](http://www.coolprop.org/fluid_properties/fluids/ParaHydrogen.html) 32.94 K, 12.86 bar. Cryogenic hydrogen feed is para; normal-hydrogen cp is wrong from 50 to 250 K.

**Hierarchy.** (1) Reference Helmholtz equation `a(rho,T)/RT = alpha0(delta,tau) + alphar(delta,tau)`, one fluid. Methane: density within 0.03 % below 12 MPa and 350 K, 0.03 to 0.15 % beyond, heat capacity within 1 % [P, [Setzmann and Wagner](https://srd.nist.gov/jpcrdreprint/1.555898.pdf)]. Its range **ends at 625 K** [P, CoolProp page]: methane film temperatures against a copper wall reach that, so state the extrapolation. Oxygen's equation is limited to 800 bar there, below some full-flow pump discharges. (2) Cubic for mixtures and flames. (3) Ideal gas for hot products.

**How wrong are cubics?** Density error against the reference equation [C flow 3]:

| Fluid, state | Reference, kg/m3 | Peng-Robinson | Soave-Redlich-Kwong |
|---|---|---|---|
| O2 90 K, 100 bar | 1163 | +13 % | 0 % |
| O2 155 K, 60 bar | 657 | -4 % | -13 % |
| CH4 120 K, 300 bar | 436 | +13 % | 0 % |
| CH4 190 K, 60 bar | 262 | -2 % | -12 % |
| CH4 300 K, 300 bar | 211 | +4 % | -4 % |
| p-H2 40 K, 200 bar | 73 | +14 % | +3 % |

**Decisions.**
- Pumps, feed lines, cooling jackets: reference equation, tabulated in `(p,h)`, bicubic, refined along the cp ridge. No cubic there: 13 % in LOX density is 13 % in ideal pump work.
- Injection and flame at `p_r > 1.5`: Peng-Robinson **with volume translation** (Peneloux shift `c`, better temperature-dependent), or SRK untranslated when the oxygen core is colder than about 130 K. Translation leaves cp errors; check `(dp/drho)_s` too, because it sets the acoustics.
- Hot products at 300 bar: `Z` is a few percent from 1 [G]; include it when claiming better than 1 % on c*.
- Scan `cp > 0`, `(dp/drho)_T > 0`, `c^2 > 0` over the whole table before use; translated cubics can cross isotherms.

**Pseudo-boiling and the Widom line.** Above the critical pressure the cp ridge replaces boiling [C flow 3]:

| p_r | CH4 T/Tc, cp max | O2 T/Tc, cp max | p-H2 T/Tc, cp max |
|---|---|---|---|
| 1.05 | 1.008, 132 kJ/kg/K | 1.008, 60 | 1.012, 377 |
| 1.5 | 1.076, 12.5 | 1.072, 6.2 | 1.096, 66 |
| 2 | 1.128, 7.5 | 1.128, 3.6 | 1.172, 39 |
| 3 | 1.204, 5.1 | 1.200, 2.4 | 1.304, 26 |
| 6 | 1.316, 3.7 | 1.256, 1.7 | 1.608, 18 |

The liquid-to-gas-like picture holds to about `p_r = 3` and breaks down above it [P, [Banuti 2019](https://pp.bme.hu/ch/article/download/12871/8227)]. So: `p_r` 1 to 1.5, treat like boiling: expect deteriorated heat transfer and property fluctuations that defeat gradient-diffusion closures. `p_r` 1.5 to 3, real-fluid RANS with variable properties is workable. Above 3 (methane jackets above 138 bar) the ridge is a broad hump and ordinary property-corrected correlations return.

**Transport.** Pure fluids: reference viscosity and conductivity correlations. Mixtures: Chung's high-pressure method (used with Peng-Robinson in the [open transcritical flamelet framework](https://arxiv.org/pdf/1704.02639) [P]) or Ely-Hanley extended corresponding states. Wilke's low-pressure rule is wrong for the dense core. Chung omits the critical enhancement of conductivity below about `p_r` 1.3, so wall heat errs there.

**Mixture trap.** Surface tension does not vanish because *pure* oxygen is above 50.5 bar. The O2/H2 mixture critical pressure at cryogenic temperature is far above either pure value [G], so a film of dissolved hydrogen may keep a real interface at 60 to 100 bar. Test it by a vapour-liquid flash on the mixing line. Inside the two-phase dome a single-phase cubic returns metastable states or imaginary sound speed.

**Open solvers.** Cantera has Redlich-Kwong and Peng-Robinson phases for mixtures [P, [Cantera](https://cantera.org/stable/reference/thermo/phase-thermo.html)]. SU2 offers a Peng-Robinson gas for a *single* fluid [P, [SU2](https://su2code.github.io/docs_v7/Physical-Definition/)]: fine for a jacket, not for a flame. Verify any OpenFOAM cubic's cp against CoolProp first.

## 4. Cycles and the power balance

### 4.1 Which cycle, and what limits it

| Cycle | Turbine gas | Turbine pressure ratio [G] | What stops p_c rising |
|---|---|---|---|
| Gas generator | fuel-rich, dumped | 12 to 20 | dumped flow fraction `x`; optimum p_c where `d(Isp)/dp_c = 0`, 60 to 130 bar |
| Tap-off | chamber gas from the wall layer, dumped | 10 to 20 | gas temperature set by injector pattern, hard start; J-2S lineage |
| Expander, closed | heated fuel, all of it | 1.4 to 2 | heat per kg of fuel |
| Expander, split | part of the fuel bypasses the jacket | 1.5 to 2.2 | same, but pump head no longer spent in the jacket on all flow |
| Expander, bleed | heated fuel, dumped | 5 to 15 | dumped fraction; no closure limit |
| Staged, fuel-rich | H2-rich preburner | 1.4 to 1.7 | turbine temperature, both pumps on fuel-rich gas, purged seal |
| Staged, oxidiser-rich | nearly all O2 | 1.4 to 1.9 | metal ignition in hot O2 |
| Full flow | both streams, both gaseous | 1.2 to 2.5 | the fuel shaft (4.3) |

**Expander scaling.** Heat per kg of propellant goes as `p_c^-0.2 D_t^-1.2 L`; at fixed pressure and chamber length that is thrust to the power -0.6: twice the thrust gives 0.66 of the heat per kg, ten times gives 0.25 [C small G]. To grow an expander, lengthen the barrel, add wetted area (ribs, dual expander, an aerospike's extra wall) or bleed. An annular chamber has far more wall per kg: one of the few genuine plug advantages, so quantify it. Methane yields about a quarter of hydrogen's turbine work per kelvin: expect to need extra heated area or a small burner.

### 4.2 Set up the balance as a square nonlinear system

Unknowns, for full flow: `mdot_o, mdot_f`, the two cross-feed splits, two shaft speeds, two turbine pressure ratios, two preburner pressures, two preburner temperatures, `p_c`, jacket heat, jacket outlet state. Residuals:
1. Shaft power, each shaft: `eta_t mdot_t (h_in - h_out,s) - mdot_p dh_p,s/eta_p - P_bearing = 0`, with `dh_s` from the real-fluid table along an isentrope. `dp/rho` underpredicts hydrogen pump work because hydrogen compresses.
2. Turbine swallowing: `mdot sqrt(R T)/(A_noz p)` equals its choked or map value. Omit it and a design "closes" at a flow the turbine cannot pass.
3. Each injector and valve: `mdot = C_d A sqrt(2 rho dp)` or compressible form.
4. Chamber: `mdot = p_0 A_t C_d/c*`, with c* from enthalpy *after* jacket heat and turbine work.
5. Jacket: heat and pressure drop from sections 8 and 9, not a constant.
6. Pump head and efficiency by map at `phi = Q/(N D^3)`, `psi = dH/(N D)^2`; turbine by `U/C_0`.
Newton with analytic or complex-step Jacobian, every residual below 1e-8 of its own scale. In a closed cycle turbine work returns as pump enthalpy, so chamber stagnation enthalpy equals tank enthalpy within 0.01 %: a one-line test that catches most sign errors.

**Transients:** same residuals plus shaft inertia, metal heat capacity, volume filling, valve schedules. NASA's RL10 model matched a series of real engine starts using guessed metal temperature and bearing friction [P, [NASA 1997](https://ntrs.nasa.gov/api/citations/19970010379/downloads/19970010379.pdf)]: give initial wall temperature a distribution. Include two-phase choking in injector and valves (homogeneous-equilibrium or Henry-Fauske bound) or the start is too fast.

### 4.3 The full-flow ladder, worked

Assumptions, all [G]: main O/F 3.6; turbine exit at 1.12 p_c; pump exit at 1.18 times preburner; 120 bar jacket on fuel only; efficiencies 0.72 fuel pump, 0.76 oxygen pump, 0.78 turbines; gas-phase equilibrium preburners; each shaft driven only by its own stream, side flows raised by kick stages not charged. Result [C flow 4]:

| Preburner O/F (gas K) | p_c, bar | Fuel: PR, preburner, pump | Oxygen: PR, preburner, pump |
|---|---|---|---|
| 0.20 (755) / 60 (700) | 200 | 2.03, 455, 657 | 1.37, 307, 362 |
| 0.20 / 60 | 300 | **does not close** | **does not close** |
| 0.25 (869) / 55 (766) | 250 | 2.08, 584, 809 | 1.48, 416, 491 |
| 0.25 / 55 | 300 | **does not close** | 1.80, 605, 714 |
| 0.30 (956) / 50 (842) | 300 | 2.23, 748, 1002 | 1.61, 541, 638 |
| 0.25 / 55, all efficiencies +5 points | 300 | 2.25, 758, 1014 | 1.56, 522, 617 |
| 0.30 / 50, all efficiencies +5 points | 350 | 2.29, 898, 1179 | 1.66, 651, 768 |

**What this decides.** The fuel shaft binds: methane is light (425 kg/m3), carries the jacket drop, and has only 22 % of the flow. Closure is a **fold**: as p_c rises the solution disappears, it does not degrade gently. Report distance to the fold and its sensitivities: five efficiency points, or about 100 K of fuel-side gas, buy about 50 bar here. If a published engine does not close with your losses, state which loss or temperature must be better, and by how much.

Injector drops buy stability (6.4): cut them last.

### 4.4 Preburner chemistry and materials

- Oxidiser-rich products at O/F 55 are near 766 K with frozen cp 1096 J/kg/K; 45 gives 933 K [C]. The danger is not strength but **metal ignition**: alloy 718 burns in high-pressure oxygen once a particle or rub lights it, so choose oxygen-side alloys or enamel coatings by promoted-combustion threshold pressure, not yield [G].
- Fuel-rich methane at O/F 0.2 to 0.3: equilibrium without soot gives 755 to 956 K with 76 to 85 % CH4 remaining [C]. Real CH4 cracks far slower than the millisecond residence, so temperature and cp are both uncertain: run a stirred reactor plus plug flow with C2 chemistry, and bound soot.
- Mixture-ratio streaks matter more than the mean: 10 % more oxygen in a local fuel-rich stream adds 45 to 60 K at the blade, and 10 % less oxygen in an oxygen-rich one adds about 90 K [C, slopes of flow 4]. State a pattern factor.
- Full flow buys: no fuel-rich gas beside the oxygen pump, hence no purged interpropellant seal, and two gaseous injector streams. Price: two hot-gas systems and a coupled start.

## 5. Injectors

**Similarity set.** Velocity ratio `VR = u_g/u_l`; momentum flux ratio `J = rho_g u_g^2/(rho_l u_l^2)`; mixture ratio; `We = rho_g (u_g - u_l)^2 d_l/sigma`; `Re_l`; density ratio; recess and post-tip thickness over `d_l`; `p_r`. Above the mixture critical pressure drop We and Ohnesorge.

**Shear coaxial (gas or supercritical fuel around liquid oxygen).** Dense-core length `L_core/d_l ~ C J^-n`, n about 0.5 supercritical, C between 6 and 12 [G]; subcritical exponents nearer 0.2 to 0.4. J of 5 to 20 and VR above 10 give stable hydrogen flames; low hydrogen temperature lowers u_g and J and has long been the route to instability. For methane the density is about eight times higher, so VR falls to 3 to 6 and **recess is needed**; a large-eddy study of seven swirl-coaxial methane elements finds violent longitudinal activity at low fuel temperature [P, [2023](https://arxiv.org/pdf/2311.15034)]. Sweep fuel temperature, not only throttle. NASA's guide puts the mixing optimum at a recess of one post diameter for gas-liquid coaxial elements [P, [SP-8089](https://archive.org/stream/NASA_NTRS_Archive_19760023196/NASA_NTRS_Archive_19760023196_djvu.txt)]. Deeper recess can put the flame inside the cup: heat the post tip.

**Swirl coaxial.** Characteristic `K = A_in/(pi R_s r_o)` sets film thickness, air-core radius, `C_d` and cone half-angle (Abramovich theory; correct for viscosity at small K). Tangential holes and swirl chamber form a resonator with its own transfer function (Bazarov), which can couple with chamber 1T: compute it. A cone that reaches the wall burns it.

**Impinging.** Unlike doublet mixing is best near `rho_1 u_1^2 d_1 = rho_2 u_2^2 d_2` (Rupe) [G]. Keep free-jet length at 5 to 7 orifice diameters, not beyond 10 [P, SP-8089]. The Hewitt parameter `d/u_j` ranks high-frequency susceptibility: smaller holes and faster jets raise the highest frequency an injector can drive (`St = f d/u_j` near 0.1) [G].

**Pintle.** Total momentum ratio `TMR = (mdot u)_radial/(mdot u)_axial`; spray half-angle `theta = arccos[1/(1+TMR)]`; design near 1. Blockage factor `BF = N d/(pi D_p)` 0.3 to 0.7; skip distance about one pintle diameter; `D_chamber/D_pintle` 3 to 5 [all G]. The recirculation torus holds the flame and heats the wall: flux peaks where the sheet lands. Treat any pintle combustion efficiency from RANS as +/- 3 % [G].

**Discharge.** `C_d` depends on cavitation, `L/d` and inlet radius, with hysteretic hydraulic flip below `L/d` about 4 at sharp inlets [G]. For flashing or transcritical feed use the real isentrope, not `sqrt(2 rho dp)`.

**Method.** Real-fluid LES with a tabulated flame for one or seven elements; RANS with a calibrated element for the chamber. At least 10 cells across the post tip and 20 across the shear layer at its origin. Below critical pressure: volume of fluid plus Lagrangian droplets.

## 6. Combustion stability

**6.1 Chamber modes.** `f_mnq = (a/2 pi) sqrt[(s_mn/R)^2 + (q pi/L_eff)^2]`, `s_mn` roots of `J_m'(s) = 0` [P, [NASA SP-194](https://ntrs.nasa.gov/api/citations/19720026079/downloads/19720026079.pdf)]: 1T 1.8413, 2T 3.0543, 1R 3.8317, 3T 4.2012, 1T1R 5.3313, 2T1R 6.7060, 2R 7.0156. Annular chambers use `J_m' Y_m' - Y_m' J_m'` roots for the inner-to-outer radius ratio; for a thin annulus `f_m = m a/(2 pi R_mean)`: an annular aerospike has a dense family of *low* tangential modes that a bell lacks. A 0.13 m-radius methane chamber at 300 bar has 1T at 2.77 kHz and 1L at 1.76 kHz; a 0.225 m hydrogen chamber at 200 bar has 1T at 2.03 kHz [C flow 5, a = 1230 and 1560 m/s]. Use a sound-speed **field**: cold gas near the injector lowers 1T by 5 to 20 % [G]. Solve the Helmholtz equation with impedance at the nozzle (Crocco admittance; short-nozzle limit `(u'/a)/(p'/p) = (gamma-1)M/(2 gamma)`, longitudinal) and at the injector.

**6.2 Drive against damp.** Rayleigh: energy grows if the period average of `integral (gamma-1)/(gamma p_bar) p' q' dV` exceeds acoustic flux through nozzle plus viscous, particle and device losses. Plot the field, then its volume integral **minus losses**: a positive index alone proves nothing.

**6.3 Response models.** Crocco `n-tau`: `w'/w_bar = n [p'(t) - p'(t-tau)]/p_bar`; neutral curve `n(f)`, `tau(f)`; n of 0.3 to 1, driving strongest near `tau = 1/(2f)` [G]. Organise test data with it; do not predict from nothing. Flame transfer function, then **flame describing function** `F(omega, |u'|)` for limit-cycle amplitude, triggering and hysteresis, from forced LES at three amplitudes and six or more frequencies per mode. Coaxial flames answer transverse *velocity* as well as pressure, so a pressure-only function misses 1T.

**6.4 Low and intermediate frequency.** Chug (below about 200 Hz) couples feed inertance, injector resistance, combustion lag and chamber filling `tau_c = L*/(Gamma^2 c*)`. Minimum injector drop over chamber pressure by practice: about 5 % achieved with coaxial, 10 to 15 % unlike impinging, 15 to 25 % like impinging [P, SP-8089]. For a liquid `dp/p_c` falls linearly with flow, so a fixed injector goes from 20 % to 2 % at one-tenth thrust. NASA's throttled hydrogen engine reached 10:1 and met chug at the bottom [P, [CECE](https://ntrs.nasa.gov/api/citations/20090028814/downloads/20090028814.pdf)]; an oxygen-rich preburner chugged at nearly 200 % of chamber pressure and fell well below 10 % after an orifice was added upstream of the fuel manifold [P, [RS-84 preburner](https://ntrs.nasa.gov/api/citations/20150016307/downloads/20150016307.pdf)]. Model manifold compressibility between the resistance and the injector. Buzz (200 to 1000 Hz) is a feed or dome organ mode locked to injector lag: compute dome and post acoustics separately and flag crossings within 10 % of a chamber mode at any throttle.

**6.5 Devices.** Baffles: length 0.2 to 0.3 of chamber diameter "appear to be optimum", cell width 0.2 to 0.4 of the wavelength, hub needed for radial modes [P, SP-194]; use an odd number of blades against spinning and standing 1T. Quarter-wave slot `L = c_cav/(4 f)` with end correction; Helmholtz `f = (c/2 pi) sqrt[A/(V(l + dl))]`. **Cavity gas temperature is the design variable nobody measures**: `f ~ sqrt(T)`, so a 20 % temperature error detunes 10 %, wider than most cavity bandwidths. Stagger depths to cover a band. Resistance is non-linear: size area for the expected amplitude.

**6.6 Evidence.** Stable means: growth rate negative with uncertainty for all modes below 5T or 20 kHz; a finite pulse decays within `1250/sqrt(f)` milliseconds, f in Hz [G, community guideline]. An LES that stays quiet for 5 ms has not shown stability: show decay after a 30 % pulse, on two meshes. Benchmark: Purdue's variable-post-length chamber [P, [flamelet study](https://arxiv.org/pdf/1711.00981)]. Axisymmetric LES ranks geometries; it does not give amplitude. Two chemistry models gave the same mode frequencies but different tangential amplitude at 200 bar [P, [2021](https://arxiv.org/pdf/2108.12046)].

## 7. Nozzles

**7.1 Bell contour.** Rao's thrust-optimum: Lagrange multipliers on a control surface through the exit for fixed length, giving `sin(2 theta_E) = 2(p_E - p_a) cot(mu_E)/(rho_E u_E^2)` and a kernel built by characteristics. Throat arcs 1.5 R_t upstream, 0.382 R_t downstream; canted-parabola approximation (TOP) needs only initial and exit wall angles. Truncated ideal contour (TIC): MOC to a uniform exit, cut. Decide by separation, not by the 0.1 to 0.3 % of thrust [G] between them: **TOP and Rao bells carry an internal shock from the curvature jump at the throat arc, so they can go into restricted shock separation; TIC bells do not**, and show only free separation. NASA accepts the parabola when a loss of about 0.25 % is tolerable [P, SP-8120].

**7.2 Method of characteristics.** Axisymmetric, irrotational. Along `dr/dx = tan(theta - mu)`: `d(theta + nu) = [sqrt(M^2-1) - cot(theta)]^-1 dr/r`. Along `tan(theta + mu)`: `d(theta - nu) = -[sqrt(M^2-1) + cot(theta)]^-1 dr/r`. On the axis take the limit `theta/r -> d(theta)/dr`. Start line: Sauer or Hall-Kliegel at `R_c/R_t` above 1, else Euler. Integrate `nu(M)` for the equilibrium gas, not constant gamma. Check: mass flux across every characteristic constant to 0.1 %.

**7.3 Plugs (Angelino).** For an annular plug with lip radius `r_e`, base ratio `eta_b = r_b/r_e`, exit area ratio `eps_e`:
`alpha(M) = nu(M_e) - nu(M) + mu(M)`; `r/r_e = sqrt{1 - eps(M)(1 - eta_b^2) M sin(alpha)/eps_e}`; `x/r_e = (1 - r/r_e)/tan(alpha)`.
Checks: at `M = M_e`, `M sin(mu) = 1` gives `r = r_b`; at `M = 1` the throat flow is inclined by `nu(M_e)`. Linear plug: height `h/h_e = 1 - eps(M) M sin(alpha)/eps_e`. Straight characteristics from the lip: exact for the plane plug, slightly wrong for the annular one; refine by adjoint after the baseline closes.
- Internal expansion `nu_internal` to the cowl lip fixes throat tilt, cowl heating and weight. High internal Mach shrinks altitude adaptation; low exposes a hot, sharp lip.
- **Compensation acts only through waves from the free jet boundary reaching the ramp.** Above design pressure ratio there is none: a plug is then a fixed area ratio. Below it, recompression shocks strike the ramp: resolve them for heat.
- Truncated base: open wake (base pressure tracks ambient) switches to closed wake (constant fraction of p_c). RANS places the switch 20 to 50 % off in pressure ratio [G] and base pressure 10 to 30 % off; use scale-resolving simulation there, RANS for the ramp.
- Clustered cells: gaps create oblique interaction shocks between jets, streaks of high heating, and loss of 1 to 5 % [G]. Side ends of a linear engine spill: never quote two-dimensional thrust for a linear spike without the end loss.

**7.4 Separation.** `p_sep/p_a` against wall Mach number just upstream [P formulas, [DLR dissertation](https://elib.dlr.de/69234/1/DissertationRalfStark.pdf); values C]:

| M_sep | Fixed 0.4 | Schmucker `(1.88M-1)^-0.64` | Stark `1/M` |
|---|---|---|---|
| 2.5 | 0.40 | 0.433 | 0.400 |
| 3 | 0.40 | 0.374 | 0.333 |
| 4 | 0.40 | 0.301 | 0.250 |
| 5 | 0.40 | 0.256 | 0.200 |

NASA calls the fixed 0.4 inadequate and separates laminar from turbulent data by a transition Reynolds number [P, [NASA 1978](https://ntrs.nasa.gov/api/citations/19780022611/downloads/19780022611.pdf)]. Stark's relation is for turbulent flow, fails below about Mach 2.25 to 2.5, and fails for cones of half-angle over 10 degrees [P, same dissertation]. Decision: predict location with Stark, set *no-separation margin* with Schmucker (it is the higher, conservative one, by 12 to 28 % between Mach 3 and 5), and avoid an exit wall pressure within 20 % of the separation value [P, SP-8120]. A bell's lip pressure is above the one-dimensional mean. For 300 bar and eps 34 the one-dimensional exit value of 0.77 bar is nearly three times the limit; at eps 100 it is 0.20 bar and the bell separates at sea level [C small I].

**7.5 Free and restricted shock separation, side loads.** Free: the jet stays off the wall. Restricted: it reattaches behind a cap shock, with closed bubbles, wall pressure above ambient and high heating. Side-load events: free-to-restricted jump; end effect when the last bubble opens at the lip; random separation-line motion; combustion wave at start. NASA's three-dimensional start of a large regeneratively cooled engine reproduced the peak load and pulsation frequency only with a **cooled** wall; the adiabatic wall halved the load [P, [2008](https://ntrs.nasa.gov/api/citations/20080033098/downloads/20080033098.pdf)]. Response = aerodynamic spectrum times structural admittance (pendulum mode, gimbal stiffness, ovalisation); a rigid-nozzle force is not a load. Events are intermittent bursts, not stationary noise [P, [2025](https://arxiv.org/pdf/2512.12317)]: report a distribution of peaks, not one spectrum. Relief ports have cut peak side loads by about a third in tests [P, [NASA 2025](https://ntrs.nasa.gov/api/citations/20250005032/downloads/Tinney_PAR3_ported_eucass2025.pdf)].

**7.6 Dual bell.** Base bell, inflection, extension with constant or *positive* (rising towards the exit) wall pressure. Then the separation point runs to the exit in milliseconds; a falling wall pressure makes it creep and shakes the bell. Extension length trades transition time against stability and side load [P, [DLR](https://elib.dlr.de/77678/1/ICMAR-2012-Ralf-Stark.pdf)]. Compute transition and return ratios separately (hysteresis), with ambient pressure falling as in flight, never by jumping between steady states. Charge aspiration drag of the sub-ambient extension at sea level, and the impulse lost because natural transition comes *before* the optimal altitude. RANS gives the inflection pressure well and the transition ratio within 5 to 15 % [G].

**7.7 Upper-stage bells.** eps 80 to 250: thick transitional layers, relaminarisation, radiation-cooled skirts, water condensation in the core. Length has a flat optimum: report its curvature, not one "best".

## 8. Hot-gas side heat

**8.1 Bartz.** `h_g = (0.026/D_t^0.2)(mu^0.2 cp/Pr^0.6)_0 (p_0/c*)^0.8 (D_t/r_c)^0.1 (A_t/A)^0.9 sigma`, `sigma = {0.5 (T_w/T_0)(1 + 0.5(gamma-1)M^2) + 0.5}^-0.68 {1 + 0.5(gamma-1)M^2}^-0.12` [G form]. Published comparisons: about 50 % high in air at 5 to 17 bar; in a storable-propellant engine, scatter from 80 % above to 45 % below in the throat region, attributed to combustion near the nozzle inlet [P, [survey inside a NASA report](https://ntrs.nasa.gov/api/citations/19710011726/downloads/19710011726.pdf)].

**Why it misses, and the fix for each.**
1. *Wrong potential.* With dissociated gas use `q = rho_e u_e St (H_aw - H_w)`, total enthalpy including formation, `H_aw = h_e + r u_e^2/2`, `r = Pr^(1/3)` turbulent. Throat of a 300 bar methane chamber against an 800 K wall [C flow 1]: 8.43 MJ/kg if gas at the wall reaches equilibrium, 6.43 if its composition stays frozen, 6.24 to 6.68 for `cp dT` depending on the reference temperature. Hydrogen at 200 bar: 10.63, 9.66, 9.46 to 10.32. So near-wall chemistry is worth up to 31 % of throat flux in methane (CO oxidation and water-gas shift, slow below 1200 K) and 10 % in hydrogen (radical recombination, fast). Quote both bounds.
2. *Reference state.* Evaluate properties at Eckert reference enthalpy `H* = 0.5(H_w + H_e) + 0.22(H_aw - H_e)`.
3. *Acceleration.* `K = (nu/u^2) du/dx` above about 3e-6 relaminarises [G]. Estimated throat K: 3.8e-8 at 300 bar and 0.13 m; 1.5e-6 at 20 bar and 5 cm; 3.0e-5 at 5 bar and 1 cm [C small E].
4. *Origin.* The layer restarts at the injector, film slot or lip. Bartz has no origin: use an integral energy method or RANS.
5. *Mixture at the wall*, not the mean: outer-row bias of 1 to 2 O/F units changes flux by 20 to 50 % [G].
6. *Barrel*: heat release builds over the first 5 to 10 cm, so injector-end flux is below Bartz and combustion-zone flux above it.

**8.2 What a prediction should achieve.** RANS SST with wall-resolved grid: 10 to 20 % at throat, 20 to 40 % in the barrel [G]. Halving wall spacing changed flux by only 0.4 to 0.8 % in a NASA film-cooled nozzle study [P, [2010](https://ntrs.nasa.gov/api/citations/20100033432/downloads/20100033432.pdf)]; that is not accuracy, because the turbulence model moves it far more. Benchmarks with sealed values: single-element GO2/GH2 wall flux ([2005](https://ntrs.nasa.gov/api/citations/20050209932/downloads/20050209932.pdf)) and NASA's plug-nozzle calorimeter chamber ([1993](https://ntrs.nasa.gov/api/citations/19940008097/downloads/19940008097.pdf)).

**8.3 Film cooling.** Gaseous: `eta = (T_aw - T_aw,film)/(T_aw - T_c)` against `x/(m s)`, `m = (rho u)_c/(rho u)_g`; the near field is wake mixing behind the lip [P, NASA 2010], so lip thickness and inlet profile are inputs. In reacting gas use total enthalpy and species; a fuel film may burn downstream and *raise* flux after the throat. Liquid: integrate evaporation `d(mdot_f)/dx = -pi D (q_conv + q_rad)/(h_fg + cp dT)` with entrainment above a critical gas shear; supercritical film has no latent heat, so its length collapses. Loss: expand the film as its own streamtube at its own O/F; 5 % of flow as film costs about 1 to 2 % Isp [G]. Best film: fuel, tangential, several slots, velocity ratio near 1.

**8.4 Transpiration.** `St/St_0 = B/(e^B - 1)`, `B = F/St_0`, `F = (rho v)_w/(rho u)_e`; foreign light gas is better by roughly `(M_e/M_c)^0.6` [G]. Trap: a hot spot raises viscosity and lowers density, coolant avoids it, and it burns through. Require wall pressure drop well above the external pressure variation along each plenum.

**8.5 Radiation.** H2O and CO2 at 100 to 300 bar over 0.2 m are optically thick in the bands and pressure-broadened: low-pressure Hottel charts and weighted-grey models fitted at 1 bar are extrapolations. Share of barrel flux: hydrogen 2 to 5 %, methane 5 to 15 %, aluminised solids 25 % and more [G]. Method: narrow-band or correlated-k from HITEMP, discrete ordinates or Monte Carlo on the finished flow; couple once if above 5 %. Alumina and soot: Mie theory, stated complex index.

**8.6 Detonation chambers.** NASA's kerosene calorimeter chamber saw injector-plane flux an order of magnitude below high-performing methane units, and cites throat flux above twice Bartz in other data [P, [NASA 2024](https://ntrs.nasa.gov/api/citations/20240015029/downloads/NASA%20Calorimetry%20RP%20RDRE%20AIAA%20Teasley%20Final.pdf)]. Flux peaks in the first wave height, not at the throat: move the coolant's best conditions there. Use the period-averaged product `<h(T_aw - T_w)>`, not the product of averages.

## 9. Coolant side

**9.1 Base correlation.** Gnielinski: `Nu = (f/8)(Re - 1000)Pr/[1 + 12.7 sqrt(f/8)(Pr^(2/3) - 1)]`, `f = (0.79 ln Re - 1.64)^-2`, 3000 < Re < 5e6 [G]. Then multiply, in this order:
- property: `(rho_w/rho_b)^0.3 (cp_mean/cp_b)^n`, `cp_mean = (H_w - H_b)/(T_w - T_b)`, `n` 0.4 to 1 by the position of the ridge (Jackson form) [G]. For hydrogen, NASA's thrust-chamber data followed `St Pr^0.6 = 0.023 Re^-0.2` with properties **integrated** across the film, below and above critical, with a standard entrance term and Ito's curvature term [P, [NASA TN 1973](https://ntrs.nasa.gov/api/citations/19730010241/downloads/19730010241.pdf)];
- entrance: `1 + (x/D)^-0.7` type or Taylor's exponent `0.57 - 1.59 D/x` on `T_b/T_w` for hydrogen [G];
- curvature (Ito): `[Re (r/R_c)^2]^(+/-0.05)`: plus where the coolant is thrown at the heated wall (throat of a bell), minus where it is thrown away. The effect takes about 15 diameters to build [P, same TN]. NASA's guide allows the bonus for gases and **not** for liquids [P, [SP-8087](https://ntrs.nasa.gov/api/citations/19730022965/downloads/19730022965.pdf)]. On an aerospike plug the curvature sign at the throat is the opposite of a bell's: check it before taking the bonus;
- roughness: friction from Colebrook with `k_s`, heat `Nu_r/Nu_s = (f_r/f_s)^(0.68 Pr^0.215)`. At Re 1e6: `k_s/D` 0.005 gives 2.62 times friction for 1.90 times heat; 0.02 gives 4.18 for 2.51 [C small M]. Printed channels sit here. `k_s` is not Ra: it is 2 to 8 times Ra depending on powder shape [G]. Heat saturates; pressure loss does not.

**9.2 Limits from NASA's guide** [P, SP-8087]: gas coolant below Mach 0.3, never above 0.5; liquids below 61 m/s; if cooling margin is under 15 %, rectangular channels narrower than aspect ratio 2, or two-dimensional conduction accounted for. Above aspect ratio about 8 the coolant stratifies and one-dimensional fin theory over-predicts cooling by 10 to 30 %: solve it conjugate [G].

**9.3 Deteriorated heat transfer.** At near-critical pressure and high flux a gas-like film insulates the wall and `T_w` spikes. The controlling group is `q/G` (J/kg), with a threshold set by `p_r`, derived numerically for three light hydrocarbons [P, [abstract](https://iris.uniroma1.it/handle/11573/507326)]; it threatens methane engines above roughly 50 bar chamber pressure [P, [abstract](https://iris.uniroma1.it/handle/11573/868669)]; more pressure or more roughness mitigates it [P, [abstract](https://iris.uniroma1.it/handle/11573/524510)]. The full texts did not open, so **no threshold number is given**: derive it from wall-resolved RANS. Keep methane at `p_r` above 3 wherever `T_b < T_pc < T_w`. Two-equation models find the spike but disagree on its height by 100 K or more.

**9.4 Methane against copper.** NASA-sponsored heated-channel tests: no carbon deposit in clean methane up to 774 K copper surface, minor carbon at 863 K after minutes; but 1 ppm H2S or CH3SH corrodes copper to Cu2S, roughens and finally blocks channels; at about 0.1 ppm H2S-equivalent no measurable performance loss in 15 to 25 minutes [P, [NASA CR 1991](https://ntrs.nasa.gov/api/citations/19910011994/downloads/19910011994.pdf)]. So for reusable copper methane chambers **sulfur is the life limit before coking**. Put sulfur ppm, wetted-wall temperature and hours in the life model. Nickel closeouts catalyse coke. Kerosene cokes: keep the wetted wall below 728 K [P, SP-8087].

**9.5 Hydrogen.** Density falls tenfold along the jacket: include acceleration and a choke check. Parallel channels maldistribute when `d(dp)/d(mdot) < 0`. Ortho-para conversion is too slow to matter: use frozen para.

**9.6 Coupling.** Hot gas, wall and coolant are one problem. Iterate until wall temperature moves less than 1 K and jacket enthalpy rise equals hot-side heat within 0.2 %. Two-dimensional slices every 2 mm at the throat; full three-dimensional conjugate only for manifolds, lips and linear corners.

## 10. Turbulence and combustion closures in field solutions

**10.1 Choose by the question.**

| Question | Method | Cost class | Known failure |
|---|---|---|---|
| Thrust, wall pressure, attached heat | axisymmetric RANS, SST or SA, `y+ < 1`, growth 1.15 | minutes to an hour | none serious |
| Separation line and base pressure | RANS for trend, hybrid for value | days | SST separates early or late with the shear-stress limiter; `a_1` is a tuning knob, publish it |
| Side load, buffet, base wake | IDDES or wall-modelled LES, full 360 deg | 10^4 to 10^5 core-hours | grey area delays shear-layer instability; use a shear-layer-adapted length scale |
| Injector flame | LES, one element | 10^4 to 10^5 | subgrid real-gas pressure is non-linear and unclosed |
| Fine wall heat in full chamber | wall-modelled LES sector | 10^5 | wall model lacks reaction and variable property |

SST has many variants: name the exact one on the [turbulence-model resource](https://tmbwg.github.io/turbmodels/sst.html) [P]. State turbulent Prandtl (0.85 to 0.9) and Schmidt (0.5 to 0.9) numbers; `Sc_t` moves coaxial flame length by tens of percent [G] and belongs in the uncertainty budget.

**Wall-modelled LES needs** spacing 0.05 to 0.10 boundary-layer thickness in the outer layer and matching height near 0.1 thickness [P, [University of Maryland](https://wmles.umd.edu/wall-stress-models/grid-requirements/)]. For a 0.26 m by 0.6 m chamber with a 2 mm layer that is about 290 million cells in the layer alone, 98,000 steps for 5 ms, 1.6e5 core-hours at an assumed 20 microseconds per cell-step, near $5,800; a 30-degree sector near $490 [C small F]. So: sectors for heat, full annulus with coarser walls for tangential dynamics. DES inside an attached layer loses 10 to 15 % of skin friction [G]: shield the layer in RANS mode.

**Transition:** gamma-Re_theta was fitted at low speed; bound thrusters by fully laminar and fully turbulent runs.

**10.2 Combustion.**
- *Equilibrium mixture-fraction PDF*: allowed for hydrogen well inside the chamber above 50 bar; wrong at lips, walls and in the nozzle.
- *Flamelet progress variable (FPV/FGM)*: state `phi(Z, var Z, C)`; patch three failures: wall heat loss needs an enthalpy-defect dimension; film plus main fuel, a second mixture fraction; compressibility, a correction from tabulated to local state. One 200 bar study rescales the source term by a power law in pressure because the table holds a single pressure [P, 2108.12046]; check the exponent over your range. Assumes thin flames: Damkohler number well above 1.
- *PaSR*: reacting fraction `kappa = tau_c/(tau_c + tau_mix)`; depends on `C_mix`: calibrate on one case, freeze, then predict.
- *Thickened flame*: thickness times F, efficiency E, dynamic sensor. Built for premixed flames; it thickens a diffusion flame's mixing. At methane-oxygen lips resolve instead.
- *Direct finite rate, no closure*: only when `Delta < 0.1` flame thickness, almost never at 100 bar, where flames are microns thick. Label it "implicit".

**10.3 Thermodynamics and numerics.**
- **Transcritical pressure oscillations.** Fully conservative schemes with non-linear equations of state create spurious pressure waves at contact surfaces. *Double flux* freezes effective gamma and reference energy per cell per step and removes them at the price of energy conservation error [P, [2017](https://arxiv.org/pdf/1704.02637)]. A discontinuous Galerkin method now keeps both pressure equilibrium and total energy [P, [2026](https://arxiv.org/pdf/2612.09917)]. Use double flux in the flame, conservative fluxes at shocks; publish the energy drift.
- *Low Mach zones* (M < 0.1 in chamber head, jackets, base): unpreconditioned Roe dissipation scales as `a` and smears by `1/M`. Use SLAU2 or AUSM+up2 or Turkel preconditioning; all are in [SU2](https://su2code.github.io/docs_v7/Convective-Schemes/) [P]. Unsteady preconditioning needs dual time stepping.
- *Shocks*: Roe or HLLC on aligned grids gives carbuncles at Mach discs and plug recompression; use HLLE or a rotated flux at the shock only.
- **Two gases.** SU2's RANS mixes gases only when incompressible [P, link in 3]. For a hot jet into air use OpenFOAM's `reactingPimpleCentralFoam` [P, [code](https://github.com/unicfdlab/hybridCentralSolvers)], or one gas and say so.
- Open codes: SU2 (steady, adjoint, single-fluid real gas), OpenFOAM `rhoCentralFoam` (central-upwind, poor at low Mach), RYrhoCentralFoam for gas-droplet detonation [P, [paper](https://arxiv.org/pdf/2009.09596)], PeleC for adaptive detonation. None gives trusted transcritical flames out of the box: run the oxygen-hydrogen mixing-layer test first.

## 11. Detonation and the rotating detonation engine

**11.1 One-dimensional theory.** CJ speed from conservation plus `u_2 = a_2` (equilibrium sound speed). Checks [C flow 2]: H2/O2 stoichiometric 1 atm 298 K, 2830 m/s, pressure ratio 18.8; CH4/O2 2389 m/s, 29.3; CH4/O2 at 10 bar, equivalence 1.1, 2539 m/s, 32.4. ZND: von Neumann state then finite-rate integration to sonic plane; outputs induction length `Delta_i` at peak thermicity, exothermic length `Delta_e`, reduced activation energy `eps_i = E_a/(R T_vN)`, stability parameter `chi = eps_i Delta_i/Delta_e`. Tool: [Shock and Detonation Toolbox](https://shepherd.caltech.edu/EDL/PublicResources/sdt/), on Cantera [P].

**11.2 Cell size.** `lambda = A Delta_i`, A from 10 to 60 [G]. It is a statistical length with +/- 50 % scatter, and computed cells for fuel-air mixtures come out **3 to 6 times or more too small** at atmospheric conditions even when resolved [P, [2026 review](https://arxiv.org/pdf/2611.28138)]. Size from measured cells scaled by the ratio of computed `Delta_i`, and carry a factor of three.

**11.3 Annulus rules** [G, Bykovskii-type]: fill height `h ~ (12 +/- 5) lambda`; channel width at least `0.2 h` and above about `lambda`; wave number `N ~ pi D/[(7 +/- 2) h]`; length at least `2h`. At rocket pressures `lambda` for methane-oxygen is far below a millimetre [G]: injection and cooling set the width, and waves multiply until refill time matches the period `T = pi D/(N D_w)`. Predict wave count with bands; never prescribe it.

**11.4 Why measured waves are slow.** Laboratory measurements cluster near 78 % of ideal CJ speed and about 20 % of the ideal pressure ratio. Burnt gas mixed into fresh gas explains it: 12 % vitiated volume halves the pressure ratio, while 50 % costs only 20 % of speed. Heat release in the detonation itself ranges from about 30 % at low mass flux to about 80 % at high [P, all [DOE report](https://www.osti.gov/servlets/purl/1601159), mainly hydrogen-air]. Book three streams: `phi_d` detonated, `phi_p` parasitic (ahead of the wave, contact burning), `phi_c` commensal (behind). **Speed is a poor measure of quality; pressure ratio and `phi_d` are good ones.** NASA's model also finds slow waves with almost unchanged specific impulse [P, [Paxson](https://ntrs.nasa.gov/api/citations/20180004332/downloads/20180004332.pdf)]. Separate the causes by switching each off: partial premixing, vitiation, lateral expansion (curvature `D(kappa)`), wall losses, slow kinetics.

**11.5 Performance bookkeeping.** Compare at equal **manifold** pressure, not at peak wave or mean annulus pressure. Report equivalent available pressure `EAP`, the total pressure that would give the measured vacuum thrust at the measured flow and temperature through the same exit, and `PG = EAP/p_manifold - 1`. A constant-pressure rocket sits near -10 to -20 % by the same measure [G]. A gain claimed without injector loss is void. Integrate thrust over whole periods, mass-average entropy and angular momentum, and feed swirl to the nozzle.

**11.6 Numbers of cells.** 20 or more cells per `Delta_i` for a regular two-dimensional detonation, 50 or more for irregular methane [G]; at 20 bar methane-oxygen that is sub-micron, so a full engine **cannot** be resolved. Use a calibrated reduced-rate model, say that cell structure is absent, and test CJ speed within 1 % and refill height converged. Numerical diffusion ignites contact surfaces: `phi_p` that falls with every refinement is numerical. Premixed injection overstates everything: use discrete injectors before claiming thrust.

**11.7 Operability.** Report mode jumps with flow, counter-rotating pairs, galloping and plenum coupling (injector recovery time against wave period). Even choked injectors see back-flow behind the wave.

## 12. Plumes

**Near field.** Prandtl-Meyer turn at the lip, barrel shock, Mach disc, triple point, slip line. For a sonic orifice `x_MD/D = 0.67 sqrt(p_0/p_a)`, reported valid above a pressure ratio of 15 [P, [Caltech](https://authors.library.caltech.edu/50075/)]: 11.6 diameters at 300 bar into 1 bar, 116 into 10 mbar [C]. That is an *orifice* law: for a nozzle scale with exit Mach and `p_e/p_a`, or solve. The cap-shock pattern belongs to internal-shock bells.

**Afterburning.** Fuel-rich exhaust ignites in air by shear-layer mixing: needs H2/CO/OH chemistry, `Sc_t`, and base recirculation. Apply a compressibility correction above convective Mach 0.5. Afterburning switches off with altitude (roughly 30 to 50 km [G]).

**Light.** Methane plumes: near-invisible core, blue CH*, C2*, CO+O chemiluminescence, orange only with soot or film. Hydrogen: faint OH* and water bands; most energy is infrared, water at 1.4, 1.9, 2.7 and 6.3 microns, CO2 at 4.3. Solve radiance by ray integral of `kappa_lambda(T, X, p)`, in cd/m2, at one exposure.

**Vacuum.** Far-field source flow `rho = B (r_e/r)^2 f(theta)`, `f = cos^n(pi theta/(2 theta_lim))` with a boundary-layer tail beyond the inviscid limiting angle. Nearly all back-flow is boundary-layer gas: resolve the layer at the lip.

**Continuum breakdown.** Gradient-length Knudsen number `Kn_GLL = (lambda/Q)|grad Q| > 0.05`, and Bird's `P` with the same threshold for expansions [P, [summary](https://arxiv.org/pdf/2203.02933); [NASA thesis](https://ntrs.nasa.gov/api/citations/20180007512/downloads/20180007512.pdf)]. Hand over one way at the 0.05 surface. DSMC: cell below local mean free path, time step below a third of collision time, 20 or more particles per collision cell; variable soft sphere for mixtures. Open code: [SPARTA](https://sparta.github.io/doc/compute_lambda_grid.html), which reports mean free path per cell [P]. State if condensation is omitted.

## 13. Solid motors

Scope: internal ballistics of historical and paper motors from published constants.

**13.1 Steady pressure.** Saint-Robert (Vieille) `r = a p^n`. `mdot = rho_p A_b r`, choked nozzle `p A_t/c*`, so `p = (rho_p a c* K)^(1/(1-n))`, `K = A_b/A_t` (Klemmung). `n < 1` is required for stability, 0.2 to 0.5 usual [G]. Everything is amplified by `1/(1-n)`: at n = 0.35, 1 % of burning area is 1.54 % of pressure; at 0.7 it is 3.37 % [C flow 7]. Temperature: `sigma_p = (dln r/dT)_p`, `pi_K = (dln p/dT)_K = sigma_p/(1-n)`; `sigma_p` 0.0018/K at n 0.35 gives 0.277 %/K, 7.2 % pressure over 25 K. Plateau and mesa behaviour breaks one-exponent fits: tabulate `r(p)`.

**13.2 One-dimensional unsteady ballistics.** Solve along x, port area `A(x,t)`, perimeter `P(x,t)`:
`d(rho A)/dt + d(rho u A)/dx = rho_p r P`; momentum with no axial momentum in the injected gas; energy with injected `h_0`. Mass addition costs stagnation pressure even without friction [C small B, gamma 1.14]: port-to-throat ratio 1.1 gives aft Mach 0.70 and head-to-aft static ratio 1.56; 1.5 gives 0.44 and 1.22; 2 gives 0.31 and 1.11; 3 gives 0.20 and 1.05. **Therefore zero-dimensional ballistics is banned below `A_p/A_t = 3`**, and local pressure, not head pressure, goes into `r`.

**13.3 Regression.** Level set `phi_t + r |grad phi| = 0`. With uniform `r` this is one eikonal solve, and every time is a contour. Fast sweeping or fast marching, closest-point initialisation, reflecting symmetry and inhibited faces; WENO5 when `r` varies in space. Get area from volume, `A_b = dV/dw`, not a smeared delta. Corners limit the order: a square port burnt outward by a quarter side has perimeter error 1.19, 0.92, 0.64, 0.50 % on 40, 80, 160, 240 cells across the domain [C flow 7], and `1/(1-n)` multiplies it into pressure. Use factored or second-order sweeping and a grid index on `A_b(w)`; check exact cylinder, square and sphere.

**13.4 Erosive burning.** `r = r_0 + r_e`. Lenoir-Robillard: `r_e = alpha G^0.8 D_h^-0.2 exp(-beta rho_p r/G)`, `beta` near 53 [G]; threshold behaviour, worst at ignition in the aft port, vanishes as the port opens. NASA found two published models of this family **drastically over-predict large motors**; a blowing-wall friction parameter `N = sqrt(C_f/2) U/v_w` collapsed sub-scale data better, yet the authors call it only close to bridging 2 to 7 inch data and 60 inch motors [P, [NASA 2014](https://ntrs.nasa.gov/api/citations/20140012534/downloads/20140012534.pdf)]. Never tune `alpha` on a small motor and claim a large one; publish the spread with and without. The mid-web *hump* is a separate effect.

**13.5 L-star instability.** Filling time `tau_ch = L*/(Gamma^2 c*)`: 1.6 ms at L* 1 m, 31 ms at 20 m [C small N]. Thermal-wave time in the solid `alpha_s/r^2`. Bulk instability appears when their ratio is of order one, so critical `L* ~ p^(-2n)`: suspect low pressure and small volume. Use Zeldovich-Novozhilov or QSHOD response.

**13.6 Aluminium.** It leaves the surface as agglomerates of tens to hundreds of microns plus few-micron oxide smoke [G]: use a bimodal size distribution.
Two-phase loss has three parts: condensed mass cannot expand; velocity lag; thermal lag (plus latent heat released late by supercooled alumina). Stokes number at the throat: for 3 micron droplets 0.23 at `R_t` 5 cm, 0.017 at 0.68 m; for 10 micron 2.6 and 0.19 [C flow 7]. So loss **falls with scale**: never carry small-motor efficiency to large ones. A 2026 calculation at 65 bar lost 5.0 % thrust from 1 to 150 micron droplets [P, C from its table, [MDPI](https://mdpi.com/2226-4310/13/2/143)]. Use Euler-Lagrange with a drag law valid at slip Mach and Knudsen, breakup at `We` near 12 in the throat, two-way coupling (condensed fraction near 30 % by mass is never dilute).
Submerged nozzles trap droplets in the aft cavity as slag, by Stokes number against the turning streamline. NASA correlated expelled slag with pressure and side-force blips in booster tests [P, [1997](https://ntrs.nasa.gov/api/citations/19970022237/downloads/19970022237.pdf)].

**13.7 Acoustics and stability.** Closed-closed longitudinal modes `f_q = q a/(2L)`, with `a` reduced by particles, `a_mix ~ a/sqrt(1 + C_m)` for small droplets in equilibrium. Base flow Taylor-Culick: `u_x = pi v_w (x/R) cos(pi r^2/2R^2)`, `u_r = -v_w (R/r) sin(pi r^2/2R^2)`: rotational, exact, and an ideal code test. Growth rate `alpha = alpha_pressure-coupling + alpha_velocity-coupling + alpha_vortex - alpha_nozzle - alpha_particle - alpha_structure +/- alpha_flow-turning`.
- Pressure coupling, QSHOD form: `R_p = n A B/[lambda + A/lambda - (1 + A) + A B]`, `lambda(lambda - 1) = i Omega`, `Omega = alpha_s omega/r^2`. The peak near `Omega` 5 to 30 [G] decides which mode can be driven. A and B are fits, not physics; validity ends near 1 to 3 kHz.
- **Flow turning is disputed.** The standard NATO text concludes that generation of vorticity and the "pumping" gain cancel for purely longitudinal modes in a cylindrical chamber, that other shapes need their own integral, and that the effect is often far smaller than nozzle damping [P, [Culick, AG-AVT-039](https://archive.org/stream/DTIC_ADA466461/DTIC_ADA466461_djvu.txt)]. Report with and without.
- Nozzle damping dominates longitudinal modes, little for transverse. Particle damping peaks at `omega tau_d = 1`: about 90 micron at 15 Hz, 16 at 500 Hz, 8 at 2 kHz [C small C]: smoke damps kilohertz tones, not a large booster's first longitudinal mode.
- Vortex shedding: obstacle (inhibitor stubs), angle (grain corners), parietal (from the burning wall itself, which grows with `x/R` above roughly 6 to 8 [G]). Lock-in when shedding frequency `St U/l` or `(m - 1/4)/(l/(kU) + l/a)` crosses an acoustic mode; frequency then steps in a sawtooth through the burn. NASA's transit-time study and five-segment motor comparison show it in large boosters [P, [1996](https://ntrs.nasa.gov/api/citations/19960029274/downloads/19960029274.pdf), [2004](https://ntrs.nasa.gov/api/citations/20040085907/downloads/20040085907.pdf)]. Predict the frequency path first; amplitude needs three-dimensional LES with flexible inhibitors and is good to a factor of two [G].

**13.8 Throat recession and charring.** Surface balance: `rho_s s_dot = rho_e u_e C_M B'`, `C_M` from heat transfer by `Le^(2/3)`. Reactions of carbon with H2O (first), OH and CO2. Regimes: kinetic at surface below about 2800 K, diffusion-limited above; aluminised propellant runs hot and is diffusion-limited, *less* erosive per degree because alumina has tied up oxygen; rate rises almost linearly with pressure; droplets miss the throat and hit the convergent section [P, [2008](https://www.yang.gatech.edu/publications/Journal/JPP%20(2008,%20Thakre).pdf), [2013](https://www.yang.gatech.edu/publications/Journal/JPP%20(2013,%20Thakre).pdf)]. Roughness raises it noticeably; radiation matters mostly in the kinetic regime [P, [2014](https://www.yang.gatech.edu/publications/Journal/JPP(2014,Turchi,nozzle%20erosion).pdf)]. Scale tests by Bartz `(p/p_m)^0.8 (D_m/D)^0.2` and by oxidiser mass fraction and density [P approach, [SP-8115](https://archive.org/stream/NASA_NTRS_Archive_19760013126/NASA_NTRS_Archive_19760013126_djvu.txt); exponents G]. Feedback: `dp/p = -[1/(1-n)] dA_t/A_t`; couple it.
Carbon phenolic: `d(rho)/dt = -sum A_i exp(-E_i/RT) rho_0i[(rho - rho_c)/rho_0i]^m_i`, in-depth conduction with pyrolysis-gas enthalpy, `B'_c(p, T_w, B'_g)` tables (CMA and FIAT lineage). Pyrolysis gas blocks heat: `St/St_0 = ln(1 + 2 lam B')/(2 lam B')`. Traps: conductivity by ply angle, ply lift from pore pressure, soak after shutdown.

**13.9 Transients.** Start: pressure history only, as induction, flame spread at `V(x)` and chamber filling, from published head-end traces. Tail-off: uneven web burn-out leaves slivers, then pressure decays with `tau_ch`, slower if n is high. For a pair of boosters sample the tail-off difference. Fix the end-of-burn definition before comparing times.

**13.10 Spin.** Radial acceleration above tens of g raises burn rate where the surface faces inward, more with aluminium held at the surface [G]; it throws droplets outward, thickens slag, and forms a core vortex whose conserved angular momentum chokes the throat (lower `C_d`, higher pressure). Add angular momentum to the one-dimensional model.

**Open tools:** CEA or Cantera for c*; your own level set and one-dimensional gas dynamics (a few hundred lines); OpenFOAM or SU2 for port flow with blowing. The industrial performance and stability codes are not open.

## 14. Verification, validation, uncertainty

**14.1 Terms.** Code verification: right order on an exact solution. Solution verification: numerical error of *this* answer. Validation: comparison with *unspent* measurements. Calibration spends data. Standard: [NASA-STD-7009](https://standards.nasa.gov/standard/NASA/NASA-STD-7009) [P].

**14.2 Code tests, each kept as a script.** Manufactured solution with source terms covering every term, boundary and property law; observed order within 0.1 of formal [P method, [Sandia](https://www.osti.gov/servlets/purl/759450)]. Then exact cases: isentropic nozzle; Prandtl-Meyer; oblique shock; Sod and a real-gas Riemann problem; Taylor-Culick; CJ and planar ZND; Taylor-Green for LES dissipation; an advected oxygen-hydrogen contact at 100 bar, pressure drift below 0.1 %; laminar flat plate; conjugate slab. Order falls to one at shocks.

**14.3 Grid convergence.** Three systematically refined grids, `r >= 1.3`, on the deciding quantity. `p_obs = ln[(f3 - f2)/(f2 - f1)]/ln r`; `GCI = F_s |(f2 - f1)/f1|/(r^p - 1)`, `F_s = 1.25` with three grids, 3.0 with two [P, [NASA](https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html)]. If `p_obs` exceeds formal order, use formal; if the sequence oscillates or `p_obs < 0.5`, report the spread times 3 and call it unconverged. LES has no grid-independent limit under implicit filtering: report resolved energy fraction, two grids and a statistical error `sigma/sqrt(N_eff)` with `N_eff = T/(2 T_int)`.

**14.4 Residual levels that are honest** [G, tighten freely].

Mass, steady: 0.05 % of inflow. Total enthalpy: 0.2 %; double flux 0.5 %, published. Thrust by two routes: 0.1 %. Elements: 0.01 %. Steady residuals: down 5 orders *and* monitored outputs flat over the last 20 % of steps. Cycle residuals: 1e-8 scaled. Conjugate wall temperature: 1 K per iteration. Solid motor, mass burnt against expelled plus stored: 0.1 %. Entropy: no production outside shocks, layers and flames. A steady solver that limit-cycles reports unsteady flow: do not average it and call it converged.

**14.5 Uncertainty.** `E = S - D`; `u_val^2 = u_num^2 + u_input^2 + u_D^2`. If `|E| <= k u_val` the model error is not resolved: that is "not contradicted", never "validated to E". Split aleatory from epistemic: closures (turbulence model, Sc_t, kinetics) are epistemic, so show an envelope. Sobol total index `S_T` with Saltelli sampling costs `N(2d + 2)` runs with second order [P, [SALib](https://salib.readthedocs.io/en/latest/user_guide/basics.html)]: 18,432 at d 8, N 1024: only on a surrogate or a one-dimensional model. Sparse polynomial chaos: `(d+p)!/(d!p!)` terms, 165 at d 8 order 3, about 330 runs [C]; check leave-one-out error below 5 % of variance, and never across a separation jump, mode change or closure fold. Tool: [Dakota](https://snl-dakota.github.io/docs/6.20.0/users/usingdakota/studytypes/uq.html).

**14.6 Blind protocol.** (1) Separate agents, separate storage; where one report mixes open and sealed pages, the keeper splits it first. (2) Lead writes metric, tolerance and what failure means. (3) Forecast with inputs, commit and grid is hashed (SHA-256); the hash is posted. (4) Keeper returns values and digitising error. (5) Score once; show misses, largest first. (6) Later tuning turns the case into calibration. A 10 % gate can be passed by luck 1 time in 5 if the prior range is +/- 50 % [C]: use three independent quantities. An answer in a model's training memory is not blind: prefer whole obscure curves to famous peaks. Reports in this table that are linked above may be cited by the lead, not opened.

| Play | Keeper opens, lead does not |
|---|---|
| Expander | start-time table 6.2.1, NASA 19970010379 (4.2) |
| Injector and barrel heat | flux profiles at four pressures, NASA 20050209932 (8.2) |
| Annular plug heat | calorimeter flux map, NASA 19940008097 (8.2) |
| Stability | amplitude and frequency against post length, arXiv 1711.00981 and the experiments it cites |
| Side loads | measured peaks, NASA 20080033098, tables |
| Dual bell | transition and return ratios, DLR 77678; wall heat, [DLR 70895](https://elib.dlr.de/70895/1/jpc_heat-flux.pdf) |
| Solid booster | thrust, pressure, oscillation tables (mass table 3.14 is open), [NASA 19900003335](https://ntrs.nasa.gov/api/citations/19900003335/downloads/19900003335.pdf) |
| Rotating detonation heat | figures 14 to 17, NASA 20240015029 |

## 15. Symptom, likely cause, first check

| Symptom | Likely cause | First check |
|---|---|---|
| c* efficiency above 100 % | face pressure used as nozzle stagnation | divide by 1.02 to 1.08 for contraction ratio |
| Isp 5 to 10 s above CEA | gas-phase reactant enthalpy, or regenerative heat added twice | tank enthalpy balance |
| Two thrust routes differ > 0.1 % | base or lip area missed, coarse exit plane | close the control volume patch by patch |
| Isp equals equilibrium at 10 bar | no recombination limit | ODK at `p_c^2 R_t` |
| Frozen flow at throat | third-body efficiencies missing | print H, OH against x |
| LOX density 1300 kg/m3 | untranslated Peng-Robinson | CoolProp at inlet state |
| Negative cp or NaN sound speed | cubic inside the two-phase dome | flash the mixing line |
| Pressure ripple at the LOX jet edge | conservative scheme, non-linear state law | advected-contact test |
| Cycle Newton diverges as p_c rises | past the closure fold | continuation in p_c, plot turbine ratio |
| Cycle closes too easily | constant efficiency, no swallowing equation | turbine choked flow |
| Expander start too fast | liquid-only injector, warm-wall guess | two-phase `C_d`, wall temperature sweep |
| Turbine blade hot though mean is right | mixture streak | pattern factor from preburner field |
| Flame lifts on refinement only | numerical anchoring at coarse lip | 10 cells across post tip |
| Flame far too long | `Sc_t` or missing recess | repeat at 0.5 and 0.9 |
| 1T frequency 10 to 20 % high | uniform hot sound speed | Helmholtz with a(x) field |
| Cavity does nothing | detuned by gas temperature | sweep `T_cav` +/- 30 % |
| Oscillation at throttle, 50 to 200 Hz | chug, manifold compliance | `dp_inj/p_c`, manifold volume |
| LES quiet, engine known unstable | too short, no trigger, axisymmetric | pulse 30 %, full annulus |
| Pressure rise inside a bell | internal shock from throat arc jump | curvature plot, try TIC |
| RANS separation too early | SST limiter `a_1`, laminar inlet | second model, Stark line |
| Side load half of measured | adiabatic wall | measured wall temperature |
| Side force on a symmetric plug | mesh bias or unconverged wake | rotate mesh 45 degrees |
| Plug shows compensation above design ratio | wrong boundary or gamma | ramp pressure must freeze |
| Base pressure flat when it should track ambient | wake closed too early by RANS | hybrid run at two ratios |
| Throat flux 1.5 times data | Bartz at chamber cp and temperature | enthalpy potential, Eckert state |
| Barrel flux high at injector end | instant combustion assumed | heat-release length |
| Flux rises after film slot | film burns or cracks | species at wall, O/F_w |
| Wall spike at 60 bar methane | deteriorated heat transfer | `q/G`, position of `T_pc` in film |
| Jacket exit hotter than heat in | cp ridge integrated with coarse steps | enthalpy march, not temperature |
| Printed channel drop twice prediction | `k_s` taken as Ra | Colebrook fit to cold data |
| Bulge ahead of a Mach disc | carbuncle | HLLE, misaligned mesh |
| Detonation speed changes with grid | induction zone unresolved | cells per `Delta_i` |
| Contact burning vanishes on refinement | numerical diffusion | `phi_p` against 1/N |
| "Pressure gain" from peak pressure | wrong station | EAP over manifold |
| Wave count jumps at restart | hysteresis | approach from both sides |
| Back-flow in vacuum too small | nozzle layer missing at lip | layer mass fraction |
| Motor pressure low at ignition, right later | erosive burning or port loss omitted | `A_p/A_t` against x |
| Pressure trace tilts through burn | throat recession or hump | `A_t(t)`, then `r(w)` |
| Burning area steps with grid | delta-function area | `dV/dw` |
| 15 to 30 Hz sawtooth frequency | vortex shedding locking | stub length and speed |
| Small-motor loss copied to large | Stokes number changed | recompute at new `R_t` |

## 16. Thirty mistakes that make a specialist close the page

1. Isp without stating vacuum, sea level or average.
2. p_c without station.
3. An aerospike beating a bell of another area ratio, called compensation.
4. Compensation claimed above design pressure ratio.
5. Two-dimensional thrust for a linear engine, ends ignored.
6. Constant gamma through a nozzle.
7. "Equilibrium Isp" presented as delivered.
8. Pump power from `dp/rho` for hydrogen.
9. A cycle with no residuals shown.
10. A 300 bar full-flow engine whose fuel shaft does not close.
11. Nickel 718 in hot oxygen with no ignition argument.
12. Droplets drawn above the mixture critical pressure, or none below it, unargued.
13. Peng-Robinson LOX untranslated.
14. Stability claimed from a quiet simulation.
15. A Rayleigh map without losses.
16. A baffle or cavity with no frequency.
17. Separation at `0.4 p_a` for a modern contour.
18. Restricted separation shown in a truncated ideal bell.
19. Side load on a rigid nozzle called a structural load.
20. Bartz quoted as measured flux.
21. Curvature bonus with the wrong sign.
22. Roughness that helps heat and costs no pressure.
23. "Validated" from one curve seen beforehand.
24. A grid index quoted as total uncertainty.
25. Detonation gain from peak pressure, injector loss hidden.
26. Premixed simulation used to sell a real injector.
27. Shock diamonds in the wrong place, or a bright orange hydrogen flame.
28. Zero-dimensional ballistics at port-to-throat below 3.
29. Small-motor erosive or two-phase constants used at booster size.
30. An invented engine not labelled "calculated, never built".

## 17. Not settled here

- NASA's solid-motor guides SP-8039 and SP-8076 opened only as unreadable scans; no number is taken from them.
- We opened no source with numbers for the methane deterioration threshold, the JANNAF two-phase correlation, or methane-oxygen cell size at rocket pressure.
- The plug freezing penalty (2), curvature sign on plugs (9.1) and full-flow fold (4.3) are our inferences or simple sums.
