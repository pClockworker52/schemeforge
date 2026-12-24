# Particle-code heat check, 2026-12-24: does our particle code still reach the settled answer when the metal heats up? (frozen)

Status: **Frozen 2026-12-24 (Peter: "Freeze"), as drafted in 85316c8; result at the end.** At the freeze only the trials of section 9 had been run. `kind = check`. No hunch, no budget slot, no bond anywhere in it.
Origin: outcome row of `slice-rate-check-2026-12-24.md` ("then the slice with heat; then a sphere in 3D"). Asked for by Peter, 2026-12-24: "Draft the heat test for the particle code".

## In plain words

- **What we know:** the particle code settles on the 2D mesh's edge flow with the assumed strength law (§82). The 2D mesh still settles when the metal heats up and gets softer (§81).
- **Question:** does the particle code still settle, on the same answer, when it heats up too?
- **How:** §82's runs again with heat switched on, in the hard version (heat weakens everything), against §81's finished 2D runs.
- **Why now:** the 3D sphere is expensive. If heat works here, the sphere can start with heat on and need not be run twice.
- **What it cannot do:** say whether real aluminium is this strong, show 3D, or give a bond.

## 1. Set-up

| Item | Setting |
|---|---|
| Slice | §82 unchanged: decks of `sl_cs30.py`, three layers, frictionless, no cap |
| Material | §82's LAW44 card (law L, k = 0.857, D = 10⁷ s⁻¹) with §81's heat fields, **H1**: c 896.9 J/(kg K), T₀ 293 K, T_m 933 K, m 0.895; softens the static strength and the rate part; all plastic work becomes heat; no conduction |
| Reference | §81's quads H1-256-600 and H1-256-800-t90. No new quad run, unless the frames for 38 ns are gone (section 4) |
| Engine | `cs30-law44sph` b87b14848 plus **one character** in `dfunc0.F` (below), on a new fork branch. Output only |

**The output fault.** For particles the engine writes a user variable only if `(IUS + 1) < NUVAR`. LAW44 has one variable, the temperature, so it writes zeros. `<=` cures it.
The physics is not touched. Quads use another routine and were not affected (§81).

**H2 is not run:** it is the milder version, and on the quads it settled better than H1.

## 2. Runs

| Runs | Speed | Time on 8 threads (from §82's rows) |
|---|---|---|
| R/16, R/32, R/64 at spring α 5; R/32 at α 1.25 (spring guard) | 600 m/s (decides) | 4.5 min, 30 min, 3.7 h; 35 min |
| the same four | 800 m/s (stated beside) | 4.5 min, 40 min, 4.0 h; 40 min |

Both R/64 runs side by side: **one night, about 6 h with the rungs.** Both speeds run in any case. End 48 ns; at 600 m/s 60 ns if there is no rebound by then. Frames every 1/3 ns, with `USR1`.

**Why only one spring strength on R/64:** in §82 the spring changed u by 0.2 % on R/64 and by 0.4–0.6 % on R/32. Softer metal could bring the spring back, so R/32 is run at both.

## 3. Rungs (all must pass; a failure stops the work)

| Rung | Test | Limit |
|---|---|---|
| T1 law with heat in particles | §82's P1 block with k = 0.857 and H1 at γ̇ = 10⁷ and 10⁸ s⁻¹. Exact at shear 0.3 (`heat_layer_check.py`, `point`): **500.0 MPa, 325.0 K** and **1844.7 MPa, 399.9 K**. Compare at the frame's own time, shear 0.2–0.3 | stress 1 %, temperature rise 2 % |
| T2 the build | §82's L16-5-600 (no heat) on the new engine: same u and rebound time | ε ≤ 10⁻⁴; one record |
| T3 time step | R/16, α 5, 800 m/s with heat, time step halved: ε(u) at 38 ns | 0.02 |
| T4 the rule | `scripts/slice_heat_rule.py`: all five planted classes; §82's rows give "right answer" at both speeds | all right |

## 4. Quantity

**u(b)** as §82: outward displacement of the block's surface, bins of 0.05 R.

| Speed | Moment | Judged bins (as §81) |
|---|---|---|
| 600 m/s | each run's own rebound | 0–19 |
| 800 m/s | **38 ns on every run, slice and quads** | 0–21 |

- **Why 38 ns:** H1 at 800 m/s has no sharp rebound. The particle is almost at rest from about 37 ns and is pushed again from about 46 ns, so the rebound time jumps between meshes (§81.5).
- **The quads' u at 38 ns is not in the rows yet.** WSL A writes it from the kept frames of H1-64-, H1-128- and H1-256-800-t90 **before any slice run**, with its steps. If the frames are gone, H1-256-800 is run again to 40 ns (about 1.5 h).
- **Step and gap** as §82: ε₁ = ε(R/16, R/32), ε₂ = ε(R/32, R/64), g = ε(slice, quads on R/256). **Spring guard:** ε(α 1.25, α 5) on R/32.
- **Validity** as §82. At 800 m/s a rebound is not required; the run must reach 38 ns.

## 5. Rule (first that applies; in code: `scripts/slice_heat_rule.py`)

"Settles" and "agrees" exactly as §82: ε₂ ≤ 0.05 and ≤ 0.8 ε₁ (ratio waived if both ≤ 0.02); g on R/64 ≤ 0.10 and not larger than on R/32 (waived if both ≤ 0.05).

| Class | Rule |
|---|---|
| **invalid** | a run on R/32 or R/64 fails validity |
| **right answer** | settles and agrees, and the spring guard is ≤ 0.05 |
| **spring open** | settles and agrees, but the spring guard is > 0.05 |
| **approaching** | the gap falls to 0.7 or less from R/32 to R/64, and did not grow before |
| **wrong answer** | settles, but the gap stays |
| **does not settle** | anything else |

- **Can the rule tell them apart?** With planted profiles and 1 % scatter per bin the right class comes out in more than 99 % of trials.
- **Can it see heat at all?** Yes, but not by much. §82's slice **without** heat, held against the quads **with** heat, has a gap of 0.134 at 600 m/s and is called "wrong answer". So a run in which the
  heat silently did nothing would be caught. T1 and the temperatures check it directly.

## 6. Outcome (Peter decides)

| Class at 600 m/s | Reading | Next |
|---|---|---|
| **right answer**, also at 800 | the particle code carries the settled flow with heat | the sphere in 3D, with heat on |
| **right answer** at 600 only | works at the lower speed | the sphere at 600 m/s; the 800 m/s case is looked at beside it |
| **spring open** | the spring may decide again once the metal is soft | R/64 at α 1.25, about 4 h, then judged by §82's rule |
| **approaching** | on its way, not there on R/64 | sphere without heat first, or R/128 on the slice; Peter decides |
| **wrong answer** or **does not settle** | heat brings back a fault of the particle code that the law had hidden | one bounded search on the slice (where, when, how hot); the sphere waits |
| invalid | | tables to Peter |

A "right answer" is **not** a converged bond.

## 7. Reported, not judged

- **Temperature:** largest value and where and when; along the surface at the judged moment, with ε₁, ε₂ and the gap to the quads. Largest T against melting (933 K); particles above it, if any.
- **Heat balance:** plastic work rebuilt from the temperatures against the solver's (quads: 1.0–1.4 % above).
- Stretch, slip and first-layer ε_p with ε₁, ε₂ and gap. A bond needs stretch and slip, and in §82 they were less settled than u.
- u at the runs' own rebound at 800 m/s; at 600 m/s also at the quads' rebound time.
- Force over time, indentation, contact half-width, largest plastic rate, spring energy, zigzag.
- What heat changes on the slice compared with what it changes on the quads (u, stretch, slip).
- Outlines at the judged moment with the temperature of the outer particles, for pictures.

## 8. Self-attack

- **Heat makes hot spots.** A particle that heats up gets softer and deforms more. On the quads this stayed bounded; particles smooth differently, so it may stay bounded for a numerical reason. The temperature ladder shows it.
- **The strength law still does most of the work.** A pass says heat does not spoil it, nothing more.
- **The heat signal is small at 600 m/s** (u changes by 15 % on the quads). A pass with a gap near 0.10 would be weak; the gap is stated beside the class.
- **38 ns was chosen after seeing §81's quads,** before any slice run with heat was read. It is the time §81.5 already used.
- **Three meshes only,** as in §82. A slice is not a sphere.

## 9. Tried before this draft

In the modeller's scratch build (53ce98fd6 with the starter line, gfortran), so that no surprise waits after the freeze:

| Tried | Found |
|---|---|
| T1's block with heat, 10⁷ and 10⁸ s⁻¹ | runs; last frame, slightly before shear 0.3: 499.6 MPa, 324.4 K and 1848.9 MPa, 397.6 K (exact at 0.3: 500.0, 325.0; 1844.7, 399.9). The rung compares at equal times |
| temperature output of particles | zeros; with the one-character fix the values above; all other output of both blocks identical in every frame |
| L16-5-600 with heat, whole run | normal end after 48 ns, 0 starter errors; largest T 606 K, reached by about 20 ns and then steady; 18 of 9261 particles above the quads' 552 K; none melts |
| heat against work, every particle above 0.1 % strain, at 30 ns | the flow stress implied by the heat is 202–1460 MPa, median 377: plausible for this law |

- **Only temperature and strain were read from the impact run; its edge flow was not.** The modeller therefore knows that R/16 is about 50 K hotter than the quads at its hottest particle.
- These trials replace no rung. WSL A runs everything again on its own build.

## 10. Prediction (modeller, before any run is read)

600 m/s: right answer 0.70, approaching 0.10, does not settle 0.08, wrong answer 0.05, spring open 0.04, invalid 0.03. 800 m/s: right answer 0.55.
Largest temperature on R/64 within 50 K of the quads' (552 K at 600 m/s): 0.6, stated with R/16's 606 K known.

## 11. Facts and relatives

- **Closest relatives:** §82 (the same slice without heat), §81 (the same heat on the quads), §48 and §63 (3D particles with today's law, softening on and off).
- **The strength law is an assumption** ("assumed strength law"). The literature check is due before any comparison with experiments (Peter, 2026-12-24).
- Blind rules hold: simulation output only; nothing from `~/.schemeforge/`; CS-20c stays sealed.

## 12. Who computes

WSL A, after the freeze: engine branch, preflight, reference rows at 38 ns, rungs, the eight runs, class, reported items, write-up as §83. Run and validity rows are committed before any u of the slice is read. If all rungs
pass, no stop before the class.

## Result (2026-12-24, modeller; §83 at 7278164)

Recomputed from the committed u rows with the frozen rule: both classes, every step, gap and spring guard of §83.3 agree. All rungs passed, all runs are valid.

| Speed | Class | Steps ε₁ / ε₂ | Gap to the quads on R/16 / R/32 / R/64 | Spring guard |
|---|---|---|---|---|
| 600 m/s (decides) | **right answer** | 0.085 / 0.043 | 0.158 / 0.067 / **0.023** | 0.004 |
| 800 m/s, 38 ns | **right answer** | 0.068 / 0.041 | 0.134 / 0.062 / **0.020** | 0.011 |

**Outcome row: "right answer, also at 800".** Next by the row: the sphere in 3D, with heat on. Peter decides.

**Modeller's reading, post hoc, changes no verdict:**

- **Settled, with little room:** ε₂ 0.043 and 0.041 against 0.05. The gap falls by a factor of 2.2–3.1 per refinement.
- **R/32 is 6–7 % off in u.** That is the finest sphere run so far. If the sphere behaves like the slice, "settles" needs its R/64.
- **Bond inputs lag:** stretch and slip within 4–6 % of the quads, but by the rule used for u neither would pass (ε₂ 0.07–0.10).
- **The outermost block layer is too hot** (R/64, 600 m/s: 137 K rise against 100 K at equal depth; second layer 137 / 137, third 154 / 158).

**Is it shaking (§83.5's inference)? Not on R/16.** Test on the modeller's own R/16 run at 600 m/s and a quad run of the same size (`results/slice_heat_layer_time.csv`): if the strain came in bursts shorter than a frame
(0.33 ns), the layer's heat would exceed the heat that its frame-mean rates give. It does so by 1.7 % only. Instead the layer strains more than the quads' top row (0.444 against 0.344), steadily over the first 12 ns and
over nearly the whole contact, and more strain in the same time costs more at this law. So on R/16 it is a smooth over-straining of the outermost layer. Not tested on R/64, where the strain excess is 9 % and the
excess in work per strain 27 %. Cause open; "surface treatment" (kernel cut off at the surface, contact force on the outer particles) is an INFERENCE.

**Use for the sphere:** read u as here; take temperature and ε_p from the second layer or as a mean over a fixed depth, never from the first layer alone. That is a proposal; it needs a rule in the next spec.

**Prediction:** right answer at 600 (0.70) and 800 m/s (0.55), hottest particle within 50 K (0.6): all three came true.
