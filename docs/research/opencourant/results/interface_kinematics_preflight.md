# Interface-kinematics check: preflight (task 2026-12-13-b item 2; spec interface-kinematics-check-2026-12-13.md, frozen 959ead0)

Written 2026-12-13 by WSL A before any script was written or any frame read. Rows: `interface_kinematics_preflight.csv`.
Sources read for this page: directory listings, the decks (`*_0000.rad` /NODE blocks, `*_0001.rad` /RUN and /ANIM/DT),
`facets.txt` (hash only), `fi_meta.json`, the committed run rows `facet_impact_i1_runs.csv` and
`bonded_impact_runs.csv`, and engine/generator source. No animation frame, T01 record, interface file or point record
was opened.

## K1. Run directories, frames and frame times

The run directory of each case is the latest valid attempt in the committed rows (§57.4: B32 attempt 2, J32 attempt 3).

| Case | Role | Directory | Frames | Points from (§59) |
|---|---|---|---|---|
| B8 | reported | `~/oc_runs/hvi_fi/runs/I1/B8` | 51 (`AL08A001`–`A051`) | C8 |
| B16 | judged | `~/oc_runs/hvi_fi/runs/I1/B16` | 51 (`AL16A001`–`A051`) | C16 |
| J16 | judged | `~/oc_runs/hvi_fi/runs/I1/J16` | 51 | CJ16 |
| B32 | judged | `~/oc_runs/hvi_fi/runs/I1/B32_a2` | 51 (`AL32A001`–`A051`) | C32 |
| J32 | judged | `~/oc_runs/hvi_fi/runs/I1/J32_a3` | 51 | CJ32 |
| C16 | reported (bonded) | `~/oc_runs/hvi_bi/runs/C16` | 51 | C16 |
| C32 | reported (bonded) | `~/oc_runs/hvi_bi/runs/C32` | 51 | C32 |

- **All frames are present** in all seven directories. Every directory also holds `T01.csv` (particle ZMOM, for t_rb),
  `facets.txt`, `fi_meta.json` and the decks.
- **Frame times** (nominal, from the decks): `/RUN` T_END = 6.66666666667·10⁻⁸ s and `/ANIM/DT` 1.33333333333·10⁻⁹ s in
  every `*_0001.rad`, so frame k (1–51) is at t = (k − 1) · 1.3333 ns, 0 to 66.67 ns (2.0 D/V). The script reads the
  actual TIME of every frame and uses those.

## K2. `facets.txt` for both skins, and where the material points come from

- Each `facets.txt` holds both skins (the generator `hvi/decks/fi_cs13.py`, unchanged since §57.4):
  - the embedded MLS sphere skin, body 1 (`sphere_vertices`, `fi_cs13.py:282–288`): 225 / 841 / 3364 facets at
    R/8 / R/16 / R/32 (`fi_meta.json` `n_sphere_facets`);
  - the substrate F2 face skin on z = 0, body 2 (`substrate_vertices`, `fi_cs13.py:291–323`): 1458 / 6050 / 24 642
    facets, counter-clockwise from +z (`:318–322`), so the facet normal points out of the substrate, towards the
    particle.
- **The no-bond runs have no point record** (`bond none`: no `hvi_points.bin`). The material points are the §59 bond
  points (spec §2), and the §59 decks are the §57.4 I1 decks with only the bond lines changed. Checked here: for each
  no-bond run, `facets.txt` (sha256) and the deck's `/NODE` block (sha256) are **identical** to those of the §59 run
  named in the table (`points_facets_equal`, `points_node_block_equal` = 1 for all five). So the §59 `.last` (facet,
  q, reference position, w) gives the same material points on the no-bond run's substrate skin. The script repeats
  §60's construction check (part 1: the reference skin rebuilt from this run's own deck at the points equals that
  `.last` to 10⁻⁹ R) on every run, and part 2 (frame 0 within the float32 bound) on each run's own frame 0.
- Point counts as §60/§59: 23 328 / 96 800 / 394 272 (R/8 / R/16 / R/32); r is the reference radius √(x² + y²) of
  the point, bins k = floor(r / 0.05 R).

## K3. Skin rebuild and the partner ray cast, against the engine (`hvi_facet.F90` at a9d2b18b4)

- **Vertices:** x_v = Σ_k w_k x(uid_k) every cycle (`hvi_facet.F90:81–86`); the script uses §60's `Skin.vertices`
  (`bf_parta.py`, 45bdedeae), from the frame's float32 positions by stable NODE_ID.
- **Facet normal:** n = (x₂ − x₁) × (x₃ − x₁) / |…| in `facets.txt` vertex order (`tri_geom`, `:274–281`, called at
  `:88`); outward by construction, checked at the reference (`:516–528`). The script uses the same formula on the
  current skin for n_X (the substrate facet holding X).
- **Gap sign:** the engine's gap is g = (x_u − x_l)·n_l with the particle facet as lower (§60 preflight P3). The ray
  cast here uses the substrate normal: g = (x_Y − x_X)·n_X, positive when the particle surface is above the substrate
  surface along n_X, i.e. open, as the spec's "positive when open".
- **Ray cast** (spec §2): the line x_X + g n_X, g ∈ [−s, s], against every particle-skin facet (Möller–Trumbore, with
  the hit's barycentrics in the facet's vertex order); candidate facets from a k-d tree of particle facet centroids
  within s + the largest centroid–vertex distance of the frame (a necessary condition for a hit with |g| ≤ s). The
  partner is the hit of smallest |g|; its facet and barycentrics are the material point Y.
- **s:** the deck's particle spacing, `fi_meta.json` `s` = R/n: 1.25 / 0.625 / 0.3125 µm at R/8 / R/16 / R/32.

## K4. Readings I will take unless told otherwise (each listed in §61)

1. **s** is the particle spacing R/n (K3); the spec uses s without defining it here, and s is the spacing throughout
   the facet work (`fi_meta.json`, §56).
2. **The ray is the full line** through x_X along n_X, both signs of g, |g| ≤ s; a hit exactly on a shared edge or
   vertex (barycentric tolerance 10⁻¹²) goes to the facet of smaller |g|, then the lower facet index.
3. **Times off the frame grid** (t_rb, t_rb + 5 ns, t_rb + 10 ns): the frame nearest in time (as §60's adopted
   reading 1). t_rb is the first T01 record with particle ZMOM ≥ 0 (diagnostic amendment 1 Q-4), per run.
4. **s_off at t_rb** is defined for points with t₁ ≤ t_rb (contact begun), in contact at t_rb or not; **s_off at
   t_sep** for points with a t_sep. A point in contact at the last frame has no t_sep; a point never in contact has no
   t₁. Bin means are over the defined points; a bin with no defined point has no mean, and a judged bin without a mean
   on either side is reported and left out of that ε.
5. **W** in ε is the bin's reference weight (Σ w of all its points) on run b, the reference of the comparison.
6. **g_open** is reported where X has a partner at that frame; a point without a partner (no hit within s) is counted,
   not given a value.
7. **Sampling check:** L recomputed from the odd frames only (1, 3, …, 51), consecutive in that subsample and both in
   contact; flagged where the bin means differ by more than 5 % of the full-frame mean.
8. **C16 and C32:** s_off at t_rb only (spec §5), from §60's cached skins of the same frames (`frames_C16.npz`,
   `frames_C32.npz`, built by `bf_parta.py` 45bdedeae), after the frame-0 check.
9. **"L split at the time the contact edge passes"** (spec §5, optional): no clean definition is found. With the
   in-contact rule above, the edge passes X outward at t₁ and inward at t_sep, which already bound L. A split at the
   time of the largest contact radius would be a new definition, so it is not reported.

## K5. Cost

Frames are converted and cached once per run, as §60 (B32 and J32 about 73 MB a frame). Free disk 47 GB on C:,
23 GB RAM. No engine time.
