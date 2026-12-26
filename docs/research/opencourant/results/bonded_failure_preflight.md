# Bonded-failure diagnostic: preflight (task 2026-12-13-a item 2; spec bonded-failure-diagnostic-2026-12-13.md)

Written 2026-12-13 by WSL A before any script, code or frame read. Fork `~/sph-hvi-contact`, branch `cs14-bondpt`
(head 4a6fc481f; the engine source is unchanged since 5e7b24e14, only `hvi/decks/*.py` were added). Rows:
`bonded_failure_preflight.csv`. `check_untouched.sh` green.

## P1. Kept run directories and frame counts

The §59 run directories are all kept, complete (decks, `facets.txt`, `skin.txt`, `fi_meta.json`, both `.rad`, `T01`,
`hvi_interface.bin`, `hvi_points.bin` and `.last`, `tl_diag.csv`, restart files):

| Run | Directory | Animation frames | Frame interval | Size |
|---|---|---|---|---|
| C8 (reported) | `~/oc_runs/hvi_bi/runs/C8` | 51 (`AL08A001`–`A051`) | 1.333 ns (T_END/50; `/ANIM/DT` in `AL08_0001.rad`) | 171 MB |
| C16 | `~/oc_runs/hvi_bi/runs/C16` | 51 (`AL16A001`–`A051`) | 1.333 ns | 1.2 GB |
| CJ16 | `~/oc_runs/hvi_bi/runs/CJ16` | 51 | 1.333 ns | 1.2 GB |
| C32 | `~/oc_runs/hvi_bi/runs/C32` | 51 (`AL32A001`–`A051`) | 1.333 ns | 8.1 GB |
| CJ32 | `~/oc_runs/hvi_bi/runs/CJ32` | 51 | 1.333 ns | 8.1 GB |

T_END = 66.67 ns (2.0 D/V). Frames request `/ANIM/ELEM/EPSP`, `/ANIM/ELEM/P`, `/ANIM/VECT/VEL`; positions and node ids are in
every frame. Time history (`T01`, particle MASS and ZMOM among others) every 0.333 ns (`/TFILE/4`).

## P2. How a skin vertex is built

- **Generator** (`hvi/decks/fi_cs13.py`, unchanged since §57.4): vertex v = Σ_k w_k x(uid_k), affine weights summing to 1.
  - Sphere (body 1): MLS, N = 16 nearest particles first, on the subdivided sphere triangulation
    (`sphere_vertices`, `fi_cs13.py:282–288`).
  - Substrate (body 2): F2 face skin on z = 0, one vertex per layer-1 column, normal weights wn1, wn2 on layers 1 and 2
    (C16: 1.4744, −0.4744), and in-plane 1.5 / −0.5 on the outer row and column (`substrate_vertices`,
    `fi_cs13.py:291–323`; facets two per grid cell, counter-clockwise from +z, `:318–322`).
  - Written by `write_facets` (`fi_cs13.py:326–330`): first line `nv nf`, then nv lines `nw uid w …`, then nf lines of
    three 1-based vertex indices; the decks' `facets.txt` are from `i1deck` (`:369–374`) on the deck's own `/NODE`
    positions. The uid is the deck node id (= `NODE_ID` in the converted animation, as `bi_anim.py:131–134`).
- **Engine**: read and checked at `hvi_facet.F90:576–592` (Σ w = 1 to 10⁻¹², one body per vertex, primary particle
  = first listed); reference skin xv0 from the positions at the first call (`:609–614`); current skin every cycle
  (`:102–107`).
- **`skin.txt`** is the cs12 Y skin (triangles of particle uids, no weights). In facet mode it feeds only the skin
  output (§59.1); the bond points and their facets come from `facets.txt` alone. The diagnostic rebuilds the skins
  from `facets.txt`.
- **The point's facet** is a substrate facet (`bond.point_body = 2`). Its reference position in `.last` is
  xv0 · bpb(q) (`hvi_facet.F90:769`), so the record itself carries a float64 copy of the engine's reference skin at
  the points.

## P3. Where g, δ_t, D and σ_B live per point (`engine/source/elements/sph/hvi_facet.F90`)

- **Point → patch**: `bps(q, f)` = patch index ip (`:261`); patch → point `pt_of(ip)` (`:265`, out.points only).
- **Lower / upper**: with `point_body = 2`, `new_patch_pt` (`:451–461`) stores the body-1 (particle) facet as lower lf
  and the substrate facet as upper uf; n_l is the **particle** facet's normal (`:467`, `:491`).
- **Per patch `pat_r(:, ip)`** (layout `:80–81`):
  - g = `pat_r(15)`: g = (x_u − x_l)·n_l (`:493`, stored `:496`);
  - |δ_t| = `pat_r(16)`: δ_t = (x_u − x_l) − g n_l − t₀, projected on the tangent plane (`:494–497`), with t₀ =
    `pat_r(8:10)`, the tangential offset at activation (`:465–469`);
  - D = `pat_r(13)` (`:513`, `:519–524`); κ = `pat_r(14)`, the running maximum of δ (`:514`, `:517–518`, `:523`);
  - σ_B = `pat_r(11)`: f_B·σ_flow at activation (`:471`); refreshed every cycle while D = 0 (`:501–510`), with σ_flow =
    min of the two facets' fsf (`:503`), fsf = min of the three vertex primaries' SIGY (`:111`; `sflow_sp`,
    `tl_mod.F90:623`); frozen from D > 0.
- g and |δ_t| are updated every cycle for bonded patches (state 1, `:485`); **κ and D only while g > 0** (`:511`).
  In the failure cycle g and |δ_t| are stored (`:496–497`) before the patch turns state 2 (`:525–530`), and are not
  touched again, so after failure `pat_r(15:16)` hold the failure-cycle values.
- **Onset opening, corrected.** The spec writes d₀ = σ_B w / k_p (by analogy with the pair law). The facet law has
  **d₀ = σ_B / k_p** (`:515`), with k_p = stfac · B_ab / s_ab a stiffness per area (`:498–500`; traction
  −(1 − D) k_p (g n_l + δ_t), force = traction × A_ref, `:533`). d₀ does not depend on the point weight w.
  - δ_c,eff = max(δ_c, d₀(1 + 10⁻⁹)) (`:516`); D = δ_c (κ − d₀) / (κ (δ_c − d₀)) for κ > d₀ (`:520`); failure at D ≥ 1,
    i.e. κ ≥ δ_c (`:525`).
  - From the cards (stfac 3, B = ρ₀C₀² = 76.0 GPa for both bodies, s = R/n): k_p = 1.824·10¹⁷ / 3.648·10¹⁷ /
    7.296·10¹⁷ Pa/m at R/8 / R/16 / R/32. For σ_B = 100 MPa, d₀ = 0.55 / 0.27 / 0.14 nm, i.e. d₀ ≪ δ_c = 937.5 nm.
    σ_B itself is in no existing output, so no actual d₀ is quoted.

## P4. Size of the extended record at R/32, against free disk

- Present `.last` at R/32: 23 656 340 bytes = 20 + 60 × 394 272 points (C32, CJ32 files). Only `.last` is per point;
  the series file is 2436 bytes and is unchanged by the extension.
- Extension (spec §2 B1): σ_B onset, σ_B end/fail, δ_max, g and |δ_t| at δ_max, t(δ_max), g, |δ_t| and D at the end,
  t onset = 10 float64 = 80 bytes per point → **55 198 100 bytes (55.2 MB)** per `.last`. With the alternative of Q-3 (b)
  below (+4 float64): 67 814 804 bytes (67.8 MB).
- Engine memory: per-point arrays shaped as `pt_tact` (nbp × nff = 16 × 28 006 at R/32): 35.8 MB (10 fields) or 50.2 MB
  (14), against §59's C32 max RSS 15 638 440 kB (14.9 GiB; `bonded_impact_runs.csv`).
- Rerun outputs as in §59: C16 + CJ16 2.4 GB, C32 8.1 GB, M1′ on C8 2 × 0.17 GB; ≈ 10.9 GB in all.
- **Free disk 48 GB on C:** (2026-12-13; `df /mnt/c`), which bounds the WSL disk (WSL `/` reports 638 GB, but its vhdx
  lives on C:). Fits.

## P5. Definitions that cannot be built as written (questions; stopped here)

- **Q-1 (frame-0 check).** Animation coordinates are written as 4-byte floats (`xyznod.F:49–62`, `WRITE_R_C`,
  `write_routines.c:517`). A skin rebuilt from any frame carries float32 rounding: about 6·10⁻⁸ relative per
  coordinate, amplified by Σ|w| ≤ 2.83 (C16 `fi_meta.json`). So "the rebuilt skin at frame 0 must equal the reference
  to 10⁻⁹ relative" fails by construction. Proposed:
  - (a) the construction at 10⁻⁹: the skin rebuilt from the deck's float64 `/NODE` positions by stable id, against
    the engine's own float64 reference, i.e. the point positions in `.last` (xv0 · bpb), relative to R; plus
  - frame 0 against that reference within the float32 bound, per vertex 2⁻²⁴ Σ_k |w_k| max|x_k|, stated per run
    (every vertex within its bound, and the largest ratio reported).
  - (b) something else Peter names.
- **Q-2 (ε_p particle, Part A 2).** "The substrate particle carrying the most weight at its facet": at facet level
  (Σ_v w/3) the three layer-1 particles of an interior facet weigh exactly the same (wn1/3). On C16, 5832 of the 6050
  substrate facets tie (deck file only, no frame read). Proposed: (a) per point, the particle with the largest weight
  at the point, Σ_v bpb_v(q) w_{v,k}. The facet-centroid point (bpb = ⅓, ⅓, ⅓) still ties; there, take the mean ε_p of
  the tied particles. Or (b) per facet, the mean ε_p of the tied particles (one value per facet).
- **Q-3 (δ_max, Part B 1).** The law's running maximum κ grows only while g > 0 (`:511`). The spec's "largest opening
  reached" of δ = √(g² + |δ_t|²) (§1, without the g > 0 restriction) differs from κ whenever a compressed point slides
  (|δ_t| grows at g ≤ 0, §35). Proposed: (a) δ_max := κ (the law's opening: the one that reaches δ_c at failure and that
  R-margin compares with δ_c), with g, |δ_t| and t at the cycle κ last grew; and (b) **also** record the all-cycle
  maximum of √(g² + |δ_t|²) with its g, |δ_t| and t (4 more float64; output only), reported only.
- **Q-4 (rebound onset, R-normal).** No definition exists in the spec or earlier sections. Proposed: the first
  time-history record (0.333 ns) at which the particle's z-momentum (`T01`, ZMOM of part "particle", as
  `fi_cs13._e_and_more`) is ≥ 0, i.e. the particle stops approaching.

**Readings I will take unless told otherwise** (each listed as a deviation in §60):
1. "At t_act / t_fail" in Part A: the frame nearest in time (frames every 1.333 ns); "over its bonded life": the
   frames from t_act to t_fail (or the end), with the max of λ_max and the min and max of J_A.
2. Bin medians are unweighted over the points in the bin; bins of r = √(x² + y²) of the reference position, 0.05 R, as
   `bi_judge.py`.
3. R-facet across meshes: in each failing bin, the frame nearest the median t_fail of the R/16 failed points there,
   and the median λ_max of all points of that bin at that frame, at R/16 and at R/32.
4. R-strength: the R/32 median is over points with a damage onset (D > 0). If there are none, the reading is
   undefined and reported with its count.
5. R-lattice: in the bins where |φ_end(C16) − φ_end(CJ16)| > 0.1 (§59 rows `bonded_impact_points.csv`), relative
   difference |a_B − a_J| / ((|a_B| + |a_J|)/2) of the bin medians of δ_max/δ_c, σ_B onset and λ_max (at t_fail or the
   end). For the shear share it is the weight fraction of the bin's ever-bonded points with |δ_t| ≥ |g| at δ_max.
6. R-shear / R-normal: "failed weight" is Σ w over the R/16 points with t_fail ≥ 0, read at δ_max (= the failure
   cycle for a failed point, Q-3 (a)). Ties |δ_t| = |g| count as shear (as the spec's ≥).
