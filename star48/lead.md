# STAR 48: what makes a spinning solid motor wobble?

Technical brief for the lead. Calculated, never built. Public sources only. It leaves out how to make, load, light or test a motor; the propellant is a set of published ballistic constants. No manufacturer or agency has approved this work.

**Marks.** [M] measured. [P] published, link opened while writing this. [C] calculated here; the script is named and sits in `sums/`. [G] guessed. A number with no mark is a requirement or a definition.

**Sources used most.**

| Short name | What it is | Link |
|---|---|---|
| Catalog | Maker's public catalog, pages 99 to 105 | https://www.northropgrumman.com/wp-content/uploads/NG-Propulsion-Products-Catalog.pdf |
| Sheet-79 | 1979 data sheet and nozzle section, in NASA CR-166735 | https://ntrs.nasa.gov/api/citations/19820002238/downloads/19820002238.pdf |
| AF-87 | Fluid Mechanics of Spinning Rockets, AFRPL TR-86-072 | https://archive.org/details/DTIC_ADA177350 |
| AF-90 | Flow Induced Nutation Instability in Spinning Solid Propellant Rockets, AL-TR-89-084 | https://archive.org/details/DTIC_ADA222504 |
| GT-87 | Nutation instability in Ulysses/PAM-S, Georgia Tech | https://repository.gatech.edu/server/api/core/bitstreams/e0ad48dc-966b-44ed-a1af-9f4cebc88e5c/content |
| JANNAF-24 | NASA paper using the STAR 48BV as reference motor | https://ntrs.nasa.gov/api/citations/20240015535/downloads/JANNAF%209871%20Propellants%20for%20Space%20Kibbey.pdf |
| Slag patent | US 4,744,215, baffles against slag motion in the STAR 48 | https://patents.google.com/patent/US4744215A/en |
| Debris report | NASA report on solid motors and orbital debris, 2004 | https://ntrs.nasa.gov/api/citations/20070013536/downloads/20070013536.pdf |
| Slag motor | Subscale spinning slag motor, analysis against weighed slag | https://ntrs.nasa.gov/api/citations/19970022590/downloads/19970022590.pdf |

## 1. The question, and why it is still worth asking

From 1980 on, upper stages that flew spinning on this motor began to cone during the burn. The first 40 to 50 s look normal: a small residual nutation decays, as jet damping says it should. At 50 to 60 s there is a short violent transient. In the last 5 to 15 s the nutation grows roughly exponentially, then stops within a second or so of burnout [P, AF-87, GT-87]. Eleven PAM-D flights ended with cone half-angles from 5.0 to 17.1 degrees [P, AF-87 table 1].

About twenty mechanisms were proposed and two survived [P, AF-90]:

- **Slag.** Molten alumina collects outboard of the submerged nozzle and sloshes. NASA's debris report calls it "the likely cause". The slag patent says its inventors read it out of flight telemetry. It puts the pool at one quart to two gallons, which is 2.6 to 21 kg at 2.8 kg/L [P volume, G density, C mass].
- **Jet gain.** The chamber gas answers the wobble with a forced inertial wave, the pressure pattern turns relative to the body, and classical jet damping becomes jet driving. The two Air Force reports argue this and give a model that needs no fitted constants.

A NASA-sponsored report of 1990 still says "not yet definitely established" [P, https://ntrs.nasa.gov/api/citations/19900015866/downloads/19900015866.pdf]. Later papers, known to us by title or abstract only, take the pendulum route (Or 1992; Halsmer and Mingori 1995; van der Ha and Janssens 2005; Janssens and van der Ha 2015) or two-phase simulation (Chinese Journal of Aeronautics, 2017). **Give those five half an hour; where only an abstract opens, say what it claims and go on.** If one closes the question, change the claim to "first test of both mechanisms on the same motor, same flights, one code".

**Your deliverable answer is one of five, chosen by rules written before the runs:** gas alone; slag alone; both, with shares; neither; or not decidable from public data, in which case you name the one measurement that would decide it.

### 1.1 What must be explained, as numbers

Let `w = omega_1 + i omega_2` be the transverse rate in body axes, `Omega` the spin, `I0` the roll inertia, `I1` the mean lateral inertia, `sigma = I0/I1`. For an axisymmetric body

    I1 (dw/dt - i lambda w) = (R + J + i S) w + i L F_side
    lambda = (sigma - 1) Omega        body-frame nutation rate, negative (retrograde) for a prolate vehicle
    sigma Omega                       the same motion seen from inertial axes

`J < 0` is classical jet damping, `R` is everything else in phase with `w`, `S` only shifts the frequency. The growth rate is `alpha = (R + J)/I1`. Units in the old reports: 1 ft-lbf/(deg/s) = 77.7 N m s/rad.

**Compare `R + J`, never `R`.** Flight gyros give `alpha`. The reports got "measured R" by adding back their own model of J, so a published R curve carries that model inside it. WESTAR V, last 7 s: `alpha` = 0.190 /s [M via P], `I1` = 1,012 kg m2 at 81.5 s [C from the AF-90 listing], so `R + J` = 192 N m s/rad = 2.5 ft-lbf/(deg/s) [C, `sums/flow.py`]. At the final 24.3 deg/s that is a net torque of 82 N m [C].

**How small this is.** 82 N m over an arm of 2.1 to 2.8 m is a side force of 29 to 39 N on a motor pushing with 68,600 N: 0.04 to 0.06 % of thrust [C]. With jet damping added back, 40 to 65 N. You cannot get that by subtracting two big unsteady numbers (section 9).

### 1.2 Six facts any mechanism must reproduce

1. Torque proportional to `|w|` over the whole observed range: linear and self-excited, not a fixed imbalance.
2. For WESTAR V, `R + J` is negative on average in the first 40 to 50 s and positive over the last 15 to 20 s.
3. A transient near 50 to 60 s with both signs. **No model we opened gives it**; GT-87 says so of its own. It coincides with peak mass flow and side-web burnout.
4. Growth ends with the burn. Vehicles without liquid stores show no further growth; vehicles with liquid keep growing slowly [P, AF-87 §2.3 and 4.3].
5. Stiffening the exit cone changed nothing (WESTAR V had steel inserts) [P, AF-87].
6. The smaller STAR 37E stages, same general layout, did not cone [P, AF-87 table 1]. A model that makes them cone is wrong.

## 2. Identity: which STAR 48 you are drawing

| | TE-M-711-3 (1979 sheet) | 48B short, TE-M-711-17 | 48B long, TE-M-711-18 | 48BV, TE-M-940-1 |
|---|---|---|---|---|
| Exit cone | **2-D carbon-carbon** | **carbon-phenolic** | **carbon-phenolic** | carbon-phenolic, flexseal, +/-4 deg |
| Diameter / length, in | 49.0 / 72.0 | 49.0 / 72.0 | 49.0 / 80.0 | 49.0 / 81.7 |
| Propellant, lbm (kg) | 4,402 (1,997) | 4,431.2 (2,010) | 4,431.2 (2,010) | 4,431.2 (2,010) |
| Loaded, lbm (kg) | 4,660 (2,114) | 4,705.4 (2,134) | 4,720.8 (2,141) | 4,772.0 (2,165) |
| Burnout, lbm (kg) | 235 (107) | 245.4 (111) | 257.8 (117) | 305.5 (139) |
| Case / nozzle, lbm | 129 / 39 | 128.5 / 81.2 | 128.5 / 96.6 | 128.5 / 116 |
| Throat / exit diameter, in | 3.98 / 25.06 | 3.98 / 25.06 | 3.98 / 29.5 | 3.98 / 29.43 |
| Initial area ratio | 39.6 (average 35.0) | 39.6 | 54.8 | 54.8 |
| Propellant / effective Isp, s | 290.7 / 289.3 | 287.9 / 286.0 | 294.2 / 292.1 | 294.2 / 292.1 |
| Burn time, s; mean / max pressure, psia | 84.0; 586 to 588 / 634 | 84.1; 579 / 618 | 84.1; 579 / 618 | 84.1; 579 / 618 |
| Mean / max thrust, lbf | 15,000 / 17,200 | 15,100 / 17,110 | 15,430 / 17,490 | 15,430 / 17,490 |
| Mass fraction | 0.945 | 0.942 [C] | 0.939 [C] | 0.929 [C] |

All [P] from Sheet-79 and Catalog unless marked.

**The motor that coned in the flight data is the first column's family**, carbon-carbon cone, 1980 to 1983. **The motor on New Horizons is the 48B.** Draw the 48B long nozzle as the hero; run the physics on the PAM-D geometry of the flight data; print which is which. Chamber, grain and submergence are common to both, to the resolution of public drawings.

**Worth one line on the page.** The first motors had a carbon-carbon exit cone. One came apart 5.6 s into a ground firing on 17 December 1980 [P, Sheet-79 §4.4]. Two PAM-D stages performed badly in February 1984, and ablative cones were then qualified [P, abstract, https://doi.org/10.4271/841621]. The 48B, qualified that year, has a carbon-phenolic cone. The short nozzle went from 39 to 81.2 lbm (+19 kg) and lost 3.3 s of effective specific impulse [C from P]. Say "after", not "because", unless you open a source for "because".

**Traps in the record**
- 292.1 s is *effective*: impulse over everything that leaves, burnt insulation included. Per kilogram of propellant it is 294.2 s.
- Sheet-79 lists the throat insert as Graph-I-Tite G-90; the same report's nozzle section and Catalog say 3-D carbon-carbon. Use that and record the conflict.
- AF-87 table 2 lists a Rossby number of 0.31 late in the burn; AF-90 gives 0.82 for the same instant. Recomputing `v_b/(R Omega)` from the reports' own columns gives 0.83 [C, `sums/motor.py`]. Use 0.8.
- Throat radius grows by 7.05 mm in AF-87 table 2 but by about 5.2 mm in AF-90's program. The 1979 sheet's average area ratio of 35.0 supports the table [C]. Use the table.
- Table 2's mass flow integrates to 2,063 kg against 1,997 to 2,010 kg loaded, 2.6 to 3.3 % high [C]. Scale it before you use it for inertia.
- "Cone angle" in table 1 is the half-angle between roll axis and angular momentum: `theta = atan[(|w|/Omega)(I1/I0)]`. It reproduces WESTAR V (8.2 deg) and INSAT-1A (16.9 against 17.1) [C].

## 3. State points, station by station

### 3.1 Through the burn

Published history, WESTAR V class vehicle [P: AF-87 table 2; AF-90 appendix A polynomials]. Columns after the bar are [C], `sums/wobble.py` and `sums/motor.py`; acceleration uses a **guessed** burnout vehicle mass of 1,250 kg, so find the real one before you quote any number that contains `a`.

| t, s | p, psia | web burnt, in | throat area, in2 | mass flow, kg/s | spin, rad/s | I0 / I1, kg m2 | | sigma | body-frame wobble, rad/s | Ro | a, m/s2 | a/(Omega2 R_dome) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 530 | 0.0 | 12.44 | 19.2 | 5.375 | 796 / 2,880 | | 0.276 | 3.89 | 2.6 | 20 | 1.1 |
| 20 | 570 | 4.73 | 13.31 | 22.1 | 5.374 | 763 / 2,503 | | 0.305 | 3.73 | 1.4 | 21 | 1.2 |
| 40 | 610 | 9.51 | 14.19 | 25.2 | 5.404 | 701 / 2,073 | | 0.338 | 3.58 | 1.04 | 30 | 1.7 |
| 55 | 630 | 13.16 | 14.84 | 27.2 | 5.447 | 635 / 1,715 | | 0.370 | 3.43 | 0.86 | 39 | 2.1 |
| 70 | 560 | 16.79 | 15.50 | 25.3 | 5.507 | 550 / 1,329 | | 0.415 | 3.22 | 0.80 | 47 | 2.5 |
| 85 | 520 | 20.29 | 16.15 | 24.5 | 5.585 | 450 / 911 | | 0.494 | 2.83 | 0.83 | 54 | 2.8 |

The AF-90 lines, in slug ft2 and rad/s, `t` in s: `I1 = 2124.097 - t(12.932835 + 0.048777 t)`; `I0 = 586.776 - t(0.618636 + 0.0279545 t)`; `Omega = 5.375 - 8.2353e-4 t + 3.8754e-5 t^2`; mass centre ahead of the exit plane, ft: `L = 6.30257 + 0.0219089 t - 7.5576e-5 t^2 + 2.6788e-6 t^3`. At 85 s they give I1 = 672, while the flight table lists 630 for the same vehicle. Carry 7 % on inertia into every comparison.

One turn takes 1.13 s. The wobble seen from outside takes 4.2 s at ignition and 2.3 s at burnout [C]. The e-folding time late in the burn is about 5 s. **The whole event is human-speed. The page can run in real time.**

### 3.2 Through the gas path, mean conditions

Published ideal pressures [P, Sheet-79 fig. 4.4.1.2, gamma 1.15].

| Station | A/A* | p, kPa | Mach | cumulative Isp, s |
|---|---|---|---|---|
| Head-end burning surface | large | 3,990 mean, 4,370 max | under 0.01 | |
| Throat | 1 | 2,380 | 1 | 184.1 |
| | 4 | 200 | 2.5 | 241.8 |
| | 9 | 69 | 3.0 | 262.2 |
| | 16 | 34 | 3.4 | 273.9 |
| | 25 | 17 | 3.7 | 281.8 |
| Short exit | 39.6 | 10 | 4.0 | 289.3 |

Ballistic constants, treated as given [P, Sheet-79; AF-90]: burn rate 0.282 in/s at 1,000 psia, exponent 0.30, density 0.0651 lbm/in3 (1,802 kg/m3; AF-90 uses 1,732, so state yours), c* 5,120 ft/s (1,561 m/s), adiabatic flame temperature 6,113 F (3,651 K), gamma 1.13 in the chamber and 1.18 at the exit, sound speed 1,095 m/s. Do not repeat the composition line on that sheet.

Derived scales late in the burn [C, `sums/flow.py`]: gas leaves the surface at 2.7 m/s; injection Reynolds number `rho v_b R/mu` about 7e4 with viscosity 9e-5 Pa s [G]; Ekman number 1e-5; residence time 0.15 s; reduced frequency `lambda R/v_b` = 0.7; free volume grows from 0.089 to 1.20 m3. Conserved angular momentum would spin the gas at the throat edge at about 640 rad/s, 36 m/s of swirl. So: the core is inviscid, the response is neither quasi-steady nor fast, and swirl at the throat is 3 % of sonic. Quasi-steady jet damping, closed inertial modes and zero swirl are all outside their range.

## 4. The slag hypothesis, taken seriously

### 4.1 A sign rule to attack on day one

Put a small amount of slag, mass `mu`, at distance `l` behind the mass centre, with lateral offset `s` (complex, body axes), on a body with thrust acceleration `a = T/M`. Newton for the slag and Euler for the body give, for the coned state,

    torque on body:  N = i mu [ (a - l (sigma Omega)^2) s  -  l^2 sigma Omega w ]
    growth part:     Re(N/w) = - mu (a - l (sigma Omega)^2) Im(s/w)

The first bracket is thrust through an offset mass, less that mass's centripetal reaction at arm `l`. If the pool is **passive** (it takes no net energy from the gas) and rests in stable balance in the spinning dome, dissipation is non-negative, and for a prolate vehicle that forces `Im(s/w) >= 0`. Therefore:

> **A stable passive pool behind the mass centre damps the wobble whenever `a > l (sigma Omega)^2`, and feeds it when the thrust is off.** [C, derived here, not reviewed]

For WESTAR V the right-hand side is 3 to 17 m/s2 while `a` is 20 to 54 m/s2 [C, a with a guessed mass]: on the damping side for the whole burn. After burnout `a = 0` and the same pool should *feed* the wobble. The flights did the opposite: growth while thrusting, none after. If this survives attack, passive slag has the wrong sign twice.

Three hand checks agree [C, `sums/wobble.py`, results in `sums/wobble.txt`]:

- Linear eigenvalues of a point mass on a stiff spring and dashpot. The sign flips between 13 and 14 m/s2; the rule predicts 14.2.
- The same system time-marched with full nonlinear rigid-body equations: -0.0011 /s with thrust, +0.0003 /s without (linear: -0.0010, +0.0003).
- A rotating shallow-water pool, thickness from its true equipotential, in a spherical aft dome against the nozzle root, coupled to the body. For 0.3 to 20 kg at 40, 55, 70 and 80 s every coupled mode damps, at most 0.020 /s.

**How slag could still win.** Give each an honest run:

1. *Soft pool.* A pendulum softer than the spin flutters: thrust is a follower force and couples the two motions. At 80 s, 2.5 kg on a 3 rad/s pendulum gives +0.27 /s, the size seen in flight; the sign turns to damping between 4 and 6 rad/s, spin being 5.6 [C, `sums/wobble.txt` part A]. **So a pendulum model can fit the flights by choosing a soft pendulum.** But a pool in a 0.62 m dome under 51 m/s2 has `sqrt(a/R)` = 9 rad/s, and a pendulum softer than the spin has no stable rest place in the dome. Softness needs a cause: a pool leaning on a moving gas boundary, one held on the side wall, or froth.
2. *Active pool.* Gas from the precessing vortex drags the pool round. Then the pool is not passive and the rule does not apply. The energy comes from the gas and the verdict is "both".
3. *Slope.* On a wall steeper than about 58 degrees to the lateral plane, the vertical part of the wobble acceleration out-pushes the lateral part and the forcing changes sign [C, by hand, `tan(psi) = l sigma/((2 - sigma) r)`]. The aft dome near the belly is that steep. Test it.
4. *Location.* In flight the pool sits where `a z - Omega^2 r^2/2` is least. Against a spherical dome of radius `R_d` it runs down to the nozzle root if `a > Omega^2 R_d` and climbs to the belly if not. The ratio is 1.1 at ignition and 2.8 at burnout for WESTAR V, and about 0.6 for the tandem stage of section 11, whose acceleration was about a third [P ratio, C]. **So the two vehicles kept their slag in different places.** If their gain curves share a shape, slag location cannot be setting it.

**An argument not to reuse.** AF-90 rejects slag because measured gain does not depend on vehicle acceleration. For a stiff pool the offset goes as `1/a` and the torque as `a s`, so `a` cancels [C]. The conclusion may be right; that argument is not.

### 4.2 How much slag, and where from

NASA's debris report gives, from dozens of ground firings, slag equal to 0.04 to 0.65 % of the propellant [P]: 0.8 to 13 kg here [C]. X-ray films of two other motors show the pool growing linearly to 75 % of the burn, holding, then swelling at tail-off [P, same, figs 10 and 11]. AF-90 reports from X-ray films that slag moves "more like a gas or low-density froth than a liquid". So carry `mu(t)` as an unknown with a prior, and run a froth case at 0.3 of liquid density.

Ground firings lack axial acceleration, so they cannot tell you the flight mass. Your capture model can: predict the ground cases, then turn `a` on.

**Droplet dynamics.** `tau_p = rho_p d^2/(18 mu f)`, `f = 1 + 0.15 Re_p^0.687` (Schiller-Naumann; valid to Re_p near 800, spheres only). A droplet is captured when it can cross turning streamlines: settling speed `tau_p g_eff` against `v_b` = 2.7 m/s. With rho_p 2,800 kg/m3 [G]:

| Diameter, um | relaxation, ms | ground, 50 rpm | ground, 100 rpm | flight, 20 s | flight, 80 s |
|---|---|---|---|---|---|
| 10 | 0.2 | 0.00 | 0.01 | 0.00 | 0.01 m/s |
| 100 | 17 | 0.25 | 0.85 | 0.38 | 0.71 |
| 200 | 69 | 0.75 | 2.2 | 1.1 | 1.9 |
| 300 | 156 | 1.3 | 3.5 | 1.8 | 3.0 |

[C, `sums/flow.py`; g_eff is spin and axial acceleration added as vectors at the case wall.] So smoke never matters to the pool, 100 um droplets matter only in dead water, and 200 to 300 um agglomerates decide it. The mass in that tail is the most influential unknown.

**Two populations, always.** Fine oxide smoke, order 1 um, follows the gas: put it in the gas as added heat capacity and molecular weight. Agglomerates, 5 to 700 um in the quench-bomb data NASA used, with a mean near 100 um and captured droplets up to about 200 um [P, slag motor paper], are Lagrangian parcels. Never run one mean diameter: capture goes as the third moment of the tail. Droplets shatter in the throat (critical Weber number 12 to 28 [G]), so plume samples of 8 to 11 um [P, https://ntrs.nasa.gov/api/citations/19960016118/downloads/19960016118.pdf] must not be fed back into the chamber.

**Capture rule.** Everything that reaches a wall behind the attachment point under the nose stays; everything that reaches it ahead is swept out. NASA used that rule and matched weighed slag in a spun 5 inch motor [P, slag motor paper]. Use it first. Then test re-entrainment by film stripping.

**Spin can raise burn rate** where acceleration points into the propellant, through retained metal. The slag motor's designers stayed under that threshold [P]. Source a threshold, or leave the effect out and say what 1 % would do.

### 4.3 The pool itself

- Shallow-water model first: rotating frame, `m = 1`, thickness `H(r)` from the equipotential, linear drag.
- Then volume-of-fluid, sharp interface (geometric PLIC or isoAdvector). Capillary length `sqrt(gamma_s/(rho a))` is about 2 mm at 50 m/s2 with 0.65 N/m [G]; the pool is 5 to 50 mm deep [C]. Surface tension matters only for froth and film.
- Liquid alumina is thin, a few mPa s [G; source it], so the pool boundary layer `sqrt(2 nu/Omega)` is under 1 mm and inertia rules. **Do not tune viscosity to get drive.** Report the pool's equivalent damping and the wall shear it comes from.
- Freezing: alumina solidifies at about 2,050 C [P, the 1990 NASA-sponsored report above]. The pool stays liquid while it sees the flame, and for some tens of seconds after burnout, which is exactly the window in which it should feed the wobble if it is there. **That post-burn silence is evidence, unless the slag left at tail-off. Compute how long a pool stays liquid and the growth it would show.**

## 5. The gas hypothesis, taken equally seriously

### 5.1 The equations to solve

In axes fixed to the body, with `omega = Omega e3 + omega'(t)`, `|omega'| << Omega`:

    d(rho)/dt + div(rho u) = 0
    d(rho u)/dt + div(rho u u + p I - tau) = -rho [ 2 omega x u + omega x (omega x r) + (d omega/dt) x r + A_cm ]
    d(rho E)/dt + div(rho H u + q - tau.u) = -rho u . [ omega x (omega x r) + (d omega/dt) x r + A_cm ]

`r` is measured from the *vehicle* mass centre, up to 2.8 m ahead of the exit plane, not from the motor. The forcing on the gas by the wobble is `-rho [2 omega' x u + omega' x (Omega x r) + Omega x (omega' x r) + (d omega'/dt) x r]`. Leave out the Euler term `(d omega'/dt) x r` and you lose a term the size of the others, because `lambda` is comparable to `Omega`.

**Boundary conditions that decide the answer**
- Burning surface: gas leaves along the local normal *in body axes*, with zero tangential velocity relative to the propellant. It is born with the body's own velocity. Mass flux `rho_p r_b (p/p_ref)^n` with n = 0.30. Its perturbation, `n p'/p` of the mean, is quasi-steady here because `lambda` is far below the solid's thermal relaxation rate `r_b^2/kappa`; compute that ratio once and print it.
- Inert walls: no slip, blowing from charring insulation in the aft dome at a few percent of propellant flux.
- Exit: supersonic, extrapolated. Include the whole nozzle to the exit plane. Angular momentum leaves at an arm of `L`, not at the throat.

**Do the torque twice.** (i) Integrate pressure, shear and injection momentum over every wall inside the motor. (ii) Balance angular momentum over the control volume. The two must agree to 1 % of `mdot L^2` = 1.9 N m s/rad [C]. This check catches sign errors, a wrong origin and lost injection momentum, the three easiest ways to get this problem wrong.

### 5.2 Why nobody can do it by hand

*Classical jet damping* assumes the gas adjusts at once and leaves with the body's lateral velocity: `J` of order `-mdot (L_e^2 - k^2)`. GT-87's own late-burn value is -117 N m s/rad, -0.61 `mdot L^2` [C from P]. Their jet gain is +339, or +1.76 `mdot L^2`. So forced waves are claimed to beat damping three to one, on a best-fit cylinder with an incompressible core. That has the most to prove.

*Closed-cylinder inertial modes* (Kelvin): `xi J1'(xi) + (2 Omega/nu) J1(xi) = 0`, `(nu/2 Omega)^2 = 1/(1 + xi^2/k^2 R^2)`, `k = n pi/length`. Using the published slenderness history, the retrograde `n = 1` modes at 80 s lie at 0.92 and 0.47 of spin while the wobble needs 0.54; at 50 s, 1.05 and 0.54 against 0.64 [C, `sums/wobble.py` part D]. **There is no exact coincidence in the simplest model.** The prograde branch comes within 3 to 8 %, which is a trap: the sign convention decides whether you report a resonance. Settle it by derivation and a solved test (V2) before anyone mentions resonance.

With a through-flow Rossby number of 0.8 the modes are swept: a wave is carried out of the chamber in about half a wobble radian. So expect broad, damped response and phase that depends on where gas enters. What matters is the *map* of `R + J` against (`lambda/Omega`, Ro, slenderness, submergence), not a resonance hunt.

**Burning geometry matters more than closure.** AF-87 fig. 12 gives burn-back contours at 0, 20, 40, 60, 80 and 100 % of the burn, drawn to scale in inches [P]. The head-end web is 20.5 in, curved, and burns to the end; the side and aft grain has radial slots near 38 and 45 in and is largely gone, dome first, by about 60 %. Gas enters from everywhere early and from the head only late. The transient at 50 to 60 s sits on that change. Solve the real contours. The old models used cylinders, which may be why neither shows the transient.

### 5.3 Third candidate: the transient as a crossing

A growing pool changes its own wave speed, so its slowest `m = 1` mode sweeps past the wobble frequency at some mass. In the shallow-water sums that mass falls from about 10 kg at 40 s to 5 kg at 55 s and 1 kg at 80 s [C]. A crossing gives a brief torque and a frequency shift together, as AF-90 shows in flight. In our sums it damps rather than drives, but it is the only slag signature that naturally appears *once, in mid-burn*. The gas alternative is side-web burnout. The two predict different times on vehicles with different `a`, `Omega` and `sigma`. **Forecast the time of the transient on the tandem stage under each hypothesis before the keeper opens that record.** We found nobody who had used this discriminator. Search before you claim that.

## 6. Deciding, by rules fixed in advance

Model the gain as `R + J = G_gas(t; geometry, state) + G_slag(mu(t), a, Omega, sigma) + G_int`, with `mu(t) = mu_f g(t)`, prior on `mu_f` log-uniform from 0.1 to 25 kg, `g` linear to 75 % then flat (alternatives: linear to the end; froth). Unknowns: `mu_f`, pool damping, agglomerate tail mass, gas closure (three), vehicle mass (+/-20 % until sourced), inertia (7 %).

- Likelihood in `alpha(t)` averaged over 5 s windows, with the published scatter as noise and a bias term for digitising.
- Fit on WESTAR V only. Forecast everything else.
- Compare the four models (gas, slag, both, neither) by marginal likelihood (nested sampling) and by leave-one-flight-out prediction.
- Say "gas alone" only if its blind forecasts hold *and* removing slag changes `alpha` by less than the forecast error. Say "slag alone" only if a run with a computed, not fitted, pool gives drive of the right sign. Bayes factor under 10 means "not decidable".
- Print the falsifier beside the verdict.

Discriminators, strongest first: sign of post-burn growth; time of the transient at a third of the acceleration; dependence on spin at fixed geometry.

## 7. The motor, subsystem by subsystem

### 7.1 Internal ballistics

- Lumped balance: `rho_p A_b r_b = p A_t/c* + d(rho V)/dt`. Kn = A_b/A_t is 217 at ignition; web-average burning area 3,300 in2 [P, Sheet-79]. With n = 0.30 pressure goes as `Kn^(1/(1-n))` = Kn^1.43: 1 % of area is 1.4 % of pressure.
- Published trace to match: 530 psia at start, dip near 16 s, peak 634 psia near 56 to 60 s, 520 at burnout, tail-off inside about 2 s [P, Sheet-79 fig 4.2.2; AF-87 table 2]. Humps at about 8 and 26 s are probably the radial slots burning out. A burn-back that misses them has the slots wrong.
- Burn back the surface with a level set or a fast-marching distance field on the axisymmetric contour, 1 mm cells. Read AF-87 fig 12 with a digitiser and check that its contours are equally spaced along normals: that is your reading error.
- Web 20.47 in, web fraction 84 %, sliver zero, propellant volume 67,590 in3, volumetric loading 92.6 % [P]. Case volume is therefore 72,991 in3 (1.196 m3) [C]. A sphere of 24.43 in radius holds 61,074, so the belly is a short cylinder of about 6.4 in [C].

### 7.2 Where the specific impulse goes

JANNAF-24 puts delivered over theoretical at 91.4 % [P], so theory is 322 s at area ratio 54.8 [C]. Its loss list: divergence 1.7 %, boundary layer 1 %, kinetics 1 %, throat erosion 1 % [P]. That leaves about 4 % for two-phase flow and combustion [P, C]. Rules:

- Two-phase loss is droplet lag, in velocity and temperature, in the throat, where acceleration peaks. It scales roughly with `d43^2/r_throat` until droplets shatter. Use a droplet distribution with collision and break-up; the published stack is a check, not a fit.
- A two-phase axisymmetric RANS run already holds divergence, boundary layer and lag. Add kinetics only.
- Alumina is about 0.34 of the propellant mass going by the debris report's own ratio (0.65 % of propellant is 1.9 % of oxide) [C from P]. It freezes in the cone near 2,320 K and pins the local temperature there. Omit latent heat and exit temperature is wrong by hundreds of kelvin.
- Erosion of the throat drops the long nozzle's area ratio from 54.8 to 42.2 over the burn [C from P].

**Mass fraction ceiling.** Burnout mass is case 128.5, nozzle 96.6 and about 64 lbm of insulation, liner and small parts; 31.8 lbm of it leaves during the burn [P, C]. The case scales as `p V rho/sigma`: at fixed volume it shrinks only if pressure falls, and pressure buys area ratio inside a fixed envelope. The graphite-cased version had 6,205 lbm in 6,768 loaded, 0.917, at 1,400 psia [P]: it bought 306.0 s instead of mass fraction.

### 7.3 Throat, entrance, cone

**Throat ring.** 3-D carbon-carbon, density about 1,900 kg/m3 [G]. Bartz with 1.0e4 W/m2K gives a cold-wall flux of 35 MW/m2 [C]; at 3,000 K wall it is under a third of that. Measured recession from the published throat areas is 7.05 mm of radius in 85 s, 0.083 mm/s, or 0.158 kg/m2s, so the dimensionless loss `B' = m_dot/(rho_e u_e C_M)` is about 0.03 [C]. Model it as heterogeneous kinetics for C + H2O, C + CO2, C + OH in series with turbulent transport: diffusion rules when hot, kinetics below about 2,000 K wall [G], so recession starts slowly. Droplet impact belongs on the nose and entrance, not at the throat. **Check:** predict the area history; do not fit it.

**Why the wobble cares.** A throat worn 0.1 mm more on one side moves the thrust line. A fixed offset triggers coning but cannot drive it, because it turns with the body. AF-87 rules it out on that ground.

**Entrance and submergence.** The nose sits about 12 in ahead of the aft opening [P, read from Sheet-79]. Submergence makes the dead-water annulus that keeps slag and bares the aft dome to recirculating flame early. Half-angles are 16.5 degrees at the exit and 18.1 effective on the 1979 sheet [P, read from the scan], so the cone is contoured, not straight.

**Carbon-phenolic cone (48B).** In-depth charring: decomposition in three Arrhenius reactions, pyrolysis gas through the char, swelling and shrinkage, surface recession. Use an open charring code with the community's open test material, and say that the real ply angle and resin are unknown. Ply lift comes from cross-ply tension plus pore pressure behind the char.

**Carbon-carbon cone (1979).** Two-dimensional weave, minimum thickness where the cone meets the throat pack, called a weak point in the 1981 review [P, Sheet-79 §4.4]. Peak thermal stress at 5 to 10 s, when the inner face is hot and the outer is cold: `sigma_theta ~ E alpha dT/(2(1 - nu))`, with E and alpha both strong functions of temperature. The ground failure came at 5.6 s [P].

**Joints and gaps.** From inside out: throat ring in a carbon-phenolic retainer; carbon-phenolic insulators; cone; soft felt so that a hot cone can grow; closure bolted to the aft boss [P, Sheet-79 fig 4.4.1.2]. Radial growth of a 0.1 m ring of carbon-carbon at 2,500 K rise and 1.5e-6 /K [G] is about 0.2 mm on radius. Gaps must be closed hot and open cold. Run a 2,000-draw Monte Carlo on the throat-to-retainer and cone-to-closure gaps with +/-0.05 to 0.15 mm machining tolerances [G] and show the fraction that close.

### 7.4 Case

Ti-6Al-4V, solution treated and aged: minimum ultimate 165 ksi (1,138 MPa), minimum yield 155 ksi (1,069 MPa), proof 732 psi, minimum burst 960 psi, nominal wall 0.069 in (1.75 mm) [P, Sheet-79]. Ratios 1.05 and 1.25 put maximum expected pressure near 697 to 768 psi, so the sheet's own ratios do not share one base; 732/1.05 = 697 [C]. Say which you use.

- **Sphere:** `p R/2t` = 123 ksi at 697 psi, 170 ksi at 960 [C]. That is 3 % above minimum ultimate with no biaxial gain. NASA's case monograph reports textured 6-4 bursting up to 33 % above its uniaxial strength [P, https://ntrs.nasa.gov/api/citations/19700020430/downloads/19700020430.pdf]. So the domes are sized to the edge, and by burst.
- **Belly: the trap.** A cylinder at the same wall would carry 340 ksi of hoop at 960 psi. It cannot be 0.069 in. It needs about 0.123 in for burst on von Mises [C]. A constant-thickness shell bursts in the belly at half its rated burst. Solve the thickness distribution for equal burst margin, then weigh it: bare shell comes to about 103 lbm against 129 published [C]; bosses, bands and tabs must explain the rest.
- **Junction bending.** Equal burst strength wants a thickness ratio of 1.78 across the sphere-to-cylinder join; equal radial growth wants (2 - nu)/(1 - nu) = 2.45 [C]. The mismatch is taken in bending over `sqrt(R t)/[3(1 - nu^2)]^(1/4)` = 1.0 in (26 mm) [C]. Put 10 elements across it and taper the wall over two such lengths.
- **Bosses.** Pressure on a 16 in opening pushes the nozzle off with 623 kN at 697 psi, nine times the thrust [C, opening diameter read from drawing]. Blow-off, not thrust, sizes bolts and flange. Flange rotation opens the seal: predict gap at the O-ring line against squeeze, both quasi-static and at the ignition rise rate.
- Radial growth at 697 psi: 3.2 mm [C]. The insulation and bond line must follow.
- **Fracture:** leak before burst fails here. At 850 MPa and `K_Ic` of 45 to 65 MPa m^0.5 [G, source it for the condition], critical depth is about 1 mm in a 1.75 mm wall [C, by hand]. State what flaw proof testing at 1.05 screens for: `a_i <= a_c/1.05^2`.
- **Weld lands:** electron-beam or arc girth welds need about 1.1 to 1.3 times the wall [G].
- **Launch:** the case can be in the spacecraft load path. Unpressurised axial buckling at R/t = 354 is ruled by imperfections. NASA SP-8007's correlation, `gamma = 1 - 0.901 (1 - e^(-sqrt(R/t)/16))` [P, https://ntrs.nasa.gov/api/citations/19690013955/downloads/19690013955.pdf], gives 0.38 and an allowable of 74 MPa, one fifteenth of yield [C]. Grain stiffness helps; take no credit unless you model it.

### 7.5 Insulation, liner, heat soak

About 60 lbm of internal insulation [P, Sheet-79] over 4.7 m2 averages 5.3 mm if its density is 1,100 kg/m3 [G]. It is thickest in the aft dome, exposed early, and thin at the head end, exposed only at burnout. Thickness at each station is `r_e(x) t_exp(x)` plus the depth that keeps the case below its limit.

Heat reaches the case late: `delta^2/alpha` is about 280 s against an 85 s burn [C]. **The case is hottest minutes after burnout.** Run 1,200 s after burnout with internal radiation, slag conduction where the pool freezes, and no convection.

**The link back to slag.** If kilograms of alumina freeze in the aft dome they print a hot ring on the case after burnout: 5 kg at 1.1 MJ/kg of latent heat [G] is 5.5 MJ over a few tenths of a square metre. Predict that ring for each slag mass. A thermocouple or an infrared picture of a spent stage would settle the flight mass. That may be "the one measurement".

### 7.6 Grain as a structure

Bonded viscoelastic solid, nearly incompressible, so use mixed or hybrid elements; plain displacement elements lock. Loads: pressure while the case grows, up to 5.5 g on the head-end web, spin. Report principal strain at slot roots and bond stress at flap ends as ratios to a generic published allowable, never as this propellant's strength.

### 7.7 Attachments and the bits nobody draws

External bands and tabs at about seven stations on the 1979 drawing; forward and aft flanges; safe-and-arm unit, transfer lines and starter ring as plain closed shapes with no function shown. The 48BV adds a flexible bearing, two actuators and +/-4 degrees [P].

### 7.8 Thrust dispersion

Total impulse is mass times specific impulse and hardly moves; thrust and time trade against each other. Drivers: grain temperature (0.10 %/F over the 30 to 100 F operating range is 7 % in pressure and thrust [C from P]); burn-rate scatter lot to lot, about 1 % [G]; throat recession spread; metal burnt; thrust line offset and tilt. Draw 2,000 samples on the lumped model and publish the 3-sigma envelope beside the two published traces. For the wobble, what counts is the spread in *burnout time*: at 0.19 /s of growth, one more second of burn is 21 % more cone.

## 8. Loads, margins, transients, failures

Margin `MS = allowable/(factor x stress) - 1`. Factors: 1.25 on ultimate for the case from the sheet's burst ratio; 1.4 for other metal parts [G; cite the standard you use]; 2.0 on bonds [G].

| Case | Load | Parts it sizes |
|---|---|---|
| Launch, unpressurised | quasi-static plus random vibration through the flange | case buckling, tabs, exit cone root |
| Pressure rise | 0 to peak in about 0.1 s [P delay time] | seal gap opening, dome-cylinder bending |
| Maximum pressure | 634 to 697 psi near 56 s | domes, belly, bosses, aft bolts |
| Peak throat gradient | 3 to 10 s | throat ring, cone hoop and cross-ply stress |
| Late burn | 520 psi, thinnest insulation, 5.5 g, spin 5.6 rad/s | aft dome, nozzle bending under wobble (`omega_t` = 0.4 to 0.9 rad/s) |
| Soak | zero pressure, case at peak temperature | flange under spacecraft load |

Report margins as computed, negative ones included. A negative margin is a finding about our model, not about the motor.

**Transients.** Start: 0.1 s delay, thrust overshoot to about 14,500 lbf in the first second on the sheet [P]. Take the pressure trace as given; do not model ignition. Mid-burn: side web out, mass flow peaks at 27 kg/s then drops 7 % in ten seconds. Tail-off: pressure falls in one to two seconds, slag loses its weight, swells, and some leaves [P, debris report].

**Failure modes and how each shows in the solution**

| Failure | Signature in the numbers | What not to confuse it with |
|---|---|---|
| Self-excited coning | `alpha` > 0, cone grows with an e-fold near 5 s, body-frame signal retrograde at `lambda` | fixed misalignment: offset steady in body axes, no growth |
| Thrust offset | 0.5 mrad gives 79 N m and shifts the spin axis 0.3 degree [C] | coning start |
| Soft-pool flutter | pool softer than spin, growth as `sqrt(mu)` near resonance | damping by a stiff pool, linear in `mu` |
| Cone loss at 5 s | thrust drops about a third while pressure stays normal (`C_F` from 1.94 to about 1.24 to 1.6) | grain crack: pressure rises |
| Grain crack | pressure up by 1.43 times the added area fraction | slot burn-out hump: small, on time |
| Case burn-through | local temperature runaway in the aft dome late, side thrust steady in body axes | wobble |

## 9. Numerical plan

### 9.1 The rule that shapes everything

The answer is a torque of 1e2 N m on a flow that carries 7e4 N. **Compute it as a linear response, not as a difference.** A few time-accurate runs then prove it.

An explicit compressible run that resolves acoustics on 5 mm cells costs about 2,900 core-hours for one operating point [C, `sums/flow.py`]. An implicit pressure-based run at 0.5 ms on 4 M cells costs about 170 [C]. The wobble's own time scale is 0.33 s.

### 9.2 Stage A: base flow and `m = 1` response (the decider)

- Domain: burn-back contour at 18 times (every 5 s), chamber, submerged annulus, nozzle to the exit. Axisymmetric with swirl, compressible, in the spinning frame.
- Equations: section 5.1 plus energy with frozen effective gas (smoke in the gas), gamma varying from 1.13 to 1.18.
- Closure: run three. (a) laminar with injection-driven core, valid while surface-injection turbulence stays near the wall; (b) k-omega SST with rotation-curvature correction, which over-mixes vortex cores; (c) a stress-transport model, SSG/LRR-omega. Eddy-viscosity models relax a vortex core to solid rotation. That is where the torque is made. Report spread across closures as model error.
- Mesh: 90k cells for the whole map; 40k, 90k and 200k at 30, 55 and 80 s. Vortex core radius at least 15 cells, first wall cell y+ below 1 on inert walls, and on blown walls the cell set by `mu/(rho v_b)` rather than by y+.
- Linearise about the base flow. Ansatz `q'(x,r) exp(i theta + i lambda t)`. Solve `(i lambda M - A_1) q' = f(w)`, with `f` the wobble forcing. Sparse direct LU: 0.6 M complex unknowns on 90k cells, 1.4 M on 200k, so about 30 and 70 GB of memory [C; fill G]. Rent one 256 GB machine for it; your own 16 GB fills near 40k cells. Torque from `q'` gives `R + J + iS` directly.
- Axis conditions for `m = 1`: `p' = 0`, `u_x' = 0`, `u_r' + i u_theta' = 0`. The common bug is `u_r' = 0`, which kills the vortex-centre displacement that is the whole mechanism.
- Linearise the closure as well, or freeze eddy viscosity and show both.
- Tools: BROADCAST (compressible Navier-Stokes with automatic linearisation, https://github.com/onera/Broadcast) and OpenGLSA (matrix-free global stability, https://arxiv.org/abs/2611.29145). A finite-element code with an `m = 1` weak form is shorter and takes body forces easily. Choose by whichever reproduces V2 first.
- Output: a map `R + J + iS` on (time, lambda/Omega, Omega, L, closure). **That table drives the page.** Store it as a tensor under 200 kB.
- Also get the adjoint. The sensitivity `d(R + J)/d(wall mass flux)` painted on the grain shows which surface makes the wobble.

### 9.3 Stage B: time-accurate check in three dimensions

- Implicit pressure-based compressible (rhoPimpleFoam class) in a non-inertial frame with full fictitious forces: OpenFOAM's `tabulatedAccelerationSource` (https://github.com/OpenFOAM/OpenFOAM-7) takes them from a table of rates, in the momentum equation only; their work, about 6 J/kg, can be left out [C]. Prove its signs on V2 and V5. The grain is frozen for 2 wobble periods (4 s; the surface would move 24 mm).
- 4 M cells for four times: 30, 55, 70, 82 s. One grid step to 9 M at 82 s.
- **Mirror pairs.** Run `+w` and `-w` with the same numerical seed. Half their difference removes the even part and most of the noise. Lock-in at `lambda` over whole periods. Discard the first period.
- Amplitude: 5 deg/s and 25 deg/s. A linear mechanism gives the same gain. If it does not, fact 1 is wrong and you have news.
- Time step 0.5 ms in the chamber; the nozzle then runs at a Courant number of hundreds and is quasi-steady to better than 1 %. Prove it once with 0.05 ms for 0.2 s.
- Turbulence: stress-transport first. One hybrid RANS/LES at 82 s only if Stage A's closures disagree by more than the slag-gas gap.

### 9.4 Stage C: slag

1. Capture: Lagrangian parcels in the Stage A flow at eight times, three size distributions, spin alone and spin with thrust. 2e5 parcels, two-way coupling only for the heavy case. Dispersion by a continuous random walk with near-wall correction; the plain walk without it piles droplets on walls.
2. Pool: shallow-water map, 20 masses by 18 times by 5 drags, minutes in total. Then volume-of-fluid at 60 points on a 1 to 2 M cell annular dome, forced at `lambda`. Extract complex offset `s/w` and torque.
3. Two-way: at 55 and 80 s put the VOF pool's measured surface shape into Stage B as a moving wall, and put Stage B's gas shear on the pool. This is the only run that can show an active pool. If the shear moves `Im(s/w)` through zero, the passivity rule is dead and the verdict changes.

### 9.5 Stage D: flight

Rigid body with varying `I0, I1, L, mdot`, gains from A to C, initial conditions from the residual nutation, fourth-order Runge-Kutta at 2 ms, or closed form in `alpha`. Include the unequal lateral inertias. Do not add `(dI1/dt) w` as damping *and* a jet damping that already holds it: the momentum flux carries both, and double counting adds about 0.02 to 0.03 /s of false damping [C: `dI1/dt / I1`].

### 9.6 Stage E: hardware

Axisymmetric finite elements with contact (CalculiX or code_aster class) for the case and joints. Ablation and charring in one dimension at 30 stations, then a two-dimensional nozzle at five times. Soak to 1,300 s.

### 9.7 Precision and gates

| Quantity | Needed | How you know |
|---|---|---|
| `R + J` | 2 % of `mdot L^2` (4 N m s/rad) | wall integral against control volume; three grids with the convergence index |
| Phase of the vortex core | 3 degrees | Stage A against Stage B |
| Pool offset `s/w` | 10 % and the sign | grid and time step halved |

## 10. Compute and money

Prices used: two-dimensional and small jobs $0.0275 per core-hour, large ones $0.0375, graphics card $4 per hour. **Read today's price list first and redo this table.**

| Work | Amount | Cost |
|---|---|---|
| Stage A: 18 times, 5 inertia and spin states, 3 closures; 3 grids at 3 times | 2,600 core-h | $71.5 |
| Stage C pool: 60 volume-of-fluid cases plus maps | 1,500 core-h | $56.25 |
| Stage C capture: 24 cases | 1,600 core-h | $60.0 |
| Stage B: about 20 runs near 170 core-h, one finer | 3,600 core-h | $135.0 |
| Stage E: nozzle, char, throat, shells, soak | 900 core-h | $24.75 |
| Rendering and film | 18 card-h | $72.0 |
| Reference and surface pictures | | $25.0 |
| **Sum** | 10,200 core-h | **$444.5** |
| A third spare | | $148.2 |
| **Total, rounded up** | | **$595 cap** |

[C, `sums/flow.py`.] Buy Stage A before Stage B. Two 192-core machines for 27 hours hold the sum but not the peak: Stage B alone wants 450 cores if it waits for hour 15. Start its 82 s pair at hour 9 on the contour you have, or rent a third machine for those eight hours. Stop idle machines from inside the job script.

## 11. Validation and the blind protocol

### 11.1 Things that must work before the motor is touched

| | Case | Accept when |
|---|---|---|
| V1 | Torque-free prolate body; then a body with a ring damper, thrust off | growth matches the energy-sink formula to 2 %; the sign flips for an oblate body |
| V2 | Forced `m = 1` flow in a closed, precessing, spinning cylinder | resonance at Kelvin's frequencies to 1 %; amplitude trend as in open simulation and experiment (start at https://arxiv.org/abs/1508.00334 and https://arxiv.org/abs/2409.17789). This settles the prograde/retrograde sign |
| V3 | Injection-driven pipe flow, no spin | Taylor-Culick: `u_x = pi v_b (x/R) cos(pi r^2/2R^2)` to 1 % at injection Reynolds number 1e4 |
| V4 | The same with spin and an exit hole | circulation conserved outside the core |
| V5 | Straight pipe with through-flow, slowly pitching | classical jet damping `mdot L^2` recovered as `lambda` tends to zero, to 1 % |
| V6 | Rotating tank free-surface modes, axial gravity | `m = 1` frequency against shallow-water theory to 2 %, damping within 25 % |
| V7 | The 5 inch spun slag motor | weighed slag within a factor 1.3 for both size distributions in the open paper |
| V8 | Case hand formulas | sphere membrane stress to 1 %; junction decay length to 5 % |

If your machine cannot recover jet *damping*, its jet *driving* is meaningless.

### 11.2 Open flight data: use to develop

WESTAR V in full (gyro rates, growth, spin, inertias: AF-87 figs 7 to 11, AF-90 appendix A, GT-87 figs 10 to 20). And these PAM-D rows [P, AF-87 table 1]:

| Flight | spin, rpm | I0/I1, slug ft2 | last rate, deg/s | growth, 1/s | cone, deg |
|---|---|---|---|---|---|
| SBS-B | 50.3 | 365/630 | 25.3 | 0.227 | 8.6 |
| SBS-C | 51.0 | 365/658 | 17.5 | 0.278 | 5.9 |
| RCA-C' | 61.1 | 273/557 | 53.4 | 0.260 | 16.5 |
| RCA-D | 60.7 | 273/557 | 36.3 | 0.235 | 11.7 |
| WESTAR IV | 50.8 | 339/630 | 19.7 | 0.231 | 6.8 |
| WESTAR V | 52.4 | 339/630 | 24.3 | 0.190 | 8.2 |
| INSAT-1A | 41.4 | 277/828 | 25.3 | 0.175 | 17.1 |
| Galaxy A | 48.3 | 386/654 | 15.0 | 0.160 | 5.0 |

**Matching WESTAR V is calibration, not validation.** The published theory gives 0.30 /s [P, AF-87 §4.3] and 0.244 /s [P, GT-87 table 3, at 85 s] against 0.190.

### 11.3 Sealed data: a keeper holds it

One agent is keeper before any solver runs. It reads the pages below, seals the file, publishes its hash, and answers only format questions. **The lead and every solver agent must not open these pages.**

| Sealed item | Where the keeper finds it | What the solvers are given |
|---|---|---|
| S1. Slag mass left in a STAR 48 against spin rate, ground firings | Debris report, printed page 91, figure 96 | spin rates, horizontal axis, no thrust acceleration, pressure trace |
| S2. Gain history and transient time on the tandem two-motor stage's first burn | GT-87 figures 21 and 22; AF-90 figure 25 | motor contour, thrust, spin 7.1 rad/s, inertias, mass-centre arm |
| S3. Final cone and growth on the larger PAM-DII flights | AF-87 table 1, PAM-DII rows | spin, inertias, arm, burn time |
| S4. The STAR 37E flight series | AF-87 table 1, first block | contour, spin, inertias. The lead knows only that it "did not cone"; the numbers are sealed |

The keeper hands out cropped images of AF-87 and GT-87 with these parts blacked out. If a solver has already seen a value, strike that item from the blind list and say so. For each item file a forecast with an 80 % interval, hashed, before opening. Score with the interval score and show the misses at the same size as the hits.

**Null models to beat.** For growth: the mean of the eight rows above (0.22 /s). For cone: exponential with that mean. For slag: `mass proportional to spin rate squared` through one ground point the keeper supplies. If the null wins, say the null wins.

### 11.4 Planted faults the checks must catch

Each row of the records table (section 15) names its faults. A script plants each one and the named check must go red. Add three that cross rows: a 0.5 mrad thrust tilt called coning; the droplet distribution replaced by its mean; the burn-back shifted by 5 s.

## 12. Taking it apart, and putting it back

Order for one drag, from whole to parts. Every step is a straight pull or a turn on the axis, collision-tested at 200 positions, both ways:

1. Attach ring and clamp hardware forward. 2. Transfer lines and the closed safe-and-arm box. 3. Exit cone aft with its aft bands. 4. Nozzle bolts, one ring, turned by their real pitch. 5. Closure and submerged nose as one unit, aft through the 16 in opening. 6. That unit into nose cap, throat ring, retainer, insulators, felt, closure, O-rings. 7. Starter ring from round the nose, a closed shape. 8. The case opens at its girth weld as two shells, moving forward and aft. **State on the page that a real case is welded shut.** 9. Insulation shells with their flaps. 10. The grain, one solid, drawn as a plain translucent body with no surface detail that would teach making.

Check that the nose passes the opening. Keep 0.3 mm of real air or a bonded joint between nested shells; less shows as flicker. Expect about 250 separate solids and add none to reach a count; each has a name, a material, a mass and a source or a named assumption; summed mass within 2 % of 2,141 kg, dry within 3 % of 131 kg [C from P: 289.6 lbm].

## 13. The page

**One file, at most 7 MiB, no network, wide and phone.** First frame: the whole motor alone in dark space, 48B long nozzle, finished metal. One drag along its axis takes it fully apart and back. Then the parts close and one line appears:

> **Push the nose, then let go.**

Real time, true size. The motor spins once every 1.1 s. A push gives it a wobble that goes round every 2.5 s. The case turns to glass. Three things move together, all from solved fields: the gas core, bending away from the axis and lagging; the bright ring of slag in the aft dome, tilting; the nose, drawing its curve on the dark. Early in the burn the wobble dies in the hand. Late in the burn it grows under the hand. **That change must be felt before it is read.**

- The burn runs on a rim around the motor: 85 s, or drag it.
- Second discovery, never captioned first: wipe the slag ring with a finger and it is gone. Push again. The visitor feels whether anything changed. If the verdict is "gas", almost nothing does. If it is "slag" or "both", it does. **Build the interaction before the verdict is known. The page shows whichever is true.**
- Cut the thrust: the core dies at once. The slag, now weightless, keeps moving. What the wobble does next is the sign rule of section 4.1.
- True magnitudes suffice. At 24 deg/s the pool surface tilts 2.6 degrees and its edge rises 13 mm on a pool about 20 mm deep [C]; the cone is 8 degrees. No exaggeration.
- State runs in the page: rigid-body integration at 240 Hz, gains by interpolation in the response tensor, fields as low-rank modes (8 complex `m = 1` modes per time, 16-bit) advected as streaklines. Touch to motion within 50 ms; 60 frames per second on a laptop, 30 on a three-year-old phone.
- Below the machine, three figures at most: growth against time, ours and flight, with bands; the blind forecasts with misses; the grain painted by who makes the wobble (adjoint).
- Under 120 words outside figures. Labels say measured or calculated, and "calculated, never built".

## 14. Light and materials

One hard key from upper left at 5,800 K, a very weak cool fill, a thin rim. The exposure is set for the metal, so the plume and slag glow without clipping.

- Titanium case: warm grey, eta 2.74, k 3.79 at 550 nm [G; take from an open optical table], roughness 0.28 with fine circumferential machining marks on bands (anisotropy 0.6), duller blasted domes, straw to blue oxide only at weld-heat zones 5 to 8 mm wide.
- Carbon-phenolic cone: near-black, tape-wrap lines at shallow pitch, roughness 0.55, faint amber sheen of resin at the edge.
- 3-D carbon-carbon: visible orthogonal bundles about 1 mm, near-graphite sheen.
- Slag: liquid alumina near 2,500 to 3,000 K. Semi-transparent: emissivity 0.2 to 0.5 rising with depth [G], so thin film looks dimmer than the pool.
- Hot gas inside the case: emission from smoke, optically thick over centimetres. Say that the glass view shows calculated streaks, not what an eye would see.
- Plume in vacuum: broad and thin, with a bright inner cone of droplets.

One artist agent judges full-size renders beside the 1979 drawing and catalog photographs.

## 15. Records table (open; put it on the page and in `records.json`)

| # | Number to beat | Today | Unit | Command | Real thing it must accept first | Faults it must catch |
|---|---|---|---|---|---|---|
| 1 | Growth over last 7 s, WESTAR V, error against 0.190 | +0.11 (AF-87 theory 0.30), +0.05 (GT-87, 0.244 at 85 s) | 1/s | `check growth` | V1, V5 | wrong sign of lambda; frozen inertia |
| 2 | Blind growth, mean absolute error over S2, S3 | none yet; null 0.22 for all | 1/s | `check blind-growth` | the open rows, leave-one-out | value leaked: hash after opening |
| 3 | Mid-burn transient time, blind | none yet | s | `check transient` | WESTAR V, 52 to 58 s | burn-back shifted 5 s |
| 4 | Largest drive from any stable passive pool under thrust | none positive, -0.020 to 0 [C] | 1/s | `check pool-sign` | V1, V6 | viscosity x10; thrust left on after burnout |
| 5 | Slag mass against spin, blind interval score | none yet | kg | `check slag-mass` | V7 | single mean droplet; no turbulence drift term |
| 6 | Torque closure, wall against control volume | none yet | % of mdot L2 | `check torque-balance` | V3, V5 | origin at throat; Euler force missing |
| 7 | Linear response against 3-D | none yet | % and degrees | `check response-3d` | V2 | axis condition swapped |
| 8 | Pressure history | none yet; two published traces | % rms | `check ballistics` | both traces | slots misplaced |
| 9 | Throat area history, predicted | none yet; +7.05 mm radius published | mm | `check throat` | AF-87 table 2 | no kinetics limit |
| 10 | Effective Isp, long nozzle | 292.1 published; forecast none yet | s | `check isp` | Sheet-79 station table | latent heat off; losses counted twice |
| 11 | Case shell mass at equal burst margin | 103 bare, 129 published whole [C, P] | lbm | `check case` | V8 | constant thickness |
| 12 | Peak case temperature and when | none yet | C, s | `check soak` | a 1-D slab with exact solution | run stopped at burnout |
| 13 | Parts that come out without touching | none yet | of all | `check take-apart` | a bolt in a hole | oversize nose |
| 14 | Strangers who say, after 30 s, when the wobble changes sides | none yet | of 10 fresh readers | `check readers` | a control page with the gain set to zero | controls also say yes |

Each later maker gets one command that reruns a row and refuses a worse value.

## 16. How to spend the hours

**35 hours. Critical path:** V5 and V2 (hour 5) -> one base flow and one response at 80 s (hour 9) -> 18-time map (hour 15) -> 3-D pairs (hour 23) -> forecasts hashed and opened (hour 26) -> verdict, page locked (hour 31) -> independent check and publish (hour 35).

**Eight agents start in the first minute, each in its own folder, no shared files.**

| Agent | First work, needing nobody | Hands over | To |
|---|---|---|---|
| Keeper | Seal S1 to S4, hash, crop figures | contour and flight inputs by hour 1 | all |
| Contour | Digitise the burn-back, level set, `A_b(t)`, inertia | `contour_t.npz`, first version at hour 2 | gas, slag, parts |
| Gas, linear | V2, V3, V5 on a plain cylinder | response solver, then the tensor | flight, page |
| Gas, 3-D | Moving-frame solver on a cylinder, V5 | pairs at four times | referee |
| Slag | Attack section 4.1 by an independent derivation; V1, V6; shallow-water map; then droplets | pool tensor, `mu(t)` | flight, page |
| Hardware | Case shell, V8, then throat, cone, soak | thickness, gaps, temperatures | parts |
| Parts and light | CAD from sections 2 and 7 at published sizes; take-apart test; one finished render by hour 6 | part file, `ports.json` | page |
| Page | The hand, with a two-number fake gain table labelled fake | running page at hour 4 | everyone looks |

The lead owns claims, decision rules and budget. At hour 12 one agent becomes **referee**: it checks only what it did not build, and tries to break the verdict.

**No agent waits.** Every handoff has a stand-in from minute one: cylinder for contour, fake tensor for tensor, plain solids for finished parts. When blocked, take another planted fault, grid, flight row or part from your own list.

**Cheapest proofs first.** Hour 1: the sign rule, by hand, twice, by two agents who do not talk. Hour 2: Westar V growth from the polynomials. Hour 3: V5 in one 2-D run. Hour 5: prograde or retrograde. If the sign rule falls, the slag branch becomes the main line and Stage C gets half of Stage B's money.

**Drop in this order:** hybrid LES; the 9 M cell grid; the 48BV variant; cone cross-ply map; launch buckling; third closure at early times. **Never drop:** V2, V5, the sealed tests, the post-burn silence test, the page's hand, and the take-apart check.

**Stop rules.** A solver that has not passed its simple case in 3 hours is replaced by the other route, not tuned. If gas and slag cannot be told apart by hour 26, publish "not decidable" with the measurement that would decide.

## 17. Where this sits in the graph

**Builds on.** The shared handbook and two published engines: https://disco.tangle.tools/posts/4e68acbd1527905362288d873dc3c178 and https://disco.tangle.tools/posts/65d623e775d953ee942fd5aa5656100a, whose wave running round a ring is a cousin problem. Planned sisters: the Shuttle booster grain (slag in a far larger pool), the dual-bell nozzle.

**Routes a later maker can take**

1. *Spin twice as slowly.* Does the wobble vanish before slag stops being held? Needs only the tensor.
2. *Move the nozzle.* How does the gain change with submergence, from buried to flush? Did one layout choice buy the problem?
3. *Baffle or bead.* The slag patent's six ribs: do they stop slag, or stop gas? A direct test of its claim.
4. *Cure it with shape.* Use the adjoint to redesign the burn-back so `R + J` stays negative to burnout at the same impulse.
5. *A bench version in water and air.* Which dimensionless groups must a tabletop spinning tank match (Ro, lambda/Omega, slenderness, slosh ratio), and which can it not?
6. *Active cure.* How few newton-seconds, given by which law, hold the cone under one degree? Compare with the flown fix in https://patents.google.com/patent/US5163640A/en.

Publish for them: `contour_t.npz`, the gain tensor, the pool tensor, `ports.json` (faces, axes, bolt circles, gaps), `records.json`, with licences and failed runs.

## 18. What this brief could not settle

Two-phase nutation paper of 2017, Janssens and van der Ha 2015, and the slag tomography papers of the 1980s would not open or were seen as abstracts only. Real vehicle masses at burnout, slag density and viscosity at temperature, agglomerate size for this motor, bolt counts, weld positions, liner thickness and cone ply angles are not in any page opened: mark them assumed. The sign rule of section 4.1 is new here and unreviewed. **Break it first.**
