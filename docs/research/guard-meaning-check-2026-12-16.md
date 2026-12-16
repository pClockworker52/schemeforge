# Guard-meaning check, 2026-12-16: is G16's surface disorder hourglass noise or a sharp layered shear? (frozen)

Status: **frozen 2026-12-16 (Peter: "Freeze guard check"), as drafted in 1074c39; amendment 1 adopted 2026-12-16
(Peter; post-data rule change, see the end).** `kind = check`, zero compute: existing frames
of D0 and G16 only. No run, no build, no hunch, no budget slot. **Post hoc**: designed after §66's guard values were
seen.

## Why

§66: with softening off and the yield-stress hourglass spring, G16 is valid, but its guard fails. A_hg (the mean
departure of surface-layer particles from a linear fit of their neighbours' displacement) is 0.496 spacings against
D0's 0.055.

The guard cannot tell two different things apart:
- **Hourglass noise:** neighbouring particles zig-zag against each other within a layer, a numerical mode with no
  physical meaning. Then §66's "fail" stands.
- **A sharp layered shear:** whole particle layers slide against each other, with neighbours inside a layer moving
  together. This is a real shear concentrated into about one spacing. A stiff spring would suppress it as well. Then
  the guard was aimed at the wrong thing, though a shear one spacing thick is itself set by the mesh.

The answer decides between the next steps: a different hourglass form (noise), or a re-specified guard and judging
the §66 quantities (layered shear).

**Seen before this draft:** the §66 guard rows (A_hg per layer: G16 0.39 / 0.70 / 0.39, D0 0.074 / 0.061 / 0.035;
t_rb and frames). Nothing else of G16 has been read. The prediction (§5) is informed by the layer-2 peak.

No comparison with measured data, no CS-20c, no unbonded-centre radius.

## 1. Inputs

- **D0 and G16 animation frames** (`~/oc_runs/hvi_so/runs/{D0,G16}`): positions per particle.
- **Reference positions** (frame 0).
- **The §66 guard script** (`so_check.py`, e6630b92d): particle set, layers and fit.

**Particle set** (as the guard): substrate particles of the top 3 reference layers with reference r ≤ 1.0 R. **Main
frame:** the guard frame (D0 18, G16 19).

## 2. Quantities

For each particle i in the set:
- take the guard's linear fit (a, B) of displacement over reference neighbours within 2 s;
- form the residual **ρ_i = u_i − (a + B X_i)** (a vector).

**Neighbour pairs.** Reference distance ≤ 1.05 s, both in the set.
- **In-layer pairs:** the same reference layer.
- **Cross-layer pairs:** adjacent reference layers.

**Residual correlation**, per pair class:

  C = Σ_pairs ρ_i · ρ_j / Σ_pairs |ρ_i| |ρ_j|

computed as **C_in** (in-layer pairs) and **C_cross** (cross-layer pairs). It runs from −1 (neighbours opposite) to +1
(neighbours alike).

**Direction share** (reported): the fraction of Σ |ρ_i|² in the radial, hoop and normal directions (normal = z).

## 3. Judged (G16, main frame)

| Class | Rule | Reading |
|---|---|---|
| **noise** | C_in ≤ −0.2 | neighbours in a layer move against each other: hourglass noise |
| **layered shear** | C_in ≥ +0.3 and C_cross ≤ 0 | layers move as units, against their neighbouring layers: sharp shear between layers |
| **mixed** | anything else | neither pattern dominates |

D0 is computed the same way and reported, as the stiff-spring reference.

## 4. Reported only

- C_in, C_cross and the direction shares per layer (1, 2, 3) and in 0.2 R radial bands, for G16 and D0.
- **Growth:** A_hg, C_in and C_cross of G16 and D0 on every third frame from first contact to the guard frame.
  Noise typically grows with a sign pattern that flips between frames; a shear grows steadily.
- **One figure:** the residual vectors ρ_i of layer 2 of G16, in plan view, at the guard frame.

## 5. Outcome rule (names the next question, not a fix)

| Class | Meaning | Next question (Peter decides) |
|---|---|---|
| noise | §66's "fail" stands: the physically scaled spring does not hold the layer | a different hourglass form (the viscous form, SPEC-TL difference item 5), or a step back on the host |
| layered shear | the guard was aimed at the wrong thing. G16 shows a sharp shear the stiff spring suppressed, about one spacing thick and so set by the mesh | a re-specified guard and the §66 judged runs. Expect the shear thickness to scale with s |
| mixed | no clear reading | report; Peter decides |

## 6. Prediction (modeller; informed by the layer-2 peak)

- Noise 0.6, layered shear 0.2, mixed 0.2.

## 7. How this check could mislead (self-attack)

**Could pass trivially:**
- **The fit itself can make residuals look alternating.** A least-squares fit over a neighbourhood leaves residuals
  that sum to about zero, so a few neighbours are pushed negative. The −0.2 threshold and the D0 reference (same fit,
  no noise expected) show how big this bias is. If D0's C_in is itself ≤ −0.2, the noise class is not judged and the
  check reports "fit bias".

**Could fail for unrelated reasons:**
- **A shear inside one layer** (not between layers) gives neither pattern and lands in "mixed".
- **The guard frame is 0.333 ns before G16's t_rb** (§66.1); the growth rows show whether this matters.

## 8. Who computes

WSL A, with a script committed before any new quantity is computed.
- Rows: `guard_meaning_{pairs,verdict,growth}.csv` and the figure, under `docs/research/opencourant/results/`.
- Write-up: §67.
- The modeller recomputes the verdict from the committed rows.

## Amendment 1 (2026-12-16, modeller; ADOPTED 2026-12-16, Peter: "Adopt amendment 1"; answers WSL A's stop before §67)

**What WSL A found** (rows d08c886, script 31c8470b9; the set and fit reproduce §66's A_hg):
- The B16 substrate layers sit at depths 0.5 s, 1.554 s and 2.554 s (the F2 surface layers, solver-facts row 57).
- The layer 1–2 gap is 1.054 s, just over the spec's 1.05 s cutoff, so no layer 1–2 pair was counted. C_cross covers
  layers 2–3 only, and says nothing about the surface layer sliding on layer 2, which is the interface the
  layered-shear reading is about.
- This is the modeller's miss: row 57 was in the facts checked.

**Literal values already seen** (reported, and kept as such):
- G16: C_in 0.689, C_cross (2–3 only) 0.163 → class "mixed".
- D0: 0.980 and 0.997, so no fit bias.

**Proposed:**
1. The cutoff becomes 1.06 s for all pairs. It admits exactly the vertical layer 1–2 pairs (1.054 s) and nothing
   else: in-layer second neighbours are at 1.41 s, cross-layer diagonals at 1.45 s.
2. The judged class uses the 1.06 s pairs. The 1.05 s values above stay in the record as the literal reading.
3. C_cross is also reported separately for layers 1–2 and 2–3.
4. **This is a rule changed after data were seen**, so it is Peter's decision. The 1.06 s values are not yet
   computed. The literal C_in (0.689) already excludes the noise class whichever cutoff is used, because in-layer
   pairs do not change.

## Results (§67, merged 2026-12-16; recomputed by the modeller from the committed rows)

Rows: literal `guard_meaning_{pairs,verdict,growth}.csv` (d08c886); amendment `guard_meaning_a1_{pairs,verdict}.csv`
(9a6428c), script `gm_check.py` a400f9b33 on `cs14-bondpt`. The set and fit reproduce §66's A_hg exactly (D0 0.0546,
G16 0.4959). The 1.06 s cutoff adds 203 pairs per run, all vertical layer 1–2 pairs at 1.053944 s, none other.

| G16, frame 19 (24.00 ns) | C_in | C_cross all | layers 1–2 | layers 2–3 |
|---|---|---|---|---|
| 1.06 s (judged) | 0.689 | 0.036 | −0.061 | 0.163 |
| 1.05 s (literal) | 0.689 | 0.163 (2–3 only) | — | 0.163 |
| D0, 1.06 s | 0.980 | 0.952 | 0.931 | 0.997 |

- **Class: mixed** (C_in ≥ 0.3 but C_cross 0.036 > 0; no fit bias, D0 C_in 0.980). §5 row: "mixed: no clear
  reading"; Peter decides. The literal reading is also mixed.
- Not noise: neighbours within a layer move alike. The surface layer moves slightly against layer 2 (−0.061), and is
  itself the least coherent layer (C_in 0.342 against 0.788 / 0.832). C_cross is negative only in the 0.4–0.6 R band
  (−0.125).
- G16's residual is mostly normal (z) in layers 2–3; layer 1 carries a hoop share of 0.33 (not axisymmetric). D0's is
  mostly radial.
- Prediction (§6): noise 0.6 not met; mixed had 0.2.
- Verification: all 34 C values in the amendment pair rows recomputed from sum_dot / sum_abs (difference < 10⁻¹²);
  totals equal the sums of their layer rows; the class recomputed by §3 is "mixed".
