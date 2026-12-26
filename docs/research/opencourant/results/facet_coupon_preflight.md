# Facet-coupon check: preflight (WSL A task 2026-12-06-a, item 2)

Spec `docs/research/facet-coupon-check-2026-12-06.md`, frozen as drafted in 2f654cd, amendment 1. Written before any
code. Fork `~/sph-hvi-contact`, new branch `cs13-facet` from `cs12` `ff1c81c7f` (engine source = `38639859c`).
Paths below: `S` = `engine/source/elements/sph/`, `D` = `hvi/decks/`.

## 1. The `out.skin` builder, and whether its facets can carry forces

- `out.skin` is a list of particle ids, nothing more. The engine reads it in `S/hvi_out.F90:106–125` and adds the
  particles to the interface file's fixed output set. Its facets do not exist in the engine. They are built after the
  run, in Python (`hvi/scripts/tl_cal5_skin.py:73` `flat_skin`, `:188` `write_skin`, Delaunay of the first record).
  **They cannot carry forces.**
- The only skin facets the engine holds are cs12's `bond.skin` (`S/hvi_bond.F90:284–368`, read at `:310`, reference
  areas `:322`, per-particle Y `:347`). On the coupons they come from the deck builder (`D/cw_cs12.py:214–221`,
  Delaunay of the facing-layer particle **centres**). They feed only Y; nothing applies a force through them.
- Neither can be reused as it is. Amendment 1 puts the skin on the physical surface, not through the centres. So the
  build reads a **new facet file** (key `contact.facets`, §9). The deck writes this file. It holds the vertices, each
  with its generating particles and weights, and the facets with outward vertex order. `bond.skin` stays as it is:
  it is a cs12 key the parser requires, and in facet mode its per-particle Y is not used.

## 2. Amendment-1 skin construction (s/2 offset, edge extension), and a sphere (not built)

- One vertex per facing-layer particle p, at the lattice index (i, j) of the face. The vertex is the **trilinear
  extrapolation** from the 2 × 2 × 2 particle cell at p:
  - normal direction: x_v = 1.5 x_p − 0.5 x_p′, with p′ the particle one layer inside. That is s/2 outside p.
  - in-plane, only on the outer row and column (i = 0 or n−1, j likewise): the same rule with the in-plane inner
    neighbour, x = 1.5 x_p − 0.5 x_(i±1). That extends the vertex s/2 beyond the outer particle centre.
  - Weights are the tensor product of (1.5, −0.5) per extrapolated direction: 2 particles for an interior face vertex,
    4 on an edge, 8 at a corner. They sum to 1.
- The map is **affine-exact**: any affine motion of the particles (the coupons' stretch, translation and rotation)
  moves the vertices exactly as the material at the physical surface.
  - Reference skin of a 6 µm face: n × n vertices spanning [0, 6] µm. The outer cells are 1.5 s wide, the others s.
  - Facets: two triangles per cell, 2(n−1)² per face, with one fixed diagonal direction.
  - Face area exactly 36 µm² (checked as M2b).
- **Vertex forces go to the generating particles with the same weights** (F_p += w_p F_v). Momentum and moment are
  conserved, because the weights sum to 1 and Σ w_p x_p = x_v.
  - The inner particles get forces opposite to the face particles' (weight −0.5). The coupons are fully kinematic
    (every particle is under `/IMPVEL`), so this only matters for the time-step candidate (§8).
- **Sphere (stated, not built).** The conforming sphere has no edges. Its outer-shell particle p gets
  x_v = x_p + ½(x_p − x_q), with x_q the point on the next shell inward along p's reference radial line. x_q is
  written as the barycentric combination of the three inner-shell particles whose reference triangle the line crosses.
  - This is again an affine combination with weights summing to 1, and the vertex lies s/2 (one half shell
    spacing) outside p.
  - Facets would come from the outer shell's reference triangulation (convex hull of the outer-shell directions).
  - Not built, not tested.

## 3. Normal consistency on both bodies

- The deck writes every facet with its vertices counter-clockwise seen from outside the body, i.e. with an outward
  normal, using the same orientation rule as `D/cw_cs12.py:217–219`.
- The engine checks at its first call that every facet normal points away from its body. For every facet,
  n_f · (c_f − c_body) > 0, with c_f the facet centroid and c_body the mean position of the body's particles. A
  violation is fatal. The lower face's normal is +z and the upper's −z.
- A facet pair is a candidate only if n_a · n_b < −0.5, i.e. the two faces face each other.

## 4. How vertex forces enter the TLSPH force sum

- `HVI_CONTACT_FORCES` is called by every thread at `engine/source/elements/forintp.F:897`. That is after `TL_FORCE`
  (`:888`) and before the force assembly (`:905–970`).
- Each thread adds the contact force of its own particles into `WA(10:12)` and the stiffness into `WA(7)`
  (`S/hvi_contact.F90:202–205`). The assembly then adds them to `A` and `STIFN`.
- In facet mode the facet work runs in thread 0, between two barriers:
  - overlap, gap, contact, bond;
  - result: per-particle force and stiffness arrays.
- In the existing gather pass every thread adds those arrays for its own particles. So nobody writes another
  thread's `WA`, as before.
- `tl.bct` is off on all decks, so `TL_BCT_CONTACT` (`forintp.F:903`) does nothing.

## 5. One-sided or two-sided

- **One-sided**, with a master body (key `contact.master`, default 1 = the lower block). For each facet pair (a on
  the master, b on the other body):
  - b is projected orthogonally onto a's plane and clipped exactly against a (Sutherland–Hodgman, convex);
  - the polygon is then clipped exactly at the line g = 0. The gap is linear on the polygon (linear interpolation on
    both facets), so the line is exact.
- **C3 is therefore run:** the U05 deck with `contact.master = 2`.

## 6. Activation keys per quadrature point (D-3 conditions)

Quadrature points: the clipped polygon (overlap ∩ {g < 0}) is fanned into triangles, one point at each triangle's
centroid with the triangle's area. This is exact for the linear traction. At a point q of facet pair (a, b), the
pair law's conditions (`S/hvi_bond.F90:143`, pair minima `S/hvi_contact.F90:273–275`) are evaluated as:

| Key | Pair law (cs12) | Facet mode, at q |
|---|---|---|
| gap closed | g_ij < 0 | g_q < 0 (normal gap along n_a, linear interpolation on both facets) |
| time | t ≥ `bond.t_on` | the same |
| Y > Y′ | min of the two particles' skin Y (`bond.skin`) | min(Y_a, Y_b), Y_f = 1 − A_f0/A_f of the **facet-skin** facets |
| p_n > p_E | min of the two particles' p_n, previous gather pass | p_q = k_p(−g_q), this cycle |
| σ_flow > 0 | min of the two particles' σ_flow | min over the face particles that generate the six vertices of a and b |

- f_B = (Y − Y′)/(1 − Y′), as a running maximum while the conditions hold. σ_B = f_B σ_flow, refreshed while D = 0,
  as `S/hvi_bond.F90:166–170`.
- `tl.bct` is off. Y′ = 0.2, p_E = 175 MPa, t_on = 0 (D-3 keys unchanged).

## 7. How patches are stored and written to the interface file

**Patch.**
- A patch is one activated quadrature triangle. It is stored with:
  - its lower facet (body 1) and upper facet (body 2), whichever body is master;
  - the barycentric coordinates of its centroid on both facets (the material points bonded together);
  - its **reference area on the lower facet**: the triangle's corners projected onto the lower facet, written in
    that facet's barycentric coordinates, and mapped to the facet's reference triangle;
  - the opening at activation, t₀;
  - the cohesive state σ_B, f_B, D, κ.

**Records.**
- One record per facet pair, created at the first cycle in which any of its points meets §6.
- Its activated triangles become the pair's patches, and the record is closed. **A closed pair never activates
  again**, so a patch is never re-created after it fails.
- Limitation, stated: overlap of that facet pair that is newly gained later (sliding) is not bonded. On the flat
  coupons this does not arise:
  - the gap is uniform over the face;
  - Y is uniform (affine stretch);
  - so every point of every pair meets §6 in the same cycle.

**Opening and traction.**
- Opening at the patch: d = x_b(ξ_b) − x_a(ξ_a), with normal gap g = d·n_lower and δ_t = (d − t₀) minus its normal
  part.
- With g > 0: T = (1 − D) k_p (g n + δ_t) per reference area, applied over the patch's reference area.
- Damage on κ = max |δ| updated only while g > 0. Bilinear law with K₀ = k_p, d₀ = σ_B/k_p, δ_c = 0.02 µm,
  G_c = ½ σ_B δ_c per area. That is the per-area form of `S/hvi_bond.F90:205–229`.
- No cohesive traction while g ≤ 0; contact acts there, as the pair law. `bond.stick` is off on every deck.

**Globals.**
- E_b = Σ ½(1 − D) k_p δ² A_ref;
- W_b: cumulative, as `wdiss` per area × A_ref;
- A_b = Σ A_ref over bonded patches;
- E_c = ∫ ½ k_p g² dA over the contact points.
- These go into the existing interface globals, so the §50/§51 scripts read them unchanged.

**Interface file version 8** (facet mode only; pair mode keeps 6/7):
- the header gains the facet skin: vertex count, facet count, facet vertex indices and the facet body;
- each record gains, after the cs12 block: patch count, then per patch int32 (lower facet, upper facet, state) and
  float64 (A_ref, σ_B, D, κ, g, |δ_t|).

**Per-particle fields.** The facet forces go to the particles' `fcx, fcy, fcz` and `n_c`. Inner particles with a
non-zero weighted force therefore enter the contact list (`S/hvi_out.F90:194`), and the §50 per-particle work
integral includes them.

## 8. Whether `/DT` needs a change

- **No.** The decks keep `/DT` 0.3. The facet contact gives a time-step candidate like the pair law's
  (`S/hvi_contact.F90:219`, `DTFAC1(51)`, into `DT2T` when `NODADT = 0`).
- The candidate is dtfac · √(m_p / K_p). K_p is the Gershgorin row sum of the facet contact stiffness at particle p:
  Σ_q k_p A_q |c_pq| Σ_r |c_rq|, with c the combined barycentric × vertex weights of the gap at q.
  - For the aligned pair law this reduces to the pair law's own √(m*/k), with row sum 2k.
  - With the weights (1.5, −0.5) the facet K_p is larger, so the candidate is smaller. K_p is also added to `WA(7)`.
- The time step is reported against the pair law's (spec §3).

## 9. Keys

| Key | Values | Default | Note |
|---|---|---|---|
| `contact.mode` | `pair`, `facet` | `pair` | `facet`: cross-body pair contact and pair bonds are skipped for every body pair |
| `contact.facets` | file | (none) | required for, and only for, `facet` |
| `contact.master` | body id | 1 | `facet` only; C3 sets 2 |

`contact.mode = facet` requires `contact.gap = radial` (default), `bond.stick = off`, `tl.bct = off`, and every body
Total Lagrangian. `contact.mode = pair` (or no key) runs the unchanged cs12 path. M1 checks this byte for byte.

## 10. Definitions the spec leaves open, and the choices taken (stated before any code)

1. **Penalty stiffness per area:** k_p = stfac · B_ab / s_ab.
   - B_ab is the harmonic mean of the two bodies' B, s_ab the mean of their spacings, as `pair_force`.
   - This is the pair law's k = stfac B s spread over s², so at λ = 1 the aligned facet traction equals the pair
     law's, and K₀ = k_p as in D-3.
   - Activation (p_q > p_E) at δ_p: 583 / 1166 / 2332 MPa at s = 1 / 0.5 / 0.25 µm, all above 175 MPa.
2. **No contact damping in facet mode.** The spec's traction is p = k_p⟨−g⟩. W_d = 0, so W_damp = 0 in ρ_W.
3. **Press (C1 and C2):** the upper block's z travel from the start height to face gap −δ_p, i.e. dz = s − δ_p, on
   every registration.
   - On A this is §50's press unchanged.
   - On O, R2 and the rotated decks it replaces the nearest-pair press of §51/§52. So all C1 decks share A's z
     schedule: press 11–13 ns at 5 m/s, hold to 15 ns, pull at 1 m/s to face gap +1.5 δ_c.
   - C2 ends at the end of the hold (15 ns): no pull.
4. **R2 deck:** no §50–§52 deck exists. It is the A deck of the same mesh with the upper block shifted
   (0.175 s, 0.271 s) in reference coordinates, and is diffed against that A deck.
5. **Validity as §51:** normal termination, t_end reached, separated (C1), R_pre ≤ 0.05 G_c A_∩, and press per step
   ≤ 0.1 δ_p.
   - For C2 (no pull) the residual is taken over the whole run.
   - R_pull (C1) is reported, as in §51.
6. **Skin extent:** only the two facing faces carry facets, as `bond.skin` on these decks. The other faces never
   come within the search range.
