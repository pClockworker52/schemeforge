# α·s collapse check, 2026-12-14: does the substrate surface flow depend on α and s only through α·s? (frozen)

Status: **frozen 2026-12-14 (Peter: "Freeze"), as drafted in c625f2f.** No C value had been computed at the freeze. `kind = check`, zero compute: existing rows
only, no run, no build, no hunch, no budget slot.

## Why

The hourglass reading (`hourglass-reading-2026-12-14.md`) found that on our LAW4 decks the hourglass spring keeps
Young's modulus in the plastic layer. The modeller's hypothesis is that the spring acts like an extra stress of about
α E e, with e ≈ |∇F| s for a smooth field. If that is what sets the substrate surface flow, then **α and s should
enter only as the product α·s**, and refining the mesh should act like lowering α.

This check tests that on rows that already exist. It **kills** the hypothesis cheaply if the collapse fails. If the
collapse holds, the hypothesis survives a test it could have failed, and the next question is the LAW4 yield-stress
switch, which needs a build.

It decides nothing about bonding or physics, and nothing against measured data (no CS-20c, no unbonded-centre
radius).

## What the modeller has already seen (stated before the freeze)

This is not a blind test. These values are in the §61, §62 and §63 write-ups and were read there:
- **u_r/R of the substrate surface at t_rb, bin 12 (0.625 R):** B8 0.197, B16 (M0) 0.309, B32 0.419; V4a (α 2)
  0.431, V4b (α 10) 0.220.
- **u_r/R, bin 18:** M0 0.269, V4a 0.346, V4b 0.203, and Δ_ref 0.070.
- **Aggregates:** §63's T for V4a is +1.139 and for V4b −0.886, against one R/16 → R/32 step. So in aggregate, V4a
  lies slightly beyond B32.
- **Depth:** half-depths (§62: 4.4–6.2 finer spacings; §63 V4a: 4.05 s).
- **e(off):** M0 0.064, V4a 0.083, V4b 0.054 (§63), and on the pair law 0.094 / 0.065 / 0.057 at R/8 / R/16 / R/32
  (§30).

**Not seen:** the per-bin comparison of V4b with B8 or of V4a with B32 outside bins 12 and 18, and any C value below.
The prediction in §6 is informed by what was seen and says so.

**Already evident and outside the hypothesis:** the rebound energy does **not** follow α·s. Lowering α raises e(off)
(0.064 → 0.083), while refinement lowers it. The hypothesis is about the substrate surface flow only. The rebound drift
needs another cause.

## 1. Rows used (all committed)

- `interface_kinematics_ur_rb.csv` (§61, γ = 0.2): u_r/R of substrate point X at each run's own t_rb, per bin, for
  **B8, B16 and B32**.
- `substrate_sens_bins.csv` (§63): u_X/R at t_rb per bin for **M0 (α 5), V4a (α 2) and V4b (α 10)**, all at R/16 on
  the B lattice, with B16's weights W_B16_um2.

M0 equals §61's B16 to 0.0 R (§63.4). It stands for R/16 at α = 5 in both pairs.

## 2. Pairs and quantities

α·s, with s in units of R:

| Pair | Run a | Run b | α·s of a | α·s of b | Reference step Δ |
|---|---|---|---|---|---|
| **P1** | V4b (R/16, α 10) | B8 (R/8, α 5) | 0.625 | 0.625 | Δ₁ = B16 − B8 |
| **P2** | R/16 at α = 2.5 (interpolated) | B32 (R/32, α 5) | 0.156 | 0.156 | Δ₂ = B32 − B16 |

- **Interpolation for P2:** u₁₆(α 2.5) = u_V4a + (u_M0 − u_V4a) · ln(2.5/2) / ln(5/2), per bin, linear in ln α between
  the two R/16 runs that bracket it. The raw comparison V4a against B32 (α·s 0.125 against 0.156) is reported.
- **Bins:** bins 0–18 where both runs and the step have a value. A pair with fewer than 15 such bins is undefined.
- **Weights:** W from B16 (`W_B16_um2`), as §63.

**Collapse residual:**

  C = Σ_b W |u_a(b) − u_b(b)| / Σ_b W |Δ(b)|.

C = 0 is a perfect collapse. C = 1 means the pair disagrees by as much as the refinement step the hypothesis claims
to explain.

**Signed residual** (reported): C_s = Σ W (u_a − u_b) sgn Δ / Σ W |Δ|. Positive means run a lies beyond run b in the
refinement direction.

**Floor** (reported): §63's lattice floor S_lat = 0.0016. No J run exists at α ≠ 5.

## 3. Judged

Per pair: **C ≤ 0.25 collapses; C > 0.5 fails; in between, partial.**

| P1 | P2 | Verdict |
|---|---|---|
| collapses | collapses | **holds**: α·s carries the surface-flow step at both ends |
| fails (either pair) | any | **killed**: the surface flow does not depend on α and s through α·s |
| other | other | **partial** |

The thresholds are looser than the convergence classes, because α·s scaling is a leading-order argument and the mesh
changes other errors too.

## 4. Reported only

- C and C_s per pair, and the raw V4a–B32 comparison.
- Per-bin values, u_a − u_b, and Δ.
- The interpolation's leverage: the size of (u_M0 − u_V4a) · ln(1.25)/ln(2.5) per bin.

## 5. Outcome rule (names the next question)

| Verdict | Meaning | Next question (Peter decides) |
|---|---|---|
| holds | refinement acts on the surface flow like lowering α | does a yield-stress hourglass modulus for LAW4 (key-gated) remove the α sensitivity, and does the surface flow then converge from R/16 to R/32? |
| partial | α·s carries part of the step, or holds at one end only | the same switch test, read as partial evidence; or the V1 skin route |
| killed | the hourglass is a sensitivity, not the refinement mechanism | the V1 skin route at R/32, or the free-surface kernel truncation (source reading) |

## 6. Prediction (modeller; informed by the values listed above)

- **Holds 0.45, partial 0.35, killed 0.2.**
- P1 is the less certain pair: R/8 has other large errors (§59: every bond fails there).

## 7. How this check could mislead (self-attack)

**Could pass trivially:**
- Bins where u hardly varies (near the centre) contribute little to either sum, so C is dominated by bins 6–18,
  which is where the step is.
- The ln α interpolation in P2 could absorb a mismatch. The raw V4a–B32 value and the interpolation leverage are
  reported to show this.
- The modeller has seen bins 12 and 18. The verdict rests on all bins, but agreement there was partly visible.

**Could fail for unrelated reasons:**
- R/8 carries other discretisation errors: contact at the pole (§61: the engine applies no force there at R/8–R/16)
  and only 2 particles in some bins. So P1 can fail without hurting the hypothesis at R/16–R/32. The table counts a
  P1 failure as a kill anyway, because the hypothesis claims the scaling, not only its fine end.
- t_rb differs between runs (one frame). §63 showed this changes S by at most 0.012.

## 8. Who computes

WSL A, with a short script committed before any C is computed. The rows go to
`docs/research/opencourant/results/alpha_s_collapse_{bins,verdict}.csv`, the write-up to §64, and the modeller
recomputes. The computation takes minutes.

## 9. Not in this check

- The LAW4 switch build.
- R/32 runs at other α.
- Depth-profile collapse: the depth rows exist only for V4a and for the B refinement pairs, at different reference
  layers.
- e(off), which does not follow α·s (see above).

## Results (§64, WSL A; merged and recomputed by the modeller 2026-12-14)

Rows `alpha_s_collapse_{bins,verdict}.csv` (f4750cd), script `as_check.py` 207f36d5f. The modeller recomputed C,
C_s and the leverage from the input rows; all match.

| Pair | C | C_s | Class |
|---|---|---|---|
| P1: R/16 α 10 against R/8 α 5 | 0.199 | +0.199 | collapses |
| P2: R/16 α 2.5 (interpolated) against R/32 α 5 | 0.158 | −0.138 | collapses |
| raw: R/16 α 2 against R/32 α 5 (reported) | 0.139 | +0.139 | – |

**Verdict: holds** (§5 row "holds"). The prediction (holds 0.45) hit. It was not blind (see above).

**Modeller's notes:**
- **P1's residual is one-sided:** R/16 at α 10 lies beyond R/8 at α 5 in 18 of 19 bins. So α·s carries about
  four fifths of the coarse step, not all of it.
- **The interpolation moves u more than either residual** (leverage 0.277). The result does not depend on it,
  because the raw α 2 comparison is also below 0.25, and B32 lies between R/16 at α 2 and at α 2.5 in aggregate.
- **No sign of convergence in α·s:** each halving of α·s adds about the same amount (bin 12: +0.11 R per step at
  both ends). The α·s → 0 limit is not reachable with E in the spring, because α = 0 leaves the zero-energy modes
  unstopped.
- **The collapse shows the scaling, not the mechanism.** Whether the Young's-modulus spring is the culprit is the
  switch test's question.
