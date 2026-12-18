# VCI rung check (route 1(b) Stage 2): preflight (task 2026-12-19-a)

Spec `docs/research/vci-rung-check-2026-12-18.md`, frozen as drafted in a9ee3d8. Committed before any code or run.
Engine base `cs21-vciskin` 66a438cb6 (§72). Fork scripts on `cs14-bondpt`; engine code on a new branch (P1.4).

## P1. S0 realisation

### P1.1 What the engine does now (66a438cb6, `hvi_facet.F90`)

- **Vertices** (`facet_step`, lines 108–115; `setup`, 627–634): x_v = Σ_k w_k x_k + d_v with `contact.facet_offset =
  on` (d_v constant, read at the end of the vertex line).
- **Forces back** (lines 326–331): ffp_sp(:, m) += w_k · fvf(:, v), all three components.
- **No vertex velocity** is used; the contact force depends on vertex positions only (W_d = 0 in facet mode, §56.2).
- **Outward check** at setup: n_f · (centroid_f − body centroid) > 0 for every facet, else fatal.

A plane vertex needs x_v with its plane-normal component zeroed and the rest from its particle. No vertex-weight
combination can do that per component, so **S0 needs a small engine key** (option (b) again).

### P1.2 The key: `contact.facet_plane = on`

- Requires `contact.facet_offset = on`. Each vertex line ends with an integer mask after the offset:
  `nw uid w ... dx dy dz m`, m = 0 (none), 1 (plane x = 0), 2 (plane y = 0), 3 (both: the poles and the substrate
  corner column).
- With W_v = diag(1 − b₁, 1 − b₂, 1) (b₁, b₂ the mask bits):
  - **position:** x_v = W_v Σ w x + d_v, in `facet_step` and `setup`. The deck writes d_v with zero masked components
    (setup checks |x_v0 masked| ≤ 10⁻¹² of the facet spacing, else fatal);
  - **force:** ffp_sp(:, m) += w_k · W_v fvf(:, v), so the plane-normal component at a plane vertex is not applied
    (spec S0, item 3). It is the transpose of the kinematics, so the contact energy stays conservative.
- **Only coordinate planes through the origin,** as in every quarter deck (slide planes x = 0, y = 0).
- **Key absent:** the code paths are unchanged (no extra read; masks not allocated).
- **About 30 lines.** Also listed: the number of plane vertices per mask.

### P1.3 Facets (deck side, `vc_cs22.py`)

**One weight per vertex (1.0 on its own particle), constant offsets, as §72.** A particle may now drive up to four
vertices: its own, one per plane, and a pole or corner vertex.

- **Substrate quarter** (plain lattice, x, y ≥ 0, z ≤ 0):
  - **Faces:** the top, bottom, x = Lx and y = Ly faces, each a structured grid of its own vertices (offset ½ s Σ n, as
    §72), extended to the planes.
  - **Plane vertices:** a face particle in the column next to x = 0 (X = ½ s) gets a vertex at X_v = (0, Y + d_y,
    Z + d_z), mask 1; the same for y = 0, mask 2. The corner column gets mask 3.
  - **Quads** split into two triangles, outward.
  - The ½ s strip of §72.1 item 6 becomes two ½ s cells on each side of the plane, cut at the plane.
- **Sphere quarter** (B lattice; skin = outer shell projected to R about the fitted centre c on the axis, as §72):
  - **Plane row:** the real skin vertices of the §72 full-hull facets that cross x = 0 (or y = 0).
  - **Plane vertex:** for each plane-row particle p, X_v = c + R · normalize(W(q_p − c)) on the plane's great circle,
    d_v = X_v − W X_p (masked component 0). This is the mirror-pair mean of the particle and its image, radially
    projected to R as every sphere vertex is.
  - **Pole vertices:** the bottom pole (the impact point) and the top pole get mask 3, driven by the skin particle
    nearest the axis in the bottom (top) cap.
  - **Plane-vertex duplicates:** if two plane vertices of one plane lie within 0.25 s of each other, the one of the
    particle nearer the plane is kept.
  - **Triangulation:** the convex hull of the four-fold mirror of all vertices (plane vertices map to themselves). A
    facet is the quarter's if all three vertices have x ≥ 0 and y ≥ 0. Row check: no hull facet crosses a plane.
    Argument: a facet containing a mirror pair (a, a′) has a's plane vertex, the arc midpoint, inside its
    circumcircle, so it cannot be Delaunay. Crossing facets of other pairs are checked, not assumed.
- **Both bodies:** one `facets.txt` (offset and mask on every vertex line), one `vci.txt`.

### P1.4 S_I from exactly these facets

S_v = Σ_{f ∋ v} A_f n_f / 3 over the quarter's facets (reference). **S_I = Σ_{v of I} W_v S_v.** A plane vertex's share
goes to its particle, without its plane-normal component.

**Why W_v** (reading R1; it is the spec's "share going to its particle" made consistent with S0's force rule):
- In the full body the plane vertex is driven by the mirror-pair mean (weights ½, ½), so particle p receives
  ½ S_v^full.
- S_v^full = S_v^q + mirror(S_v^q) = 2 W S_v^q, so ½ S_v^full = W S_v^q.
- The dropped component is the slide-plane reaction, as in §72's C0 note.

S0c tests it; if the reading were wrong, the quarter patch would not be consistent.

**Coupon and free-press blocks** (R1, R2) have no symmetry planes: their S0 skin is the closed box skin of each block,
with mask 0 everywhere. The 9.6° blocks (C2 coupons, U05) are built in the block's own frame.

### P1.5 Checks S0a–S0d (spec; readings)

- **S0a:** Σ_f A_f per face against the quarter's physical face areas (substrate: top and bottom Lx Ly, sides Lx Lz
  and Ly Lz; within 10⁻¹²); sphere: total against πR², reported.
- **S0b:** **open question Q1** (below).
- **S0c:**
  - **Static cases:** `vc_operator.py` with the new S_I: T2 and T3 quarter with images (uniaxial, hydrostatic for T3,
    the amendment-1 deviatoric state), full-body shear (mirrored S_I, no planes), and C0, at R/8, R/16, R/32;
    consistent if E_int, E_skin, E_net ≤ 0.01.
  - **Full-body S_I:** the mirror of the quarter's. Plane and pole vertices are shared (weights ½ / ¼), and the shares
    add up to the quarter's W_v S_v.
- **S0d:**
  - **Branch:** `cs22-facetplane` from 66a438cb6 (worktree `~/oc_runs/wt_cs22` of `~/sph-hvi-contact`), committed and
    pushed before building; installed in `~/oc_runs/ocroot_<sha>`.
  - **T-A0:** the 55-run suite with keys absent, as §72 (`a0_compare.py`, A0_FILES the four suite files).
  - **N0″:** the §69 B0 deck, keys absent, against N0′ (§72).
  - **N1″:** the N1′ deck (offset on, d = 0) plus `contact.facet_plane = on` and mask 0 on every vertex, against N1′.
    It shows the mask path with m = 0 changes nothing.
  - **How:** byte comparison, restart trailers excepted, as §69 / §72.

## P2. R1 coupons

- **Decks:** the thirteen §56 coupons as §71 K2 (`~/oc_runs/hvi_fc/decks/FC<case>tlb`: FA, FO, FR at 1 / 0.5 /
  0.25 µm; FC, FU at 0.5 / 0.25 µm).
  - **Already plain:** the blocks are plain cubic lattices (12–48 per side, 8–32 layers).
  - **Changed:** `facets.txt` is replaced by the closed box skin of both blocks (mask 0). On the facing faces the
    reference vertex positions equal §56's (the physical face, edges included); only the kinematics change (one weight
    + offset, not 1.5 / −0.5). New `vci.txt` from the same facets. Sidecar + `contact.facet_offset = on`,
    `contact.facet_plane = on`, `tl.vci = vci.txt`.
  - **Unchanged:** everything else.
  - **Deck checks:** card diff, and the facing-face vertices equal §56's reference positions (10⁻¹² s).
- **Engine:** the S0 build.
- **Runs:** 2 threads each; §56 took minutes per run (§71 K2 likewise).
- **Judged:** valid as §56 (`kw_check.py` K2 path); |ρ_A − ρ_A,§56| ≤ 10⁻³ on all thirteen; |ρ_W − ρ_W,§56| ≤ 10⁻³
  on the nine C1, as §71 K2, since ρ_W is defined on C1 only. τ on C2 is reported.

## P3. R2 free press

- **Decks:** `fi_cs13.i0p_deck` geometry (A05; U05 = 9.6°), the I0′ loads, ramp, hold and constraints (/BCS 111
  bottom, /BCS 110 + /CLOAD top; F₁′ = 30 MPa × A_∩: 1.0800·10⁻³ / 1.0033609·10⁻³ N; t_r 21.667 ns, t_end 35.209 ns;
  window t ≥ 32.500 ns).
  - **Blocks:** the I0′ blocks are already plain cubic lattices (`cubic_net`, LAW2 elastic below 30 MPa). Only the
    skins change: closed box skins on both blocks (S0), one `facets.txt` and one `vci.txt`.
  - **Gap shift:** the rigid gap shift is re-solved as I0′ did, gap in [0, 10⁻¹⁵ m].
  - **Modes:**
    - **VCI:** `tl.vci`.
    - **VCIMR:** `tl.vci` + `tl.vci_mr`.
    - **off:** no `tl.vci`, same facets.
- **Judged (as §57.3):**
  - dt_min ≥ 0.2 dt_first;
  - max |R| ≤ 0.02 W_in, with R(t) = ΔW_ext − ΔB_E;
  - mean total facet normal force over t ≥ 32.5 ns within 1 ± 0.05 of F₁′.

  `fi_cs13.i0_run / i0_judge` logic, with B_E extended as P5 (reading R2: the VCI work enters the energy residual as it
  enters B in R3).
- **Reported:**
  - ε_p,max;
  - net VCI force and impulse (`tl_diag` f_int_sum_z, p_drift_z);
  - the layer forces in the centre columns against P·S_I. These come from a second, identical run with
    `tl.force_dump` at three cycles in the window, chosen from the first run's `tl_diag` (cycle column). The second
    run's `tl_diag.csv` must equal the first's byte for byte (same thread count), otherwise the layer forces are not
    reported.

## P4. R3 elastic impact

- **Decks:** the §72 P8 / P16 / P32 decks (B-lattice sphere, plain substrate, `al_cs22.build` face_split "lattice"),
  with S0 skins and:
  - **elastic cards:** `/MAT/LAW4` (both parts) Johnson–Cook A 148.4 MPa → **1.0·10¹² Pa**; B, n, C, m, T_melt and
    the /EOS/GRUNEISEN card unchanged. The largest von Mises stress in Hertz is about 0.6 p₀ ≈ 3.5 GPa ≪ 10³ GPa, so
    ε_p = 0, checked as ε_p,max = 0 in every run;
  - **velocity:** `/INIVEL/TRA` −600 → **−50 m/s**;
  - **end:** `/RUN` t_end = 2.5 t_H, computed below; `/TFILE`, `/ANIM` and `tl.out_interval` keep 200 / 50 / 200
    records over the run.
- **Hertz** (sphere on a half-space; E 70 GPa, ν 0.35 from the card; ρ 2700; R 10 µm; V 50 m/s; full-sphere mass):
  - E* = E / (2(1 − ν²)) = 39.886 GPa; m = 1.1310·10⁻¹¹ kg;
  - δ_max = (15 m V² / (16 E* √R))^(2/5) = 5.36·10⁻⁷ m;
  - a_max = √(R δ_max) = 0.231 R; t_H = 2.87 (m² / (R E*² V))^(1/5) = 31.6 ns;
  - F_max = (4/3) E* √R δ_max^(3/2) = 0.0660 N; p₀ = 3 F_max / (2π a_max²) = 5.88 GPa (0.084 E).

  The values are recomputed in the deck rows with full precision.
- **End time:**
  - **Set:** t_end = max(2.5 t_H, t_sep + 10 ns) is set as 2.5 t_H ≈ 78.9 ns.
  - **Checked:** after each run, t_sep + 10 ns ≤ t_end, with t_sep the last time the total contact force is nonzero
    (interface file). If it fails, that run is repeated longer, with its own row.
  - **Initial gap:** the facet gap is 2.5·10⁻⁹ / 3.1·10⁻¹⁰ / 3.8·10⁻¹¹ m (P8 / P16 / P32, §72 decks), < 0.1 ns at
    50 m/s.
- **Modes:** VCI (judged), VCIMR (judged), off (reported); R/8, R/16, R/32.
- **Current host (reported):**
  - **Deck:** the §57.4 / §63 I1 B16 deck (F2 substrate and skin, MLS N = 16 sphere skin) with the same elastic cards,
    velocity and end.
  - **Engine:** the S0 build with all new keys absent, neutral by T-A0 / N0″.
- **Validity (judged):**
  - normal termination;
  - mass unchanged (T01 body mass over the deck mass, 1 ± 10⁻⁶, as §71);
  - no particle above 3 V (`out.energy` v, as the I1 code; if absent, the largest |v| from the anim frames);
  - dt_min ≥ 0.2 dt_first.
- **Contact impulse, separation, F_max, a_max:** from the interface file (total facet normal force; contact radius
  from the active patch extent, as §71.7).

## P5. B and the momentum bookkeeping with the VCI work

- **B (§57.3 / I1 code, `fi_cs13._B`):** B = (KE + E_int + E_c − W_hg − W_visc − W_wall + W_d) / KE₀.
- **With VCI:**
  - **B_VCI = B − W_vci / KE₀,** with W_vci = Σ_bodies `w_vci` from `tl_diag.csv` (∫ f_vci · v dt, `tl_mod.F90:1038`;
    with `tl.vci_mr` the column includes the restoring force's work, `tl_mod.F90:1124`).
  - **Why subtract:** the VCI force is part of the internal force but its work is not in E_int (E_int integrates the
    stress power), so it enters like the hourglass work.
  - **Judged:** |B_VCI − 1| ≤ 0.02 at every `tl_diag` record. B without the VCI term is reported.
- **Momentum (plain VCI):** **open question Q3** for the reading. Per body, from `tl_diag.csv`:
  - **p_drift_z:** the time integral of the net TL internal force in z (VCI term included; without VCI it is round-off);
  - **contact impulse J_b:** |pz_end − pz_0 − p_drift_z,end|;
  - **ratio:** max_t |p_drift_z(t)| / J_b, as §23 ("largest over the run") and `tl_cal5_skin.vci_drift`.
  - **For VCIMR:** p_drift_z (restoring force included) is round-off by construction and is reported; p_vci_z (without
    the restoring force) is reported too.
- **Guards (inventory item):** `tl.cond_max` and `tl.smin_min` are **fatal stops, not corrections**
  (`tl_mod.F90:364–367`): they never "act" on a particle in a run that terminates normally. Reported per run: the
  listing's largest condition number and smallest singular value over the bulk value, against the two thresholds. A
  normal termination means a count of 0.
- **Contact force on particles without S_I (reported):** from the interface file's per-particle facet forces,
  Σ |f_c| on particles with S_I = 0 over Σ |f_c|, the largest over records. It is zero by construction (every vertex
  has weight 1 on a skin particle).

## P6. R4 plastic smoke

The §72 P16 deck (600 m/s, I1 cards, plain substrate) with S0 skins and the selected form(s), to 0.5 D/V. Reported:
- the I1 validity quantities (normal termination, mass, B_VCI, max |v| / V, dt);
- the guard A_hg (`hg_switch_guard.csv` definition).

No u, no interface kinematics read.

## P7. Run costs (estimates)

| Item | Runs | Threads | Each | Total |
|---|---|---|---|---|
| Build | 1 | 16 | 0.5 h | 0.5 h |
| T-A0 | 55 | suite | | 2.5 h |
| N0″, N1″ | 2 | 1 each, concurrent | 2.6 h | 2.6 h |
| R1 | 13 | 2 | 2–30 min | ~2 h |
| R2 | 6 (+6 dump reruns) | 2 | ~10 min | ~2 h |
| R3 R/8 | 3 | 8 | ~10 min | 0.5 h |
| R3 R/16 | 3 + host | 8 | 1.3–2 h | ~4 h (2 concurrent) |
| R3 R/32 | 3 | 24 | ~5–8 h | ~15–24 h (one at a time; RSS about 13 GB) |
| R4 | 1–2 | 8 | 15 min | 0.5 h |

The R/32 estimate scales §71's K32 (14 h on 24 threads, F2 deck) by the plain deck's 3.3× larger dt (§72.1 item 3).
The 50 m/s run spans 2.4 D/V-equivalent time instead of 2.0. Memory: one R/32 at a time, VMEM 64 GB as K32. Every
run row is committed before its quantities are read.

## P8. Open questions to the modeller (asked before any S0b judgement)

- **Q1, S0b with constant offsets.**
  - **The conflict:** a vertex follows its particle with a constant offset, x_v = W_v F X_p + d_v. So under x = F X it
    is at F X_v − (F − I) d_v, not F X_v. |d_v| is up to ½ s √3 (substrate corners) and about ½ s on the sphere, so
    the miss is about ε |d_v| ≈ 9·10⁻⁴ s at ε = 10⁻³, not 10⁻¹² s.
  - **This is §72's construction:** "the constant offset does not rotate with the surface", deferred to Stage 3.
  - **Proposed:**
    - S0b judges x_v = W_v (F X_p) + d_v within 10⁻¹² s (the construction holds) and plane vertices on their plane
      within 10⁻¹² s;
    - max |x_v − F X_v| / (ε s) is reported.
- **Q2, S0b shear on the quarter.** F = I + ε e_x⊗e_z does not map the plane x = 0 to itself, so a plane vertex cannot
  both stay on x = 0 and follow F X_v (the reason for amendment 1). Proposed:
  - S0b on the quarter with the plane-compatible F (uniaxial, hydrostatic, the amendment-1 deviatoric state);
  - shear on the full body (four copies, plane vertices shared by mirror pairs), as amendment 1 does for S0c.
- **Q3, the momentum rule's reading.** Proposed (as §23 and `tl_cal5_skin.vci_drift`):
  - per body (sphere and substrate, both judged);
  - the largest |p_drift_z(t)| over the run over that body's contact impulse |Δp_z − p_drift_z,end|;
  - ≤ 0.02 at R/16 and R/32, and R/32 ≤ 0.6 × R/16, for each body.
- **Q4, R2's residual with VCI.** Proposed: the VCI work enters the §57.3 residual as in B_VCI (P5). The residual
  without it is reported.

Nothing in S0b, R2's residual or R3's momentum is judged before the answer. The S0 code, the build, the neutrality
runs, S0a and S0c do not depend on Q1–Q4 and go ahead.
