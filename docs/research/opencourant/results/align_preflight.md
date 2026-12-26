Fork commit: sph-hvi-contact cs12 `60cbd21b9` (script hvi/decks/al_align.py, rows align_preflight.csv).

# Alignment check preflight (WSL A task 2026-12-05-a; spec alignment-check-2026-12-05.md, frozen d67f79c)

Date 2026-12-05. **Status: STOPPED at preflight before any deck.** Variants H and D, as written, break the quarter
model's symmetry. Spec §1 and the task say: stop and ask. No deck was written and no run was started. Nothing was
read from any §30 run output beyond the committed row `tl_cs22_runs.csv` AL16off (particles 4269, e = 0.06493).

Script `hvi/decks/al_align.py` (preflight only). Rows `hvi/results/align_preflight.csv` (12 rows: B, H, D, J ×
R/8, R/16, R/32). Lattice arithmetic only, no engine call.

## 1. The §30 off deck and its builder

- Deck: `hvi/decks/al_cs22.py:72-111`, `build(work, "off", n_r)` (last changed `57bff3f67`). Particle body:
  `al_cs22.py:78` → `sph_interface.sphere_body` (SF `scripts/sph_interface.py:67-77`: lowest centre lifted to
  z_low = 0.5 s; particle mass m_p = ρ·(4/3 πR³)/4 / N) → `sph_rung1.sphere(n_r, "quarter", conform=True)`
  (SF `scripts/sph_rung1.py:37-78`). Substrate `al_cs22.py:79` (`sph_block`, `cubic_net`, unchanged by every variant).
  Symmetry planes x = 0 and y = 0 (`/SPHBCS/SLIDE`), `al_cs22.py:87`.
- The raw particle lattice is cell-centred laterally: x, y = (k + ½) s (`sph_rung1.py:49`); the quarter cut keeps
  x > 0 and y > 0 (`:57`); then particles within s of the surface move radially to R − s/2 and surface pairs closer
  than s/2 merge (`:61-76`). The substrate net is also cell-centred at (k + ½) s (`sphdeck.cubic_net`). So in the base
  the particle columns stand over the substrate columns, and every particle is about s/2 from each plane.
- `al_align.lattice(n_r, variant)` replicates `sph_rung1.sphere` with one transform of the raw lattice before the cut.
  For B it is asserted identical (array_equal) to `sph_rung1.sphere` at R/8, R/16, R/32; B16 gives 4269 particles, as
  the §30 row.

## 2. Engine behaviour at a symmetry plane (source reading)

- TL bodies use slide planes only and build reference neighbour lists with the plane images
  (`engine/source/elements/sph/tl_mod.F90:194-231`). A particle exactly on a plane has its image at its own position;
  the list builder then stops the run: `fatal('two reference points of a TL body coincide, particle …')`
  (`tl_mod.F90:266-267`).
- The SPH ghost routine (`spsym.F:114-119`, single reflections) would likewise put the ghost on top of the particle.
- The builder's note: particles must lie on the positive side of each plane (SF `sphdeck.py:13-15`).

## 3. The variants against the quarter model

Any lattice that is mirror-symmetric about x = 0 has its lateral coordinates at k s or at (k + ½) s. The base uses
(k + ½) s. H and D both move lattice points onto the planes:

| variant | R/8 | R/16 | R/32 |
|---|---|---|---|
| H: lattice points exactly on x = 0 or y = 0 (inside the sphere) | 198 | 796 | 3202 |
| D: same | 140 | 562 | 2270 |

- **H** (shift (s/2, s/2)): lateral coordinates become k s, so one row of points lies on each plane. The full lattice
  stays mirror-symmetric, but the quarter model cannot hold it:
  - keep the plane rows (x ≥ 0): the engine stops at t = 0 (§2);
  - drop them (the builder's x > 0 cut): the nearest particles sit 0.976 s from the plane (R/16), so particle and
    image are 1.95 s apart: **one lattice row is missing along each plane** of the implied full body. Count
    3863 against 4269 (−9.5 %); the builder renormalises the particle mass (+10.5 %, 7.32·10⁻¹⁶ against
    6.62·10⁻¹⁶ kg), so the total mass is unchanged but its distribution is not that of the shifted lattice.
- **D** (45° about the impact axis): the rotated net's mirror lines include the images of the old diagonals, which are
  x = 0 and y = 0, and the old diagonal points (i + ½, ±(i + ½)) s land on them. Same alternatives: keep → engine stops;
  drop → nearest particle 0.691 s from the plane, image gap 1.38 s against the rotated row spacing 0.707 s (one row
  missing); count 3988 (−6.6 %), m_p +7.0 %.
- **J** keeps the symmetry: the implied full body is the mirror of the jittered quarter (the jitter is mirrored, not
  independent across the planes), and no particle comes near a plane (smallest x or y 0.29 s at R/16; the 0.25 s clip
  never acts: 0 clipped coordinates on all meshes).

Under the spec's not-determinable clause ("a variant breaks the symmetry or the particle mass changes by more than
1 %"), H and D as written fail on symmetry (kept) or on the lattice/per-particle mass (dropped). I have not picked
either.

## 4. Particle count, mass and smallest distance (the drop-plane-rows version of H and D, for reference)

Total quarter mass 2.8274·10⁻¹² kg in every row (builder renormalisation). d_min: smallest particle–particle distance;
d_img: smallest particle–image distance (single reflections, as the engine).

| variant | n_r | particles | m_p (kg) | d_min / s | d_img / s |
|---|---|---|---|---|---|
| B | 8 | 534 | 5.295e-15 | 0.513 | 0.943 |
| H | 8 | 427 | 6.622e-15 | 0.670 | 1.891 |
| D | 8 | 464 | 6.094e-15 | 0.513 | 1.370 |
| J | 8 | 534 | 5.295e-15 | 0.286 | 0.554 |
| B | 16 | 4269 | 6.623e-16 | 0.523 | 0.969 |
| H | 16 | 3863 | 7.319e-16 | 0.500 | 1.952 |
| D | 16 | 3988 | 7.090e-16 | 0.542 | 1.382 |
| J | 16 | 4269 | 6.623e-16 | 0.281 | 0.582 |
| B | 32 | 34239 | 8.258e-17 | 0.511 | 0.985 |
| H | 32 | 32598 | 8.674e-17 | 0.539 | 1.973 |
| D | 32 | 33104 | 8.541e-17 | 0.513 | 1.395 |
| J | 32 | 34239 | 8.258e-17 | 0.202 | 0.595 |

The base's d_min ≈ 0.51 s comes from the conform step (merged surface pairs, `sph_rung1.py:64-76`).

## 5. Variant J as built here (readings to confirm)

- Body surface = the sphere of radius R about the conform centre (the builder's SPH surface, s/2 outside the outer
  centres, `sph_rung1.py:41-42`); jittered particles: |p − c| ≥ R − 2 s. 309 / 1392 / 5965 particles at R/8, R/16,
  R/32.
- Applied to the final quarter body of `sph_rung1.sphere` (after conform, merge and z normalisation), before the lift
  to z_low.
- **Particle order:** the builder's array order (meshgrid "ij": x index, then y, then z; after the cut and the merge
  deletions); per particle three draws dx, dy, dz = `rng.uniform(-0.2 s, 0.2 s)` in that order, rng =
  `random.Random(20261205)`, one stream for the body. Clip: x, y raised to 0.25 s if below (never acts).
- The jitter moves the lowest particle down by 0.191 s on every mesh, so its centre sits 0.81 s instead of 1.00 s
  from the substrate's top-layer centres at t = 0. I did not re-lift the body; spec §1 says interior particles
  unchanged and speed and keys unchanged.

## 6. Questions for the modeller (via Peter)

**Q1 (H and D).** In the quarter model, H and D put lattice points exactly on the symmetry planes; the TL engine
cannot hold them (`tl_mod.F90:266`), and dropping them removes one row along each plane. Options I can see (no engine
change in any of them):
- (a) run H and D, **and a full-model base B16f**, as full models without symmetry planes (substrate 7R × 7R): about
  4× particles, R/16 about 2–3 h and ~5–6 GB each (from §30's 31 min and 1.35 GB on the quarter; estimate, to be
  measured on R/8 first); E judged against B16f instead of the quarter B16; M0 on the quarter B16 as frozen;
- (b) half models (plane y = 0 only) with H = (s/2, 0)-type shifts: changes the variant definition;
- (c) shift the substrate lattice instead of the particle: same plane problem (the substrate net also sits at
  (k + ½) s);
- (d) accept the drop-plane-rows version (counts −9.5 % / −6.6 %, per-particle mass +10 % / +7 %): fails the spec's
  1 % mass clause on the per-particle reading.
**Q2 (J).** Confirm the readings in §5: surface = sphere of radius R about the conform centre; no re-lift after the
jitter (initial centre gap 0.81 s at the lowest particle instead of 1.00 s), or re-lift so the lowest centre is again
at z_low.
**Q3 (mass clause).** "Particle mass changes by more than 1 %": total particle-body mass (unchanged by construction
in every variant) or per-particle mass?
