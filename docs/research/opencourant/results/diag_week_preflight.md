# Diagnostic week: preflight (task 2026-12-18-a; spec diagnostic-week-check-2026-12-17.md, frozen in 5fa0b1b)

Written before any computation of this task. Sources read: the spec, `tl_mod.F90` and `hvi_mod.F90` at `cs16-hgvisc`
310545917 (diff against c63b488c0), the I1 decks `~/oc_runs/hvi_fi/decks/{B8,B16,B32}`, `fi_cs13.py`
(`substrate_vertices`, `i1deck`), `tl_cal5_flatface.py` (`face_split`), `ss_cs15.py`, `ss_check.py`, `hs_check.py`
(`a_hg`), `so_check.py`, `vh_check.py`, and the committed guard rows `softoff_switch_guard.csv` and `hg_visc_guard.csv`.

## P1. Frames per run (D1)

All six runs hold 51 animation frames (1.333 ns apart). D1 reads each run at its own guard frame, as the guard rows
name it (`frame` is 1-based, `AL16A0nn`):

| Run | Directory | Guard row | Frame (t, ns) | t_rb (ns) | A_hg (row) |
|---|---|---|---|---|---|
| B16 (E spring, softening on) | `~/oc_runs/hvi_fi/runs/I1/B16` (§57.4) | `hg_visc_guard.csv` | 18 (22.668) | 23.334 | 0.058322 |
| D0 (E spring, softening off) | `~/oc_runs/hvi_so/runs/D0` | `softoff_switch_guard.csv` | 18 (22.668) | 22.668 | 0.054585 |
| G16 (yield spring, softening off) | `~/oc_runs/hvi_so/runs/G16` | `softoff_switch_guard.csv` | 19 (24.001) | 24.334 | 0.495934 |
| V16 (viscous α_v 5) | `~/oc_runs/hvi_vh/runs/V16` | `hg_visc_guard.csv` | 19 (24.000) | 24.667 | 0.277610 |
| V16v10 | `~/oc_runs/hvi_vh/runs/V16v10` | `hg_visc_guard.csv` | 19 (24.002) | 24.335 | 0.192453 |
| V16v20 | `~/oc_runs/hvi_vh/runs/V16v20` | `hg_visc_guard.csv` | 19 (24.002) | 23.668 | 0.127724 |

Check fixed now: D1 recomputes `hs_check.a_hg` at that frame for every run, and the value must equal the row to
relative 1e-12 (else stop and ask). The particle set is `a_hg`'s: substrate = deck parts other than the particle's part,
layers = distinct reference z (rounded to 1e-12 m), top three, reference r ≤ 1.0 R; 609 particles per run (203 per
layer). Layers 4–6 (for the ū_r,k profiles) are the next three distinct reference z values.

## P2. What `tl.hg_dump` writes (cs16-hgvisc 310545917), and the V0 extension

- `tl.hg_dump = c1 c2 c3` is accepted **only with `tl.hg_form = viscous`** (fatal otherwise, `hvi_mod.F90`). At a listed
  cycle it writes `tl_hg_pairs_<cycle>.csv`: one row per **viscous-mode** list entry only (`dmp(1, e) = 1`): uid i, j,
  image code, gate, cap, X_ij, x_ij, v_j − v_i, F_i, F_j (image-reflected), ε_p,i/j, h, c, ρ₀, m of both, W′, the
  viscous hourglass force and α_v; and `tl_hg_parts_<cycle>.csv`: uid, x, X, v, F per particle.
- **It covers no spring pair** (spring entries are marked 0 and skipped) and **no stress force, no P and no K⁻¹**. An E-spring
  run (I1 B16, key `tl.hg_form` absent) cannot use it at all.
- **Hence V0 needs an output-only extension**, as the spec allows: a new key `tl.force_dump = c1 c2 c3` on
  `cs16-hgvisc` (any `tl.hg_form`, needs `tl.bodies`). At the force stage of a listed cycle `tl_force` stores, per TL
  particle, the stress part Σ V_i V_j (Q_i + Q_j) ∇W, the hourglass part (spring or viscous) and the viscosity part
  separately; `tl_output` of that cycle writes `tl_force_parts_<cycle>.csv`: uid, body, x, X, v (force-stage
  values), F, P (`pold`, the first Piola stress of this cycle), K⁻¹, ehg, V₀, h₀, m, f_stress, f_hg, f_visc, f_vci and
  the sum written into WA(10:12) by `tl_force`. Nothing else changes; the key absent leaves every path as 310545917.
- **Build checks before use** (both on the B0 deck of §69: the I1 B16 deck to 0.5 D/V, 1 thread, as §69 B0):
  - **N0 key absent:** all outputs byte-identical to §69 B0 (310545917), by `hs_check.compare_runs` (restart trailers
    excepted, as §69).
  - **N1 key on** (`tl.force_dump = 6000 6000 6000`, the B2′ cycle): every output other than the dump identical to §69
    B0 in the same way. This run is also the **V0 dump** (I1 B16, E spring, softening on, cycle 6000 ≈ 15 ns).
- **V0 rule** (fixed now): the Python operator builds its own neighbour list from the deck's reference positions (the
  two slide planes x = 0 and y = 0, images as `tl_setup`: single and paired reflections within reach 2 h_max(1 + 10⁻⁹)
  of each plane, pairs within 2 h̄), its own K, K⁻¹ and F from the dumped x; it takes P and ehg from the dump. Per
  particle and per part (stress, hourglass), e_i = |f_py,i − f_eng,i| / max(|f_eng,i|, 10⁻⁸ max_k |f_eng,k|). **V0
  passes** if max_i e_i ≤ 10⁻¹⁰ for both parts over all TL particles (both bodies), and F and K⁻¹ agree to the same
  measure. Reported: the image-entry and surface-layer subsets separately. Stop and ask if it fails.

## P3. Slab construction (D2, D3)

- **Laterally periodic**, not a wide slab: the operator is evaluated in Python, and periodic images (shifts ±L in x and
  y) make every column a centre column with no edge. Period L = 8 s (the support is 2h = 2.245 s, h = 2^(1/6) s as the
  decks); 8 × 8 = 64 columns at x, y = (i + ½) s. A particle's images count as neighbours like any other point.
- **Depth:** 16 layers. **F2:** layer 1 at depth 0.5 s with V 0.71 s³, layer 2 at 1.554 s with 0.89 s³ (exactly
  0.5 + 1 + (0.5 − 0.5·0.71^(1/3)) s, as `face_split`), layer k ≥ 3 at (k − 2) s + 1.554 s with s³; deepest at 15.554 s.
  **Plain cubic:** layer k at (k − ½) s, V = s³. Mass = ρ V, h = 2^(1/6) s for every particle, one body. The physical
  surface is z = 0 (the skin plane of the I1 decks). The bottom is a free plain-cubic face; no symmetry planes.
- **Which columns:** all 64 are equivalent; the rows give column (0, 0) and the largest difference over the 64 columns
  as a check (should be round-off).
- **Interior layers (D2):** the three layers with the smallest depth ≥ 6 s: F2 6.554, 7.554, 8.554 s; plain 6.5, 7.5,
  8.5 s. Their supports reach neither face (bottom layer at 15.55 s).
- **D2 field:** u_x = κ Z²/2 with Z the reference depth below z = 0, u_y = u_z = 0, κ = 10⁻³ / Z_max (Z_max = depth
  of the deepest layer), so |∇u| ≤ 10⁻³. P = linear elastic σ(sym(F − I)) with E = 70 GPa, ν = 0.35 (the I1 cards);
  G = E / (2(1 + ν)). ehg = E (LAW4, elastic). t_hg = Σ over layers 1–3 of a column of f_x,HG / s²;
  Q = t_hg / (G κ s). Same for the interior layers.
- **D3 interior residual:** Σ|f_int| over layers 4 … 13 (layers ≥ 4, without the bottom three, which belong to the
  bottom free face), over 64 |P·n| s². f_int = stress part + hourglass part (the hourglass part of a linear field is
  zero; reported separately). **E_col:** Σ over the top eight layers of a column of f_int, plus P·n s², n = +e_z.
- **Self-similarity (stated now, before evaluation):** with κ s fixed by the |∇u| rule, the D2 slab is the same in
  units of s at every spacing, and the spring is linear in α. Criteria D2 (i) and (ii) therefore hold up to the small
  geometric nonlinearity of the spring (r/|r| in the current configuration) and round-off; they cannot fail for this
  construction. D3 is also s-independent. This is a property of the spec's construction, reported, not a choice here.

## P4. Viscosity key (D5)

- All I1 decks (`AL16_hvi.inp` of §57.4 B16, hash 60a0e2972b0b6c92, which §63 M0 copies) carry `tl.visc = lammps`,
  `tl.visc_q1 = 0.1`, `tl.visc_q2 = 0`; the engine listing echoes `tl.visc = lammps, q1, q2 = 1.0E-01 0.0E+00`. The
  linear coefficient is **`tl.visc_q1`** (parser: ≥ 0, no upper bound, `hvi_mod.F90`; solver-facts row 120).
- D5 decks: the §57.4 B16 deck copied byte for byte, one line changed: `tl.visc_q1 = 0.05` (D5a, ×0.5) and
  `tl.visc_q1 = 0.2` (D5b, ×2). Engine `2bcd9546b`, 8 threads, as §63 M0 (`ss_cs15.py` run and validity code). u(b)
  as §63 (`ss_check.ur_at`, `bin_means`, γ 0.2); S = Σ W |u − u_M0| / Σ W |Δ_ref|, bins 0–18, u_M0 and Δ_ref from the
  committed §63 / §61 rows (`substrate_sens_bins.csv` M0, `interface_kinematics_ur_rb.csv`).

## P5. Readings that the spec leaves open, fixed now

1. **D1 A_ax weighting:** volume-weighted mean of |ρ_i| / s, as A_hg (so X = 1 − A_ax / A_hg compares like with like).
   Within a layer the volumes are equal, so the per-layer values are plain means. The unweighted mean is reported too.
2. **D1 components and bins:** cylindrical (r, θ, z) components about the axis with θ from the reference position;
   bin b = ⌊r_ref / 0.05 R⌋, r = R counted in bin 19. One grouping for all layers 1–6 (all layers have the same columns):
   from bin 0 outward, a bin with fewer than 6 particles in a layer joins the next bin until the group has ≥ 6; a short
   last group joins the previous one. The groups are stated in the rows.
3. **D1 slip J:** per group, from ū_r of layers 1–3; Σ W |J| / s with W the §61 B16 bin weights (`ss_check.ref61`,
   bins 0–18, a group's W = the sum of its bins'). Reported literally (µm²) and divided by Σ W.
4. **D1 harmonics:** the quarter model's ρ_r field is mirror-symmetric about x = 0 and y = 0, so on the full circle only
   cos(mθ) with m even is present; a_m = (2/N) Σ ρ_r cos(mθ) over the quarter for m = 2, 4, 6, 8 (per layer, all
   particles r ≤ R), with the rms of ρ_r for scale. Odd m and the sine terms are zero by the symmetry and are reported
   as such.
5. **D3 skin weights:** the spec quotes 1.5 / −0.5 (solver-facts row 118). The I1 decks' F2 substrate skin uses the
   normal weights 1 + d₁/(d₂ − d₁) = 1.4744 and −d₁/(d₂ − d₁) = −0.4744 (`fi_meta.json`: `sub_wn1`, `sub_wn2`;
   1.5 / −0.5 is the in-plane weight on the outer rows). E_vw is computed with both; if the D3 class differs between
   them, I stop and ask before judging. For the plain cubic surface both readings give 1.5 / −0.5.
6. **D4 columns:** the column nearest the axis and the mean over all columns of B8, B16 and B32, layers 1–4 = the parts
   L1, L2 and the top two layers of the bulk part; volume = mass / ρ (the engine's V₀ = s₀³ with s₀ = (m/ρ₀)^(1/3)).
   The deficit is given to the layer 3/4 midplane (spec) and to the layer 2/3 midplane (solver-facts row 116's 2.05 s).

## P6. Order

D4 → D1 (script committed, rows committed, then read) → fork `tl.force_dump` (check_untouched, commit, build) → N0, N1
and V0 rows → D2, D3 (operator script committed, rows committed, then read) → D5 deck diff committed → D5 runs →
validity rows committed → u and S → §70. Stop at the first failure.
