# Skin-weight check: preflight (task 2026-12-18-b; spec skin-weight-check-2026-12-17.md, frozen as drafted in df85ba6)

Written before any K deck, engine run or K check. The u-formula script `hvi/scripts/kw_check.py` (fork `cs14-bondpt`
63dee21b0, t_rb comparison fixed in c9dc6b58b) was committed and run before this file, because the preflight item
"the u formula on the M0 rows" needs it (deviation; its rows are committed with this file). Fork sources cited at
`2bcd9546b` unless said otherwise.

## P1. `facets.txt` format (engine reader `hvi_facet.F90:590-626`; deck writer `fi_cs13.py` `write_facets`)

- Line 1: `nv nf` (a comment after `#` is ignored).
- `nv` vertex lines: `nw uid_1 w_1 ... uid_nw w_nw`, 1 <= nw <= mw = 16. Each vertex is the affine combination
  x_v = Σ_k w_k x_p(uid_k) of the **current** particle positions, every cycle (`hvi_facet.F90:24, 111`). The reader
  stops if the weights do not sum to 1 within 1e-12, if the particles lie in two bodies, or if a uid is unknown. The
  first particle is the vertex's primary (`vprim`), which gives the facet its body, flow stress, B and s (`:610, 617,
  655-656`).
- `nf` facet lines: three 1-based vertex indices, outward order.
- Contact forces go back to the particles with the same vertex weights (`:323-327`), and the Gershgorin time-step
  stiffness uses them too (`stiff`, `:356-382`).

**I1 B substrate vertices** (`fi_cs13.substrate_vertices`): one vertex per layer-1 column. Its weights are the in-plane
weight (1 inside; 1.5 / −0.5 on the outer row and column and on the planes x, y = 0) times the normal weights
(1.474409, −0.474409) on layer 1 / layer 2 (depths 0.5 s and 1.553944 s; `fi_meta.json` `sub_wn1`, `sub_wn2`). The
layer-1 particle comes first, so `vprim` is in layer 1. The sphere skin (MLS, 16 particles per vertex) is listed
first, then the substrate vertices.

| Deck | `facets.txt` sha256 (16) | nv / nf | Sphere vertices / facets | Substrate vertices |
|---|---|---|---|---|
| B8 | 5911fcf95d2103d0 | 920 / 1683 | 136 / 225 | 784 (28²) |
| B16 | 8af6814f2e645142 | 3601 / 6891 | 465 / 841 | 3136 (56²) |
| B32 | 9cde0191bd5f5fbb | 14314 / 28006 | 1770 / 3364 | 12544 (112²) |

## P2. How K is realised: (a) deck only

`facets.txt` takes per-vertex particle weights, so the K skin's particle part is written directly. The constant
offset is realised by moving the particle body instead.

- **Substrate vertex lines:** only the layer-1 entries of each line are kept, in the same order (so `vprim` is
  unchanged). Each weight is the in-plane product alone: the old weight divided by w_n1, snapped to the exact product
  of {1, 1.5, −0.5}, with the snap checked to 1e-12. Normal weights become 1 / 0, and the sum stays 1.
- **Sphere vertex lines and all facet lines:** byte-identical.
- **Particle body:** every node of `/SPHCEL/1` (the particle part; `/GRNOD/NODE/11` lists the same nodes) is moved by
  −d in `/NODE`, written in the deck's own format (`%10d` and three `%20.12g`). d is the mean of
  d_v = X_v(F2) − Σ_i w_i X_i(K) over the substrate vertices, from the deck positions. By the construction d =
  (0, 0, 0.5 s): F2's normal weights put the vertex on z = 0, the layer-1 plane is z = −0.5 s, and the in-plane
  weights are the same on both skins. **K1 checks that d_v is constant to 1e-9 s.**

**Why this is the spec's formula.** Write x_v^K = Σ w_i x_i + d for the skin of the formula, with the particle in its
deck position. The realised skin is Σ w_i x_i, with the whole particle body (particles and their MLS skin, Σ w = 1)
translated by −d. Every gap between the two skins is then the same as in the formula. Every force is translation
invariant, so the particle's motion is the formula run's motion translated by −d, provided nothing else couples the
bodies or depends on absolute z. That condition was checked:
- **Cross-body particle forces:** in facet mode the pair contact and the pair bond are skipped, for real neighbours and
  for symmetry ghosts (`hvi_contact.F90:170, 193`). TLSPH neighbours are restricted to one body (`tl_mod.F90:261`).
  The colour normals (`surface.normal = colour`, `nout_sp`) feed only the pair law and the output (`hvi_contact.F90:174,
  198`; `hvi_out.F90:321`).
- **Facet interface:** it works on the vertex positions; the search, overlap and gap are relative. The outward-normal
  check at the first call uses each body's own centroid (`hvi_facet.F90:631-650`), which moves with that body.
- **Deck cards** (`AL16_0000.rad`; the same set on B8 and B32): `/NODE`, `/SPHCEL`, `/PART`, `/PROP/TYPE34`,
  `/MAT/LAW4`, `/EOS/GRUNEISEN`, `/GRNOD/NODE`.
  - `/INIVEL/TRA` is −600 m/s on the particle node group.
  - The fixed substrate bottom (`/BCS/60` on `/GRNOD/NODE/60`) is unchanged.
  - `/SPHBCS/SLIDE/1, 2` use `/FRAME/FIX/101, 102`, which have their origin at (0, 0, 0) and normals x and y. A shift in
    z leaves both planes unchanged.
  - `/TH/PART` is unchanged.
  - Engine file `_0001.rad`: `/RUN`, `/TFILE`, `/PRINT`, `/DT`, `/ANIM/DT` and the animation fields are all in time.
  - No gravity, no rigid wall.
- **Sidecar keys** (`_hvi.inp`): none is a position.
- **Output and post-processing:**
  - u_r is radial and t_rb is a momentum, so neither depends on z.
  - The contact radius uses the current radius.
  - The penetration is a gap.
  - `fi_meta.json` `centre` is moved by −d, and `k_shift_m` is added.

**Not bitwise.** The coordinates are rounded to 12 digits (relative ≤ 5e-13, about 1e-17 m), and the neighbour
buckets change, so the summation order changes. A K run is therefore equal to the formula run only to round-off, as
every run on a different deck is.

**(b) rejected:** (a) is exact, needs no build and no T-A0, and leaves the engine at §63's build.

## P3. Engines and runs

- **K8, K16, K32:** `2bcd9546b` (`~/oc_runs/ocroot_2bcd9546b`), as §63 and D5. §63's M0 rerun on it gave u equal to
  §61's B16 in every bin (difference 0.0).
- **Threads and memory:** K32 on 24 threads with `VMEM_GB=64` (B32 attempt 2: 13.3 GB RSS, 74 284 s). K16, then K8,
  on 8 threads with `VMEM_GB=20` alongside it.
- **K2 coupons:** `f3d4feb90` (`cs13-facet`), §56's own build, so that the skin is the only difference from §56.

## P4. Model checks (decks and script committed before they are computed)

- **K1, kinematics** (on each K deck):
  1. d_v constant: max |d_v − d| ≤ 1e-9 s.
  2. Each K vertex plus d equals the F2 vertex: ≤ 1e-9 s.
  3. Under a rigid translation of the substrate the K vertices translate exactly: ≤ 1e-12 relative, in float64.
  4. The moved particle nodes differ from the B deck by −d: ≤ 1e-9 s.
  5. The sphere skin built from the moved nodes equals the old sphere skin minus d: ≤ 1e-9 s.
- **K0, static:** `dw_operator.py` D3 (the §70 slab and operator, V0-verified), with skin weights (1, 0) on layers 1
  / 2. E_vw = Σ|f_int + f_skin| / Σ|f_skin| over layers 1–2 at R/8, R/16 and R/32, for both shear and uniaxial.
  Limit: E_vw ≤ 0.025 for all six.
- **K2, coupon:** all twelve §56 C1 and C2 decks (FA, FO and FR at 1, 0.5 and 0.25 µm; FC and FU at 0.5 and
  0.25 µm). FU05M2 (C3, the master swap) is not a registration and is left out. In each, the lower block's face skin
  becomes K (face layer only), and the upper block is moved down 0.5 s, so that every skin gap is as in §56. Judged:
  |ρ_A − ρ_A(§56)| ≤ 1e-3 on all twelve runs, and |ρ_W − ρ_W(§56)| ≤ 1e-3 on the nine C1 runs. τ is reported. §56's
  validity rules apply.

## P5. The u formula on the M0 rows (`skin_weight_checks.csv`, item "M0 u formula")

`kw_check.py m0` builds the F2 vertices from the B deck's `facets.txt` (its own parser) and the particle positions of
animation frame 1 and frame k_rb. It then takes the §59 bond points (facet and barycentrics of the `.last` of C8, C16
or C32) and the §61 point set (t1 ≤ k_rb, γ = 0.2, `hvi_ik/pts_<case>_g0.2.npz`), and forms the w-weighted bin means.

**Result: equal to `interface_kinematics_ur_rb.csv` (γ = 0.2) in all 65 bins** (B8 23, B16 22, B32 20). The difference
is 0.0 R in every bin, n is equal, and t_rb is equal (23.00082, 23.33395 and 24.00031 ns). The limit was 1e-6 R.

## P6. Readings, fixed now (before any K run exists)

- **R1, the point set.**
  - The bond points are §61's for the mesh: K8 from C8, K16 from C16, K32 from C32.
  - A point counts when it is in contact by the run's own t_rb (t1 ≤ k_rb, γ = 0.2, §61 amendment 2 and §63 R1). This
    is decided on the run's own interface: the cast of the points on the K skin against the particle skin, both in
    the K run's frames.
  - The F2-formula point is not the surface the engine contacts in a K run, so the contact test cannot be made on it.
- **R2, u.** u_r of each point on the F2-formula skin (P5's code on the K run's frames), between frame 1 and frame k_rb,
  then the w-weighted bin mean. Layer-1-only u (the same points on the K skin) is reported beside it; the constant
  offset d does not enter u_r.
- **R3, references.** u_B16, Δ_ref = u_B32 − u_B16 and W (B16, γ = 0.2) come from §61's committed rows; Σ W |Δ_ref| is
  6.20. Bins 0–18.
- **R4, the quantities.**
  - S_K = Σ W |u_K16 − u_B16| / Σ W |Δ_ref|.
  - T_K = Σ W (u_K16 − u_B16) sgn Δ_ref / Σ W |Δ_ref|.
  - D_K = Σ W |u_K32 − u_K16| / Σ W |Δ_ref|.
- **R5, classes** (spec §5): no effect if S_K ≤ 0.1; converges if S_K > 0.1 and D_K ≤ 0.5; moves only if S_K ≥ 0.3
  and D_K > 0.8; partial otherwise. The rows are disjoint.
- **R6, stops.**
  - A judged bin with no point in contact by t_rb leaves the run not determinable, and the script stops (stop and
    ask, as §63 R5).
  - If a judged bin's contact W fraction on a K run differs from the B run of the same mesh, it is reported. It is not
    a stop: R1 decides the set.
- **R7, validity** (I1 limits, amendment 4, the code of `fi_cs13.i1_run` and `dw_cs19.d5run`): normal termination,
  2.0 D/V reached, particle mass unchanged to 1e-6, B in [0.98, 1.02] at every `tl_diag` record, particle speed
  ≤ 3 V in every frame. Rows are committed before any u is read.
- **R8, reported only.**
  - e(off): ZMOM / MASS / V at the last T01 record, against 0.0766 / 0.0639 / 0.0692 (§57.4).
  - a(t_rb): `edge_energy.contact_radius` at the interface record nearest t_rb.
  - Largest penetration: max(−g)/s over the points in their contact interval at k_rb (the K-skin cast). The B
    values (§61 cast) are given beside it.
  - Guard A_hg: `hs_check.a_hg` at the run's guard frame, against `hg_switch_guard.csv` (M0, B8, B32). Qualified by
    the triage, not judged.
  - Skin p_n near the axis: Σ fcz over the substrate particles in the contact list with current r ≤ 0.05 R, divided
    by the quarter disc π(0.05 R)²/4. Taken at the record nearest t_rb and as the maximum over records. Over a whole
    column it is the same total on both skins, because the layer-2 forces of F2 are inside the sum.
