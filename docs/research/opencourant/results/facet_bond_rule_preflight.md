# Facet bond-rule check: preflight (WSL A, task 2026-12-10-a item 2)

Spec: `docs/research/facet-bond-rule-check-2026-12-10.md`, frozen as drafted in aeaedf6. Fork `sph-hvi-contact`,
branch `cs14-bondpt` created from a9d2b18b4; **no engine code written**. Line numbers are `hvi_facet.F90` at
a9d2b18b4 unless stated.

**Result: stop at item 2.** The closing press as defined cannot meet the spec's own limit of front advance ≤ s/10 per
time step: on every K1 deck it exceeds the limit by 11–17×. Section C has the numbers. Three further points of the
press need the modeller's reading (C3–C5). The build design (section B) raises no question.

## A. What exists at a9d2b18b4

- **Overlap.**
  - For each master facet a and facing other-body facet b (n_a·n_b < −0.5): b is projected orthogonally onto a's
    plane (local frame o, e1, e2; lines 149–158).
  - It is clipped exactly against a's three edges (161–166), then at g = 0 (184–198). The heights hb of b's vertices
    above a's plane make g linear on the polygon, and g at a 2D point y is bary(b2, y)·hb (169–172, 199–202).
  - The clipped polygon `pc(2, 1:nc2)` is convex: the intersection of two triangles, then one half-plane of a linear
    function. Its orientation is that of b projected, i.e. clockwise in a's frame, since n_a·n_b < 0.
- **Bond today (pair_first).**
  - At each contact quadrature point with g < 0 that meets the D-3 conditions, `new_patch` (325–367) creates a patch.
    This happens only in the first such cycle of the pair (232–236).
  - Then `close_pair` (240, 317–322) closes the pair. `patches` (370–438) runs the D-3 law on all patches.
- **Which body is lower.** "Lower" is body 1 (`new_patch`, line 340: `fbd(fa_) == 1` means the lower facet is the
  master). The patch stores lower barycentrics in `pat_r(1:3)`, upper in `pat_r(4:6)`, A_ref in `pat_r(7)`, and
  `pat_i = [lower facet, upper facet, state]`.
- **Keys** (`hvi_mod.F90`, keyword list 124–129, parser 209–248). **`bond.m` is taken**: it is bay83's exponent
  (line 218). The subdivision level therefore needs a new key.

## B. Build design (`bond.rule = point`)

1. **Keys.**
   - `bond.rule = point | pair_first`, default `pair_first`. Only with `contact.mode = facet` and
     `bond.model = cs12`; otherwise fatal.
   - `bond.point_m` = the subdivision level m: integer 1–4, default 2, only with `bond.rule = point`.
   - With `pair_first` no new code path executes. The only changes are new module variables and parser cases, so M1
     can be byte-identical.
2. **Data layout.**
   - In `setup` (443–541), the n_bp = 4^m sub-triangle centroids of the reference triangle are generated once by m
     midpoint subdivisions. Their barycentrics `bpb(3, n_bp)` are the same on every facet, because the subdivision is
     affine.
   - Each lower facet f (fbd(f) = 1) gets n_bp points of weight `fa0(f) / n_bp`. The sub-triangles are congruent, so
     each has exactly a quarter, a sixteenth and so on of the facet area. Division by 4^m is exact in binary, so the
     weights of a facet sum to fa0(f) to round-off.
   - The state is `bps(n_bp, nff)` (integer): 0 means never bonded; k > 0 is the patch index. Bonded or failed is read
     from `pat_i(3, k)`. A point with bps > 0 is never tested again, so **a failed point never re-bonds**.
   - Memory at s = 0.25: 1058 lower facets × 16, or × 64 at m = 3.
3. **Point test, in the pair loop after the g = 0 clip** (after line 202), replacing 232–236 and 240 when
   `rule = point`. For each point q of the pair's lower facet with bps = 0:
   - **position in a's frame:**
     - y = Σ bpb(:, q) · a2 if the lower facet is a;
     - y = Σ bpb(:, q) · b2 if the lower facet is b. Orthogonal projection is affine, so the projected point has the
       same barycentrics.
   - **inside:** y is in the clipped polygon `pc(1:nc2)` if for every edge the cross product
     (p_{k+1} − p_k) × (y − p_k), multiplied by the sign of the polygon's signed area, is ≥ 0. The boundary is
     inclusive.
     - A point on the shared edge of two polygons bonds in the first pair visited (master facet order, then the
       sorted slave order). After that its bps > 0, so it bonds at most once.
     - The O degeneracy of M2p (a row of points on an upper facet edge) is decided this way and by round-off.
   - **gap at the point:** the point's barycentrics on b give g = lb · hb (with lb = bpb(:, q) if lower = b, else
     bary(b2, y)). This is the same linear gap the contact quadrature uses (219).
   - **conditions:** g < 0, p = k_p(−g) > p_E, t ≥ t_on, min facet Y > Y′ and min flow stress > 0 (as 233, with the
     same yab, sfl).
   - **bond:** a new patch with A_ref = the point's weight directly (no area projection). It stores the lower
     barycentrics bpb(:, q) and the upper partner.
     - **Upper partner:** the other facet of the pair, with the barycentrics of the point's projection at that cycle.
       If lower = a (the master), the upper is b with bary(b2, y): the point projected along n_a onto b. If lower = b
       (master = upper, e.g. C3 / FU05M2), the upper is a with bary(a2, y): the point projected along n_a onto a's
       plane.
     - The tangential offset at activation, σ_B, f_B, the state and the D-3 law all come from the existing code (the
       tail of `new_patch`, 356–366, in a new `new_patch_pt`). `new_patch` itself stays unchanged.
   - **No `close_pair`** under `point`. `patches` (370–438) is unchanged.
4. **Contact** (205–231) is unchanged and runs under both rules.
5. **Slots.**
   - Patch arrays grow as now (332–338).
   - `bps` has a fixed size; an index outside it is an `fstop`.
   - Clip slots are as a9d2b18b4 (`fstop` at 162 and 188).
6. **Cost per cycle (point rule).** For each pair with nc2 ≥ 3: at most n_bp × nc2 cross products (16 × ≤ 16) and two
   barycentric evaluations per point still unbonded.
   - Bonded points are skipped, so the cost falls as the face bonds.
   - The contact quadrature visits the same pairs already, so the point test adds work proportional to the
     overlapping pairs times n_bp. It is measured as the K0 wall time against §57.2's, not estimated here.
7. **M3** (t = 0): `setup` writes one line to the `.out` with m, n_bp, the number of lower facets and Σ weights
   (`%.17e`). M3 compares it with the lower face's reference area, 36 µm², to 10⁻⁹ relative, on a deck copy run for
   one cycle.

## C. Closing press

**C1. Deck frame.** The §56 decks (`fc_cs13.py`, `cw_cs12.py`) put the lower face at x = 0 … 6 µm in reference
coordinates, not centred at 0. They stretch it about x = 0 by λ₁ = 1.3 to t_ps = 10 ns, so during the press the lower
face spans **x = 0 … 7.8 µm**. Reading x_h as "the lower face's edge", **x_h is at x = 0** in the deck frame.

**C2. The front-advance limit fails (blocking).**
- With θ linear from θ₀ = 0.02 to 0 over t_c = 1 ns, the front x_f = x_h + δ_p/θ advances at
  dx_f/dt = (θ₀/t_c)(x_f − x_h)²/δ_p, which grows as the square of the distance swept.
- At the far edge this is 1.22·10⁵ m/s for the stretched 7.8 µm face, or 7.2·10⁴ m/s for a 6 µm face.
- Per time step this is the following. dt_press_max is the largest engine step during the §57.2 rerun press of the
  same geometry, from `facet_coupon_rerun_runs.csv`. Rows: `facet_bond_rule_press_preflight.csv`, script
  `hvi/scripts/fb_press_preflight.py`.

| K1 deck (§57.2 case) | dt_press_max (s) | t_c in steps | max advance / step, W = 7.8 µm | × limit (s/10) | limit holds to x_f − x_h | W = 6 µm: × limit |
|---|---|---|---|---|---|---|
| A05 (FA05) | 4.58·10⁻¹² | 219 | 0.557 µm | 11.1 | 2.34 µm | 6.6 |
| A025 (FA025) | 2.31·10⁻¹² | 433 | 0.281 µm | 11.2 | 2.33 µm | 6.7 |
| O05 (FO05) | 5.02·10⁻¹² | 199 | 0.611 µm | 12.2 | 2.23 µm | 7.2 |
| O025 (FO025) | 2.52·10⁻¹² | 397 | 0.306 µm | 12.3 | 2.23 µm | 7.3 |
| R05 (FR05) | 4.82·10⁻¹² | 207 | 0.587 µm | 11.7 | 2.28 µm | 6.9 |
| R025 (FR025) | 2.41·10⁻¹² | 415 | 0.293 µm | 11.7 | 2.28 µm | 6.9 |
| rot05 (FU05) | 5.95·10⁻¹² | 168 | 0.724 µm | 14.5 | 2.05 µm | 8.6 |
| rot025 (FU025) | 3.43·10⁻¹² | 292 | 0.417 µm | 16.7 | 1.91 µm | 9.9 |

The limit holds only on the first ~2 µm of the sweep. On A05, for example, the front runs from 2.34 µm to the far
edge (7.8 µm), with θ going from δ_p/2.34 µm = 4.27·10⁻³ to δ_p/7.8 µm = 1.28·10⁻³. That takes 0.150 ns, about 33
steps, so the front advances on average 0.17 µm per step against the 0.05 µm limit.

**Options for the modeller** (numbers from the same rows; I choose none):
- (a) **Keep t_c = 1 ns, but move the front, not θ, linearly:**
  - x_f(t) runs linearly from x_h + 0.5 µm to the far edge, with θ = δ_p/(x_f − x_h); then θ goes to 0 with the
    whole face already in contact.
  - The advance per step is then 0.018–0.046 µm. That is within s/10 on 7 of 8 decks; rot025 gives 0.0267 µm against
    0.025, so it would need t_c ≥ 1.07 ns.
- (b) **Keep θ linear and lengthen t_c** until the far edge meets s/10: 11.1–16.7 ns at W = 7.8 µm, against about
  1 ns.

**C3. The face width during the press is 7.8 µm, not 6 µm.** The spec's statements use 6 µm:
- "Every point is in contact once θ < δ_p / 6 µm" becomes δ_p / 7.8 µm.
- The bound on the tangential offset becomes 7.8 µm · θ₀²/2 = 1.56·10⁻³ µm. That is still below δ_c/10 = 2·10⁻³ µm.

Which width does the modeller mean for θ₀ and for the limits? This matters for C2 (the table gives both).

**C4. Tilt-up phase.** The spec starts from the §56 state (face gap 0 everywhere at t_ps) and gives the approach, but
not how θ goes from 0 to θ₀. My reading:
- θ rises 0 → θ₀ at θ₀/1 ns over 10–11 ns (§56's approach window, unused on A), with the press at 0, so g ≥ 0 on the
  whole lower face;
- then the approach at 5 m/s takes the edge from 0 to −δ_p over 11–13 ns (ending at §56's press end);
- then the closing (13–14 ns), the hold, and the pull.

**C5. Hold length.** "Hold until bonded": §56's 2 ns hold, then §51's pull at 1 m/s to face gap +1.5 δ_c.

**Cards (for when C2–C5 are settled).**
- One /FUNCT per upper x-plane k, used on that plane's group in z, replacing the single upper z /IMPVEL (group 3002):
  v_z,k(t) = (x_k − x_h) θ′(t) + w′(t).
  - θ′ is nonzero only during the tilt-up and closing; w′ (−5 m/s approach, +1 m/s pull) only outside them. Both use
    §56's step ramps (0.02 ns).
  - x_k is the plane's stretched x, λ₁(i + ½)s.
- The skin vertices are affine (sum 1) in their particles' positions, so they follow u_z = θ(x − x_h) exactly.
- Planes: 12 / 24 upper x-planes on A, O and R2 at s = 0.5 / 0.25; 144 / 576 on the rotated decks (one per upper
  particle column).
- Largest plane speed (A): (7.475 or 7.6375 µm) × θ₀/1 ns = 150 / 153 m/s.
- x and y stay as §56 (the stretch /IMPVEL), so there is no x motion.

## D. Not done

No engine code, no deck, no run. The spec, STATUS, HANDOFF, DECISIONS and the task file are unchanged.
`check_untouched.sh` is green.

## E. Amendment 1 (spec a916738): the amended press, before any engine code

**Schedule (deck frame, x_h = 0, W = 7.8 µm):**
- stretch to 10 ns, as §56;
- **tilt-up** 10–11 ns: θ from 0 to θ₀ = 0.02 at a constant rate, press w = 0, so g = θ(x − x_h) ≥ 0 on the whole
  lower face;
- **approach** 11–13 ns: w from 0 to −δ_p at 5 m/s;
- **closing** 13–15 ns (t_a = 13 ns, t_c = 2 ns): x_f = x_h + 0.5 µm + 7.3 µm (t − t_a)/t_c, θ = δ_p/(x_f − x_h);
- **θ → 0** 15–15.5 ns, linear from δ_p/W = 1.282·10⁻³;
- **hold** 15.5–17.5 ns;
- **§51 pull** at 1 m/s to face gap +1.5 δ_c.

**Front advance per step** (`facet_bond_rule_press_preflight_a1.csv`). The front speed is constant,
(W − 0.5 µm)/t_c = 3650 m/s.

| K1 deck | advance / step at dt_press_max | of s/10 | at dt_engine_max (§57.2) | of s/10 | t_c in steps (press dt / engine max dt) |
|---|---|---|---|---|---|
| A05 | 0.0167 µm | 0.33 | 0.0221 µm | 0.44 | 437 / 330 |
| A025 | 0.0084 µm | 0.34 | 0.0109 µm | 0.44 | 866 / 667 |
| O05 | 0.0183 µm | 0.37 | 0.0238 µm | 0.48 | 399 / 307 |
| O025 | 0.0092 µm | 0.37 | 0.0119 µm | 0.48 | 794 / 613 |
| R05 | 0.0176 µm | 0.35 | 0.0229 µm | 0.46 | 415 / 319 |
| R025 | 0.0088 µm | 0.35 | 0.0114 µm | 0.46 | 830 / 638 |
| rot05 | 0.0217 µm | 0.43 | 0.0282 µm | 0.56 | 336 / 259 |
| rot025 | 0.0125 µm | 0.50 | 0.0163 µm | 0.65 | 584 / 449 |

All are ≤ s/10. The press dt is the one the closing runs at; dt_engine_max is the largest step of the whole §57.2 run.
The actual step of each K1 run is in its row.

**Cards.**
- During the closing θ′(t) = −δ_p ẋ_f/(x_f − x_h)² is not constant. Each upper x-plane k gets one /FUNCT, used by its
  z /IMPVEL (scale 1): v_z,k(t) = (x_k − x_h) θ′(t) + w′(t).
  - θ′ is tabulated at knots 0.01 ns apart over the closing.
  - The tilt-up and θ → 0 phases have constant θ′, and the phase changes get §56's 0.02 ns ramps.
- **Exact return to θ = 0.** The deck writer integrates the tabulated θ′ (trapezoid, as the function is piecewise
  linear) and sets the θ → 0 rate so that the integral of θ′ over the whole schedule is 0. The tilt-up rate is set so
  that θ = θ₀ at 11 ns. The deck row reports the residual tilt.
- The same holds for w: §56's ramps, with the approach integral exactly −δ_p.
- There is one function per upper plane because a plane's scale (x_k − x_h) multiplies θ′ but not w′.
- The upper particles' x and y /IMPVEL are §56's.
