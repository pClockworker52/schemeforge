# Substrate sensitivity check, 2026-12-14: which numerical setting moves the substrate surface flow? (frozen)

Status: **frozen 2026-12-14 (Peter: "Freeze"), as drafted in 2adce9a.** Drafted at Peter's request ("Draft the sensitivity spec with the substrate-skin swap first").
`kind = check`, one mesh (R/16), no hunch, no budget slot. Nothing below had been run or read at the freeze.

## Why, and what this check does not decide

§61 and §62 put the facet host's non-convergence in one place: under refinement the **substrate surface slides
outward about 0.1 R more per halving of s** (bin 12: 0.197 / 0.309 / 0.419 R at R/8 / R/16 / R/32), lattice-free,
while the particle surface moves ≤ 0.03 R. §62 item D puts the excess in a layer 4.4–6.2 finer spacings deep, and
reads it as "mixed": it collapses neither on z/s nor on z/R. Every bond law we weighed reads this motion, so bond-law
work is paused (DECISIONS 2026-12-14).

This check asks a narrower question: **at a fixed mesh, which of five numerical settings moves the substrate surface
flow by as much as one refinement step does?** A setting that does is a suspect; one that does not is cleared at this
mesh.

It does **not** decide:
- convergence (a sensitivity at R/16 is not a refinement study; suspects get their own R/32 follow-up);
- whether the remaining motion is physical;
- anything about bonding;
- anything against measured data. There is **no comparison with CS-20c**, and no unbonded-centre radius is reported.

**Ordered for Peter's goal of particles as substrate.** The substrate-skin variants come first. With particles as
the substrate, the flat block and its F2 skin disappear, and every body carries a particle-type skin. If the skin
construction carries the excess, the particle-substrate route avoids it. If it does not, the defect is in TLSPH
surface layers in general and will follow us there.

Facts checked: solver-facts rows 57 (F2 surface layers: V⁰ 0.71 s³ and 0.89 s³), 61 (§46 dissipation sweep), 63
(§48 softening off), 78 (§41: ε_p peak in the outermost substrate layer; largest drift is numerical dissipation),
118 and 124 (facet interface; I1 no-bond rebound). Keys read at fork `cs14-bondpt` (`hvi_mod.F90`):
`contact.stfac` (:203), `contact.master` (facet loop `hvi_facet.F90:146–156`), `tl.hg_alpha` (:279, default 10).
Skins are deck files (`contact.facets`, vertex weights per particle, `hvi_facet.F90:24`), so a skin change is a deck
change. **Not covered:** the substrate surface motion u_r has never been measured against any of these settings.
**Closest relatives:** §46 (α and q1 against e(off) and substrate E_int, not u_r; only α ≥ 2 valid), §48 (softening
off against e(off), 0.80 of the step left; pair contact, not facet), §53 C3 (master swap on flat coupons: identical
to 4·10⁻¹⁵), §53 I0-M (MLS N = 16 skin on a flat block: weights −0.21 to 1.31, cond ≤ 67).

## 1. Runs

All on the §57.4 I1 no-bond deck at **B16** (facet contact, P-HG-Al at 600 m/s, quarter model, CS-18b TL keys, BCT
off, to 2.0 D/V, 51 frames), on the current fork build. One setting changes per run; everything else is
byte-identical to the baseline deck.

| Run | Change against the I1 B16 deck | Group |
|---|---|---|
| **M0** | none (baseline rerun) | check |
| **V1** | substrate skin: linear MLS on the 16 nearest particles at the F2 reference points, same facets (the I0-M build); only the vertex weights change | skin |
| **V2** | `contact.master = 2`: the substrate skin becomes the master, the particle skin the other body | skin |
| **V3a, V3b** | `contact.stfac` × 0.5 and × 2 (from the deck value: 3 in the §23–§30 decks; the preflight confirms it for I1) | contact |
| **V4a, V4b** | `tl.hg_alpha` = 2 and 10 (deck value 5 in the CS-18b decks, preflight confirms; α = 2 is the lowest valid on impacts by §46, 10 is the default) | hourglass |
| **V5** | JC softening off on both bodies: `MAT_TMELT` = 10²⁰ on the LAW4 cards (§48 method, `hm_read_mat04.F:124`) | thermal |

Eight runs at R/16. No R/32 run is part of this check.

## 2. Quantities

Taken from §61 unchanged (spec interface-kinematics-check-2026-12-13.md with amendments 1 and 2):
- **u(b):** the radial displacement u_r of substrate skin points X at the run's own t_rb, weight-averaged per 0.05 R
  bin of reference r. t_rb is the first T01 record with particle z-momentum ≥ 0.
- **Judged bins:** bins 0–18, as §61's Q2.
- **Bin weights W:** B16's reference weights.

From existing §61 rows (no rerun):
- **Δ_ref(b) = u_B32(b) − u_B16(b):** one refinement step;
- **the lattice floor:** S_lat = Σ W |u_J16 − u_B16| / Σ W |Δ_ref|.

For each variant v, against the M0 rerun u₀:
- **Sensitivity** S_v = Σ_b W |u_v(b) − u₀(b)| / Σ_b W |Δ_ref(b)|.
- **Direction** T_v = Σ_b W (u_v(b) − u₀(b)) · sgn Δ_ref(b) / Σ_b W |Δ_ref(b)|. Positive means the variant moves the
  R/16 surface the way refinement does; negative means it moves against it.
- For V3 and V4 (two values), S and T are reported for both; the class takes the larger S.

## 3. Checks and validity (before any u is read)

- **M0:** u₀ equals §61's B16 u_r per bin to 10⁻⁶ R. If not, stop and ask: the build or deck has changed.
- **Validity per run:** the I1 limits of the facet-impact check, amendment 4, unchanged. Those are normal
  termination at 2.0 D/V, body mass unchanged, energy balance B within 0.98–1.02 at every record, and no particle
  above 3 V. An invalid variant is reported with its reason and gets no class.
- **Coefficient limits (V1, V2):** the engine's per-particle coefficient limits (`mw` = 16, `mp` = 96) must not
  overflow. The preflight states whether overflow is detected or silently drops coefficients (the §57 concern at
  `hvi_facet.F90:285`). Silent truncation makes the run invalid.

## 4. Classes (judged, per variant)

| Class | Rule |
|---|---|
| **suspect** | S_v ≥ 0.5: the setting moves the surface by at least half a refinement step |
| **partial** | 0.2 ≤ S_v < 0.5 |
| **cleared at R/16** | S_v < 0.2, or S_v < 2 S_lat |

T_v is reported with every class. A suspect with T_v > 0 imitates refinement. A suspect with T_v < 0 holds the
surface back.

## 5. Reported only

Per run:
- the contact radius a at t_rb, and the largest penetration −g/s over the contact;
- t_rb;
- e(off);
- the particle-side partner Y₁'s u_r at t_rb (as §61 amendment 2);
- ε_p of the outermost substrate layer at 0.5 R and 0.75 R (as §41).

Also reported:
- u at the baseline's t_rb (23.334 ns), to separate a timing shift from a shape change;
- for a suspect, the depth profile of u_v − u₀ at 0.7 R and 0.9 R (as §62 item D).

## 6. Outcome rule (fixed now; names the next question, not a fix)

| Result | Meaning | Next question (Peter decides) |
|---|---|---|
| V1 or V2 suspect | the skin construction or the one-sided contact carries a step-sized share | does the suspect variant converge at R/32? Does a particle-type skin on both bodies (the future particle-substrate set-up) remove the excess? |
| V3 or V4 suspect (skin variants not) | the surface flow depends on a numerical parameter by a refinement step's size | is that parameter's effect itself mesh-dependent (R/32 pair at both values)? |
| V5 suspect | thermal softening drives the surface flow | does softening off converge at R/32? If it does, heat conduction in the fork becomes a candidate build |
| V5 cleared | softening does not drive it at this mesh | heat conduction is not pursued for this defect |
| several suspects | interacting causes | report all; Peter picks the R/32 follow-up |
| all cleared | none of the five settings carries the excess | the TLSPH surface particles themselves (truncated kernel support, the odd top-layer volumes) or physical flow; next is a substrate-only refinement or a source reading, not a parameter |

V5's row applies alongside the others, since V5 also gates the heat-conduction option.

## 7. How this check could mislead (self-attack)

**Could pass trivially (a setting looks guilty for an unrelated reason):**
- V3a (softer contact) lets the bodies overlap deeper, which moves the contact edge and with it u_r. The penetration
  and a(t_rb) rows show this; a suspect whose a(t_rb) moves by more than 0.05 R is flagged as "via contact area".
- A shift of t_rb alone changes u at t_rb. The fixed-time reading (§5) separates this.

**Could fail for unrelated reasons (a real cause looks cleared):**
- Two settings can interact; one at a time misses that.
- A setting can matter only at R/32. R/16 sensitivity is not convergence behaviour.
- ×0.5 and ×2 may be too small a range. α is bounded below by §46's validity (α = 0.5 breaks B).
- V1 changes only the vertex weights on a flat face. F2 and MLS may differ little there, so V1 is a weak test of
  "particle-type skin". The stronger test (curved substrate with a sphere-type skin) is listed under §9.

## 8. Prediction (modeller, before any data)

- At least one suspect: 0.5.
- V1 suspect 0.15 (on a flat face MLS and F2 differ mainly in lateral smoothing); V2 0.25; V3 0.3; V4 0.3;
  V5 0.15 (§48 left 0.80 of the e(off) step with softening off).
- All cleared: 0.35.

## 9. Not in this check

- **R/32 runs of any suspect** (a follow-up spec, on Peter's go).
- **A curved substrate:** a large-radius cap with a sphere-type skin. This would test the particle-substrate
  geometry directly, but it changes the contact mechanics as well as the skin (effective radius R·R_s/(R + R_s)).
  So it is not a one-setting variant and cannot be compared with the flat baseline. It needs its own refinement pair
  and a cap-skin builder (a deck-side script).
- The artificial viscosity q1 (§46 covered it against e(off)).
- Heat conduction (gated by V5).
- Any bond.

## 10. Preflight (WSL A, committed before any run)

- The fork build and branch for the runs. Is `cs14-bondpt` with the bond off byte-identical in output to
  `a9d2b18b4` on the I1 deck? If not, M0 decides.
- The I1 B16 deck with file:line for `contact.stfac`, `tl.hg_alpha`, `contact.master` and `MAT_TMELT`, and the
  values in use.
- The V1 skin build (script, N = 16, weights range and condition number), and a byte diff of all eight decks against
  the baseline.
- The behaviour of the coefficient limits (§3).
- The §57.4 I1 B16 wall time and memory, so the cost of eight runs is known.

## 11. Cost

Eight R/16 runs, no build. §46's R/16 runs took hours each; the preflight gives the I1 figure.

## Results (§63, WSL A; merged and recomputed by the modeller 2026-12-14)

Source: `opencourant-verification.md` §63; rows `substrate_sens_{decks,runs,checks,bins,verdict,depth}.csv`
(df8de26 … ce5a1bc). The modeller recomputed Δ_ref and S_lat from §61's `interface_kinematics_ur_rb.csv` (γ = 0.2),
and S and T of all seven variants from `substrate_sens_bins.csv`, at each run's own t_rb and at M0's t_rb. Every
value matches; M0 equals §61's B16 to 0.0 R. All eight runs are valid (B ≤ 1.0019, v ≤ 1.49 V).

| Variant | S | T | Class |
|---|---|---|---|
| V1 MLS substrate skin | 0.524 | −0.524 | **suspect** (holds the surface back) |
| V2 substrate as master | 0.024 | −0.024 | cleared at R/16 |
| V3 stfac 1.5 / 6 | 0.005 / 0.023 | +0.005 / −0.023 | cleared at R/16 |
| V4 hg_alpha 2 / 10 | **1.139 / 0.886** | +1.139 / −0.886 | **suspect** (brackets the baseline) |
| V5 softening off | 0.226 | −0.226 | partial |

S_lat = 0.0016. No class changes at M0's t_rb (S within 0.012). No suspect acts via the contact area (|Δa| ≤ 0.043 R).

- **§6 rows:** "V1 or V2 suspect" and "several suspects". Peter picks the R/32 follow-up.
- **§6 gap (modeller's):** the table has no row for a partial V5, so it does not say whether heat conduction is
  pursued. That call is Peter's.
- **Reported:**
  - V4a's difference is a surface layer, half at 4 s, like §62's refinement excess (4.4–6.2 s).
  - V1's difference reaches deeper (6–7 s).
  - V1 moves the particle side more (+0.085 R in bin 12) while it holds the substrate back.
  - e(off) moves with α (0.083 / 0.064 / 0.054 at α 2 / 5 / 10) and with V1 (0.045).
- **Predictions (§8):** "at least one suspect" (0.5), V1 (0.15) and V4 (0.3) hit. V2, V3 and V5 missed, as did
  "all cleared".
