# VCI static check, 2026-12-18: does the boundary-consistent operator balance a uniform stress on both bodies, with the skin and the operator sharing one set of facets? (frozen)

Status: **frozen 2026-12-18 (Peter: "Freeze"), as drafted in dda2f23.** `kind = check`. Stage 1 of the route 1(b) plan
(`docs/plans/2026-12-18-boundary-fix.md`; Q1–Q4 accepted by Peter 2026-12-18). Static and offline, plus one short
engine run for the operator check. No impact is judged. No hunch, no budget slot. Nothing below has been computed.

## Why

§70 D3: under a uniform stress, the F2 layers and the F2 skin disagree on where the surface load goes (E_vw 0.48).
§71: matching the skin alone moves u but leaves the mesh step. Route 1(b) makes the operator itself exact at the
boundary (VCI, `hvi/VCI-DESIGN.md` §2–§3) and lets the skin and the operator share one set of facets. Before any
dynamic run this stage asks: is the uniform state an exact discrete equilibrium on the flat substrate and on the
curved sphere, with the load where the skin puts it?

## 1. The construction (fixed now)

**One set of facets per body, used twice.** Each body's skin particles (layer 1, defined in §2) carry one contact-skin
vertex each. The vertex sits on the physical reference surface: x_v = x_I + d_I with the constant reference offset
d_I = X_v − X_I (substrate: the plane z = 0 above layer 1; sphere: X_v = R X_I / |X_I| from the sphere's centre).
Facets are a triangulation of these vertices in the reference configuration.
- **Contact:** each vertex has one particle weight (1.0 on its own particle). The facet contact hands a facet's
  force to its vertices by the facet code's own quadrature, so a skin particle receives ∫Ψ_I t dA with the hat
  function Ψ_I of its vertex.
- **Operator:** the same facets give S_I = Σ_{f ∋ I} A_f0 n_f0 / 3 on the physical surface, written to the `tl.vci`
  file. ξ_I = (S_I + B_I) / ⟨R_I⟩ (VCI-DESIGN §3), computed by the engine.
- **Faces:** every external face of each body carries facets and S_I, loaded or free; the symmetry planes do not
  (the images make the sums symmetric there). The preflight lists the faces of the I1 substrate block and how its
  bottom boundary condition enters.
- **Lattices:** substrate plain lattice, full volumes (s³), layers at 0.5 s, 1.5 s, 2.5 s … below z = 0 (Q3); sphere
  as the I1 B decks.

Under a uniform P the exact discrete equilibrium is then f_I = −P · S_I on skin particles and 0 elsewhere (engine
sign as VCI-DESIGN §1), and a uniform traction P·n through the facets gives exactly P · S_I on the same particles.

## 2. Preflight (committed before any computation)

- **P0a, skin particles:** the rule that picks layer 1 on each body. Substrate: the top particle of every column (and
  the outermost particles of the side and bottom faces). Sphere: the rule of the old triangulated skin
  (SPEC-TL-b 8.5, `tl_cal5_skin.py`) or the I1 MLS skin's particle set, whichever gives a closed triangulation; the
  preflight states which and why.
- **P0b, deck realisation:** whether `facets.txt` takes one-weight vertices at an offset position (§71 option (a)),
  or whether a small output-neutral key is needed (§71 option (b)). A key is committed and pushed before building,
  with T-A0 neutrality.
- **P0c, engine:** `tl.vci` and `tl.vci_mr` as in 2bcd9546b and 1b25ed8ab (with `tl.force_dump`); the file format;
  whether the engine writes the VCI force into the dump (§70.1 item 1 says yes).
- **P0d, the Python operator:** `dw_operator.py` (V0-verified in §70) gains ξ_I, S_I, P̄_I and the restoring term of
  `tl.vci_mr`, and mirror images at the symmetry planes for the quarter sphere. Committed before any evaluation.

## 3. Checks

**V0′, operator with VCI.** One engine run: the plain-lattice I1 B16 deck with both new skins and both S_I files,
`tl.vci` on, `tl.force_dump` at cycle 6000 (as §70 N1), elastic-plastic as I1, plain VCI. Python equals the engine
to relative 10⁻¹⁰ on the stress, hourglass, VCI and total forces, all particles and the image particles separately.
A second dump with `tl.vci_mr` on checks the restoring term. Nothing in §4 is read before V0′ passes.

**K1′, skins at t = 0.** Every vertex on the physical reference surface (substrate |z| ≤ 10⁻⁹ s; sphere
||x_v| − R| ≤ 10⁻⁹ s). Under a rigid translation every vertex translates exactly (10⁻¹²). Each vertex has one weight.

**C0, closure.** Σ_I (S_I + B_I) = 0 per body (images included), relative to Σ |S_I|: ≤ 10⁻¹². Reported: Σ A_f0
against the physical face areas (substrate exact; sphere quarter against πR², a polygon deficit of order s²/R²).

## 4. Patch tests (judged)

Uniform F, linear elastic stress from the deck's E and ν (as §70 D3), ε = 10⁻³:
- **flat:** simple shear F = I + ε e_x ⊗ e_z and uniaxial F = I + ε e_z ⊗ e_z;
- **sphere:** additionally hydrostatic F = (1 − ε) I (uniform pressure on the whole surface).

Each with plain VCI and with VCIMR (its restoring term should vanish under a uniform stress; reported), and with VCI
off as the control.

| Test | Body | Meshes |
|---|---|---|
| T1 | the §70 periodic slab, plain lattice, S_I on the top face only; the bottom three layers are excluded from every measure (as §70) | R/8, R/16, R/32 |
| T2 | the I1 substrate block, plain lattice, all faces | R/8, R/16, R/32 |
| T3 | the I1 particle sphere (quarter, images), all three deformations | R/8, R/16, R/32 |

**Measures** (over all particles of the body; normalised by Σ_I |P · S_I|):
- **interior residual** E_int = Σ_{I ∉ skin} |f_I|;
- **skin error** E_skin = Σ_{I ∈ skin} |f_I + P · S_I| (the operator against what the skin hands down);
- **net force** E_net = |Σ_I f_I + Σ_I P · S_I| (per body; zero for a closed surface, a check on the images).

**Judged, per test, deformation and mesh (plain VCI):** **consistent** if E_int, E_skin and E_net are all ≤ 0.01;
**defect** if any is ≥ 0.05; **marginal** otherwise.

**Stage 1 passes** if V0′, K1′ and C0 pass and T1, T2 and T3 are consistent at every mesh and deformation.

The control (VCI off) is reported in the same measures: E_skin there is the D3 mismatch for the plain lattice
(about 0.02 on the slab by §70) and on the sphere (unknown).

## 5. Reported only

- the near-surface layer forces per layer and column (slab) and per radial shell (sphere), as §70.7;
- max |ξ_I| s / V_I per layer (how deep the correction reaches);
- the conforming-sphere case 5 of §24 (disc load on the cap) with the new skin: layers 1–2 on the axis over the
  half-space value, R/16 and R/32, against §24 (0.90–0.95);
- the S_I count and the number of particles with ξ_I ≠ 0 per body.

## 6. Outcome (names the next step; Peter decides)

| Result | Next |
|---|---|
| pass | Stage 2 spec (dynamic rungs: free press, elastic impact, coupons; VCI or VCIMR rule) |
| T1–T2 consistent, T3 not | the curved surface needs attention (skin particle rule, facet quality, offset): stop and ask |
| T1 or T2 not consistent | the VCI derivation does not hold for this operator on the facet skin (VCI-DESIGN §7 item 1): stop and ask |
| V0′ fails | the Python operator or the dump: stop, nothing judged |

## Self-attack

- **Exactness is built in.** With S_I and ξ_I from the same facets, a uniform state is exact in exact arithmetic
  (VCI-DESIGN §3). The check is that the engine, the images, the bottom face and the sphere's skin rule really
  implement that. A pass says the implementation is right, not that impacts improve.
- **Static only.** The constant offset d_I does not rotate with the surface; that matters only under deformation
  (Stage 2–3) and is reported there.
- **The sphere's skin rule** is the weakest part: a lattice-cut sphere has stepped shells. A non-closed or badly
  shaped triangulation shows up in C0 and E_net.
- **VCIMR's restoring term** is zero under uniform stress, so Stage 1 cannot choose between VCI and VCIMR. That is
  Stage 2's job.

## Prediction (modeller, before any computation)

Stage 1 passes 0.75. If it fails, most likely T3 (sphere skin rule or triangulation) 0.15, V0′ or implementation
0.07, T2 (block edges, bottom face) 0.03.

## Who computes

WSL A, in order: preflight P0a–P0d (committed) → decks and S_I files for B8, B16, B32 (rows committed) → K1′, C0 →
V0′ (one run, dump; rows before reading) → T1, T2, T3 (operator script committed before evaluation; rows before
reading) → write-up **§72**: deviations first, checks, the judged table, class, outcome row, predictions against
results, what was read. Push and stop.

Blind rules hold: simulation output only, nothing from `~/.schemeforge/`, CS-20c sealed.

## Amendment 1 (2026-12-18, modeller, pre-data; question from WSL A at preflight 82c1e1c)

**Problem:** simple shear F = I + ε e_x ⊗ e_z is not compatible with the mirror plane x = 0 of the quarter models
(T2, T3): the image displacement R u differs from (F − I) R X, so within 2h of the plane the operator does not see the
uniform state. Uniaxial and hydrostatic commute with both reflections; T1 has no planes.

**Fix (adopted by the modeller as a pre-data definition fix; reported to Peter):**
1. **T2 and T3 shear are judged on the full body without images** (WSL A's option (i)): the four mirror copies of the
   quarter, no slide planes, the same S_I and facets mirrored (including the strip and plane-crossing facets listed in
   the preflight). Chunked evaluation is fine. The judged measures and limits of §4 are unchanged.
2. **Reported only:** the plane-compatible deviatoric state F = I + ε (e_x ⊗ e_x − e_z ⊗ e_z) on the quarter with
   images, T2 and T3, all three meshes, same measures. It checks the image handling under a deviatoric stress, which
   is the set-up the impact runs use.
3. Uniaxial and hydrostatic stay on the quarter with images, as frozen.

Nothing had been evaluated for T2 or T3 when this was written.

## Results (2026-12-18, §72; rows to 7d9f6dc, verified by the modeller)

Verified: every class in `vci_static_patch.csv` recomputes from E_int, E_skin, E_net by the §4 thresholds (81 rows, no
mismatch); the verdict row lists 21 / 21 judged cells consistent. Worst judged measure 2.7·10⁻¹¹ (limit 0.01). V0′
(Python = engine with VCI, 1.4·10⁻¹²), K1′ and C0 pass.

**Stage 1 passes** (prediction 0.75). Outcome row: Stage 2 spec.

- **Control (VCI off):** E_skin 0.485 on the slab, 0.49–0.51 on the substrate block, 0.53–0.55 on the sphere. The
  spec's "about 0.02" was the modeller's error: that was §70's E_vw against the 1.5 / −0.5 skin, not against the
  one-weight layer-1 skin of this construction.
- **VCIMR** is consistent on the closed bodies (T2, T3) and a defect on the slab's uniaxial case (0.81), whose open
  bottom carries no S: the restoring term is zero under uniform stress only on a closed surface.
- **For Stage 2:**
  - the contact facets miss a strip ½ s wide along each symmetry plane (only facets with three real vertices). Real
    facet area: substrate quarter 0.973 / 0.986 / 0.993, sphere 0.865 / 0.935 / 0.968 of πR², at R/8 / R/16 / R/32.
    The strip runs through the impact axis. The earlier facet skins (§56–§71) had vertices on the planes, so this is
    new with this construction;
  - the engine is `cs21-vciskin` 66a438cb6 with the key `contact.facet_offset` (option (b); T-A0 55/55, N0′, N1′
    neutral);
  - the plain-lattice deck's time step is 3.3 × the F2 deck's (1.22·10⁻¹¹ against 3.68·10⁻¹² s at R/16).
