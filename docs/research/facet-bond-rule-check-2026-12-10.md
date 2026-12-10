# Facet bond-rule check, 2026-12-10: does a material-point activation rule bond the whole area when contact spreads? (frozen)

Status: **frozen 2026-12-10 (Peter: "Freeze"), as drafted in aeaedf6.** Nothing below had been built or run at the freeze. `kind = check` with a build
extension; no hunch, no budget slot. Basis: facet-coupon check (§56, passed; rerun on a9d2b18b4, §57.2), facet-impact
check (§57.4: registration removed, contact history converged, rebound drift unchanged), and facet-impact spec §6.
Peter chose this route on 2026-12-10 ("I very much would like option 2").

**Scope.** This is the first step of the bonded-impact route. If Peter freezes it, in-solver **bond representation**
is unparked, on coupons only. In-solver **calibration** of δ_c or σ_B stays parked (DECISIONS 2026-12-04, option 3).
Nothing about impacts is judged here.

## 0. Why

The cs13-facet bond rule activates per **facet pair**:
- in the first cycle in which any quadrature point of the pair meets the D-3 conditions, those points become patches;
- the pair is then **closed** (`hvi_facet.F90`, header lines 33–35; activation 232–236; `closed` / `close_pair` 312–322;
  `new_patch` 325–367 at a9d2b18b4).

On §56's coupons the whole overlap closed at once, so this never mattered. In an impact the contact front sweeps
outward across the substrate. A pair then first activates when the front has just entered it, bonds that sliver, and
closes, so the area behind the later front never bonds. The rule would under-count the bonded area by an amount that
depends on how the front crosses the facets, which is a mesh-dependent error of exactly the kind the facet interface
removed from contact.

## 1. Build (WSL A, fork `sph-hvi-contact`, new branch `cs14-bondpt` from a9d2b18b4)

**Key `bond.rule = point | pair_first`.** `pair_first` is the a9d2b18b4 rule and must stay byte-identical (M1).

**`point` rule:**
- **Bond points are fixed on the lower skin.** Each lower-skin facet is subdivided in its reference configuration by
  edge midpoints, m = 2 times (16 congruent sub-triangles). There is one bond point at each sub-triangle centroid, and
  its weight is that sub-triangle's reference area. The weights of a facet sum to its reference area exactly.
- **Each cycle:** for each facet pair's exact clipped overlap (unchanged from cs13), every lower bond point of that
  pair that is unbonded and has never failed is tested.
  - Is the point inside the clipped polygon?
  - Are the gap, the pressure p = k_p⟨−g⟩ and the D-3 conditions met at the point (t ≥ t_on, min facet Y > Y′,
    p > p_E, min flow stress > 0; BCT off)? The gap is interpolated on both facets.

  If both hold, the point bonds: a patch is created with the point's weight as its reference area. The upper partner
  is the upper facet and barycentrics at the point's projection at that cycle.
- **No pair is ever closed.** The patch law (D-3 bilinear per area, δ_c = 0.02 µm, G_c = ½ σ_B δ_c), the tangential
  offset at activation, and the cohesive traction only while g > 0 are all unchanged.
- **A failed point never re-bonds** (D-3, as §56).
- **Contact is unchanged.** It is the exact clipped quadrature with edge-midpoint points, k_p = stfac · B/s.
- **Slot limits:** any slot or array overflow is a hard stop (`fstop`), as in amendment 1 of the facet-impact spec.

The preflight states the following with file:line, committed before any code: the data layout of the bond points, the
point-in-polygon test, how the upper partner is found when the lower body is not the master, and the cost per cycle.

## 2. Coupons

All decks are §56's, with only the keys and the prescribed motion changed. The card-level diff is committed before any
run. s = 0.5 and 0.25 µm unless stated.

| Item | Geometry | Loading | Rule |
|---|---|---|---|
| **K0 regression** | all 14 §56 decks (C1 A, O, R2 at s = 1, 0.5, 0.25; C2 rotated and 0° at 0.5, 0.25; C3) | as §56 | `point` |
| **K1 closing press** | C1 A, O, R2 and C2 rotated 9.6°, at s = 0.5 and 0.25 (8 runs) | **closing press** (below), hold until bonded, then §51's normal pull until every patch has failed | `point` |
| **K-old (control)** | K1 A05 and K1 rot05 | as K1 | `pair_first` |
| **K-m3 (reported)** | K1 O05 with m = 3 | as K1 | `point` |

**The closing press (K1, K-old, K-m3)** follows the §56 stretch to t_ps. The upper block's face is brought to the face
gap
g(x, t) = θ(t) · (x − x_h) − δ_p,  with x_h = −3 µm (the lower face's edge), δ_p = 0.01 µm, θ₀ = 0.02.
- **Approach:** at §56's press speed, until g(x, t) = θ₀ (x − x_h) − δ_p. The front then stands at x_h + 0.5 µm.
- **Closing:** θ falls linearly from θ₀ to 0 over t_c = 1 ns. The front x_f = x_h + δ_p / θ sweeps the whole face,
  and every point is in contact once θ < δ_p / 6 µm.
- **Hold:** at θ = 0 (uniform −δ_p, as §56), then the pull.
- **Implementation:** a z-only prescribed motion per upper x-plane, u_z,k = θ(t) · (x_k − x_h) plus the press. It is a
  linearised rotation with no x motion, so no point slides tangentially in the lab frame. Because of the face tilt the
  tangential offset at a bonded point is at most 6 µm · θ₀² / 2 = 1.2·10⁻³ µm, below δ_c / 10.
- The preflight states the per-plane velocity cards, the maximum front advance per time step (it must be ≤ s/10),
  and t_c in time steps.

**Reference area A_∩:** the committed values in `data/facet_coupon_area.csv` (A 36; O (6 − s/2)²; R2 34.67385625 and
35.333964062; rotated 33.445363164 µm²). At the end of the hold the faces are the §56 faces at −δ_p.

## 3. Quantities and rule

ρ_A = A_b / A_∩, with A_b the summed reference weight of the points bonded at the end of the hold. ρ_W and τ are as §56.

**Pass** if all of the following hold:
- **K0:** every run passes §56's limits (|ρ_A − 1|, |ρ_W − 1|, |τ − 1| ≤ 5 %, and C3 as §56);
- **K1:** every run has |ρ_A − 1| ≤ 5 % and |ρ_W − 1| ≤ 5 %;
- **K-old (the control):** both runs give ρ_A ≤ 0.90.
  - If K-old does not, the closing press does not show the defect, and the check is **not determinable**, whatever K1
    gives.

Validity is as §51/§56 (energy residual ≤ 0.05 G_c A_∩, reaches t_end). An invalid run is not a pass. **Not
determinable** if more than one K1 run is invalid.

**Reported:**
- ρ_A against the static model M2p (below);
- K-m3 against K1 O05;
- the bonded-point count, and the patch count against the §56 runs;
- dt and wall time against the K0 decks' §57.2 rerun;
- ρ_A(t) during the closing for K1 and K-old.

## 4. Outcome rule (fixed now)

- **Pass:** the `point` rule becomes the facet bond rule. The modeller drafts the bonded-impact check:
  - the §55/§57.4 rebound set (B and J lattices, R/16 and R/32) with `bond.rule = point`;
  - judged on the mesh convergence of the bonded area and the bonded-region radii, with e reported only.

  Freezing it is Peter's decision. Nothing about impacts is claimed from coupons.
- **Fail in K0 only:** the `point` rule broke something §56 had right. The failing item is recorded; the build is
  fixed and K0 rerun once, with Peter's go.
- **Fail in K1:** recorded in multi-particle-tried.md with the run and ρ_A(t). The modeller says whether the deficit is
  at the front (activation) or behind it (failure of points already bonded).
- **Not determinable:** recorded; Peter decides.

## 5. Model checks (before any run is read)

- **M0:** with `contact.mode = pair`, the build reproduces cs12 byte for byte on A05 (M1 of §56).
- **M1:** with `bond.rule = pair_first`, the build reproduces a9d2b18b4 byte for byte on FU05 and FO025.
- **M2p (static; modeller, committed with this draft):** `scripts/facet_point_rule_model.py` →
  `data/facet_point_rule_model.csv`. On rigid, flat, fully closed faces it computes the point rule's ρ_A at
  m = 0 to 3.
  - At m = 2, A and the 0° control give exactly 1. R2 gives 0.980 / 0.990 / 0.995 at s = 1 / 0.5 / 0.25, and the
    rotation gives 1.0021 / 1.0014 / 1.0004.
  - **O is degenerate:** its upper face edge lies exactly on a row of bond points, so round-off decides those points.
    With them excluded or included, ρ_A is 0.976–1.046 (s = 1), 0.989–1.022 (0.5) and 0.995–1.011 (0.25). All are
    inside 5 %, but s = 1 has the smallest margin. This holds for K0's O decks too.
- **M3 (WSL A, at t = 0 on every deck):** the bond-point weights sum to each lower face's reference area (36 µm²) to
  10⁻⁹ relative.

## 6. Prediction (modeller, before any build)

- Overall pass: 0.65.
- K-old shows the defect (ρ_A ≤ 0.90 on both runs): 0.85.
- K0 passes: 0.85. If anything fails there, it is O at s = 1 on ρ_A: 0.5.
- K1 ρ_A within 2 % of M2p on every run: 0.6.

## 7. Who does what, cost

- **WSL A:**
  1. the preflight, committed before code;
  2. the build and M0, M1, M3;
  3. the decks and their diff;
  4. K-old first (if it does not show the defect, stop and report);
  5. K0, K1, K-m3, with each run row committed before any ratio.

  Rows go in `facet_bond_rule_{decks,runs,verdict}.csv`; the write-up is **§58**.
- **The modeller:** M2p (done), and the verdict recomputed from the rows.
- **Cost:** a build of one to a few days, and about 25 small runs (14 K0, 8 K1, 2 K-old, 1 K-m3) of minutes each.

## 8. Not in this check

- Bonded impacts; the stage 2 named in §4.
- Bond failure under sliding. A bonded point tears once its opening (normal plus tangential) passes δ_c = 0.02 µm, as
  D-3. In an impact the jet slides the edge region, so bonds there may form and tear. That is the D-3 law's physics
  and is not changed here.
- Any calibration of σ_B, δ_c or G_c in the solver.
