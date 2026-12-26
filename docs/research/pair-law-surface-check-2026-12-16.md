# Pair-law surface check, 2026-12-16: does the substrate surface excess predate the facet contact? (frozen)

Status: **frozen 2026-12-16 (Peter: "Freeze pair-law check"), as drafted in 6fc378a; amendment 1 adopted 2026-12-16 (modeller, pre-data
definition fix, see the end).** `kind = check`, post-processing only:
existing frames of existing runs. No build, no engine run, no hunch, no budget slot. Nothing below has been computed.

## Why

§61–§64: on the facet host, the substrate surface's radial motion at rebound onset grows by about 0.1 R per mesh
refinement (bin 12: 0.197 / 0.309 / 0.419 R at R/8 / R/16 / R/32). It scales with α·s (§64), so the hourglass spring
sets it. §65–§67: the physically scaled spring does not hold the layer.

Open question: **is this excess a property of the TLSPH substrate (any contact), or of the facet contact?** The §30
pair-law no-bond runs use the same deck except the contact (the I1 deck is "the §30 off deck" with `contact.mode =
facet`, solver-facts row 124): same substrate, F2 layers, LAW4, hourglass α, mesh ladder. Indirect evidence says
"substrate": on the pair law, the outermost-layer plastic strain peak rises with refinement and substrate hourglass work
falls (§41), and interface-layer energies drift 0.5 R deep (§45). No pair-law run has the §61 surface displacement.

What the answer decides:
- **host:** the excess belongs to the TLSPH substrate. Changing the contact will not remove it, every pair-law result
  since §26 carried it, and a particle substrate built the same way would inherit it.
- **contact-driven:** the facet contact (skin, load distribution, pole gap) makes it. The fix is on the contact side.

## 1. Inputs (existing; the preflight confirms each)

| Run | Host | Lattice | Source |
|---|---|---|---|
| P8, P16, P32 | pair law, §30 off | aligned (B) | `~/oc_runs/hvi_cs22/runs/off/AL08`, `AL16`, `AL32` (§30, §41 read their animations) |
| PJ8, PJ16, PJ32 | pair law, §55 quarter, surface-jittered particle | J | `~/oc_runs/hvi_align/runs` (if animations exist; reported only) |
| F8, F16, F32 | facet, §57.4 I1 | B | §61 B8, B16, B32 (attempt 2) |
| FJ16, FJ32 | facet | J | §61 J16, J32 (attempt 3); reported only |

The jitter is on the particle surface only; the substrate is the same lattice in all runs.

## 2. Quantities

The §61 u(b) uses substrate **skin points**, which the pair-law runs do not have. So both hosts are measured on
**substrate particles**, the same way.

- **Surface displacement of a column:** the F2 layers 1 and 2 (depths 0.5 s and 1.554 s) stand in vertical columns
  (zero horizontal offset, §67). Per column, u_s = 1.5 u_r(layer 1) − 0.5 u_r(layer 2), the radial displacement
  extrapolated to the surface with the F2 skin weights (solver-facts row 118; a straight line through the two layer
  depths would give 1.474 / −0.474, reported as a variant). u_r is radial in the reference
  cylinder about the impact axis, in units of R.
- **u(b):** the mean u_s over the columns whose reference radius falls in 0.05 R bin b, at the run's own t_rb (first
  T01 record with particle z-momentum ≥ 0; frame nearest t_rb, as §61). Bins 0–18.
- **Weights W(b):** the F16 column count per bin.
- **Refinement step of a host:** Δ_h(b) = u_h32(b) − u_h16(b); also Δ'_h(b) = u_h16(b) − u_h8(b) (reported).
- **Judged ratios** (16 → 32 step, B lattice):
  - size ρ = Σ W |Δ_P(b)| / Σ W |Δ_F(b)|;
  - direction T = Σ W Δ_P(b) · sgn Δ_F(b) / Σ W |Δ_F(b)| (positive: the pair law grows the same way).
- **Reported:** ρ and T for the 8 → 16 step; level L16 = Σ W |u_P16 − u_F16| / Σ W |Δ_F|; layer 1 alone (no
  extrapolation); the depth profile at bins 8–12 (mean u_r per layer 1–8) and its half-depth d½ in finer spacings, as
  §62 item D; the J runs where they exist (ρ_J, T_J, and |u_PJ16 − u_P16| as the pair-law lattice floor); e(off) and
  t_rb of every run from existing rows.

## 3. Checks before any judged value (stop and ask on a failure)

- **M0, right runs:** e(off) recomputed from each pair-law run's T01 equals the committed §30 / §55 value to 10⁻⁴;
  the deck diff between P16 and F16 shows only contact keys (list every other differing card). A substrate key
  difference (material, α, F2, softening, lattice) stops the check.
- **M1, bridge (facet runs):** the particle-based u(b) must track §61's skin-point u(b) on F16 and F32:
  - E_br = Σ W |u_F(b) − u_F,skin(b)| / Σ W |Δ_F,skin(b)| ≤ 0.25 on each run;
  - Σ W |Δ_F| / Σ W |Δ_F,skin| within 0.8–1.25.

  If the bridge fails, the particle measure does not see the §61 excess, and nothing is judged.
- **M2, columns:** every layer-1 particle in bins 0–18 has a layer-2 partner at zero horizontal offset (count
  reported; a missing partner stops).

## 4. Classes (judged, 16 → 32, B lattice)

| Class | Rule | Meaning | Next question (Peter decides) |
|---|---|---|---|
| host | 0.7 ≤ ρ ≤ 1.4 and T ≥ 0.6 | the pair law grows the surface the same way: the excess is the substrate's | hourglass form (viscous) or step back; contact changes will not fix it |
| contact-driven | ρ ≤ 0.35, or T ≤ 0 | the pair law grows it much less or the other way: the facet contact makes it | contact-side fix; re-read §63's skin result (MLS skin S 0.52) |
| mixed | otherwise | both play a part | report; Peter decides |

The J runs and the 8 → 16 step are reported, not judged. If they give a different class, it is listed first in the
write-up.

## 5. Prediction (modeller; informed by §41 and §45)

host 0.6, mixed 0.3, contact-driven 0.1.

## 6. How this check could mislead (self-attack)

1. **Depth:** layer 1 sits 0.5 s deep, a different physical depth on each mesh. The extrapolation and bridge M1 are
   there to catch this; layer 1 alone is reported.
2. **Load, not response:** the pair law pushes on particle centres with a lattice registration; the facet contact on
   skins, with no force at the pole on R/8–R/16 (§61). A "contact-driven" result could come from a different load
   rather than a different substrate response. The level L16 and e(off) are reported to show how different the loads
   are.
3. **Registration:** the aligned pair-law lattice is a biased registration (§55: 20–40 % of the e(off) step). The J
   runs, where they exist, bound it.
4. **t_rb differs between hosts.** Each run is read at its own t_rb, as in §61–§64.
5. **Engine:** the pair runs ran on the §30 build, the facet runs on a9d2b18b4. M0's deck diff covers decks, not
   code; the preflight lists the code difference outside contact (fork log between the two builds, file names only).
6. **Not a cause:** the check says where the excess lives, not whether it is resolved physics or a mesh mode. It says
   nothing about §66–§67 (those used the yield spring).

## 7. Who computes

WSL A, in order, stopping at the first failure:
1. **Preflight** (committed before any frame is read): the run directories, frames and their interval, whether each
   frame holds positions and stable ids; t_rb sources; the P16/F16 deck diff; the code difference between the two
   builds (§6.5); whether the PJ runs have animations; disk.
2. **Script** with §2–§4 definitions in its docstring, committed before any new quantity is computed.
3. **M0–M2 rows**, committed; then the judged rows `pair_surface_{checks,bins,verdict}.csv`, committed before reading.
4. **Write-up §68:** deviations first, preflight, checks, judged table, class, the §4 row, the §5 prediction against
   the result, what was read. Push and stop.

Blind rules hold: simulation output only, no measured data, nothing from `~/.schemeforge/`, CS-20c sealed.

## Amendment 1 (2026-12-16, modeller; ADOPTED as a pre-data definition fix, reported to Peter; answers WSL A's stop)

**What WSL A found** (checks 9341edb, from column positions only; no displacement read): on the R/8 lattice the
innermost column sits at r = 0.088 R, so bins 0, 2 and 4 hold no column. R/16 and R/32 have columns in every bin
0–18. The spec did not say what an empty bin does.

**Fix:** any step or level that involves R/8 (the reported 8 → 16 step, for u_s and layer 1 alone, and the PJ 8 → 16
values) is summed over the bins where every run in it has a column (for R/8: bins 1, 3, 5–18), with the F16 weights
unchanged. The excluded bins are named in the row. Nothing judged changes: ρ and T on 16 → 32 use bins 0–18 as
frozen.

**Why the modeller may adopt it:** it touches a reported quantity only, and no displacement had been read.

**Also noted (WSL A's script, not the spec):** the frame-time tolerance was widened to 5 % of the frame interval
(cf33d7702), because R/8 frames are written up to 10 ps late. A frame selection check, not a definition; listed as a
deviation in §68.

## Results (§68, merged 2026-12-16; recomputed by the modeller from the committed rows)

Rows `pair_surface_{checks,bins,verdict}.csv` (9341edb, 8afb6a7), script `ps_check.py` on `cs14-bondpt`. Checks M0–M2
pass (bridge E_br 0.022 / 0.012, step ratio 0.993).

| Comparison | ρ | T | Class |
|---|---|---|---|
| **16 → 32, B, u_s (judged)** | **0.725** | **0.723** | **host** |
| 16 → 32, B, layer 1 alone | 0.705 | 0.704 | host |
| 16 → 32, B, u_s with 1.474 / −0.474 | 0.724 | 0.722 | host |
| 16 → 32, J | 0.767 | 0.766 | host |
| 8 → 16, B, u_s (bins 1, 3, 5–18) | 0.730 | 0.730 | host |
| 8 → 16, B, layer 1 alone (same bins) | 0.698 | 0.698 | mixed (0.002 under the line) |

- **Class: host**, with a thin margin on size: ρ 0.725 against the 0.7 line. T ≈ ρ, so the pair-law step goes the same
  way as the facet step in every bin.
- Bin 12 u_s at t_rb: pair law 0.142 / 0.220 / 0.299 R, facet 0.200 / 0.310 / 0.420 R (R/8 / R/16 / R/32). The pair
  law grows about 0.08 R per refinement, the facet contact about 0.11 R.
- Level at R/16: L16 = 0.91 of a facet step (the pair law sits lower). Depth of the step: d½ 3.5 / 4.4 (pair, 8→16 /
  16→32) against 4.1 / 5.0 finer spacings (facet).
- Lattice floors: pair law 0.23 of its own step (registration), facet 0.002.
- Prediction (§5): host 0.6, met.
- **Reading:** most of the excess (about 0.7 of the step) belongs to the TLSPH substrate and is there with either
  contact; the facet contact adds about 0.3 on top and raises the level. A contact change alone will not remove it.
- Verification: ρ and T of all six comparisons recomputed from the bin rows with F16 weights (sum 183); every value
  matches; the excluded R/8 bins are 0, 2, 4.
