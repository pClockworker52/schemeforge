# Skin-weight check, 2026-12-17: does the F2 skin–operator mismatch (§70 D3) drive the substrate surface excess? (frozen)

Status: **frozen 2026-12-17 (Peter: "Freeze"), as drafted in df85ba6.** `kind = check`. No hunch, no budget slot. One skin construction changed on
the I1 no-bond decks, three runs (B8, B16, B32), plus a static model check. Nothing below has been computed.

## Why

§70 D3 found that the F2 substrate surface and the F2 skin disagree about where a surface load goes:
- under a uniform stress, the solver's stress force carries the surface traction on layers 1 / 2 as 1.011 / −0.011
  of P·n s²;
- the F2 skin hands a contact load to those layers as 1.474 / −0.474 (`fi_meta.json`; the extrapolation weights from
  the skin plane z = 0 through layers at 0.5 s and 1.554 s).

Every contact load therefore adds a spurious couple of about 0.46 P·n s² per column between layers 1 and 2. D3 was
static and elastic. Its share of the impact's surface excess is not known.

**Where the mismatch comes from (fact, before any data):** the F2 layers (volumes 0.71 / 0.89 s³) were chosen in §23
under the pair contact law, on 1D columns (layer error 0.021 against the plain lattice's 0.381). The facet skin with
its linear extrapolation came later (§56, `cs13-facet`) and was never checked against the F2 layers' operator.

**The question:** if the skin hands contact loads to the layers the way the operator expects, does the substrate
surface flow change, and does it converge better?

## 1. The changed skin (K)

**K skin:** each substrate skin vertex follows layer 1 only, plus its constant reference offset:

  x_v(t) = Σ_i w_i x_i(t) + (X_v − Σ_i w_i X_i),

where the sum runs over the layer-1 particles of the vertex's existing trilinear in-plane stencil, and the in-plane
weights w_i are those of the current skin with the layer-2 part removed (normal weights 1 / 0 instead of
1.474 / −0.474). Contact forces go back with the same weights. So the skin sits on the physical surface at t = 0,
translates with layer 1, and hands its load to layer 1 only.

- **Static fit:** against D3's operator (1.011 / −0.011) this gives E_vw = 0.022 (layers 1–2, as §70), the plain
  surface's level, against 0.476 now.
- **Why not weights fitted to D3 (1.011 / −0.011):** that would tune the skin to one static load case. 1 / 0 is the
  principled form ("load where the operator puts it") and is fixed before any data.
- **Particle skin:** unchanged (MLS sphere skin).
- **Everything else** in the I1 B decks unchanged: P-HG-Al at 600 m/s, quarter model, R = 10 µm, E spring α 5,
  softening on, `tl.visc_q1` 0.1, `contact.stfac` as the decks.

**Realisation:** the preflight states how K is built and shows it is the formula above:
- (a) deck only: if `facets.txt` takes per-vertex particle weights, layer-1-only weights put the vertex at the
  layer-1 plane (0.5 s below the surface); then the particle starts 0.5 s lower so every gap is the same as with the
  offset. Equivalent to the formula because the offset is a constant vector and nothing else in the deck depends on
  absolute z (the preflight confirms this, including the substrate's fixed bottom and the output frames);
- (b) an engine key adding the constant offset d_v, bitwise neutral when off (T-A0 on written metrics, as A2).
The preflight picks (a) if it is exact, else (b), and says why.

**Plain cubic surface not tested:** its static fit is equally good (0.022), but it fails §23's column test (0.381) and
would change the mass and volume (D4) at the same time. One change at a time.

## 2. Model checks (before any impact run)

- **K0, static:** §70's D3 slab and Python operator (`dw_operator.py`, V0-verified) with the K skin's distribution:
  E_vw ≤ 0.025 at R/8, R/16, R/32. Fails → stop and ask.
- **K1, kinematics:** at t = 0, every K skin vertex within 10⁻⁹ s of its current F2 position; under a rigid
  translation of the substrate, the K skin translates exactly (10⁻¹²). Fails → stop.
- **K2, coupon:** the §56 flat facet coupon (aligned, offset, rotated) with the K substrate skin: area and work
  ratios within 10⁻³ of §56. Fails → stop and ask.
- **(b) only:** neutrality with the key off, T-A0 on written metrics.

## 3. Runs

| Run | Deck | Mesh |
|---|---|---|
| K8 | I1 B8 with K skin | R/8 |
| K16 | I1 B16 with K skin | R/16 |
| K32 | I1 B32 with K skin | R/32 (about 12 h) |

Validity per run: the I1 limits (facet-impact check, amendment 4): normal termination at 2.0 D/V, mass unchanged, B
within 0.98–1.02 at every record, no particle above 3 V. Rows committed before any u is read.

## 4. Quantities

**u(b) is measured the same way on both skins.** §63's u(b) is the radial displacement of substrate skin points at
t_rb. With K the skin points move differently by construction, so the judged u is computed from the **particles**
with the old F2 formula on every run:

  u(b) = 0.05 R bin average (B16 weights W) of u_r of the point 1.474 x₁ − 0.474 x₂ (deck weights, interpolated as
  the current skin), at the run's own t_rb (first T01 record with particle z-momentum ≥ 0), bins 0–18.

On the M0 runs this equals §61/§63's u (check: within 10⁻⁶ R of `interface_kinematics_ur_rb.csv`). Layer-1-only u is
reported beside it.

From existing rows: Δ_ref(b) = u_B32(b) − u_B16(b) (§61), Σ W |Δ_ref| = 6.20.

- **Shift:** S_K = Σ W |u_K16 − u_B16| / Σ W |Δ_ref|, and its direction T_K (§63 definition; positive = the way
  refinement moves).
- **Step:** D_K = Σ W |u_K32 − u_K16| / Σ W |Δ_ref|. By construction the current skin's step is 1.

## 5. Classes (judged)

| Class | Rule | Meaning |
|---|---|---|
| **no effect** | S_K ≤ 0.1 | the mismatch does not drive the excess |
| **converges** | S_K > 0.1 and D_K ≤ 0.5 | the skin is a lever on the mesh drift |
| **moves only** | S_K ≥ 0.3 and D_K > 0.8 | the mismatch matters, but the step stays |
| **partial** | anything else | |

Reported only: e(off) on K8 / K16 / K32 against 0.0766 / 0.0639 / 0.0692 (§57.4); the contact radius at t_rb; the
largest penetration; the guard A_hg (qualified by the triage, not judged); the skin p_n near the axis.

## 6. Outcome (names the next question; Peter decides)

| Result | Next question |
|---|---|
| converges | spec route 1(b): a boundary-consistent integration that removes the mismatch at its source (generalises to curved and moving surfaces; candidate for the upstream facet contact) |
| moves only or partial | the mismatch is a real but not the main cause; Peter chooses between 1(b) and the step back |
| no effect | route 1 closes; step back |

The step-back preparation can run in parallel whatever the result.

## Self-attack

- **K's kinematics are cruder:** the skin ignores the normal strain of the top half-layer and keeps its offset
  direction fixed. At a surface tilt θ the skin is off by 0.5 s (1 − cos θ) normally and 0.5 s sin θ tangentially;
  at R/16 and 45° that is 0.09 / 0.22 µm. A change in u could come from this geometry error, not from the load
  path. Mitigation: reported penetration and contact radius; the error halves with s, so it cannot make K converge
  by itself.
- **u is measured on the particles with the old formula** so that both skins are scored the same way; any formula
  would be a choice, this one keeps §63's numbers.
- **D3 leaves ±0.03 P·n s² on layers 3 / 4** (the F2 bulk shift). K does not touch it.
- **One lattice (B).** J is not run; §63's lattice floor (S_lat 0.0016) bounds the lattice noise at R/16.
- **A "converges" on three meshes is still a trend,** as every earlier R/8–R/32 verdict.

## Prediction (modeller, before any computation)

no effect 0.4; partial 0.25; moves only 0.15; converges 0.2.

## Who computes

WSL A, in order: preflight (`facets.txt` format and how K is realised, (a) or (b); the u formula on the M0 rows) →
K1, K0, K2 (rows committed) → K8, K16, K32 (validity rows before any u) → u, S_K, T_K, D_K → write-up **§71**:
deviations first, checks, runs, judged table, class, outcome row, predictions against results, what was read. Push and
stop.

Blind rules hold: simulation output only, nothing from `~/.schemeforge/`, CS-20c sealed.

## Results (2026-12-18, §71; rows to 19d88e8, verified by the modeller)

Recomputed from `skin_weight_bins.csv` (19 judged bins, Σ W |Δ_ref| 6.1999): S_K 0.8185, T_K −0.8185, D_K 0.9385
(K16 − K8: 0.924). All checks pass (K0 E_vw 0.0219; K1 ≤ 9·10⁻¹⁴ s; K2 13/13; M0 u formula exact on 65 bins); all
three runs valid. K realised in the deck (option a).

**Class: moves only.** The K skin lowers u at every mesh and in every bin (K / B ≈ 0.69, 0.74, 0.78 at R/8, R/16,
R/32), i.e. against the direction of refinement. The refinement step stays (0.94 of the F2 skin's step, same sign in
every bin). Outcome row: "moves only or partial": the mismatch is real but not the main cause of the drift; Peter
chooses between 1(b) and the step back.

**Reading (modeller):** the shift shrinks with s, as an O(s) surface effect should; both skins appear to head for the
same limit while the drift stays. The runs cannot separate the load path from K's cruder kinematics.

**Reported only, post hoc, not judged:** e(off) K 0.0717 / 0.0441 / 0.0453 against F2 0.0766 / 0.0639 / 0.0692.
The R/16 → R/32 change is 0.0012 (F2: 0.0053; §57.4's limit 0.0047); the R/8 → R/16 change grows (0.028 against
0.013). Two points on the fine side; no claim.

Prediction: moves only had 0.15, the lowest prior.
