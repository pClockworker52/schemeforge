# VCI impact check, 2026-12-20: does the boundary-consistent host make the substrate surface flow converge? (frozen)

Status: **frozen 2026-12-20 (Peter: "Freeze"), as drafted in 1aeb741 and fdc8e3e.** `kind = check`. Stage 3 of the route 1(b)
plan (`docs/plans/2026-12-18-boundary-fix.md`). Stage 1 passed (§72). Stage 2 failed at R1 on record (§73; skin
geometry, §74) and was continued by Peter's decision: VCIMR passed R2 and R3 and was selected; R4 was valid (§75). No
hunch, no budget slot. Nothing below has been run or computed.

## Why

The I1 substrate surface displacement u(b) drifts with refinement: at R/16 it is one refinement step away from R/32
(§61, Σ W |Δ_ref| = 6.20), and three changes at the surface did not stop that drift:
- the K skin moved u but kept the step (§71: S 0.82, D 0.94);
- the viscous hourglass forms failed (§69);
- the curvature drag was not confirmed (§70 D2).

Route 1(b) replaces the F2 surface layers and their mismatched skin with a host that is consistent at its boundary:
- a plain substrate lattice with full volumes;
- one facet set per body on the physical surface (the S0 skins), with S_I from the same facets;
- VCIMR, which makes a uniform stress exact (§72) and keeps momentum in motion (§75).

**The question:** with the boundary error removed, does the R/16 → R/32 step in u shrink?

## 1. Host and runs

**Deck:** the §73 P8 / P16 / P32 decks unchanged, with `tl.vci_mr = on` added: the S16M deck of §75 R4 with the
frozen `/RUN` end of 2.0 D/V. Engine `cs22-facetplane` e78eb43c1, no code change.

The decks are:
- I1: P-HG-Al at 600 m/s, quarter model, R = 10 µm;
- sphere: B lattice; substrate: plain lattice;
- S0 skins on both bodies, `contact.facet_plane` on;
- E spring α 5, softening on, `tl.visc_q1` 0.1, `contact.stfac` as the decks;
- facet contact, no bond.

| Run | Form | Mesh | Role |
|---|---|---|---|
| V8, V16, V32 | VCIMR | R/8, R/16, R/32 | **judged** |
| O8, O16, O32 | VCI off (same lattice and skins) | R/8, R/16, R/32 | reported: what VCIMR itself does |

The V runs go first; the O runs follow. R/32: one run at a time, with the disk gate. The preflight gives costs; §73's
estimate is about 5–8 h per R/32 run.

**Validity, per run (the I1 limits, facet-impact check, amendment 4):**
- normal termination at 2.0 D/V;
- body masses unchanged;
- B_VCI within 0.98–1.02 at every record, with the VCI work counted (§75; equal to B on the O runs);
- no particle above 3 V;
- dt_min ≥ 0.2 of the first dt.

Every run row is committed before any u is read.

## 2. The surface point and u(b) (fixed now)

**Judged u:** the radial displacement at the run's own t_rb (the first T01 record with the sphere's z-momentum ≥ 0) of
each lattice's own linear extrapolation of its top two layers to the reference surface:
- **plain lattice (V, O):** layers at depths 0.5 s and 1.5 s, so the point is 1.5 x₁ − 0.5 x₂;
- **F2 (the B reference):** §71's formula, 1.474 x₁ − 0.474 x₂ (deck weights).

**Then:**
- the radial component is averaged in 0.05 R bins with the B16 weights W, over bins 0–18;
- the in-plane interpolation is as §71 (the current skin's stencil).

At t = 0 this point lies on the reference surface for both lattices (checked in M1).

**Reported beside it:** layer-1-only u, which on the S0 skin is the skin vertex's own displacement (constant offset).

From existing rows: u_B16, u_B32 and Δ_ref(b) = u_B32 − u_B16 (§61); Σ W |Δ_ref| = 6.1999.

- **Shift:** S_V = Σ W |u_V16 − u_B16| / Σ W |Δ_ref|, with its direction T_V (positive = the way refinement moves,
  §63's definition).
- **Step:** D_V = Σ W |u_V32 − u_V16| / Σ W |Δ_ref|. The B host's own step is 1 by construction.
- **Reported:** D_V′ = Σ W |u_V16 − u_V8| / Σ W |u_B16 − u_B8|, the coarser step in the same units; and S, T, D for
  the O runs.

## 3. Classes (judged; fixed now)

| Class | Rule | Meaning |
|---|---|---|
| **converges** | D_V ≤ 0.5 | the new host's R/16 → R/32 step is at most half of the old one |
| **moves only** | D_V > 0.8 and S_V ≥ 0.3 | the host changes u but the step stays |
| **no effect** | D_V > 0.8 and S_V ≤ 0.1 | neither u nor the step changes |
| **partial** | anything else | |

**Change from §71's rule:** "converges" is tested first and depends on D_V alone. §71 tested "no effect" (S ≤ 0.1)
first. That was right for a lever on the old host, but here a host with an unchanged R/16 value and a halved step would
be a real convergence. The plan said "classes as §71"; this change is made before any data.

## 4. Model checks (before any impact quantity is read)

- **M0, reproduction:** V16's T01 records up to 0.5 D/V equal those of §75's S16M run (same deck up to the end time):
  energies and momenta within 10⁻¹² relative. V16 runs on S16M's thread count.
- **M1, surface point:** at t = 0, the plain-lattice surface point of every bin column lies on z = 0 within 10⁻¹² s.
  The F2 formula applied to the §61 B16 and B32 rows reproduces u_B16 and u_B32 within 10⁻⁶ R (as §71 M0).
- **M2, bins:** the bin assignment of the plain-lattice columns is listed (columns per bin at R/8 / R/16 / R/32). A
  bin with no column at any mesh is dropped from every sum, and the drop is reported before any u is read.

## 5. Reported (not judged)

- **e(off)** per mesh (V and O) against B 0.0766 / 0.0639 / 0.0692 (§57.4) and K 0.0717 / 0.0441 / 0.0453 (§71).
- **W_vci / KE0** per V run (§75 R4: 0.057 at 0.5 D/V).
- **Contact radius** at t_rb, the largest penetration, and the near-axis skin p_n.
- **The guard A_hg** at t_rb (the hourglass-yield-switch-check definition).
- **Offset error.** The constant offsets do not rotate with the surface (§73's self-attack). Reported: the largest
  surface tilt θ at t_rb in the judged bins, and 0.5 s sin θ / Σ W |Δ_ref| as a bound on its share of u.
- **Guards:** the counts of particles where `tl.cond_max` or `tl.smin_min` act.
- **V against O at each mesh:** Σ W |u_V − u_O| / Σ W |Δ_ref|, the part of the shift that VCIMR itself makes.

## 6. Outcome (Peter decides)

| Class | Next |
|---|---|
| converges | the boundary was the drift's lever. The host becomes the I1 host. Before bonding work resumes on it: the skin's edge loss in bonded area (§74) is fixed and R1 rerun |
| moves only, partial | the boundary is now clean (a methods result) but the drift sits in the bulk plastic flow. The step back (reduced-order model) becomes the physics route |
| no effect | as above; route 1(b) stands as a methods and upstream item only |

The step-back preparation can start in parallel whatever the result.

## Self-attack

- **S_V measures a bundle.** It changes three things against the B host at once: the plain lattice, the S0 skins and
  VCIMR. The O runs separate VCIMR from the other two, not the lattice from the skin. D_V, the judged convergence,
  needs no separation: it asks whether the new host converges, not why.
- **The surface point differs between the hosts** (F2's 1.474 / −0.474 against plain 1.5 / −0.5). Both are the same
  rule ("linear through the top two layers, at the reference surface"). Layer-1-only u is reported for V, O and B.
- **The offsets do not rotate.** Near the jet, the tilt is large. The error is bounded and reported (§5), and it halves
  with s, so it cannot make V converge by itself. It could hide a convergence.
- **VCIMR adds a non-local body force.** Its work was 5.7 % of KE0 at 0.5 D/V (§75). If W_vci is large at t_rb, u
  carries a body-force artefact. W_vci and V against O are reported, so a "converges" carried by VCIMR alone shows
  there.
- **The coupon traction drop** (3.8 % / 1.9 % at s = 0.5 / 0.25 µm, §74) is a contact-geometry effect of the S0 skin.
  It shrinks with s and so works against a false "converges".
- **Three meshes are a trend, not a proof**, as in every earlier R/8–R/32 verdict.
- **One lattice per body.** No second lattice (J) is run. §63's lattice floor (S_lat 0.0016 at R/16) bounds the
  lattice noise.

## Prediction (modeller, before any computation; as in the plan)

converges 0.15, partial 0.3, moves only 0.35, no effect 0.2. V runs valid: 0.85.

## Who computes

WSL A, in order:
1. **Preflight**, committed before any run:
   - the V and O decks with a byte diff against the §73 P decks and S16M;
   - the u code (surface point per lattice, the in-plane stencil on the plain lattice, M2's bins);
   - run costs and the disk plan.
2. **M1, M2:** rows committed.
3. **V8, V16, V32:** run rows committed before any u is read. M0 is checked on V16.
4. **u, S_V, T_V, D_V and the class:** script committed before evaluation.
5. **O8, O16, O32 and the reported items.**
6. **Write-up §76:** deviations first, model checks, runs, the judged table, class, outcome row, the reported items,
   the prediction against the result, what was read. Push and stop.

Blind rules hold: simulation output only, nothing from `~/.schemeforge/`, CS-20c sealed.

## Amendment 1 (2026-12-20, modeller, pre-data; questions Q1–Q3 from WSL A at preflight 9a4b337)

Adopted as pre-data definition fixes, as WSL A proposed, and reported to Peter. No u had been read.

1. **Empty bins (Q1; the modeller's wording).** "Dropped from every sum" is replaced by **per sum**: a bin is dropped
   only from the sums that use a mesh where it has no column. The judged S_V, T_V and D_V (R/16, R/32) keep bins
   0–18 and the denominator 6.1999. D_V′ and the R/8 V-against-O row drop bins 0, 2 and 4 (no plain-lattice column
   at R/8).
2. **Contact selection (Q2).** No selection on the V and O columns. Each bin's share of columns whose layer-1
   particle carried contact force at an interface record with t ≤ t_rb is reported. If any judged bin of V16 or V32
   has a share below 1, no class is written: stop and ask. (§61 and §71 selected points in contact by t_rb; every
   judged B bin was fully in contact.)
3. **Offset bound (Q3).** The meant form is the per-bin one: Σ_b W_b · 0.5 s sin θ_b / R / Σ W |Δ_ref|, in S / D
   units. The θ_max form is reported as an upper bound beside it.

## Results (2026-12-21, §76; rows to 3e367ab, verified by the modeller)

Recomputed from `vci_impact_bins.csv` (19 judged bins, Σ W |Δ_ref| 6.1999, contact share 1.0 in every judged bin of
V16 and V32): S_V 0.9896, T_V −0.9896, D_V 0.9651; O: S_O 1.3634, D_O 0.9825; V against O at R/16 0.374. All six runs
valid; M0, M1 pass.

**Class: moves only** (prediction 0.35, the likeliest class).
- The new host lowers u at R/16 by about one refinement step in every bin, against the direction of refinement (as the
  K skin, §71). The R/16 → R/32 step stays: 0.97 of the old host's, same sign in every bin; R/8 → R/16 0.85.
- VCIMR itself raises u by about 0.37 step (V against O) and does not change the step (D_V 0.97, D_O 0.98).
- The VCI work at t_rb falls with s (11.8 / 6.8 / 2.8 % of KE0); the offset bound (0.15 / 0.09 at R/16 / R/32) is
  far below S_V and D_V.
- e(off) V 0.0573 / 0.0454 / 0.0475, O 0.0790 / 0.0491 / 0.0432 (reported).
- **Outcome row:** the boundary is now clean (a methods result), but the drift sits in the bulk plastic flow; the step
  back (reduced-order model) becomes the physics route. Peter decides.
