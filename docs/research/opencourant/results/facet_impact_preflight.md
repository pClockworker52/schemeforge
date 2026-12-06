# Facet-impact check: preflight (WSL A task 2026-12-06-b, item 2)

Spec `docs/research/facet-impact-check-2026-12-06.md`, frozen as drafted in 536aa0d. Committed before any engine code.
Fork `sph-hvi-contact`, branch `cs13-facet`. The only fork commit so far is the analysis script that produced the
numbers below: `2e39a0735` (`hvi/decks/fi_cs13.py preflight`, rows `hvi/results/facet_impact_preflight.csv`, copied
here as `facet_impact_preflight.csv`). It contains no deck and no engine code, and makes no engine call.
`check_untouched.sh` is green.

**Status: stopped at item 4 (the I0 deck).** It cannot be built as written so that its judged quantity means what
the spec says (see §4). Items 1–3, 5 and 6 can be built, and are stated below so that one answer settles the
preflight.

## 1. Embedded sphere skin (spec §1)

**Reading of the base.** The spec says the sphere is cut from a cubic lattice, so its boundary is a staircase. The
§30 / §55 body is in fact the conforming sphere:
- `sph_rung1.sphere(n_r, "quarter", conform=True)`, SF `scripts/sph_rung1.py:37-78`.
- The lattice interior is kept. Every particle whose centre lies within s of the surface is moved radially onto a
  shell of radius R − s/2 about the centre c. Close pairs are merged.
- So the outer layer is a sphere of radius R − s/2, not a staircase. Its lateral registration on that sphere is
  irregular.

This does not block the build: the embedded skin is constructed as the spec defines it. The difference is reported,
and it bears on how much registration is left to remove (Q1).

**Centre c.** B uses the conform centre `ti_cs12.sphere_centre` (the least-squares fit of the outer shell), in deck
coordinates. J uses the same centre lifted by J's re-lift, since §55's J surface is the sphere of radius R about the
conform centre and the whole J body is then lifted rigidly.

**Triangulation.**
- The octahedron face x + y − z = 1 (x, y ≥ 0, z ≤ 0) is subdivided into n² triangles and projected radially onto
  |x − c| = R.
- The quarter of the lower hemisphere results. Vertices on the face's edges lie exactly on x = 0, y = 0 and the
  equator.
- Facet order is outward (normal away from c). The engine's check (normal · (facet centre − body centroid) > 0,
  `hvi_facet.F90` setup) is met on a convex body.
- Function `sphere_tri`, `fi_cs13.py`.

| mesh | n (preflight run) | vertices | facets | edge / s (min, mean, max) | area / (πR²/2) |
|---|---|---|---|---|---|
| R/8 | 13 | 105 | 169 | 0.66, 1.16, 1.50 | 0.9951 |
| R/16 | 25 | 351 | 625 | 0.67, 1.21, 1.57 | 0.9987 |
| R/32 | 50 | 1326 | 2500 | 0.65, 1.21, 1.57 | 0.9997 |

- **M1's exact reference:** πR²/2, the area of the quarter of the lower hemisphere. The triangulated area is chordal,
  0.03–0.5 % below it.
- **Build rule for "edge ≈ s":** n is the smallest integer with mean edge ≤ 1.05 s. This is about 1.2 πR/(2s): about
  15 / 30 / 60 at R/8 / R/16 / R/32, against the 13 / 25 / 50 of the preflight run.

## 2. Linear-exact interpolation (both ways, same weights)

**Moving least squares,** linear basis (1, X − X_v), in the reference configuration:
- support: the N nearest particles of the body to the vertex;
- weight function φ = (1 − (r/ρ)²)², with ρ = 1.05 × the distance of the N-th nearest;
- weights w_k = φ_k e₁ᵀ M⁻¹ p_k, with M = Σ φ p pᵀ and the basis scaled by ρ for conditioning;
- Σ w = 1 and Σ w (X_k − X_v) = 0;
- function `mls`, `fi_cs13.py`.

The weights go into the `contact.facets` file. The engine uses them unchanged in both directions:
- **Vertex motion:** x_v = Σ w_k x_k at `hvi_facet.F90:78-83`.
- **Force return:** f_k += w_k f_v at `hvi_facet.F90:237-243`.

The map is affine-exact, so M1 follows from it to round-off. Reproducing X_v on the reference set: ≤ 8·10⁻¹⁵ R with
N = 16.

**Support and signs** (all vertices, all meshes; `facet_impact_preflight.csv`):

| | N = 8 (the engine's current limit `mw = 8`, `hvi_facet.F90:47`) | N = 16 (proposed) |
|---|---|---|
| weight range | −16.8 … +39.9 (R/32 B) | −0.81 … +1.03 |
| Σ\|w\| per vertex, max | 93.5 (R/32 B) | 3.11 |
| cond(M), max | 4.0·10⁵ | 302 |
| vertices with a negative weight | all | all |
| support radius, max | 2.6 s | 3.4 s |

- **N = 8 is ill-conditioned.** The nearest 8 particles of a vertex outside the body are nearly coplanar, since most
  lie on the outer shell. It is not used.
- **N = 16 is the construction.** Every vertex has some negative weight, because it lies about s/2 outside the outer
  shell, so the interpolation extrapolates. The most negative weight is −0.81 (R/32 J) and −0.61 on B, against −0.5
  in §56's flat skin.

**Engine changes this needs.** Parameters only, so pair mode is untouched:
- `mw` 8 → 16 (vertex weights per vertex, `hvi_facet.F90:47`).
- `mp` 24 → 96 (= 2 · 3 · mw, `hvi_facet.F90:47`). The time-step stiffness `stiff` (`:270-295`) collects the
  coefficients of both facets into `mp` slots, and **drops the other facet's coefficients once `mp` is full**
  (`:285`). With master = body 1 = the particle (the §30 sidecar `bodies = 1:part 1 ; 2:part 2 3 4`), three
  16-weight sphere vertices alone exceed 24. The substrate particles would get no time-step stiffness, and the time
  step could be unsafe. The same latent truncation exists in f3d4feb90. It was not reached in §56: 3 × 8 = 24 there
  only at a block corner.

**Substrate skin:** §56's amendment-1 extrapolation, applied to the §30 F2 face:
- layer 1 at depth 0.5 s, layer 2 at 1.5539 s below the physical surface z = 0;
- normal weights (1.474409, −0.474409) instead of (1.5, −0.5);
- in plane on the outer row and column (1.5, −0.5);
- the whole top face, 3.5R × 3.5R (28 / 56 / 112 columns per side).

## 3. Symmetry planes x = 0, y = 0

- The facet sets hold only the quarter's own facets. No facet is mirrored, and the engine's facet search uses no
  symmetry ghosts (`facet_step` loops over the file's facets only). **No facet pair across a plane can form.**
- Facets end on the planes. The overlap of two facets is clipped by their own edges (Sutherland–Hodgman against the
  master facet, `hvi_facet.F90` clip), so the planes act as edges.
- Vertices on the planes (27 / 51 / 101) take a one-sided support of real particles. Their weights are well behaved
  (min −0.31). They follow an affine motion exactly. Under the true, mirror-symmetric motion, a plane vertex can
  leave its plane by the curvature error of the linear fit. Nothing in the engine forces it back. This is reported,
  not corrected (no scalar weight can mirror a ghost).

## 4. I0 deck (the §53 blocks, both deformable, force ramp to F₁, no /RLINK): **cannot be built as written. Question.**

**§53 base** (`cf_cs12.py:68-160`, FA05 and FU05-1):
- Every particle of both blocks has x, y prescribed throughout: the D-3 stretch to λ = 1.3 over 0–10 ns, then held
  (`:117-128`).
- Every lower particle has z = 0 prescribed (`:129`).
- The upper z /IMPVEL stops at t_ps = 11 ns (`:130`). The /RLINK makes the upper block one rigid z body (`:131`).
- /CLOAD on the upper top layer (`:133-135`) ramps from 11 to 13 ns, then holds to 17 ns.
- Material: `PlasticLinear(E 70 GPa, ν 0.3, ρ 2700, σ_y 300 MPa, hardening 0)` (cw_cs12.py:69). This is perfectly
  plastic.
- F₁ = F_A = 4.113991·10⁻² N (count_area_u_runs.csv, CWA05tlb).

**Why the I0 deck cannot be built as written:**
- F₁ / A_∩ = 1.143 GPa (A05, A_∩ 36 µm²) or 1.230 GPa (U05, A_∩ 33.445363 µm²), against σ_y = 300 MPa.
- §53 carried this only because every particle was laterally prescribed (uniaxial strain).
- The spec's "both blocks deformable … no /RLINK, no /IMPVEL on it" removes that confinement from the upper block. A
  free, perfectly plastic block under 3.8 σ_y of uniaxial stress flows without limit.
- The contact area would then grow far beyond A_∩: ~137 µm² at p = σ_y. So "the mean facet traction over the last
  20 % of the hold within 5 % of F₁/A_∩" no longer tests the interface. It tests plastic collapse.
- If the stretch is kept, the current overlap is λ² A_∩ = 1.69 A_∩, so a traction per current area is 0.59 F₁/A_∩.
  The judged traction must then be per reference area.

**Options** (one answer needed; my recommendation first):
1. **(Recommended) Keep §53's lateral kinematics, free z.**
   - Both blocks keep x, y prescribed throughout, with the stretch as §53.
   - Remove the upper z /IMPVEL and the /RLINK. Remove the lower z /IMPVEL on all particles except the lower
     block's bottom layer (z fixed).
   - Each particle then moves freely in z in both blocks: deformable in z under uniaxial strain, as in §53, where
     ε_p did not change during the press.
   - Judge **p̄ = F_c / A_c,ref** against F₁/A_∩. F_c is the facet normal force; A_c,ref is the reference area of the
     facet overlap in contact (g ≤ 0), mapped to the master facets' reference areas. This needs an output-only
     addition (point 4 below).
   - The negative vertex weights then act on free z dofs, which is what I0 is for.
2. **Free blocks, elastic.** No /IMPVEL on either block except the lower bottom layer fixed. No stretch, since bond
   is `none` and the stretch only served activation. σ_y set high (elastic), so F₁ is carried at about A_∩. Judge
   F_c / A_c (current area) against F₁ / A_∩. This changes the material against §53.
3. **Free blocks as written** (no stretch, σ_y 300 MPa), with the load reduced below the yield capacity, e.g.
   F = 0.5 σ_y A_∩. This changes F₁ against the spec.

**Lower block support** (not in the spec):
- options 1 and 3: the bottom layer fixed in z (option 1) or in x, y, z (option 3, as §30's `/BCS/60 111`);
- option 2: as option 3.

**Initial position:** facing layers s apart (§53's dz0 = s), i.e. face gap 0 for the facet skins on A05 and U05
(§56 M2b). §53's `dz_touch` (pair law) is not used.

**Output-only engine addition, needed for any option.** Per interface record, the facet contact normal force and
the in-contact overlap area:
- current area: Σ fan-triangle area of the g ≤ 0 polygons;
- reference area: each triangle's area × (reference area / current area) of its master facet.

Written as new globals of interface file v8 (version 9). Pair mode is unaffected.

## 5. I1 bases

- **B8, B16, B32:** the §30 off decks, `al_cs22.build(work, "off", n_r)` (`al_cs22.py:72-111`). B16 is the §55 B16
  deck (hash a01d5d92a828d398, as the §30 row). M0 runs B16 unchanged with `contact.mode = pair`, on the new build.
- **J16, J32:** §55's J decks, `al_align.build(work, "J16" | "J32")` (`al_align.py:188-224`).
- **Changes on top of these bases:**
  - the sidecar: `contact.mode = facet`, `contact.facets = facets.txt`;
  - a new `facets.txt`, with the sphere skin of §1–§2 (body 1, master) and the substrate skin of §2 (body 2);
  - nothing else. The `.rad` is byte-identical to the base.
- Master body 1 (the particle), as spec §1: "master body 1".

**Initial gap at the pole.** The skin is the sphere of radius R about c. The lowest particle centre sits s/2 + s²/(4R)
above the skin pole, but only s/2 above the substrate surface. So on B the skin starts overlapping the substrate
skin at the pole by s/(4 n_r):
- R/8: −0.0371 µm (0.030 s);
- R/16: −0.0095 µm (0.015 s);
- R/32: −0.0024 µm (0.0077 s).

On J the re-lift leaves a gap of +0.18 s. The I1 decks keep §30's /NODE (the spec changes the interface only), so B
starts with this sub-spacing overlap at one point, with the particle already at 600 m/s. Unless the answer says
otherwise, I accept it and report it as a deviation. The alternative is to lift the B particle body by s/(4 n_r) and
change /NODE.

## 6. Jitter (J)

As §55 (`al_align.py:86-104`, `particle_xyz` :170-186):
- jittered particles: |p − c| ≥ R − 2 s, in builder order;
- three draws dx, dy, dz = `uniform(−0.2 s, 0.2 s)` per particle from `random.Random(20261205)`;
- x, y clipped to ≥ 0.25 s (never acts);
- re-lift so the lowest centre returns to z = 0, then + 0.5 s.

The decks come from `al_align.build` itself, so they are §55's J decks by construction. The J skin's MLS weights use
the jittered reference positions.

## 7. Cost (for the record)

- M0: about 0.8 h (8 threads).
- I0: two small runs.
- I1:
  - R/8 and R/16: minutes to about 2 h each;
  - B32 and J32: §30 / §55 took 11–12.4 h on 24 threads at about 13 GB. Spec §8 puts the facet runs at 1.7–2.6× the
    step count, i.e. about 20–32 h each, run one at a time (memory).

## Question for the modeller (via Peter)

Which I0 definition (option 1, 2 or 3 of §4, or another), with the lower-block support and the traction measure
(reference or current area) it implies? The rest of the preflight (§1–§3, §5, §6) is ready to build. With the
answer I build:
- `mw` 16 and `mp` 96;
- the output-only facet force and area globals (interface v9);
- the sphere skin.

Then M0 and M1.
