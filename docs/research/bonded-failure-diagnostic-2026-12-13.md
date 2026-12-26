# Bonded-failure diagnostic, 2026-12-13: why does bond survival in the impact change with the mesh? (frozen)

Status: **frozen 2026-12-13 (Peter: "Freeze"), as drafted in 488a399.** Nothing below had been built, run or read at the freeze. `kind = diagnostic` (reported
only, no pass/fail, no label changes). There is no hunch and no budget slot. Basis: the bonded-impact check (§59,
"persists / any").

**What §59 left open.** Activation (A_ever) is converged and registration-free. Survival (A_end) is neither.
- At R/8 every point fails.
- At R/16 a rim annulus fails, at 0.775–0.925 R and t_fail 40–47 ns. B and J differ only there.
- At R/32 no point fails.

The rebound does not explain the trend: e(off) is larger at R/32 than at R/16. This diagnostic asks *what* drives a
rim point past δ_c and why that changes with the mesh. It reads the mechanism, not a verdict, and picks the next
numerical step.

**Scope.** These are numerical questions about the existing decks and keys only. There is no calibration, no new
physics, no comparison with measured or literature data, and no comparison with CS-20c.

## 1. What decides survival (the law, as built)

A bonded point fails once its opening δ = √(g² + |δ_t|²) reaches δ_c = 937.5 nm, where:
- g is the normal gap;
- δ_t is the tangential offset since activation.

The law is bilinear, with peak traction σ_B at d₀ = σ_B w / k_p and D → 1 at δ_c. A failed point never re-bonds. So

  A_end = A_ever − Σ w over the points whose δ reached δ_c before the end.

Three things can set whether δ reaches δ_c:
- **(a) Demand, normal:** the surfaces separate in g (springback, rebound, lift of the rim).
- **(b) Demand, tangential:** the surfaces slide after bonding (jetting and radial flow at the rim).
- **(c) Capacity:** σ_B = σ_flow(T) of the bonded material, frozen at damage onset. It sets how hard the bond resists
  (a) and (b).

There is also a representation route:
- **(d) Facet distortion:** the skins keep their topology, and the rim facets stretch by my unmeasured estimate of
  1.5–7. A stretched facet misplaces the point and its partner, so g and δ_t carry an interpolation error.

## 2. Two parts

### Part A: post-processing only (no build, no run)

Inputs: the kept run directories of C16, CJ16, C32 and CJ32 (animation frames, `facets.txt`, `skin.txt`, and
`hvi_points.bin` with `.last`). C8 is reported.

1. **Facet geometry over time.** Rebuild both skins at every frame from the particle positions and the `facets.txt` /
   `skin.txt` weights, by stable ELEMENT_ID. Compute the following per facet:
   - λ_max(t), the largest edge stretch against the reference;
   - J_A(t), the area ratio.

   First check: the rebuilt skin at frame 0 must equal the reference to 10⁻⁹ relative. If it does not, stop and ask.
2. **Per bond point** (from `.last`: facet, reference position, w, t_act, t_fail, state):
   - λ_max and J_A of its facet at t_act, at t_fail (or at the end, if it survives) and over its bonded life;
   - ε_p of the substrate particle carrying the most weight at its facet, at t_act. This is a proxy for the σ_flow
     state: T is not written, so σ_B itself is not available here.
3. **Per radial bin** (0.05 R, as §59) and run: failed and surviving weight, with the medians of the quantities above.

### Part B: output-only record extension and reruns (build, runs)

The point record holds no opening, traction or strength, so (a)–(c) cannot be read from the existing outputs.

1. **Build** (fork `cs14-bondpt`, from 5e7b24e14, output only), under the key `out.points_ext = 1`. For each point,
   `.last` gains:
   - σ_B at damage onset, and σ_B at the end or at failure;
   - δ_max, the largest opening reached, with g and |δ_t| at that moment and its time;
   - g, |δ_t| and D at the end;
   - the time of damage onset (D > 0 first).
2. **Neutrality (M1′).** On C8, compare record-ext on with record-ext off, at the run-to-run level of the bonded-impact
   amendment 3. A_ever(t), A_bond(t), t_act and t_fail must be identical per point.
3. **Reruns, in this order:**
   - C16 and CJ16: about 1.5 h each;
   - C32: about 26 h, last. Peter may cut it after the R/16 pair.

   CJ32 is not rerun. Each run row (validity as in §59) is committed before any record is read. A rerun must
   reproduce its §59 A_ever, A_end and per-point t_fail. If not, report it and stop.

## 3. Readings, fixed before any data is read

All readings are reported only. Each is stated so the data can show it wrong.

- **R-shear (b).** At R/16, more than half of the failed weight fails with |δ_t| ≥ |g| at δ_max.
- **R-normal (a).** At R/16, more than half of the failed weight fails with |g| > |δ_t|, at t_fail after the particle's
  rebound onset.
- **R-strength (c).** In the failing bins (0.775–0.925 R), the median σ_B at onset of the failed R/16 points is
  ≤ 0.8 × the median at R/32 in the same bins.
- **R-facet (d).** In the failing bins, at R/16 the median λ_max at t_fail of the failed points is ≥ 1.3 × that of
  the surviving points in the same bins. The comparison is also made across meshes, in the same bins at the same
  times.
- **R-margin.** At R/32, the median δ_max / δ_c in 0.775–0.925 R is ≥ 0.8. In that case "none fail at R/32" is near
  the threshold, not far from it.
- **R-lattice.** At R/16, compare C16 and CJ16 in the bins where φ_end differs by more than 0.1: which of δ_max, the
  shear share, σ_B and λ_max differs most (relative)? This is reported as a ranking, not a threshold.

## 4. What each outcome means for the next step (Peter decides)

| Dominant reading | What it means | Candidate next step |
|---|---|---|
| R-shear | rim points are torn by sliding after bonding; the demand is jet slip, which is edge-local and mesh-dependent | a spec on tangential demand: whether slip at the rim converges in the no-bond runs (§57.4 decks, post-processing), before any change to the law |
| R-normal | the rim lifts off in the rebound | compare the lift with the bond capacity; check σ_B·w against the local separating force |
| R-strength | the capacity inherits the unconverged edge flow stress | a spec testing σ_B taken from a converged quantity (for example one layer in, or the bulk σ_flow(T)), as a numerical choice, judged on A_end convergence |
| R-facet | the representation, not the physics, fails at the rim | skin quality: a stretch limit, or remeshing of the skin; a coupon check first |
| R-margin only | no single route; R/32 survival is marginal | any convergence test of A_end needs a margin statement; R/64 is not affordable, so the test changes |

More than one reading can hold. The table then gives several candidates, and the modeller ranks them by the share of
failed weight each explains.

## 5. What is read

- Part A: frames, skins and the point record of the four judged §59 runs. No e or A value is re-judged.
- Part B: the extended record of the reruns.
- Nothing from CS-20c, nothing measured, no held-out paper.

## 6. Prediction (modeller, before any data)

- R-shear: 0.5. Bonds form under the jet and the rim keeps flowing outward.
- R-normal: 0.25.
- R-strength (≤ 0.8): 0.3.
- R-facet (≥ 1.3): 0.3.
- R-margin (≥ 0.8 at R/32): 0.45.
- Part A frame-0 check passes: 0.9. M1′ passes: 0.85.

## 7. Cost

- Part A: a script, and minutes of compute per run.
- Part B: a small build, C8 neutrality in minutes, about 3 h for the R/16 pair, and about 26 h for C32.
- The record size at R/32: WSL A states it in the preflight against free disk.

## 8. Not in this diagnostic

- Any change to the bond law, δ_c, σ_B or the activation keys.
- New decks or meshes.
- The physical activation thresholds (the bonded-impact spec §4) and the rebound drift.

## Amendment 1 (2026-12-13; answers WSL A's preflight §P5 / e8efabb, before any frame was read or any code built)

- **Q-1, frame-0 check (Peter).** Frames hold float32 coordinates (`xyznod.F:49–62`), so the check has two parts:
  1. the skin rebuilt from the deck's float64 positions equals the engine's reference point positions in `.last` to
     10⁻⁹ R;
  2. the frame-0 rebuild lies within the float32 bound 2⁻²⁴·Σ|w|·max|x| per vertex.
- **Q-2, which ε_p (modeller).** Take it per point: the particle carrying the most weight at the point itself. Where
  the weights tie, as at the centroid point, take the mean ε_p of the tied particles.
- **Q-3, δ_max (modeller).** δ_max is the law's κ, the running maximum of the opening, which grows only while g > 0.
  This is the quantity that reaches δ_c at failure, and R-margin, R-shear, R-normal and R-lattice read it. The record
  also carries the all-cycle maximum of √(g² + |δ_t|²), compression included, with its g, |δ_t| and time; this is
  reported only. Reason: §35 showed sliding under compression. The two maxima side by side show whether slip under
  compression builds up offset that later counts once the gap opens.
- **Q-4, rebound onset (modeller).** The first time-history record at which the particle's z-momentum is ≥ 0.
- **Correction to §1.** The facet law's onset opening is d₀ = σ_B / k_p, where k_p is a stiffness per area
  (`hvi_facet.F90:498–500, 515`). Point weight does not enter. Since d₀ ≪ δ_c (sub-nm against 937.5 nm), the law
  softens almost linearly from σ_B to zero over δ_c. So D > 0 starts at almost any opening, and the "σ_B at damage
  onset" is in practice σ_B at the first opening.
- **WSL A's readings 1–6 of §P5 are adopted as written:**
  1. "at t" means the nearest frame;
  2. bin medians are unweighted, on the reference radius;
  3. R-facet across meshes is read at the median t_fail frame per bin;
  4. R-strength at R/32 uses only points with D > 0 (undefined if there are none);
  5. R-lattice uses relative differences of bin medians, and the shear share is a weight fraction;
  6. a tie |δ_t| = |g| counts as shear.

## Results (2026-12-13, cloud, from WSL A's rows; §60, engine 2bcd9546b; C32 held by Peter)

Recomputed by the modeller from `bonded_failure_points_b.csv` and `_readings.csv`; it agrees with WSL A. Both checks
pass. The reruns C16 and CJ16 reproduce §59 exactly, per point.

| Reading | C16 | CJ16 | Prediction |
|---|---|---|---|
| R-shear (failed weight in shear at δ_max) | **1.0** (min \|δ_t\|/\|g\| 3.2) | **1.0** (2.6) | 0.5: right |
| R-normal | 0.0 | 0.0 | 0.25: right that it fails |
| R-strength | undefined (C32 not rerun); σ_B onset 333 MPa | 333 MPa | — |
| R-facet (failed / surviving λ_max) | 0.990 | 1.012 | 0.3: right that it fails |
| R-margin at R/32 | undefined | undefined | — |
| R-lattice, first-ranked quantity | δ_max/δ_c (3.5–3.9 % relative) | | — |

**What fails, and how:**
- **Mode and timing.** Every failed R/16 point fails in tangential opening after the particle's rebound onset
  (23.67 ns), between 35 and 47 ns. At failure the median |δ_t| is 0.97 δ_c and g is 0.22–0.24 δ_c.
- **Not facet stretch.** The rim facets stretch more at R/32 (1.27–1.45) than at R/16 (1.23–1.33), and nothing fails
  at R/32.
- **No hidden slip under compression.** The all-cycle maximum equals κ at every R/16 point.
- **Strength does not separate the lattices.** σ_B differs by ≤ 0.2 % between B and J.

**How to read D_end (modeller).** WSL A reports a median D_end of 0.9997 for the survivors. That does not mean they
are broken. With d₀ ≪ δ_c, D is close to 1 at any opening. The traction a surviving point still carries is
(1 − δ_max/δ_c) σ_B:
- in the rim bins 15–18 at R/16, the surviving medians of δ_max/δ_c are 0.92–0.995, so 0.5–8 % of σ_B remains;
- over all survivors the median is 0.76, so about 24 % of σ_B remains.

**Modeller's reading** (it does not change the label):
1. **The rim fails by sliding during the rebound.** Points bond at about 11.8 ns. After the rebound starts, the rim
   slides by about 1 µm tangentially, the size of δ_c (937.5 nm at the 30× rung), while the gap stays at about
   0.2 δ_c.
2. **A_end at the rim is a threshold outcome.** The tangential demand sits at δ_c across the whole rim annulus. Failed
   points reach it, and the survivors stop at 0.92–0.995 of it. A few percent of change in the demand flips points
   between failed and bonded.
3. **The continuous quantity behind it is nearly lattice-free.** The R/16 lattices differ by 3.5–3.9 % in the bin
   medians of δ_max, and that is enough to move φ_end by more than 0.1 in two bins and r_out by 0.2 R. The §59
   "persists" verdict comes from a threshold amplifying a small difference in a continuous field. It is not a large
   registration error in the bond representation.
4. **Consequence for any convergence test of bonding at this rung.** Judge the demand field (δ_t or δ_max per radius)
   rather than the bonded area, or state a margin. As read, A_end cannot converge where the demand sits at δ_c.
5. **Why R/32 does not fail is open.**
   - The demand may fall below δ_c, or σ_B may be higher: ε_p at activation is 1.48–1.78 against 1.08–1.41 at R/16.
   - The answer needs C32. Its δ_max is uncensored there, since no point fails.
   - The R/16 failed points are censored at δ_c, so an R/16 → R/32 comparison of demand is one-sided unless a run
     without bond failure is added.
