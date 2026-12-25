# Sphere check, 2026-12-24: does the particle code head for the right edge flow on a real sphere in 3D? (frozen)

Status: **Frozen 2026-12-24 (Peter: "Freeze the sphere test"), as drafted in c3b46e7.** At the freeze only the trials of section 9 had been run. `kind = check`. No hunch, no budget slot, no bond anywhere in it.
Origin: outcome row of `slice-heat-check-2026-12-24.md` ("the sphere in 3D, with heat on"). Asked for by Peter, 2026-12-24: "Draft it".

## In plain words

- **What we know:** on a thin slice the particle code reaches the 2D mesh's edge flow, with the assumed strength law and heat (§82, §83).
- **Question:** does it do the same on a real sphere in 3D, the shape we need for a bond and for many particles?
- **How:** a head-on impact looks the same all around its axis, so a 2D mesh can compute a true sphere cheaply and finely. That is the target. The 3D particle code runs on three meshes against it.
- **The catch:** the fine mesh (R/64) does not fit the machine in 3D. So we test whether the coarse and the medium mesh **point at** the target. On the slice, where the fine answer is known, that works (section 5).
- **What it cannot do:** say whether real aluminium is this strong, or give a bond.

## 1. Set-up

| Item | Setting |
|---|---|
| 3D sphere | the I1 decks B8, B16, B32 (quarter model, R = 10 µm, facet contact, F2 surface layers, `tl.visc_q1` 0.1, stfac 3, block 3.5R × 3.5R × 3R), frictionless, no bond |
| Material | §83's LAW44 card in all four parts: assumed strength law (k 0.857, D = 10⁷ s⁻¹, no cap) with heat H1. It replaces LAW4 and its Grüneisen card, as on the slice |
| Reference | §81's quad decks H1-n-V with **axisymmetry** (`/ANALY` N2D3D = 1 instead of 2) and a round block of radius **3.95R** |
| Engine | `cs31-usr1sph` a40ff90bf for both. No code change |

**Why 3.95R:** the 3D block is square, the 2D block round. 3.95R gives the same area. A round block of 3.5R gives a u larger by 3.6 % at 600 and 3.1 % at 800 m/s (R/32), because waves from the sides return before the rebound.
So the block's shape is an uncertainty of up to about 3 % in every gap. It is stated beside the class.

## 2. Runs

| Stage | Runs | Time (scaled from §61's rows to 30 ns) |
|---|---|---|
| Reference | quads on R/64, R/128, R/256 at 600 and 800 m/s | about 3 h, on 1–2 threads |
| Rungs | section 3 | about 1 h |
| **A** | 600 m/s: R/8, R/16, R/32 at spring α 5; R/16 at α 1.25 | 2 min, 35 min, **9–10 h** (24 threads, alone); 35 min |
| **B** | the same at 800 m/s, only if A gives "right answer" or "on course" | the same |

**One night per speed.** End 30 ns; 40 ns if there is no rebound by then. Frames every 2/3 ns with `EPSP`, `USR1`.

**Why no R/64:** B32 needed 13–16 GB of memory. R/64 has eight times as many particles, so about 100 GB, and the machine has 23. It would also run for about six days.

## 3. Rungs (all must pass; a failure stops the work)

| Rung | Test | Limit |
|---|---|---|
| S1 axisymmetric law | two quads, one at the axis, pulled along the axis at constant volume at true strain rate 10⁷ and 10⁸ s⁻¹ to a total strain of 0.173, heat H1. Exact at the end (`heat_layer_check.py`, `point` at shear rate √3 times the strain rate): **623.4 MPa, 332.7 K** and **2796.1 MPa, 438.1 K**. Compare at the frame's own time, last third | stress 1 %, temperature rise 2 % |
| S2 the reference | quads: ε(R/64, R/128) and ε(R/128, R/256) at both speeds, bins 0–19 | 0.02 each |
| S3 the build | B8 with its old LAW4 deck on this engine against §61's B8: ε(u) | 10⁻⁴ |
| S4 time step | R/8, 600 m/s with law and heat, time step halved: ε(u) | 0.02 |
| S5 the u code | planted field on the 3D skin with a known mean and a planted dependence on direction: error of the mean | 10⁻³ R on R/16 and R/32, 3·10⁻³ R on R/8 |
| S6 the rule | `scripts/sphere_rule.py`: all five planted classes | all right |

S2's rows are committed before any sphere run except S3 and S4. If S3 differs because the engine changed since §61, stop and ask.

## 4. Quantity

**u(b)**: outward (radial) displacement of the block's skin, at the run's own rebound, in bins of 0.05 R of the original radius, **averaged over the direction** within the quarter; sampled on the skin's triangles
(at least 90 directions, 50 radii per bin), because on R/8 a bin is narrower than a particle spacing. **Judged bins 0–19** at both speeds (the range the quads touch).

- **Steps:** ε₁ = ε(R/8, R/16), ε₂ = ε(R/16, R/32). **Gap:** g = ε(sphere, quads on R/256).
- **The line:** u_line = 2 u(R/32) − u(R/16), the straight line through both meshes continued to spacing zero; its gap g_line.
- **Spring guard:** ε(α 1.25, α 5) on R/16 (on the slice without heat 0.018 and 0.028).
- **Validity** as §83 for 600 m/s: normal end, rebound, energy balance 0.98–1.02, mass unchanged, speed below max(3 V, 1.5 v_edge), zigzag guard ≤ 0.05 s.

## 5. Rule (first that applies; in code: `scripts/sphere_rule.py`)

"Steps shrink": ε₂ ≤ 0.8 ε₁, or both ≤ 0.02.

| Class | Rule |
|---|---|
| **invalid** | a run on any mesh fails validity |
| **spring open** | the spring guard is above 0.05 |
| **right answer** | steps shrink, ε₂ ≤ 0.05, g on R/32 ≤ 0.10 and not larger than on R/16 (waived up to 0.05) |
| **on course** | the gap falls to 0.8 or less at both refinements, and **g_line ≤ 0.10** |
| **wrong answer** | steps shrink, but neither of the two above |
| **does not settle** | anything else |

**Does the line work?** Tested on the slice, where R/64 and the quads are known (committed rows):

| Slice, α 5 | Gap R/16 | Gap R/32 | Gap R/64 | Gap of the line through R/16 and R/32 |
|---|---|---|---|---|
| 600 m/s, no heat | 0.119 | 0.049 | 0.017 | **0.024** |
| 800 m/s, no heat | 0.078 | 0.033 | 0.015 | **0.020** |
| 600 m/s, heat | 0.158 | 0.067 | 0.023 | **0.030** |
| 800 m/s, heat | 0.134 | 0.062 | 0.020 | **0.037** |
| 200 m/s, today's law (known wrong) | 0.508 | 0.437 | – | **0.368** |

- So the line predicts what R/64 would give, and it says no where the code is wrong. The four good cases are similar to each other; it is **not** tested on a sphere.
- **Planted cases:** with 1 % scatter per bin the right class in 99.9 % of trials or more; with 3 % only 70 % for "right answer" (it then becomes "on course"), 96 % or more for the others.
- **"On course" is weaker than "right answer":** it says where the code is heading, not that it has arrived.

## 6. Outcome (Peter decides)

| Class at 600 m/s | Reading | Next |
|---|---|---|
| **right answer** or **on course** | the 3D particle code computes the flow under a bond, with a known error on R/32 | stage B; then the bond itself: a bonding rule on the slice first, where R/64 is affordable, then on the sphere |
| **spring open** | the spring decides on a sphere | R/32 at α 1.25 (one night), then judged again |
| **wrong answer** | the slice works and the sphere does not, so the fault is in what only 3D has: the lattice seen from different directions, the curved skin | one bounded search, starting with u by direction |
| **does not settle** | the resolution we can afford in 3D is not enough | **my advice would be to stop resolving the bond on the sphere** and to use the slice for the bond and a reduced model for 3D |
| invalid | | tables to Peter |

None of these is a converged bond.

## 7. Reported, not judged

- u by direction: along the lattice axis, at 45° and between; largest spread. The slice cannot show this.
- The gap in µm, its sign and place; beside the slice's at the same mesh.
- Stretch, slip, and temperature and ε_p **of the first, second and third layer separately**, against quads of the same depth. The first layer was too hot on the slice (§83.5); nothing may be read from it alone.
- The line for stretch and slip as well.
- u against the quads with a block of 3.5R; u at a common time; at 800 m/s also.
- Force over time, indentation, contact radius, rebound time and speed, largest T, energies, spring energy, zigzag.
- Outlines (x, z) along the axis and at 45°, with temperature, for pictures.
- Time and memory of every run, for the price of anything later.

## 8. Self-attack

- **The line was chosen after seeing the slice's rows.** It is tested on the same family of runs that suggested it. The sphere is its first real test.
- **A line through two points always exists.** It means something only because the gap must also fall at both refinements and the line must hit a target that comes from another method.
- **u is smaller on a sphere** (largest 0.073 R at 600 m/s against 0.184 R on the slice). The same error in µm is then a larger share, so the gaps on R/16 and R/32 will probably be larger than on the slice.
- **R/8 is very coarse:** 8 particles across the radius. If only R/8 spoils the fall of the gap, the class says so and the rows show it.
- **The block's shape** costs up to about 3 % of certainty (section 1), a third of the limit.
- **The quads are one method,** steady but not proven right; Hertz contact and S1 are their only exact tests in this mode.
- **One lattice position.** The sphere's particles sit in one place relative to the axis; §55 showed that this matters for the rebound with the old contact.

## 9. Tried before this draft

In the modeller's scratch build (53ce98fd6 with the starter line and the output fix, gfortran):

| Tried | Found |
|---|---|
| S1, axisymmetric law with heat | at the frame's own time: stress +0.005 / +0.24 %, temperature rise +0.01 / −0.12 % at 10⁷ / 10⁸ s⁻¹ |
| the axisymmetric reference, block 3.5R, R/16, R/32, R/64 | runs through at both speeds. ε on bins 0–19: 0.021 / **0.0045** at 600, 0.020 / **0.0060** at 800 m/s. Sharp rebound at 21.4 and 22.3 ns. Largest u 0.076 and 0.135 R. Largest T 565 and 708 K, no melting |
| block 3.95R against 3.5R, R/32 | ε 0.036 at 600, 0.031 at 800 m/s; largest u 0.073 and 0.130 R |
| 3D sphere B8 with law and heat, 600 m/s | builds, 0 starter errors; normal end at 30 ns; rebound at 20.3 ns (quads 21.4); largest T 623 K, in the block (quads 565 K); no strained particle without heat; 12 min on 2 threads, 0.2 GB of files |

- **The sphere's edge flow was not read.** The reference was read: it is the target.
- These trials replace no rung. WSL A runs everything again on its own build.

## 10. Prediction (modeller, before any u of the sphere is read)

600 m/s: on course 0.50, wrong answer 0.17, right answer 0.15, does not settle 0.10, spring open 0.05, invalid 0.03. 800 m/s, if reached, right answer or on course: 0.80. Gap on R/32 at 600 m/s between 0.08 and 0.25: 0.7.

## 11. Facts and relatives

- **Never done before; check first:** LAW44 with heat on the sphere's four parts; LAW44 in axisymmetry (S1); the quads' rebound time in axisymmetry (mass centre weighted with the radius); u averaged over direction on the skin.
- **Axisymmetric runs write no internal energy** (solver-facts §1), so the quads have no energy balance here.
- **Closest relatives:** §56 to §77 (the same sphere with today's law: u never settled), §25 (axisymmetric quads with today's law: the mesh fails early), §83 (slice with heat).
- **The strength law is an assumption** ("assumed strength law"). The literature check is due before any comparison with experiments (Peter, 2026-12-24).
- Blind rules hold: simulation output only; nothing from `~/.schemeforge/`; CS-20c stays sealed.

## 12. Who computes

WSL A, after the freeze: preflight, S6, S1, S2, S5, S3, S4, stage A, class, stage B if due, reported items, write-up as §84. Run and validity rows are committed before any u of the sphere is read (S3 and S4 excepted). If all rungs
pass, no stop before the class. Only one R/32 run at a time.

## Amendment 1 (2026-12-25, modeller): judging again after "spring open". in force (Peter, 2026-12-25: "Approve amendment 1"), as proposed in 90ccf81

**Why:** §84 gives "spring open" at 600 m/s, guard 0.0504 against 0.05. The modeller's recomputation from `sphere_u.csv` agrees. **The class stands.** Section 4 said "at the run's own rebound" but not how to read it between two frames; that gap is
the modeller's. It is not closed in hindsight, because the other readings are now known to change the class.
Section 6 asks for R/32 at α 1.25 and a new judgement, but gives no rule for it. This is the rule.

**Written with knowledge of §84,** including the interpolated values and the R/16 run at α 1.25 (gap 0.408). Nothing of R/32 at α 1.25 exists yet.

1. **Run:** S32-1.25-600, set-up as S32-5-600 except α = 1.25. Alone, about 8 h, 13.4 GB. Same frames, same validity.
2. **Moment:** u is judged at two readings: **linear between the two frames around the own rebound**, and the **nearest frame**. **Both must pass.** So no choice of frame can decide the class again. The quads are read the same way.
   The interpolated u rows of all existing runs are committed before the new run is read.
3. **Rule** (code with planted tests: `scripts/sphere_spring_rule.py`), bins 0–19. g = gap on a mesh, s = the same at α 1.25, guard = ε(α 1.25, α 5):

| Class | Rule |
|---|---|
| **invalid** | the run fails validity |
| **on course** | at both readings: g falls to 0.8 or less at both refinements; s(R/32) ≤ 0.8 s(R/16); **guard(R/32) ≤ 0.05 and ≤ half of guard(R/16)**; the lines through R/16 and R/32 at α 5 **and** at α 1.25 each within 0.10 of the quads |
| **spring decides** | anything else |

4. **Where the half comes from:** on the slice without heat the spring's effect falls 0.018, 0.004, 0.002 at 600 and 0.028, 0.006, 0.002 at 800 m/s (R/16, R/32, R/64), to about a quarter on R/32. With today's law, where nothing settled, it only fell
   to 0.54 (0.296 to 0.161). Planted cases with 1 % scatter: right in 99 % of trials.
5. **"Right answer" cannot come out:** the steps between meshes grew (0.132, then 0.173), and this run does not change them.

| Class | Next |
|---|---|
| **on course** | stage B (800 m/s, the same four runs), judged by section 5, with u interpolated to the own rebound; the nearest frame is reported beside it. A guard above 0.05 there goes to Peter |
| **spring decides** | no stage B and no bond work on the sphere; Peter decides |
| **invalid** | tables to Peter |

6. **Reported:** stretch, slip and layer temperatures as in §84.6 and §84.7 with their guards on R/32. **The slip matters most:** on R/32 it is 59 % off, and on R/16 the spring moves it by 27 %. A bond rule needs the slip, so "on course" for u is not
   "ready for a bond on the sphere".
7. **Prediction (modeller):** on course 0.77, spring decides 0.20, invalid 0.03. Guard on R/32 between 0.008 and 0.03: 0.75.
8. **Write-up:** §84.12, added below §84; §84's class is not rewritten.

## Result of amendment 1 (2026-12-25, modeller; §84.12)

**Class: "spring decides", at both readings.** Recomputed from `sphere_spring_u.csv` with the frozen rule. Five of six conditions hold; the line at α 1.25 misses the quads by 0.134 / 0.133 (limit 0.10). The class stands. Outcome row: no stage B, no bond
work on the sphere; Peter decides.

**Error of the modeller in the rule.** The line assumes that the error halves with the spacing. With s(R/16) = 0.407, known when the amendment was written, the soft line could only pass for s(R/32) between about 0.16 and 0.25 (error shape as computed).
The run gave **0.138, closer to the quads, and failed for it.** This could have been seen beforehand with the known R/16 value, and the planted cases (0.41, then 0.165) sat just inside the window. The line must not be used again as a condition without a test of
the window. The class is not rewritten for this; it means that the class says less than its name.

**What was measured, whatever the class:**
- The spring moves u by 1.1 % on R/32 (4.8 % on R/16). It does not decide u there.
- u is 14–15 % off on R/32 with either spring. Whether it arrives cannot be tested on this machine.
- Slip is 56–62 % off with either spring, stretch 25 %.

**The slip's error is the slice's (post hoc, committed rows, 600 m/s with heat, α 5).** Largest slip minus the quads' largest:

| | R/16 | R/32 | R/64 | Quads' largest slip |
|---|---|---|---|---|
| Slice | 0.038 R | 0.015 R | 0.006 R | 0.091 R |
| Sphere | 0.032 R | 0.014 R | not possible | **0.029 R** |

- **So the simplest reading is resolution, not a fault of its own on the sphere:** the same error in µm, on a slip three times smaller. On the slice it falls with every mesh. Compared are the largest values only; bin by bin is not checked (the slip per bin is not in the committed rows).
- **Consequence:** on R/32 the sphere cannot carry a bond rule that reads the slip. The slice can, on R/64.
