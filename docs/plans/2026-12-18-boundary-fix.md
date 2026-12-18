# Plan: the full boundary fix, route 1(b), 2026-12-18 (DRAFT for Peter)

Status: **draft plan, nothing frozen.** Peter chose route 1(b) after §71 (2026-12-18). Each stage below gets its own
spec, frozen by Peter before WSL A starts it. Four design questions (§2) come first.

## 1. What the fix is, and what already exists

**Goal:** a TLSPH surface on which a uniform stress is an exact discrete equilibrium, and on which the contact skin
hands its load to the same particles, in the same proportions, that the operator expects. This holds on both bodies,
flat or curved.

**Two parts, one design (the boundary representation):**
- **Operator:** variationally consistent integration (VCI; Chen, Hillman and Rüter 2013, Hillman et al. 2014, as
  read in b11). Each skin particle I carries its area vector S_I = Σ_f A_f0 n_f0 / 3 (hat functions on the reference
  skin of layer-1 particles). A test-side correction ξ_I = (S_I + B_I) / ⟨R_I⟩ makes the uniform state exact with
  the load on layer 1 alone (`hvi/VCI-DESIGN.md` §2–§3). F is unchanged.
- **Skin:** the facet skin hands the contact load to layer 1 only, as §71's K skin did (layer-1 interpolation plus
  the constant reference offset). Under VCI the operator's split is 1 / 0, so this skin matches it by construction.
- **Lattice:** the substrate goes back to the plain lattice (full-volume layers). VCI does what F2's shifted, light
  layers were chosen for (§23), and it removes the D4 deficit (0.454 s per column).

**Already in the engine (not a port).** The keys `tl.vci` (S_I file) and `tl.vci_mr` (momentum-restoring variant)
are in `hvi_mod.F90` / `tl_mod.F90` of the I1 engine `2bcd9546b` and of `cs16-hgvisc` (with `tl.force_dump`,
1b25ed8ab). They have never run with the facet contact.

**What is known about them (§23–§24, pair contact, elastic):**
- plain VCI: columns exact to 0.004; conforming-sphere layer 2 at 0.90–0.95 of the half-space value (lattice
  0.63–0.65); momentum drift 0.18 % / 0.43 % of the contact impulse at R/32 / R/64. It failed only the drift
  refinement rule (R/64 2.4 × R/32, limit 0.6 ×);
- VCIMR: drift at round-off, columns within 0.002, |B − 1| ≤ 0.0102 at R/32–R/64, but **0.026 at R/16** (above the
  I1 limit of 0.02);
- the "D2 change" (the skin's reference facets become part of the operator) was never approved; the route was
  dropped on 2026-11-24 (DECISIONS), not rejected.

**Expectation (modeller):** the fix removes the D3 mismatch and the D4 deficit and passes the patch test on both
bodies. After §71 it probably moves u by an O(s) amount and leaves the R/16 → R/32 step: "converges" about 0.15–0.2.
Its value is the methods paper and the OpenCourant contribution.

## 2. Design questions for Peter (before the Stage 1 spec)

| # | Question | Recommendation |
|---|---|---|
| Q1 | Approve the D2 change: the skin's reference facets define S_I, so the skin becomes part of the operator | yes; it is what "boundary-consistent" means |
| Q2 | VCI or VCIMR | carry both through Stages 1–2 (cheap); a rule fixed in the Stage 2 spec picks one for Stage 3 (momentum drift ≤ 2 % of the contact impulse → plain VCI; else VCIMR, if its R/16 energy balance passes) |
| Q3 | Substrate lattice: plain (full volumes) instead of F2 | yes; VCI replaces F2's purpose, and keeping F2 would mix two boundary treatments |
| Q4 | Both bodies (particle sphere too) or substrate only | both; the patch-test claim and the paper need it, and the sphere's layer-2 deficit (0.63 → 0.90) is the larger known error. Cost: the sphere's layer-1 skin must be built (preflight) |

## 3. Stages

### Stage 1: static and offline (WSL A, about one day; spec "vci-static-check")

The Python operator of §70 (`dw_operator.py`, V0-verified) gains the ξ term; V0 is repeated against an engine dump
with `tl.vci` on (`tl.force_dump`, 1b25ed8ab).
- **V0′:** Python operator with VCI = engine, 10⁻¹⁰.
- **P1, flat patch test** (the D3 slab, plain lattice, VCI): interior residual, E_col and E_vw against the layer-1
  skin all ≤ 0.01 at R/8, R/16, R/32 → consistent. Same with VCIMR (its restoring term is zero under uniform stress).
- **P2, curved:** the conforming-sphere static case (case 5) with the layer-1 skin, R/16 and R/32, reported against
  §24 (layers 1–2 over the half-space value).
- **P3, S_I files:** built for the I1 B decks (substrate plain lattice, sphere shell), closure Σ S_I + images = 0
  within 10⁻¹².
- **P4, the K skins on both bodies** built as decks (§71 option (a) where possible), K1-type kinematic check.
Stop on any failure.

### Stage 2: dynamic rungs (WSL A, about two days; spec "vci-rung-check")

Facet contact, CS-18b set-up, BCT off, no bond.
- **R1, elastic free press** (§57.3 I0′ deck, both skins on layer 1, VCI and VCIMR): dt, residual and F / F1′ by
  §57.3's limits.
- **R2, elastic impact** (I1 geometry, elastic below yield, R/16 and R/32): |B − 1| ≤ 0.02; momentum drift against the
  contact impulse (≤ 2 % at R/32; R/32 → R/16 ratio reported); contact force on skin-carrying particles ≥ 99 %.
- **R3, §56 coupons** with the layer-1 skins on VCI bodies: ρ_A, ρ_W within 10⁻³ of §56.
- The selection rule of Q2 is applied here, fixed in this spec before the runs.

### Stage 3: judged impact (WSL A, about 1.5 days of runs; spec "vci-impact-check")

I1 decks (P-HG-Al, 600 m/s, quarter model, B lattice), plain substrate lattice, layer-1 skins, the chosen VCI form, R/8,
R/16, R/32 (V8, V16, V32).
- **Validity:** the I1 limits (2.0 D/V, mass, B within 0.98–1.02, no particle above 3 V).
- **u(b):** the physical-surface displacement at t_rb, bins 0–18, B16 weights. Because the lattice changes, the surface
  point is defined for each lattice by its own linear extrapolation of layers 1–2 to the reference surface (F2: the
  §63 formula; plain: 1.5 / −0.5); layer-1-only u is reported beside it. This choice is fixed in the spec before any
  run.
- **Judged:** S_V (shift at R/16 against B16, in refinement steps; T_V its direction) and D_V (the R/16 → R/32 step
  against the F2 step). Classes as §71: no effect, converges, moves only, partial.
- **Reported:** e(off) per mesh against 0.0766 / 0.0639 / 0.0692 and against K (0.0717 / 0.0441 / 0.0453); the contact
  radius; the guard A_hg; the near-axis skin p_n.

**Outcome (draft):** converges → the host's surface flow is fixed at its boundary; bonding work resumes on it.
Partial or moves only → the boundary is clean (methods result) but the drift is in the bulk plastic flow; the step
back becomes the physics route. No effect → the same, and the boundary fix stands as a methods and upstream item only.

## 4. Stop criteria carried over (VCI-DESIGN §7)

- static layers not within 1 % with VCI (P1 fails): the derivation does not hold for this force;
- energy drift or growth from the unsymmetric operator (|B − 1| > 0.02);
- momentum drift above 2 % of the contact impulse at R/32 with plain VCI and VCIMR's energy failing at R/16: no usable
  form at the I1 meshes;
- contact load on particles without S_I (> 1 %).

## 4b. Lesson from the earlier boundary fix (BCT, §20–§21; added 2026-12-18 from the inventory)

BCT, the boundary-consistent *traction*, was exact on a uniform flat load and failed on small or changing patches
(rim loads 2–3×) and fed energy with the kinematic wall (B 1.135 / 20.4). The Stage 2 spec should test VCI on exactly
these: a contact patch that grows and shrinks, and the energy balance through it.

## 5. Not in this plan

- Bonding: no bond law runs until Stage 3 is judged.
- The hourglass form: E spring α 5 as I1, unchanged (VCI-DESIGN §5: the spring vanishes in the patch).
- Upstream: the contribution path (contribution rules, maintainers) is prepared after Stage 2 passes.

## 6. Cost

About one day + two days + 1.5 days of WSL A time, plus three spec rounds. No new engine code is expected; if the
facet skin cannot express the layer-1 sphere skin in the deck, a small key (§71 option (b)) is the fallback.

## 7. Prediction (modeller, before any computation)

Stage 1 passes 0.75; Stage 2 passes with at least one VCI form 0.6; Stage 3: converges 0.15, partial 0.3, moves only
0.35, no effect 0.2.
