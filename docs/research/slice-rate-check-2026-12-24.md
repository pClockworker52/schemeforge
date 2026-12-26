# Particle-code rate check, 2026-12-24: does our particle code reach the settled answer of the 2D mesh? (frozen)

Status: **Frozen 2026-12-24 (Peter: "freeze the particle code"), as drafted in 4a324f0; amendments 1 and 2 and the result at the end.** Nothing had been run at the freeze. `kind = check`. No hunch, no budget slot, no bond anywhere in it.
Origin: results of §80 and §81 (rows read, write-up pending). Asked for by Peter, 2026-12-24: "Draft the particle code test". Method first; the strength
literature waits (section 9).

## In plain words

- **What we know:** on a 2D mesh the edge flow settles at 600 and 800 m/s if the metal gets stronger the faster it is deformed. That was never tried in our
  particle code, the one that must carry the bond in 3D.
- **Question:** with the same strength law, does the particle code settle too, and on the **same** answer?
- **How:** the thin slice of §78 (three particle layers) with the new law, on three meshes, compared with the settled 2D mesh.
- **Why now:** at 200 m/s the slice flowed 44–74 % further than the 2D mesh, cause unknown. Above 300 m/s there was no settled mesh to compare with. Now there is.
- **What it cannot do:** say whether real aluminium is this strong, show 3D, or give a bond.

## 1. Set-up

| Item | Setting |
|---|---|
| Slice | §78 unchanged: cylinder R = 10 µm on a 3.5R × 3R block, half model, three layers, 8 skin columns, F2 surface layers, frictionless, `tl.visc_q1` 0.1, stfac 3 |
| Material | LAW44 card of §80's law L, byte for byte: S = k (A + B ε_pⁿ)(1 + ε̇_p/D), k = 0.857, D = 10⁷ s⁻¹, implicit update, no cap, **no heat** |
| Reference | §80's quads L256-600 and L256-800. No new quad run |
| Engine | `cs24-fric2d` 53ce98fd6 (heat build). It contains the slice engine 6661b34ac (checked in git). No code change expected |

- **Same law, same code:** particles call the same material routine as the quads (`spstres.F` → `mmain` → `sigeps44`; read while drafting). It has never been used for our particles.
- **The hourglass spring keeps its size.** It follows Young's modulus, not the strength. The metal gets stronger, so the spring should matter less than in §78.
- **Contact stiffness changes slightly:** it follows the bulk modulus of the card (LAW44: elastic; LAW4: from the equation of state). WSL A states both values.

## 2. Runs

| Stage | Runs | Time (estimated from §78's rows) |
|---|---|---|
| Rungs | section 3 | about 1 h |
| **A** | 600 m/s: R/16, R/32, R/64 at spring α 5 (host) and α 1.25 | R/16 6 min, R/32 45 min, R/64 6–7.5 h, on 8 threads, side by side: **about 8 h** |
| **B** | the same six at 800 m/s, only if A gives "right answer" | about 8 h |

End 48 ns; 60 ns if there is no rebound by then. Frames every 1/3 ns. R/128 is **not** planned (8 times R/64: one to two and a half days per run); see section 6.

## 3. Rungs (all must pass; a failure stops the work)

| Rung | Test | Limit |
|---|---|---|
| P1 the law in particles | a block of particles, velocity v_x = γ̇ z imposed on every particle, to shear 0.3 at γ̇ = 10⁶, 10⁷, 10⁸ s⁻¹, k = 1. Exact von Mises stress: **420.5 / 624.8 / 2565.4 MPa** (`rate_cap_check.py`, `point`, no cap) | 1 % |
| P2 the old answer | slice R/16, α 5, 200 m/s with LAW44 without the rate term (N of §79) against S16-5off-v200 of §78: ε(u) | 0.05 (the quads changed by 0.02 from the same swap) |
| P3 the build | S16-5off-v200's deck on 53ce98fd6 gives the same u and rebound time as on 6661b34ac | identical |
| P4 time step | R/32, α 5, 600 m/s with law L, time step halved: ε(u) | 0.02 |
| P5 the rule | `scripts/slice_rate_rule.py` finds all five planted classes; the 200 m/s rows of §78 give the known gaps 0.437 and 0.738 on R/32 | all right |

P1's loading is WSL A's choice if this one cannot be built; then the exact value is recomputed and committed before the run. P4's normal run is a run of stage A.

## 4. Quantity

**u(b)** as §78 and §80: outward displacement of the substrate surface at the run's own rebound, bins of 0.05 R. Judged bins as §80: 0–18 at 600 m/s, 0–20 at 800 m/s.

- **Step:** ε₁ = ε(R/16, R/32), ε₂ = ε(R/32, R/64), with ε(a, b) = Σ|u_a − u_b| / Σ|u_b|.
- **Gap:** g = ε(slice, quads on R/256). The quads themselves are steady to 0.0033 from R/64 to R/256.
- **Validity** as §78 with amendment 2: normal end, rebound, energy balance 0.98–1.02, mass unchanged, speed below max(3 V, 1.5 v_edge), zigzag guard ≤ 0.05 s.

## 5. Rule (first that applies; in code: `scripts/slice_rate_rule.py`)

"Settles": ε₂ ≤ 0.05 and ε₂ ≤ 0.8 ε₁ (ratio waived if both ≤ 0.02), as §79 to §81. "Agrees": g on R/64 ≤ 0.10 and not larger than on R/32 (waived if both ≤ 0.05).

| Class | Rule |
|---|---|
| **invalid** | a run on R/32 or R/64 fails validity |
| **right answer** | settles and agrees at α 5 **and** at α 1.25 |
| **spring decides** | settles and agrees at only one of the two |
| **approaching** | at both α the gap falls to 0.7 or less from R/32 to R/64, and did not grow before |
| **wrong answer** | settles at α 5, but the gap stays |
| **does not settle** | anything else |

**Can the rule tell them apart?** With planted profiles and 1 % random scatter per bin the right class comes out in 98 % of trials or more. With 3 % scatter it does not (38–69 % for the
three classes that need "settles"): the ratio test then measures noise. §78's profiles were smooth to about 0.001 s, far below 1 %.

**How it could pass trivially:** a tiny flow: excluded, the target has a largest u of 0.152 R. A strong law hides every error: then the gap is small for a good reason, but
only for this law. **How it could fail for unrelated reasons:** a contact difference between particles and quads (reported: contact width and force history).

## 6. Outcome (Peter decides)

| Class at 600 m/s | Reading | Next |
|---|---|---|
| **right answer** | the particle code can carry the settled flow, given this law | stage B; then the slice with heat; then a sphere in 3D |
| **approaching** | the code heads for the right answer but is not there on R/64 | R/128 at α 5 as the decider, price above; Peter decides |
| **spring decides** | the answer depends on a numerical aid | no 3D yet; the spring has to go or be tied to the metal's strength |
| **wrong answer** | the code settles on something else, so the error is in the code's surface or contact, not in the metal | one bounded search for the cause, no bond work before it is found |
| **does not settle** | not even a helpful law makes this code settle | **my advice would be to stop resolving the bond in this code** and to price a mesh-based 3D route |
| invalid | | tables to Peter |

A "right answer" is **not** a converged bond. It says the flow under a bond could be computed.

## 7. Reported, not judged

- The gap in µm and its sign; where along the surface it sits; compared with 200 m/s (§78).
- Stretch, slip and ε_p along the surface, with ε₁, ε₂ and the gap to the quads. A bond needs stretch and slip.
- Rebound time, indentation, contact half-width and force over time, against the quads.
- Largest plastic rate; energies; spring energy; zigzag.
- u at a common time (the quads' rebound).
- **For pictures:** the outline (x, z) of both bodies at rebound as rows, for the slice on R/64 and the 2D quads: law L at 600 and 800 m/s, today's law at 200 m/s, if §79's and §80's frames are kept.

## 8. Self-attack

- **The helpful law may hide a fault.** Passing here does not explain the gap at 200 m/s; it only shows that the gap is small with this law.
- **The quads are one method.** They are steady under refinement, not proven right. Two methods agreeing is strong; two disagreeing does not say which one is wrong, though the quads are the steadier.
- **0.10 is a choice.** It is the limit of §78's reference class.
- **Three meshes only,** and R/16 is coarse. "Settles" needs the R/64 run; it is not confirmed by a fourth mesh as the quads were.
- **Heat is off** to change one thing at a time. The rows of §81 suggest that heat changes the flow only moderately.
- **A slice is not a sphere.**

## 9. The strength law is an assumption

From here on it is called the **assumed strength law**. Its evidence between 3·10⁷ and about 1.4·10⁸ s⁻¹ is missing. The literature check is due **before any comparison with experiments and before any claim
about real particles**, not before this test (Peter, 2026-12-24).

## 10. Prediction (modeller, before any run)

600 m/s: right answer 0.30, wrong answer 0.25, approaching 0.20, spring decides 0.15, invalid 0.05, does not settle 0.05. Gap on R/32 at α 5 below 0.437 (its value at 200 m/s): 0.90.
Right answer at 800 m/s, if reached: 0.65.

## 11. Facts and relatives

- **Never done before; check first:** LAW44 on Total-Lagrangian particles (starter and engine); its implicit rate update there; a velocity field imposed on all particles (P1); judged bins beyond 18 on the slice.
- **Closest relatives:** §78 (the slice; "not only the spring"; overshoots at 200 m/s), §80 (reference), §48 and §63 (softening off in 3D).
- Blind rules hold: simulation output only; nothing from `~/.schemeforge/`; CS-20c stays sealed.

## 12. Who computes

WSL A, after the freeze **and after §81 is written and pushed**: preflight, rungs, stage A, class, stage B if due, reported items, write-up as §82. Run and validity rows are committed before any u is read.
If all rungs pass, no stop before the class.

## Amendment 1 (2026-12-24, modeller; at the freeze, before any run)

Gaps found on re-reading; no limit of the class rule changes.

1. **P3 cannot ask for "identical".** The old run used 8 threads, and threads sum in a varying order. P3 passes if ε(u) ≤ 10⁻⁴ and the rebound time agrees within one record. (Three and
   five layers in §78 agreed to 5·10⁻⁶.)
2. **A run on R/16 that fails validity** also gives "invalid": ε₁ and the R/16 gap would be missing. A run without rebound by 60 ns is invalid.
3. **Stage B gets the same rule,** and its class is stated beside the one at 600 m/s. If it is not "right answer", the result at 600 m/s stands, and the next step is done at 600 m/s only.
4. **P4 and the class:** P4's u on R/32 is read before the other runs finish. That decides nothing, because no rule changes after it.

## Amendment 2 (2026-12-24, modeller; questions from WSL A at preflight c14ad7e)

State of knowledge: starters, P5 and the planted-field checks only; no engine run by WSL A, no u of any new run read.

1. **Q1: (a), yes.** One line, `CALL INIT_MAT_KEYWORD(MATPARAM,"SPH")`, in `hm_read_mat44.F`, on a new fork branch from 53ce98fd6. Starter only; the engine source stays. Section 1's "no code change expected" was wrong:
   I had read the engine's path for particles, not the starter's compatibility table.
   - **Checked in the source:** the flag is read at two places in `check_mat_elem_prop_compatibility.F` (lines 158 and 245) and this line serves both. The hourglass spring reads Young's modulus from `PM(20)`; LAW44's
     reader does not set it, but the general reader does for every law above 27 (`hm_read_mat.F90`), so the spring keeps its size.
   - **Tried by the modeller** in a scratch build of 53ce98fd6 plus this line (outside the fork, WSL A's own decks): the old starter stops with 3046, the new one gives 0 errors on P1, L16-5-600 and N16-5-200. P1 deviates by at most
     0.0007 / 0.0043 / 0.14 % at 10⁶ / 10⁷ / 10⁸ s⁻¹ (limit 1 %). **This does not replace P1:** WSL A's own run decides. No impact run was made and no u read.
2. **Q2: yes, with one addition.** The two starter checks, plus: P3 runs with the **new** starter, so that the whole chain of the later runs is tested once against §78. Then P3, P1, P2, P4.
3. **Q3: yes.** If the starter checks and all rungs pass, go on through stage A to the class, and to stage B if the class is "right answer". Stop only if a check or rung fails, or a run on R/32 or R/64 is invalid.
4. **Readings** of the preflight (section 4) and the contact stiffness (+2.3 % against §78's card) are accepted. P2 measures the joint effect of the stiffness and the card.

## Result (2026-12-24, modeller; §82 at 3bc69f3)

Recomputed from the committed u rows with the frozen rule: both classes, every step and every gap of §82.3 agree. All rungs passed, all twelve ladder runs are valid.

| Speed | Class | Steps ε₁ / ε₂, α 5 | Gap to the quads on R/16 / R/32 / R/64, α 5 | Gap on R/64, α 1.25 |
|---|---|---|---|---|
| 600 m/s (decides) | **right answer** | 0.067 / 0.033 | 0.119 / 0.049 / **0.017** | 0.016 |
| 800 m/s | **right answer** | 0.044 / 0.025 | 0.078 / 0.033 / **0.015** | 0.015 |

**Outcome row: "right answer".** With the assumed strength law the particle code carries the settled flow. Next by the row: the slice with heat, then a sphere in 3D. Peter decides.

**Modeller's reading, post hoc, changes no verdict:**

- **The hourglass spring stopped mattering:** four times weaker, it changes u on R/64 by 0.2 %. In §78 (R/64, 600 m/s, softening off) the same change moved u by 12 %.
- **Settled, but not confirmed:** three meshes only, ε₂ 0.025–0.035. The gap falls by a factor of 2–3 per refinement, towards the quads.
- **The bond inputs lag behind u.** Stretch and slip are within 2–5 % of the quads on R/64, but by the rule used for u the stretch would miss 0.05 in three of four ladders (0.053 / 0.069 / 0.041 / 0.061) and the slip in two
  (0.044 / 0.054 / 0.033 / 0.051). ε_p in the first layer is 10–14 % too high. A bond rule built on ε_p would inherit that.
- **For 3D:** R/32 is the finest sphere run so far. On the slice R/32 is 3–5 % off in u. Whether that carries over to a sphere is not shown.
- **The 200 m/s gap without the rate term stays unexplained.** This law may hide its cause.

**Prediction:** "right answer" had the highest odds (0.30) and came true; at 800 m/s 0.65, came true.
