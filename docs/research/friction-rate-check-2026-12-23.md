# Friction and rate check on the 2D mesh, 2026-12-23: does the edge flow settle once missing physics is added? (frozen)

Status: **Frozen 2026-12-23 (Peter: "Freeze the 2D check"), as drafted in 1005a6a; amendments 1 to 3 and the result at the end.** Nothing had been run at the freeze. `kind = check`. No hunch, no budget slot, no bond anywhere in it.
Origin: Gemini's routes 3 and 9 and Astra's second suspect, the moving edge (scout/bond-triage-2026-12-22.md, section 11). Asked for by
Peter, 2026-12-23: "Draft the 2D check".

## In plain words

- **Problem:** the outward flow of the substrate surface does not settle when the mesh is refined. It fails in our particle code and,
  from 300 m/s on, also on a plain 2D mesh that has no spring. So the *problem itself* may be ill-behaved.
- **Idea:** two pieces of physics are missing that would both resist this flow. The surfaces slide without friction, and the aluminium
  hardly gets stronger when it is deformed faster. Add each, then both, on the 2D mesh, and see whether the flow settles.
- **Answer it gives:** which of the two, if any, makes the flow settle, and up to which speed.
- **What it cannot do:** explain the 44–74 % gap between the two codes at 200 m/s. Both had the same physics there.

## 1. Two findings from drafting

**1. The solver's own 2D friction is faulty, so friction needs a small repair.** My earlier "needs no build" was wrong.
- In `i3for2.F` the stored contact position runs from −1 to 1 within one segment. When the node moves on to the next segment, the new
  position is compared with the old one as if it were the same segment.
- Emulated for a steadily sliding node (`scripts/friction2d_check.py`): friction pushes the **wrong way in about half of the steps**, and
  its mean is −0.09 of the correct value.
- Read in source and emulated, **not yet confirmed in a run**; rung K3 does that. The 3D contacts use other routines and are not touched.

**2. The rate term must be smoothed over 0.1 ns.** Without it, a 1D shear layer with the same stress update gives a stress 14–21 % too low and
noisy at D = 10⁷ s⁻¹; with it, the exact value on four meshes (`scripts/rate_layer_check.py`). 0.01 ns is too short (blows up on the finest).
The same test shows what is at stake: without a rate term the whole motion collects in the last cell on every mesh, with it the
velocity profile no longer depends on the mesh.

## 2. Cases

The quads of §78 unchanged: half cylinder R = 10 µm on a 3.5R × 3R block, plane strain, `Isolid = 17`, TYPE5 both ways, thermal softening off.

| Case | Friction | Rate resistance |
|---|---|---|
| **N** now (control) | none | none |
| **F** friction | sticking: μ = 10, so the metal shears before the contact slips | none |
| **D** rate | none | σ_y = k (A + B ε_pⁿ)(1 + ε̇/D), D = 10⁷ s⁻¹ |
| **FD** both | as F | as D |

- **Material law:** all four cases use LAW44 (Cowper–Symonds, exponent 1) in place of LAW4, so that they differ only in the two additions.
  The card's small rate term is replaced by a constant factor of 1.016 (its value at 10⁷ s⁻¹). Pressure is linear with K = 77.8 GPa, against
  76.0 GPa in the present equation of state.
- **Smoothing:** `Fcut` = 1.592·10⁹ Hz (time constant 0.1 ns), strain-rate option 2 (total rate).
- **Why D = 10⁷ s⁻¹:** the measured hardness of pure aluminium grows by a factor of 2–4 from 10⁴ to 10⁷ s⁻¹ (triage section 10). D = 10⁷ gives a
  factor of 2 there, the low end. **Above about 3·10⁷ s⁻¹ there are no data.** At the contact edge the law extrapolates, probably too
  strongly, because the measured hardness flattens above 360 m/s. So D is a bracket, not a calibration.
- **Factor k keeps the average strength.** Otherwise case D would simply be a harder metal with a smaller crater. k is set once, on R/32 at
  400 m/s, so that D rebounds within 1 % of N's rebound time. The same k is used everywhere. k is fixed before any u is read.
- **Both additions are deliberately strong.** If even these do not help, weaker and more realistic values will not either.

## 3. Runs

| Stage | Runs | Meshes | Time (estimated from §78's rows) |
|---|---|---|---|
| Rungs and control | N at 200, 300, 400 m/s; coupons | R/32, R/64, R/128 | under 1 h |
| **A** | F, D, FD at 300 and 400 m/s | R/32, R/64, R/128 | R/128 about 15 min each; under 1 h, four at a time |
| **B** | every case and speed that settles in A, and N at 200 m/s | R/256 | about 2 h each |
| **C** | cases confirmed at 400 m/s, and N, now at 600 m/s | R/32–R/128, then R/256 | as above |

End time 45 ns; doubled if there is no rebound by then. Frames every 1/3 ns. **In all less than a day of machine time**, plus the repair and
the coupons. The rate cases may need smaller time steps; then longer.

## 4. Rungs (all must pass; a failure stops the work)

| Rung | Test | Limit |
|---|---|---|
| K1 rate law | one element, plane-strain shear at 10⁶, 10⁷, 10⁸ s⁻¹: stress against the formula | 1 % |
| K2 smoothing | D on R/64, 400 m/s, with 0.1 and 0.2 ns: ε(u) | 0.02 |
| K3 friction | block pressed on a longer block, μ = 0.2. *Sliding* over at least 5 segments: tangential/normal force = μ, never the wrong way. *Below the limit:* no lasting slip. *After lift-off:* force zero. The same slide with the unrepaired build is run too and should fail | 2 % |
| K4 repair is neutral | Q64-200 with μ = 0, both builds: result files identical | identical |
| **K5 known answer** | the class rule of section 5 on N: settles at 200 m/s, does **not** settle at 300 m/s, as §78 found with LAW4 | both right |

**The repair (F and FD only):** slip is measured from the last contact point, held on its old segment in current coordinates, as the 3D
routine does. The stored force and point are also updated while sliding, and reset on separation. New fork branch; nothing else changes.

If K3 fails, D goes ahead alone and F and FD wait for Peter.

## 5. Quantity and rule

**u(b):** x displacement of the substrate surface at the run's own rebound time, in bins of 0.05 R, bins 0–18, as §78.
**ε(a, b)** = Σ|u_a − u_b| / Σ|u_b|, b the finer mesh. ε₁ = ε(R/32, R/64), ε₂ = ε(R/64, R/128), ε₃ = ε(R/128, R/256).

| Verdict per case and speed (first that applies) | Rule |
|---|---|
| **breaks** | a run stops early or does not rebound |
| **suppressed** | largest u on R/64 below half of N's at the same speed: the flow is gone, not settled. If N itself breaks there (likely at 600 m/s): reported only |
| **settles** | ε₂ ≤ 0.05 and ε₂ ≤ 0.8 ε₁ (the ratio is waived if both are ≤ 0.02) |
| **does not settle** | anything else |

**Confirmed** = settles, and ε₃ ≤ 0.05 and ε₃ ≤ ε₂. Settling without confirmation counts as "does not settle" for the outcome.
**Values §78 already gives (LAW4):** ε₁ / ε₂ = 0.056 / 0.039 at 100 m/s and 0.059 / 0.038 at 200 (settles), 0.069 / 0.110 at 300 (does not); R/128 breaks
at 400. So the rule separates the cases we know.

**How it could pass trivially:** the flow vanishes ("suppressed" catches it); the metal is simply harder (k); large bins hide a sharp edge
(reported: bins 0–14 and the largest single-bin change). **How it could fail for unrelated reasons:** the mesh tangles ("breaks" is kept
apart from "does not settle"); the smoothing time (K2).

## 6. Reported, not judged

- **What a bond would need:** stretch of the surface next to the contact edge, slip between the surfaces, ε_p in the top element row; each with
  its own ε₁ and ε₂. A settled u does not guarantee that these settle.
- **Depth profile of the existing 200 m/s quads** against the slice (the open first step of the diagnosis). Reading only.
- N at 400 m/s: which element fails first on R/128, and where.
- If F or FD is confirmed: the same case with μ = 0.3 at that speed, R/32–R/128.
- Rebound time, indentation, contact half-width, energies, smallest time step, elastic slip in the sticking contact.

## 7. Outcome (Peter decides)

| Result | Reading | Next question |
|---|---|---|
| D or FD confirmed at 400 m/s or above | rate resistance makes the edge flow well-behaved | does it still with a defensible value, and does the slice follow? |
| only F confirmed at 400 m/s or above | the free sliding was the problem | which friction is defensible before a bond forms? |
| confirmed at 300 m/s only | the additions shift the limit but do not remove it | tables to Peter; no build |
| nothing confirmed, runs complete | even strong additions do not settle the flow, on a second method | **my advice would be to stop resolving the bond directly** and use the reduced model |
| nothing confirmed, mostly "breaks" | the mesh fails, not necessarily the physics | tables to Peter; no conclusion on the physics |

A good result is **not** a converged bond. It says that the flow which feeds the bond can settle in 2D.

## 8. Self-attack

- **The quads are one method.** They distort strongly at the edge, and their own failure can look like missing physics. "Breaks" is separated for
  that reason, but a distorted mesh can also shift u without stopping.
- **A strong rate term smooths any flow.** Settling with D = 10⁷ is likely in principle: it brings in a length V/D of 40 µm at 400 m/s, larger than the
  particle. The open point is a realistic value at the edge, for which there are no data.
- **Sticking friction moves the shear into the first element row.** u may settle while the strain there does not; hence section 6.
- **k is one number.** It keeps the average strength at 400 m/s only; at 300 m/s D is slightly softer, at 600 m/s slightly harder.
- **Thermal softening is off,** as in §78. With it on, strain may collect again.
- **400 m/s is below the speed at which aluminium bonds.** Hence stage C.
- **A cylinder is not a sphere,** as in §78.

## 9. Prediction (modeller, before any run)

Confirmed at 300 m/s: F 0.30, D 0.50, FD 0.50. Confirmed at 400 m/s: F 0.15, D 0.30, FD 0.30; at least one of the three 0.35.
Nothing confirmed with complete runs 0.30, mostly "breaks" 0.20, 300 m/s only 0.15. K3's unrepaired run fails: 0.9.

## 10. Facts and relatives

- **Facts checked in source (fork cs14-bondpt 7cc9a0df):** TYPE5 in 2D goes through `INTVO2` and `I3FOR2`; Coulomb friction only (`Ifric` models are not
  read there); LAW44's rate term, `Fcut` and total-rate option; quads' run times, u and stops from `thin_slice_runs.csv` and `thin_slice_u.csv`.
- **Never read or used before; check the output first:** friction in any impact; LAW44; `Fcut`; LAW44 with `Isolid = 17` in plane strain;
  plane-strain quads on R/256.
- **Closest relatives:** §78 (these quads), §8 and §25 (quads tangle at 600 m/s), §48 and §63 (softening off), the closed
  material-length route (DECISIONS 2026-12-02), DECISIONS 2026-11-22 (friction before bonding left open). Friction and strong rate hardening are listed as untried ideas in
  built-inventory-2026-12-18.md.
- Blind rules hold: simulation output and the open strength papers only; nothing from `~/.schemeforge/`; CS-20c stays sealed.

## 11. Who computes

WSL A, after the freeze:
1. **Preflight**, committed before any run: decks for the four cases, the repair, the class code with K5's limits, one starter run per deck type,
   section 10's unknown points. A failure is a question to the modeller, not a workaround.
2. Rungs K1–K5 and k. **Stop and report.**
3. Stage A: run rows committed before any u is read. Then B, then C, without a further stop.
4. Verdicts with committed scripts, reported items, write-up as §79 (deviations first).

## Amendment 1 (2026-12-23, modeller; questions from WSL A at §79.6, df88a9f)

State of knowledge: K1, K3, K4 and K5 have run, and the u of N at 200–400 m/s is known. **No impact with friction or a rate term exists.** Items 1
and 2 change or accept rungs after their results were seen; that is their weakness, and the write-up says so.

1. **Rate option (Q1): (a), option 3, the von Mises rate,** in every D and FD deck and in K1. The spec's "option 2 (total rate)" was my mistake: the
   stability test and the meaning of D both use γ̇/√3 in shear.
   - Checked in source: `sigeps44.F` passes option − 2 to `mstrain_rate.F`. Option 2 is √(ε̇:ε̇) and counts volume change; option 3 is the
     deviatoric rate and gives γ̇/√3. The filter works the same way in both.
   - The limit (1 %) and WSL A's reading R1 stay as fixed before the runs. K1 is judged again on the new build of item 4.
   - N and F have no rate term, so the option does not touch them.
2. **K3 (Q2): (a), accepted** on the prescribed-motion case. The elastic shortfall (2.9 % backward) stays in the write-up as a rung part not met.
   - Why: every part with a known answer passes to 0.2 %, no record points the wrong way, and inside the elastic block the nodes read 0.198–0.200. The
     shortfall sits where a node keeps losing contact.
   - What it means in an impact: friction needs some slip to build up. Own estimate for sticking at the metal's shear strength (0.23 GPa; contact
     stiffness 0.2 K, friction a tenth of it, two contacts): **about 0.07 h**, i.e. 0.0012 R on R/64, against a flow of 0.12–0.28 R. Small, and it halves with
     the mesh.
   - **New check, reported:** the largest elastic slip (stored friction force / friction stiffness) on R/64 and R/128 at rebound. If it exceeds 10 % of
     the largest u, "surfaces stick" is not true for that case, and the write-up says so beside its verdict. In FD the edge may be much stronger than 0.23 GPa.
3. **Order (Q3): confirmed.** k before K2, from rebound times only, committed before any u of D.
4. **Plastic strain (Q4): (a).** LAW44 is excluded from the user-variable branch in `dfuncc.F`, so the writer takes the stored plastic strain, as
   for LAW4. Output only, same fork branch, new commit. Three checks before any D, F or FD impact:
   - K4 repeated: all result files identical, as before.
   - K1's coupons (option 3): written ε_p within 1 % of the prescribed one.
   - The valid N runs repeated on the new build, for their ε_p: **u identical to the committed rows.** If not, stop and ask.
5. **"Suppressed" made precise:** the comparison uses N on R/64. N64-400 is complete (largest u 0.282 R), so the rule applies at 400 m/s although N breaks
   on R/128 there.
6. **No further stop if everything passes.** Order: item 4 with its checks and K1 → k → K2 → stage A → B → C. If K1, K2, a check of item 4 or the
   search for k fails: stop and ask.
7. **Accepted:** the deviations of §79.1, including K5 after K1's failure. The task text asked for it, and K5 uses neither friction nor a rate term.

**Unchanged:** cases, D, speeds, meshes, all limits, the verdict rule, the outcome table, the prediction.

## Amendment 2 (2026-12-23, modeller; questions from WSL A at §79.12, 16b99b5)

State of knowledge: k 0.855, the K2 pair and the comparison of D64-400 with N64-400 (§79.10, §79.11) are known. No F or FD impact, no D at 300 m/s,
no ε₁ or ε₂ of any D case exists. This amendment changes how the rate term is computed after K2 failed; that is its weakness.

**In short: the smoothed rate term itself is the problem, not the smoothing time.** My 1D test had used a shear strength of 100 MPa, about half the real
one. At the real strength the same update is unstable.

| Strength (von Mises), D = 10⁷ s⁻¹ | Filter 0.05 ns | 0.1 ns | 0.2 ns | 0.4 ns | Implicit, no filter |
|---|---|---|---|---|---|
| 173 MPa (my first test) | 5–15 × too high | exact | exact | exact | exact |
| 300 MPa | 8–14 × | **7–12 ×** | exact | exact | exact |
| 360 MPa | 8–12 × | **8–12 ×** | exact to 5 × | exact | exact |
| 430 MPa | 8–11 × | **8–10 ×** | 4–8 × | exact | exact |

(mean stress / exact; `scripts/rate_layer_check.py`, two meshes and two time steps.)

- The limit is set by σ_s / (3 D t_f G): stable up to about 2, unstable from about 2.5. **A smaller time step does not help.** D's card gives 3.3–5.4 at 0.1 ns and
  1.6–2.7 at 0.2 ns (plastic strain 0.01–1).
- K1 cannot see this: it prescribes the motion of every node.
- **Not shown:** that D64-400 was in fact unstable. A crater of nearly normal depth and k = 0.855 speak against a stress many times too high everywhere;
  near the edge it is possible. Until this is settled, k, K2 and §79.11 say nothing about physics, and no verdict may use them.

**Answers**

1. **K2 (Q1): none of the three.** 0.05 ns would be further into the unstable range. The filter goes, and the rate term is solved together with the stress:
   - Rate = **plastic** strain rate of the step, Δε_p/Δt. Find Δε_p ≥ 0 from σ_trial − 3G Δε_p = (σ_s + H Δε_p)(1 + Δε_p/(D Δt)), with σ_s = k(A + B ε_pⁿ) and its slope H
     at the start of the step (at ε_p = 0 as the routine does now); positive root of the quadratic. Scale the deviator to the result.
   - In `sigeps44.F`, new commit on `cs24-fric2d`. It acts only if a rate term is present, the exponent is 1 and no smoothing is set. All other cards keep the old path.
   - The meaning of D does not change: in steady plastic flow the plastic rate is the von Mises rate.
2. **Checks before any new D or FD impact:**

   | Check | Test | Limit |
   |---|---|---|
   | K1 again | the three coupons | 1 % |
   | **K6 column (new)** | one column of 64 quads, 5 µm high, vertical motion blocked on all nodes, bottom fixed, top driven to 200 m/s in 1 ns; A = 360 MPa, B = 0, D = 10⁷. Mean shear stress and velocity profile over 8–12 ns against the exact steady state | 2 % |
   | K6, old update | the same with the 0.1 ns filter: does the solver show the instability? | reported |
   | **K2 replaced** | D on R/64, 400 m/s, time-step factor 0.9 against 0.45: ε(u) | 0.02 |
   | K4 again; N64-300 again | result files identical; u identical | identical |

   Order: K1, K6, K4, N64-300 → k anew (same rule, from rebound times only) → K2. Also reported: ε(u) of the new D64-400 against the old one.
3. **D at 400 m/s (Q2): (a), D stays 10⁷ s⁻¹.** Whether it is suppressed has to be read again with the repaired update. No flattening law now.
4. **F (Q3): yes, start now,** all six stage A runs, on the present build 03dcdeae0. F uses nothing that is open here. If F settles, its stage B run may follow.
5. **A gap in section 7: "suppressed" had no row.** Added:

   | Result | Reading | Next question |
   |---|---|---|
   | D and FD only "suppressed" (or suppressed at one speed and not settled at the other) | this rate term is too strong to answer the question. It is **not** evidence that rate resistance fails | does the flow settle at a weaker, better supported rate term that lets it exist? |

   The row "nothing confirmed, runs complete" and its advice to stop apply only if D or FD runs complete **without** being suppressed at 300 or 400 m/s. For suppressed cases ε₁ and ε₂
   are reported all the same.
6. **No further stop if all checks pass:** then stage A for D and FD, then B and C as before. If a check fails: stop and ask.

**Unchanged:** cases, D, speeds, meshes, verdict rule, prediction. Section 2's smoothing line and section 4's K2 are replaced by items 1 and 2.

## Amendment 3 (2026-12-23, modeller; question from WSL A on K1, rows in cc97751)

State of knowledge: with the implicit update K6 (−0.24 %), K4 and N64-300 pass; K1 passes at 10⁶ and 10⁷ s⁻¹ and misses its limit at 10⁸ (−4.97 %). No k and no
D or FD impact exists on the new build. K1 is changed after its result was seen; that is its weakness.

1. **(a): K1 is judged against the exact solution of amendment 2's law** under the prescribed shear, limit 1 % unchanged, at all three rates. K1 then passes: the largest
   deviation is 0.14 %.
   - **The mistake is mine.** Amendment 2 changed the law to the plastic rate but kept a formula with the total rate. I called the two equal "in steady plastic flow";
     at 10⁸ s⁻¹ and a shear of 0.3 the flow is not steady yet, because the elastic strain is still growing.
   - Checked independently of the solver and of WSL A's script (`scripts/rate_point_check.py`, forward in time instead of their bisection): the exact law lies 0.03 / 0.29 / 4.86 %
     below the old formula, plastic / total rate at least 0.943. WSL A finds 4.83 % and 0.943.
   - The repair in `sigeps44.F` (e3cc7d106) was read: it is the quadratic of amendment 2 item 1 with its positive root.
2. **(b) is not needed:** a larger shear would only make the flow steadier. The exact solution tests the update directly, including the build-up.
3. **K6 with the old filter confirms the instability in the solver itself:** mean stress 6.5 times the exact value. The first D results stay void.
4. **Go on:** k → new K2 → stage A for D and FD → B → C, without a further stop if K2 and k pass, as amendment 2 item 6.

**Unchanged:** everything else.

## Result (2026-12-23, modeller; §79 at 66780ef)

Recomputed from the committed u rows: every ε, share and verdict of §79.16 agrees, including N at 200 m/s confirmed on R/256 (0.023).

| Speed | N | F | D | FD |
|---|---|---|---|---|
| 200 m/s | settles, confirmed | – | – | – |
| 300 m/s | does not settle | does not settle | suppressed | suppressed |
| 400 m/s | breaks | does not settle | suppressed | suppressed |
| 600 m/s | breaks | – | – | – |

**Outcome row: "only suppressed" (amendment 2 item 5).** Friction alone is not the cure. Rate resistance is unanswered; the row that advises stopping does not apply.

**Modeller's reading, post hoc, changes no verdict:** the D cases do not settle merely because little flow is left.

| Case | Mean flow on R/128, R | Mean change R/32 → R/64, R | R/64 → R/128, R | ε₂ |
|---|---|---|---|---|
| N at 200 m/s | 0.020 | 0.00125 | 0.00079 | 0.039 |
| **D at 400 m/s** | **0.051** | 0.00043 | **0.00024** | **0.005** |
| N at 300 m/s | 0.075 | 0.0056 | 0.0078 | 0.105 |

- D at 400 m/s has 2.5 times the flow of N at 200 m/s and changes a third as much in absolute terms. Surface stretch and slip settle too (ε₂ 0.01 each); ε_p in the top row nearly (0.06).
- **"Suppressed" compares with N,** and N has almost no rate resistance, against the measurements (triage section 10). A small share of N's flow can therefore also mean that N flows
  too much. This check cannot tell which.
- **Against it:** section 8 expected that a strong rate term smooths any flow. The largest flow of D is 0.070 R; N stops settling somewhere between 0.026 and 0.12 R (maxima on
  R/64). So D has not been shown to settle where the flow is as large as at N's failure.
- **"Weaker" is not automatically "better supported":** D = 10⁷ s⁻¹ already sits at the low end of the measured rise at 10⁷ s⁻¹. What lacks support is the linear growth above 3·10⁷ s⁻¹.

**My prediction** (0.30–0.50 for D and FD) did not come true, and it had no entry for "suppressed".
