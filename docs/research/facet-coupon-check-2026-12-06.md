# Facet-coupon check, 2026-12-06: does a facet-overlap interface bond and press the physical area whatever the grid? (frozen)

Status: **frozen 2026-12-06 (Peter: "freeze both"), as drafted in 2f654cd, with amendment 1 (end).** Nothing below
had been built or run at the freeze. `kind = check` with a prototype build;
no hunch, no budget slot. Freezing it **unparks the facet interface for flat coupons only** (DECISIONS 2026-12-05 kept
it parked); impacts need a separate spec.

**Why.** The pair interface books the wrong area: 4.000 A₀ on half-offset grids (§51), 5.6 % / 12.5 % of the face
under a 9.6° rotation (§52). Both scouts of round 2 rank first the integration of contact and bond tractions over the
overlap of two surface facet meshes (synthesis-2026-12-06.md, §1). This check asks whether such a build gives the
physical area on the same coupons, before any impact is run.

## 1. Build (WSL A, fork `sph-hvi-contact`, new branch from `cs12`; the pair law stays selectable)

- **Skins:** each TLSPH body gets a triangulated skin over its boundary particles, built once in the reference
  configuration. The existing output skin (`out.skin`, solver-facts §3) is the starting point; the preflight states
  whether its facets can be reused as they are. Facet vertices are boundary particles and move with them.
- **Interface key** `contact.mode = pair | facet` (name per preflight). With `facet`, cross-body pair contact and pair
  bonds are off for the two bodies, and the interface is:
  - **Overlap:** for each facet pair within a search range, the overlap of one facet with the other's projection
    onto its plane, clipped exactly (polygon clipping). The quadrature points sit on the overlap polygons.
  - **Gap:** the normal gap at each quadrature point, from linear interpolation on both facets.
  - **Contact:** penalty traction p = k_p ⟨−g⟩ at each point. Forces go to the vertices with the **same**
    interpolation weights as the gap, so that work and energy agree.
  - **Bond:** activation uses the frozen D-3 conditions evaluated per quadrature point (gap closed; the other keys as
    D-3, BCT off). At activation the point's overlap area becomes a **bonded patch**, stored on the lower skin in
    material coordinates. It carries the cohesive law of D-3 (σ_B, δ_c = 0.02 µm, G_c = ½ σ_B δ_c per area) until it
    opens past δ_c. A patch is never re-created after it fails.
- **Symmetry:** two-sided overlap (each body projects on the other, weights ½). The preflight states whether the build
  is two-sided or one-sided with the lower body as master. One-sided is allowed only with item C3 below.
- **Neutral:** with `contact.mode = pair` the build reproduces `cs12` bitwise (M1).

## 2. Coupons

All decks are those of §50/§51 (C1) and §52 (C2), with the interface key as the only card change; card-level diff
committed before any run.

| Item | Geometry | Meshes | Loading |
|---|---|---|---|
| **C1 opening** | the §50/§51 blocks (6 × 6 × 4 µm), registrations A (aligned), O (half-offset both ways), R2 (generic offset 0.175, 0.271 s) | s = 1, 0.5, 0.25 µm | press to face gap −δ_p (δ_p = 0.01 µm, measured between the facet planes), hold until bonded, pull normally at the §51 speed until every patch has failed |
| **C2 rotated press** | upper block rotated 9.6° in plane about the face centre (§52 geometry); control: same deck, 0° | s = 0.5, 0.25 µm | **prescribed** normal approach of the upper block to face gap −δ_p, hold. The press is kinematic on the face planes, not stopped at the nearest pair. |
| **C3 swap** (only if one-sided) | C2 with the master side swapped | s = 0.5 µm | as C2 |

**Reference area A_∩:** the exact overlap of the two faces' represented squares, clipped at the rotated perimeter, in
reference coordinates. It is computed by the modeller's script from the deck geometry and committed before any run.

## 3. Quantities and rule (per run)

- ρ_A = A_b / A_∩, with A_b the summed reference area of bonded patches at the end of the hold;
- ρ_W = W_sep / (G_c A_∩), with W_sep as §51 amendment 1: W_in − ΔE_c − W_damp over the pull;
- C2: τ = (F_n / A_∩) / (F_n / A_∩)_0°, the mean compressive traction at the end of the hold against the 0° control of
  the same mesh.

**Pass** if on every C1 run |ρ_A − 1| ≤ 5 % and |ρ_W − 1| ≤ 5 %, on every C2 run |ρ_A − 1| ≤ 5 % and |τ − 1| ≤ 5 %,
and on C3 (if run) the swapped run's ρ_A and τ are within 5 % of the unswapped run's. Validity as §51: a run with an
energy residual above 0.05 G_c A_∩, or one that stops early, is invalid. An invalid run is not a pass. **Not
determinable** if more than one run is invalid.

**Reported:** the time-step size against the pair law; the run time; the patch count against the particle count;
ρ_W on the pull with patches split by registration region; the C1 runs with the pair law (from §50–§52, not re-run).

## 4. Outcome rule (fixed now)

- **Pass:** the facet interface becomes the candidate host interface. The modeller drafts the impact check that
  follows: the §55 rebound set with facet contact (jitter on), mesh drift against §55. Freezing it is Peter's decision.
  Nothing about impacts is claimed from coupons.
- **Fail:** recorded in multi-particle-tried.md with the failing item. If the failure is in contact (τ) and not in
  bonding (ρ_A, ρ_W), the modeller says so; the facet route is not refitted.
- **Not determinable:** recorded; Peter decides.

## 5. Model checks (before any facet run is read)

- **M0:** the A05 deck of §52 rerun with `contact.mode = pair` reproduces §52's row (ρ_B = 1.0000 aligned) and the
  U05 row (8 / 144).
- **M1:** with `contact.mode = pair`, the build's output equals `cs12`'s byte for byte on the A05 deck.
- **M2 (static):** the modeller's script (extension of `scripts/ca_share_model_check.py`: rigid faces, the same facet
  overlap rule) gives ρ_A = 1 on every C1 and C2 geometry. If the static rule itself misses, the spec is wrong and
  is amended before any run.

## 6. Prediction (modeller, before any build)

- Overall pass: 0.55 (below the scouts' 0.85: explicit penalty port, quadrature on clipped polygons, and the first
  facet build in this fork).
- If it fails, the failure is in contact traction (τ) rather than in bonded area: 0.55.
- C1 O passes ρ_A within 1 %: 0.75.
- The facet build's stable time step is within 20 % of the pair law's: 0.6.

## 7. Facts check and who does what

- Covered by solver-facts §3: the skin exists as output only (bitwise neutral), skin Y is the weakest skin output
  (not used here), D-3 activation keys, list release of bonded pairs (not used with `facet`).
- Never read before, so the preflight must answer:
  - whether the skin facets have consistent normals on both bodies;
  - how vertex forces enter the TLSPH force sum;
  - whether a `/DT` key needs changing;
  - how the interface file records patches.
- **WSL A:** preflight with file:line, committed before the build. Then the build and M0–M1, then decks and the diff,
  then runs. Rows go in `facet_coupon_{decks,runs,verdict}.csv` and the write-up is **§56**. Stop and ask if a
  definition is ambiguous.
- **The modeller:** M2 and A_∩ before any run; verdict recomputed from the rows.
- Cost: a build of a few days; about 14 small runs (C1 9, C2 4, C3 1).

## Amendment 1 (2026-12-06, modeller, at the freeze; before any build, deck or run)

*Found in the modeller's A_∩ computation:* a skin through the boundary-particle **centres** covers (6 − s)² of a
represented 6 µm face (0.69 at s = 1), and its plane sits s/2 inside the physical surface. As drafted, M2 would fail
by construction, with an error that depends on the mesh. Amended:
- **Skin on the physical surface.** Each body's skin lies on its represented boundary: vertices are offset s/2 outward
  along the face normal from the boundary particles. At face edges and corners they are extended s/2 beyond the
  outer particle centres, so a 6 µm face has a 6 µm skin. The **face gap** is the distance between the two skins, zero
  at physical touch. Press depth δ_p = 0.01 µm is measured on that gap. Vertex forces go to the generating particles
  with the weights that place the vertex. The preflight states the construction (file:line) and how it extends to a
  curved body (sphere), without building that.
- **M2b (WSL A, at t = 0 of every C1 and C2 deck):** the summed reference area of each skin face equals 36 µm² to
  10⁻⁹ relative, and the initial face gap of the aligned decks before the press equals the deck's set-off to 10⁻⁹ µm.
- **A_∩ committed:** `scripts/facet_coupon_area.py` → `data/facet_coupon_area.csv` (exact polygon clipping; the
  rotated value checked by grid integration to 10⁻⁶).
  - C1 A: 36 µm² on every mesh.
  - C1 O: (6 − s/2)², which is 30.25, 33.0625 and 34.515625 µm² (as §51's A₀).
  - C1 R2: 33.3714, 34.6739 and 35.3340 µm².
  - C2 rotated: 33.445363 µm²; control 36 µm².
- The prediction (§6) is unchanged.

## Results (2026-12-06, cloud, from WSL A's rows; verification §56, fork `cs13-facet` f3d4feb90)

**Pass.** Recomputed by the modeller from `facet_coupon_{runs,verdict}.csv`, with the committed A_∩: all 14 runs valid
(energy residual ≤ 0.0019 G_c A_∩) and every judged ratio within 3·10⁻⁴ of 1. M0, M1 and M2b pass. The pair mode
reproduces cs12 byte for byte and §52's 8 / 144.

| Item | Runs | ρ_A | ρ_W | τ |
|---|---|---|---|---|
| C1 A, O, R2 × s = 1, 0.5, 0.25 | 9 | 1 ± 1.4·10⁻¹¹ | 0.99971–1.00019 | — |
| C2 rotated 9.6° and 0° control × s = 0.5, 0.25 | 4 | 1 ± 9.5·10⁻⁹ | — | 0.999993–1 |
| C3 master swapped (one-sided build) | 1 | same as FU05 to 4·10⁻¹⁵ | — | same as FU05 to 4·10⁻⁹ |

Against the pair law on the same coupons: O 4.000 A₀ and rotated 5.6 % / 12.5 % (§51, §52).

**What the pass does and does not show (modeller's reading):**
- It shows that the facet interface books the physical area, and the cohesive work G_c per area, independent of
  registration, rotation and mesh on flat faces. That is the representation question this check asked.
- ρ_A is close to exact by construction (patches are the clipped overlap of rigid, flat skins). The informative
  numbers are ρ_W (energy accounting of the bond law on that area), τ (uniform contact traction under rotation), and
  the bitwise neutrality of the pair mode.
- **Not shown, as WSL A states:** dynamic stability. Every particle in these coupons is under prescribed velocity.
  The skin's vertex weights (1.5, −0.5) are negative on the inner layer. They enlarge the stiffness bound: the time
  step is 0.38–0.58 of the pair law's. Their effect on a free, deforming body is untested.
- k_p = stfac · B/s, so the traction at a fixed press depth doubles with each halving of s (1.97 → 3.94 GPa); τ
  compares within a mesh. Under load-driven contact this sets only the penetration depth.
- One-sided build: a facet pair is closed after its first activation, so overlap gained later by sliding does not
  bond (deviation 6). That is irrelevant on coupons and relevant in an impact.

**Against the prediction (§6):** overall pass (0.55): yes. Failure in τ rather than area (0.55): not applicable. C1 O
ρ_A within 1 % (0.75): yes. Time step within 20 % of the pair law's (0.6): **no** (0.38–0.58).

**By §4:** the facet interface is the candidate host interface. The modeller drafts the impact check (the §55 rebound
set with facet contact); Peter decides on the freeze. Nothing about impacts is claimed from coupons.

**Rerun on the corrected build (2026-12-07; facet-impact amendment 2, M3b′, §57.2):** all 14 decks were rerun on
a9d2b18b4 (mp = 96; the old mp = 24 silently dropped stiffness terms). All runs are valid, and every judged ratio is
within 4.1·10⁻⁴ of 1. dt_min changes by −5.6 % to +0.8 %. **The pass stands on the corrected build.**
