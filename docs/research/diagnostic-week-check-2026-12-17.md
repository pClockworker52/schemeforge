# Diagnostic week, 2026-12-17: is the substrate surface excess a boundary defect of the hourglass spring, and was our disorder guard misleading? (frozen)

Status: **frozen 2026-12-17 (Peter: "Freeze with D5"), as drafted in c91345a; D5 is kept.** `kind = check`. Post-processing of existing frames,
offline evaluation of the solver's own force operator on static configurations, and two optional R/16 runs. No new
method is built. No hunch, no budget slot. Nothing below has been computed.

## Why

The host-brief reviewers (`scout/host-triage-2026-12-17.md`) agree on two points we have not tested:
1. **The Young's-modulus spring drags on real curvature at the free surface.** For a smooth field the pair error is
   O(s² ∇²u). In the interior it cancels between opposite neighbours; at a one-sided boundary it may not, which leaves
   an artificial surface traction of order α E s ∇²u. That would explain the α·s scaling (§64).
2. **Our disorder guard (A_hg: departure from a local straight-line fit within 2 s, threshold 2 × the stiff-spring
   value) scores real curvature as disorder, and its threshold is circular.** The guard failures of §65, §66 and §69
   then show that the softer forms change the surface, not that the change is numerical.

Two further points: the top two layers are 22 % light (solver-facts row 57: 1.60 s³ per column for 2.054 s of depth),
and the surface integration may not balance a uniform stress (Astra's "boundary integration inconsistency").

## D1. Re-score the disorder against the axisymmetric mean (post-processing, existing frames)

Runs and frames: as in the §66 / §69 guard rows (each run at its own t_rb frame): B16 (E spring, softening on), D0 (E
spring, softening off), G16 (yield spring, softening off), V16, V16v10, V16v20 (viscous, softening on). Same particle
set as A_hg (top three substrate layers, reference r ≤ 1.0 R).

- **Mean profile:** for each layer k = 1–3 and reference-radius bin of 0.05 R, the mean displacement ū_k(b) in
  cylindrical components (r, θ, z) about the impact axis.
- **Axisymmetric residual:** ρ_i = u_i − ū_k(b) for particle i in layer k, bin b. **A_ax** = mean |ρ_i| / s.
- **Explained share:** X = 1 − A_ax / A_hg (how much of the guard value the smooth axisymmetric profile accounts for).
- **Layer slip:** per bin, the jump J(b) = (ū_r,1 − ū_r,2) − (ū_r,2 − ū_r,3) · (d₁₂ / d₂₃), with d₁₂ = 1.054 s,
  d₂₃ = 1.0 s (the departure of layers 1–2 from the straight line through layers 2–3); reported as Σ W |J| / s.
- **Reported:** A_ax per layer; the azimuthal harmonics m = 1–8 of ρ_r per layer (the cubic lattice gives m = 4);
  the profiles ū_r,k(b) for k = 1–6.

**Judged (per softer run, against the E-spring run of the same softening: G16 against D0; V16, V16v10, V16v20 against
B16):**

| Class | Rule | Meaning |
|---|---|---|
| smooth | X ≥ 0.7 and A_ax ≤ 2 × the E-spring A_ax | the guard mostly scored a smooth profile; the softer form is not shown to be numerically disordered |
| scattered | A_ax ≥ 3 × the E-spring A_ax | real non-axisymmetric scatter: the softer form does disorder the layer |
| mixed | otherwise | |

## D2. Manufactured curvature (offline, static)

The force operator is the solver's own: the TLSPH stress force with the corrected gradients and the eq. 32 spring
(`tl_mod.F90` at c63b488c0), evaluated in Python on a static configuration.

- **Operator check first (V0):** the Python operator equals the engine's per-particle hourglass and stress forces to
  relative 10⁻¹⁰ on one dumped cycle of the I1 B16 run. If the existing dump (`tl.hg_dump`, cs16) lacks spring pairs or
  the stress force, extend it as an output-only key on `cs16-hgvisc`, committed before use. No evaluation is read
  before V0 passes.
- **Slab:** the substrate lattice with the F2 surface layers, laterally periodic (or wide enough that the centre
  columns see no edge; the preflight states which), depth ≥ 12 s, spacings s = R/8, R/16, R/32 of the I1 decks.
  Reference = the lattice; current positions x = X + u with **u_x = κ Z² / 2** (Z depth below the surface, u_y = u_z
  = 0), κ small (|∇u| ≤ 10⁻³ in the slab). Elastic stress from F (linear elastic, the deck's E and ν).
- **Measured, per centre column:** the hourglass force summed over layers 1–3, as a traction t_hg = Σ f_x,HG / s², and
  the same sum over three interior layers (depth ≥ 6 s). Normalised: Q = t_hg / (G κ s), G the shear modulus.
- Repeated with α = 2, 5, 10 and with a plain cubic surface (layers at 0.5 s, 1.5 s, 2.5 s, volume s³).

**Judged (F2 surface):** **confirmed** if (i) Q at fixed α varies by ≤ 10 % across the three s (traction ∝ s), (ii) Q
is proportional to α within 10 %, (iii) |Q| at α = 5 is ≥ 0.1, and (iv) the interior sum is ≤ 10⁻² of the surface sum.
**Not confirmed** if (iii) or (iv) fails. Otherwise **partial**. The plain-cubic surface is reported beside it.

## D3. Constant-stress patch test (offline, static)

Same slab and operator. Two uniform deformations, F = I + ε e_x ⊗ e_z (simple shear) and F = I + ε e_z ⊗ e_z
(uniaxial), ε = 10⁻³. The exact internal force is zero inside and, at the surface, balances the traction P·n.

- **Interior residual:** Σ |f_int| over layers ≥ 4, over Σ |P·n| s² of the surface columns (should be 0).
- **Surface balance:** per centre column, E_col = |Σ_layers f_int + P·n s²| / |P·n s²|.
- **Skin consistency:** the same traction distributed onto particles by the F2 skin weights (1.5 / −0.5, solver-facts
  row 118), against f_int: E_vw = Σ |f_int + f_skin| / Σ |f_skin| over surface particles.
- F2 and plain cubic surfaces.

**Judged (F2):** **consistent** if the interior residual, E_col and E_vw are all ≤ 0.01; **defect** if any is ≥ 0.05;
otherwise **marginal**.

## D4. Volume and mass audit (decks only)

Per column of the B8 / B16 / B32 substrate: reference volume and mass of layers 1–4, their depths, and the depth of the
skin surface. Reported: the deficit against a full slab from the skin to the layer 3 / 4 midplane, in s and in %, and
whether mass follows volume.

## D5. Artificial viscosity pair (optional, two runs)

B16 I1 deck (E spring, softening on), the linear viscosity coefficient ×0.5 and ×2. Validity as I1. u(b) as §63;
S = Σ W |u − u_M0| / Σ W |Δ_ref|. **Suspect** if S ≥ 0.3 for either, **cleared** if ≤ 0.1 for both.

## Outcome (names the next question, not a fix; classes can combine)

| Result | Next question (Peter decides) |
|---|---|
| D1 smooth for the viscous runs | the §69 guard was misleading: run the viscous form's convergence (V32 at α_v 5 with u read) |
| D2 confirmed and D3 consistent | the drag is the spring's boundary truncation: a boundary-aware or mode-selective hourglass control is a candidate |
| D3 defect | the surface integration is inconsistent: a boundary-consistent integration (Hillman et al. 2014 relative) is a candidate |
| D5 suspect | the viscosity shares the surface drag; add it to the candidate's scope |
| none of the above | step back on the host |

The step-back preparation (training and held-out partition, ablation design) may start in parallel.

## Self-attack

- **D1 could pass trivially** if the radial bins are so coarse that the mean absorbs real scatter. The bin occupancy
  is reported; a bin with fewer than 6 particles in a layer is merged with its neighbour (stated in the row).
- **D1 is still post hoc:** designed after the guard values were seen. Its thresholds use the E-spring A_ax as
  reference, as the guard did; the difference is that A_ax removes the smooth profile first.
- **D2 is elastic and static.** It tests the operator's boundary behaviour, not the impact. A confirmed drag says the
  mechanism exists; its share of the impact excess is a further question (signed force accounting, not in this week).
- **D2 and D3 rely on a Python copy of the operator.** V0 guards this.
- **D4 is facts only;** a deficit does not by itself say how much it matters.

## Prediction (modeller, before any computation)

D1 smooth for at least one viscous run 0.35, scattered 0.35; D2 confirmed 0.55; D3 defect 0.3; D5 suspect 0.25;
"none of the above" 0.2.

## Who computes

WSL A, in order: preflight (frames, the dump's contents, slab construction, viscosity key) → D4 → D1 (rows committed
before reading) → V0 → D2 and D3 (operator script committed before any evaluation; rows before reading) → D5 if Peter
keeps it. Rows `diag_week_{d1,d2,d3,d4,d5,checks}.csv`; write-up **§70**: deviations first, each item's table and
class, the outcome rows that apply, predictions against results, what was read. Push and stop.

Blind rules hold: simulation output only, nothing from `~/.schemeforge/`, CS-20c sealed.

## Results (2026-12-17, §70; rows to d351341, verified by the modeller)

Recomputed from the committed rows: D1 X and ratios, the D2 criteria, D3 E_vw (0.4756 deck weights, 0.4890 spec
weights, plain 0.0218) from the layer forces, D5 S (0.0626 / 0.1286 from the 19 judged bins). All classes match.

| Item | Class | Key number |
|---|---|---|
| D1 | G16 scattered; V16, V16v10, V16v20 mixed | A_ax 4.18 × D0; 2.08 / 1.65 / 1.30 × B16; X < 0 on every run |
| D2 | **not confirmed** | \|Q(α 5)\| 0.0036 < 0.1 (criterion iii) |
| D3 | **defect** (F2, all three spacings); plain cubic marginal | E_vw 0.476 (deck 1.474 / −0.474), 0.489 (1.5 / −0.5); E_col 3·10⁻¹⁴; interior 0.033 |
| D4 | facts | 0.454 s missing per column (14.9 % to the 3/4 midplane, 22.1 % to the 2/3 midplane); mass follows volume |
| D5 | neither | S 0.063 (×0.5), 0.129 (×2) |
| V0 | pass | stress, F, K⁻¹ bitwise; spring 2.9·10⁻¹⁴ |

**Outcome row: "D3 defect".** Under a uniform stress the F2 layers carry the surface traction 1.011 / −0.011 on
layers 1 / 2; the F2 skin hands a contact load to them as 1.474 / −0.474. The difference is a couple of 0.46 P·n s²
per column between layers 1 and 2. The plain cubic surface matches its own skin within 0.022.

**What it does not say:** D2 and D3 are static and elastic. How much of the impact's surface excess the D3 mismatch
causes is not measured. The reviewers' leading mechanism (the spring's surface curvature drag) is not confirmed: the
spring turns the layer-1 gradient error into a self-equilibrated couple, 10⁻³ of the stress force. D1 could not say
"smooth" (0.05 R bins are 0.8 s wide at R/16; X < 0 even for the E-spring runs), a design flaw of D1 (modeller).

Predictions: D1 smooth 0.35 (no), scattered 0.35 (G16 only), D2 confirmed 0.55 (no), D3 defect 0.3 (yes), D5 suspect
0.25 (no), none 0.2 (no).
