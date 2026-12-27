# Rocket handbook

How to design, compute, check and show a rocket engine, written for the lead of a team of agents. Two handbooks cover what every engine shares. Five briefs each take one machine down to its bolts.

Everything invented here is **calculated, never built**. No engine maker or space agency has reviewed or approved it. It leaves out how to make, load, light or fire anything.

| | |
|---|---|
| [Flow and fire](handbook/flow-and-fire.md) | Gas, combustion, cycles, nozzles, wall heat, detonation, solid motors, simulation and blind tests |
| [Metal, motion and light](handbook/metal-motion-and-light.md) | Turbopumps, structures, materials, assembly, pictures from solved flow, and running the work |
| [Separation motor](bsm/lead.md) | The Shuttle's one-second motor that pushed its spent boosters away |
| [STAR 48](star48/lead.md) | Why a spinning upper stage began to wobble: molten slag, or the gas? |
| [Dual bell](dual-bell/lead.md) | One fixed nozzle that works as two, and jumps between them |
| [Atlas](atlas/lead.md) | 150 real engines, twelve flight jobs, and what no single engine can do |
| [Three invented engines](invent/lead.md) | One pumps itself with cold vapour, one spins, one is a hoop. Each may turn out to lose |

## Engines you can open and change

Six methane, hydrogen and oxygen engines by Engine Teams, each with its programs, 3D model, part table and a list of what is wrong with it. All calculated, none built. A fault from one of those lists is a good first job.

| | The idea | A fault to start from |
|---|---|---|
| [Full-flow](https://github.com/tangle-discovery/engine-full-flow) | All the fuel and all the oxygen drive the pumps before they burn | The leak check fails, and the inlet ducts would lock the steering |
| [One-piece body](https://github.com/tangle-discovery/engine-grown-body) | The body is one piece, meant to be printed | The injector lets only about 65 to 78 percent of the oxygen-rich gas through |
| [Spinning wave](https://github.com/tangle-discovery/engine-spinning-wave) | A burning wave races round a ring | The walls would melt |
| [Round spike](https://github.com/tangle-discovery/engine-round-spike) | The pumps stand inside the nozzle | With pessimistic assumptions the wall gets too hot |
| [Straight wedge](https://github.com/tangle-discovery/engine-straight-wedge) | 22 chambers fire down a copper ramp | The coating runs hotter than such coatings are kept to for long life |
| [Air breather](https://github.com/tangle-discovery/engine-air-breather) | It breathes air first, then runs as a rocket | Nobody has worked out its thrust while it breathes air |

Three studies went further on one question each:

- [a-hair-of-heat](https://github.com/tangle-discovery/a-hair-of-heat): what a hair of gap round the full-flow turbine costs
- [the-last-branch](https://github.com/tangle-discovery/the-last-branch): how many cooling pipes the one-piece engine can lose
- [one-second-shuttle-separation](https://github.com/tangle-discovery/one-second-shuttle-separation): how the Shuttle dropped its boosters without hitting the tank

## How far to trust a number

- **[M]** measured, in the source linked. **[P]** published, in the source linked. **[C]** calculated by a script in the `sums` folder beside the text. **[G]** a guess, or recalled without opening the source.
- Replace every **[G]** before it reaches a result you publish.
- Money and time in the briefs rest on two guessed computing speeds. Time one case of each kind first.
- Some briefs seal published answers so that a forecast can be tested against them. One separate agent opens those pages; the lead and the makers do not.

## Running the scripts

They need Python 3 and numpy. Their printed results stand beside them, so you can read them without running anything. Some also need data that is not copied here:

| Script | What to download |
|---|---|
| `flow_sums.py`, `eq.py` | `thermo30.dat` from GRI-Mech 3.0; for the first, also the CoolProp files `Methane.json`, `Oxygen.json` and `ParaHydrogen.json` |
| `metal_sums.py`, `props.py`, `s11_check_water.py` | Constant-pressure tables from the [NIST Chemistry WebBook](https://webbook.nist.gov/chemistry/fluid/) |
| `metal_optics.py` | Optical constants from [refractiveindex.info](https://refractiveindex.info) |
| `atlas/sums` | The tables of the pages linked in the atlas brief, as plain text |

## Use it

MIT licence. Take it, correct it and build on it. A correction is worth most when it brings the opened source or a script.
