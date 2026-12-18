# VCI static check: preflight P0a–P0d (task 2026-12-18-c; spec vci-static-check-2026-12-18.md, frozen as drafted in dda2f23)

Written before any deck, S_I file, engine build, engine run or operator evaluation. Engine sources are cited at
`1b25ed8ab` (`cs16-hgvisc`, = `2bcd9546b` + cs15/cs16 + `tl.force_dump`). The VCI code (`vci_setup`, the P̄ / ξ
term of `tl_force`, `tl_vci_restore`) is the same at `2bcd9546b` and `1b25ed8ab`: `git diff` shows only the declaration
lines.

## P0a. Skin particles, vertices and facets per body

**Substrate:** the I1 block on the plain lattice (Q3). It is the quarter x, y ∈ [0, 3.5 R], z ∈ [−3 R, 0], with slide
planes at x = 0 and y = 0 and the bottom fixed.
- **Lattice:** columns at ((i + ½) s, (j + ½) s); layers at depth (k + ½) s with V = s³. This is
  `tl_cal5_flatface.face_split(..., "lattice")`: one part, no shift, no mass change.
- **External faces:** top z = 0, sides x = 3.5 R and y = 3.5 R, and bottom z = −3 R. The planes x = 0 and y = 0 are
  not faces; they carry no facets.
- **Skin particles:** the outermost lattice layer of each external face. That is every column's top particle, the
  outermost column on each side face, and the bottom layer.
- **Vertices:** one per skin particle, at X_v = X_I + ½ s Σ n_f over the faces the particle belongs to. A top-face
  particle sits at z = 0 directly above it. An edge or corner particle sits on the block's edge or corner. d_I =
  X_v − X_I is the constant reference offset.
- **Facets:**
  - The full body is the quarter mirrored at both planes (four copies). Its box surface is a structured grid of the
    vertices on each face, each quad split into two triangles, and it is closed.
  - S_I = Σ_{f∋I} A_f0 n_f0 / 3 on that full surface. A real particle gets the mean of its four mirror copies mapped
    back. This is the rule of `tl_cal5_skin.sphere_S` (VCI-DESIGN §9), applied to the box.
  - The facets the images need, between a real vertex and its mirror copy, lie in a strip ½ s wide along each
    plane. They enter S_I.
- **Bottom boundary condition:** in the deck the bottom layer is fixed (`/BCS/60`, 111). Its S_I (bottom face) still
  enters ξ. In a run the fixed particles' VCI force goes into the support reaction. In the static tests the bottom
  face is an external face like the others, as the spec asks.

**Sphere:** the I1 particle sphere is the conforming sphere: the outer shell lies at R − s/2 about a fitted centre on
the axis (`sphere_S` checks this to 10⁻⁶ s). The rule is the old triangulated skin (SPEC-TL-b 8.5,
`tl_cal5_skin.sphere_S`):
- **Skin particles:** the outer shell (|X − c| > R − 0.75 s).
- **Vertex:** X_v = c + R (X_I − c) / |X_I − c|.
- **Facets:** the convex hull of the vertices mirrored to the full sphere, which is closed by construction. S_I of a
  real particle is the mean of its four mirror copies mapped back.
- **Why this rule:** it gives a closed triangulation with exactly one vertex per skin particle. A test on the I1 B
  decks found a convex hull with every mirrored point as a vertex: 176 / 734 / 3029 shell particles at R/8 / R/16 /
  R/32, Σ S_z / Σ |S| ≤ 3·10⁻¹⁸. The I1 MLS skin's particle set is not a one-vertex-per-particle set (16 particles
  per vertex), so it cannot give one.
- **Centre:** the fit of `sphere_S`. It is compared with `ti_cs12.sphere_centre` (the I1 decks' centre) and the
  difference is reported.

**Contact facets (`facets.txt`):** for each body, the facets of the full triangulation whose three vertices are real
(copy 0), in outward order.
- The strip facets along the planes (substrate) and the plane-crossing hull facets (sphere) are not in it: the facet
  contact has no images.
- So S_I and the contact facets are the same facets except along the symmetry planes. In Stage 1 this enters nothing
  judged: T1–T3 apply P·S_I directly, and V0′ compares operators. It is listed for Stage 2: within ½ s of a plane,
  the contact load a particle gets differs from its P·S_I share.

**T1 slab:** the §70 periodic slab, plain lattice (16 layers, 64 columns). One vertex per top particle at z = 0, a
periodic structured triangulation, S_I on the top face only. The bottom three layers are excluded from every measure,
as in the spec.

## P0b. Deck realisation: option (b), a small key

`facets.txt` vertices are affine combinations of current particle positions, x_v = Σ w_k x_k, with weights summing
to 1 to 10⁻¹² (`hvi_facet.F90:599-612, 107-112, 627-632`). There is no constant term.
- **Why not (a):** §71 realised the offset by translating the particle body, because all of K's offsets were the same
  vector. The sphere's offsets here are radial, (R / |X − c| − 1)(X − c), and differ per vertex. No translation, and
  no one-weight vertex, places them, and K1′ requires one weight per vertex. So **(b)**.
- **Key:** `contact.facet_offset = on` (default off). With it on, each vertex line of `facets.txt` ends with three
  reals, d_v (m): `nw uid_1 w_1 … uid_nw w_nw dx dy dz`. The vertex is x_v = Σ w_k x_k + d_v, in the current
  (`facet_step`, line 111) and reference (`setup`, line 631) positions.
  - Everything else uses the vertices or the weights as before. The force is returned through the weights, so with
    one weight 1.0 the whole vertex force goes to its own particle. The time-step stiffness, the outward check, the
    clipping and the bond points (`xv0`) are unchanged.
  - Both bodies use the key: the substrate vertices are offset by +½ s n, with no body translation.
- **Also output-only** (needed by V0′): with `tl.vci_mr = on`, `tl.force_dump` adds three columns `fr1 fr2 fr3`, the
  restoring force (m_I / M_b) Π F_b of `tl_vci_restore` at the dumped cycle. Without `tl.vci_mr` the dump is
  byte-identical to `1b25ed8ab`'s.
- **Branch and build:** new fork branch `cs21-vciskin` from `1b25ed8ab`. It is committed and pushed before the build
  (engine only; the starter is unchanged and copied from `ocroot_1b25ed8ab`). `check_untouched.sh` is run before
  each commit.
- **Neutrality (T-A0) before any use:**
  1. **T-A0:** the 55-run suite (`a0_baseline.sh`, `a0_compare.py`) on the new build with the keys absent: 55/55
     identical on the written metrics.
  2. **N0′:** the §69 B0 deck (I1 B16, facet mode, to 0.5 D/V, 1 thread), keys absent, against §70 N0
     (`~/oc_runs/hvi_dw/runs/N0`, 1b25ed8ab). Compared byte for byte; the restart files except their 16-byte trailer
     (as §69 and §70).
  3. **N1′:** the same deck with `contact.facet_offset = on` and "0 0 0" appended to every vertex line, against N0′.
     This is the same comparison, and shows that the offset path with d = 0 changes nothing.

## P0c. Engine VCI keys and file format (`1b25ed8ab`; the same at `2bcd9546b`)

- **`tl.vci = <file>`** (`hvi_mod.F90:152, 332`; `tl_mod.F90:410-474`):
  - **File:** one line per skin entry, `uid Sx Sy Sz` (m², outward), list-directed. Several lines for one uid are
    summed, and a uid that is not a TL particle stops the run. **"Both S_I files" (spec §3) are one file** holding
    the substrate's and the sphere's entries, because the engine reads one file.
  - **Setup:** ⟨R_I⟩ = V_I + Σ_e V_j over the reference list (images included), and ξ_I = (S_I + B_I)/⟨R_I⟩, with
    B_I = `bvec` = Σ_e V_I V_j (K_I⁻¹ + R K_j⁻¹ R) ∇W (`tl_mod.F90:385-394`). ξ_I is set to 0 where |ξ_I| ≤ 10⁻¹⁰
    V_I^(2/3)/⟨R_I⟩.
  - **Force:** P̄_I = V_I P_I + Σ_e V_j R P_j R (`pold`). The term is fo ← fo − P̄_I · ξ_I, added after the list loop
    (`:1024-1031`).
  - **Exclusions:** `tl.vci` with `tl.bct = on` stops at input.
- **`tl.vci_mr = on`** (needs `tl.vci`): after `tl_force`, the net VCI force F_b of each body, projected by Π (the
  slide-plane normals x and y removed, so z only here), is taken back in proportion to mass, f_I −= (m_I/M_b) Π F_b
  (`tl_vci_restore`, `:769-799`).
- **The dump** (`tl.force_dump = c1 c2 c3`, `:1032, 1260-1276`): per TL particle x, X, v, F, P, K⁻¹, ehg, V₀, h₀, m,
  and the parts fs (stress), fh (hourglass), fv (viscosity), fc (**VCI**, −P̄·ξ) and fo (total of `tl_force`).
  - It is written in `tl_output`, from the values of `tl_force`. The restoring term of `tl_vci_restore` is not in
    it at `1b25ed8ab`; P0b adds it.
  - `fo` sums stress, hourglass and viscosity per entry, interleaved, and then adds the VCI term.
- **The viscosity part cannot be recomputed from the dump.** The LAMMPS form (`tl.visc = lammps`) needs the current
  sound speed `wa(8)`, which is not dumped. So the total is checked as Python (stress + hourglass + VCI) + the dump's
  fv. Stress, hourglass and VCI are checked on their own.

## P0d. The Python operator (fork script `hvi/scripts/vc_operator.py`, committed before any evaluation)

- **Base:** `dw_operator.Op` (V0-verified in §70; list, K⁻¹, F, stress and spring force, plane images and the periodic
  slab), imported unchanged.
- **Added terms:**
  - B_I as the engine's `bvec` (the same entries, K⁻¹ reflected for images);
  - ⟨R_I⟩ = V_I + Σ_e V_j;
  - ξ_I = (S_I + B_I)/⟨R_I⟩, with the engine's 10⁻¹⁰ threshold;
  - P̄_I = V_I P_I + Σ_e V_j R P_j R;
  - f_vci = −P̄_I · ξ_I (`matvec`, as the engine);
  - VCIMR: f_r = −(m_I/M_b) Π Σ_{b} f_vci, with Π = diag(0, 0, 1) for the planes x, y.
- **Mirror images:** the planes x = 0 and y = 0 (and their pair), as `Op(planes=...)`.
- **A chunked form** (`OpC`) for bodies above 300 000 particles (T2 at R/32: about 1.18 M particles, 55 M entries).
  It builds the same list per block of particles, in the same entry order. Before T2 R/32 it is checked against `Op`
  on T2 R/16 (largest relative force difference ≤ 10⁻¹²; row reported).
- **Material:** P-HG-Al E = 70 GPa, ν = 0.35 (`option1_alal.AL`); P = σ(sym(F − I)), small strain, as §70 D3. ehg =
  E, α = 5 (the spring is zero for a linear field; its part is reported).
- **Particle data for T2 and T3:** X, V = m/ρ and h are read from the generated decks (`/NODE`, the `/SPHCEL` masses,
  the `/PROP/TYPE34` h). At B16 they are checked against the V0′ dump's X, V₀ and h₀.

## Readings fixed now

- **R1, the measures.** All are normalised by Σ_I |P·S_I| over the body's real particles (T1: the included layers).
  - E_int = Σ_{I∉skin} |f_I|.
  - E_skin = Σ_{I∈skin} |f_I + P·S_I|.
  - E_net = |Σ_I f_I + Σ_I P·S_I|, over the real particles, all three components. On the quarter bodies the
    plane-normal components are not removed: with uniform P the sum vanishes in every component.
  - f_I is the operator's total force (stress + spring, + VCI for VCI, + VCI + restoring for VCIMR). Skin =
    particles with S_I ≠ 0.
- **R2, C0.** Σ_I (S_I + B_I) over the full body (the real particles and their mirror copies, mapped back),
  relative to Σ |S_I| over the full body. Mirror symmetry makes the plane-normal components zero, so the content is
  in z (T2, T3) and in all components on the slab (T1, top and bottom S). Judged: ≤ 10⁻¹². The real-particle sums
  are reported. Σ A_f0 is reported against the physical areas: substrate faces 3.5 R × 3.5 R (top and bottom) and
  3.5 R × 3 R (each side), exact; the sphere quarter against πR².
- **R3, K1′.** ||X_v − c| − R| ≤ 10⁻⁹ s (sphere). Substrate: |z_v| ≤ 10⁻⁹ s on the top face, and the same on each
  face's own coordinate (x = 3.5 R, y = 3.5 R, z = −3 R). A rigid translation of all particles by a = (0.3, −0.7,
  1.1) s: max |x_v(a) − x_v − a| ≤ 10⁻¹² s, float64, through the `facets.txt` arithmetic (Σ w x + d). Each vertex
  line has nw = 1 and w = 1.0.
- **R4, V0′.** Runs **V** (`tl.vci`) and **VM** (`tl.vci` + `tl.vci_mr`), each on the plain-lattice I1 B16 deck with
  both new skins (`contact.facet_offset = on`):
  - to 0.5 D/V (as the §69 B0 deck), 8 threads, `tl.force_dump = 6000 6000 6000`;
  - rows committed before the dump is read.
  - e_i = |a_py − a_eng| / max(|a_eng,i|, 10⁻⁸ max_k |a_eng,k|), as §70 V0, for f_stress, f_hg, f_vci, the total
    and F, K⁻¹. VM: also f_r.
  - Pass: max e ≤ 10⁻¹⁰ over all TL particles, and over the particles with an image entry. Python takes X, x, P,
    ehg, V₀, h₀ and body from the dump, and S_I from the run's `tl.vci` file.
- **R5, the T tests.**
  - u = (F − I) X for every particle, images included (u_image = R u, X_image = R X).
  - T1: shear and uniaxial. T2: shear and uniaxial. T3: shear, uniaxial and hydrostatic. Each at R/8, R/16, R/32,
    with VCI, VCIMR and off.
  - Judged per test, deformation and mesh (plain VCI): **consistent** if all three measures ≤ 0.01; **defect** if any
    ≥ 0.05; else **marginal**.
  - **Stage 1 passes** if V0′, K1′ and C0 pass and every judged cell is consistent.

## Open question for the modeller (stop and ask before judging T2 and T3 shear)

**Simple shear F = I + ε e_x ⊗ e_z is not compatible with the slide plane x = 0.** The quarter bodies of T2 and T3
represent that plane by mirror images. Those images carry u_image = R u (R = I − 2 e_x e_xᵀ), and for this F, R(F − I)X
≠ (F − I)RX. So near x = 0 the field the operator sees is not the uniform shear: F_I, and hence P_I and P̄_I, differ
from the patch within 2 h of the plane. Uniaxial F = I + ε e_z ⊗ e_z and hydrostatic F = (1 − ε) I commute with both
reflections, so they are fine.
- T1 (periodic, no planes) is not affected.
- Possible readings (the modeller chooses):
  - (i) T2 and T3 shear on the **full** body, the four mirror copies without images. T3 R/32 has 137 k particles;
    T2 R/32 has 4.7 M, which needs `OpC`.
  - (ii) A plane-compatible deviatoric state instead, for example F = I + ε (e_x ⊗ e_x − e_z ⊗ e_z).
  - (iii) Shear judged only on the particles beyond 2 h_max of both planes.
- **Until the answer:** every other item runs as fixed above. T2 and T3 shear are not evaluated, and no T2 or T3
  shear row is written.

## Cost and order

1. Branch, build and push.
2. T-A0 (about 2.5 h, concurrent with step 3) and N0′, N1′ (about 1.3 h each, 1 thread).
3. Decks, skins and S_I files B8, B16, B32; K1′ and C0 rows.
4. V and VM (8 threads, to 0.5 D/V, each about 20–30 min); V0′ rows.
5. T1, then T2 and T3 except the shear cells, then the shear cells after the answer.
6. §72.

Engine runs under `ulimit -v` (VMEM); the Python evaluations under an 18 GB cap.
