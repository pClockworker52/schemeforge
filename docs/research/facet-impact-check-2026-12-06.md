# Facet-impact check, 2026-12-06: does the facet interface remove registration from the no-bond rebound, and how much of the mesh drift goes with it? (frozen)

Status: **frozen 2026-12-06 (Peter: "freeze"), as drafted in 536aa0d.** Nothing below had been built or run at the
freeze. `kind = check` with a build extension;
no hunch, no budget slot. Basis: facet-coupon check (passed, §56), its §4 outcome rule; alignment check (§55).
**No bonding:** bond `none` throughout. Bonded impacts need their own spec after the activation rule is fixed (§6).

**Why.** On flat kinematic coupons the facet interface books the physical area whatever the registration (§56). In an
impact, two things are open:
- whether the build is stable on free, deforming bodies (the skin's inner-layer weight is −0.5, and the time step was
  0.38–0.58 of the pair law's);
- how much of the no-bond rebound drift (e(off) 0.0936 / 0.0649 / 0.0571 at R/8 / R/16 / R/32, §30) the facet
  contact removes. §55 put registration at 20–40 % of the R/16 → R/32 step (E = 0.0030 against D = 0.0078).

## 1. Build extension (WSL A, `cs13-facet`)

- **Sphere skin.** The TLSPH sphere is cut from a cubic lattice (solver-facts §3, F2: "the sphere stays the
  lattice"), so its boundary is a staircase. A skin on the staircase would bring registration back. The sphere skin
  is therefore **embedded**:
  - a triangulated sphere of radius R in the reference configuration (the quarter of it in the quarter model), facet
    edge ≈ s;
  - each vertex moves with, and returns its force to, nearby particles through **one** linear-exact interpolation of
    the particle displacement field (corrected kernel or moving least squares, as the preflight names), with the
    same weights both ways.

  The substrate keeps the §56 flat-face skin. The preflight states the construction (file:line), the support of each
  vertex, and whether any weight is negative.
- **Symmetry planes:** facets end on the planes x = 0 and y = 0; clipping handles them as edges. The preflight states
  how a facet pair across a plane is excluded.
- Everything else as §56 (one-sided, master body 1, k_p = stfac · B/s, no contact damping in facet mode). The pair
  mode stays bitwise.

## 2. Rungs (in order; stop at the first failure)

| Rung | Deck | Meshes | Judged |
|---|---|---|---|
| **I0 free press** | the §53 geometry (A05 and U05 blocks), both blocks deformable; the upper block loaded by the §53 force ramp to F₁ on its top layer, no /RLINK, no /IMPVEL on it; facet mode, bond `none` | s = 0.5 µm | per run: reaches t_end without time-step collapse (dt ≥ 0.2 of the run's initial dt), energy residual ≤ 0.02 of the work input, and the mean facet traction over the last 20 % of the hold within 5 % of F₁ / A_∩ |
| **I1 rebound** | the §30 off deck (quarter model, P-HG-Al, 600 m/s, to 2.0 D/V, bond `none`) with `contact.mode = facet`; base lattice B, and jitter J (§55's J: ±0.2 s within 2 s of the surface, seed 20261205) | B: R/8, R/16, R/32; J: R/16, R/32 | §3 |

I0 tests what §56 could not: free bodies under load, with the negative vertex weights. If I0 fails, I1 is not run.

## 3. Quantities and rule (I1)

e as §30: particle centre-of-mass z-velocity at the last output / V. All runs must reach 2.0 D/V with the §30 validity
checks (mass, energy residual as §30). An invalid run counts as a failure of the rung.

- **Q1, registration:** E_f = |e_J16 − e_B16|. Pair contact (§55): 0.0030.
  - E_f ≤ 0.0016: **registration removed**.
  - E_f ≥ 0.0039: **registration persists**.
  - Between: reported, and Peter decides.
- **Q2, mesh drift:** D_f = |e_B16 − e_B32| and D_Jf = |e_J16 − e_J32|. Pair contact: 0.0078 and 0.0046.
  - Both ≤ 0.0016: **converged at R/16–R/32**.
  - D_f ≤ 0.0047 (0.6 of the pair step) and not converged: **drift reduced**.
  - D_f > 0.0047: **drift unchanged**. The rest is in the bulk or the kernel, not the interface.

**Reported:**
- e per run against the pair-law runs of the same mesh (§30, §55);
- |e_B8 − e_B16| against 0.029;
- the time step and wall time against the pair law;
- a(t) at A019 and the peak contact force against §30;
- the I0 traction history.

## 4. Outcome rule (fixed now)

| Q1 | Q2 | Next (Peter decides each) |
|---|---|---|
| removed | converged | the solver can supply e₀(V): the modeller drafts a no-bond speed series (Al, then Cu and Ni) as the e₀ source, and the bonded-impact spec after §6 |
| removed | reduced or unchanged | the interface is no longer the problem; the remaining drift is the TLSPH body. Facet contact is kept for bonding. Rebound convergence needs a bulk investigation, which is a separate decision. |
| persists | any | the embedded sphere skin is not registration-free in an impact: recorded; the modeller reports which rung or quantity shows it |

Recorded in solver-facts.md and, for a failure, in multi-particle-tried.md.

## 5. Model checks (before any I-run is read)

- **M0:** with `contact.mode = pair`, B16 reproduces §55's 0.064927 to the last digit.
- **M1 (sphere skin, static):**
  - under a prescribed affine motion of the particle body (translation plus uniform stretch 1.1), every skin vertex
    follows the affine map to 10⁻¹⁰ R;
  - the reference skin area is within 1 % of πR²/2 (the quarter's surface below the equator; the exact reference is
    stated in the preflight).
- **M2:** I0 itself (dynamic stability) before any impact.

## 6. Not in this check, but a prerequisite for bonded impacts

§56 deviation 6: a facet pair is closed after its first activation, so overlap gained later by sliding does not bond.
In an impact the contact edge sweeps outward across the substrate. Before any bonded impact the activation rule needs
amending, for example by re-clipping open facet pairs each cycle and bonding only the not-yet-bonded part of the
overlap. A coupon test of that fix (slide then press) is part of the bonded-impact spec, not this one.

## 7. Prediction (modeller, before any build)

- I0 passes: 0.7.
- Q1 registration removed: 0.5; persists: 0.2.
- Q2 converged: 0.1; reduced: 0.3; unchanged: 0.6. Reason: §55 put registration at 20–40 % of the step, so the drift
  should mostly stay.
- The facet e_B16 lies within 10 % of the pair law's 0.0649: 0.5.

## 8. Who does what, cost

- **WSL A:**
  - preflight (sphere skin construction and weights, symmetry handling, the §53 deck without /RLINK, the
    load-ramp keys), committed before code;
  - build and M0–M1;
  - decks with a card-level diff against §53 / §30 / §55;
  - I0 runs, then I1 runs, with each run row committed before any e;
  - rows `facet_impact_{decks,runs,verdict}.csv`; write-up **§57**.
- **The modeller:** recomputes the verdict.
- **Cost:**
  - the sphere skin is a new construction (days);
  - I0 is two small runs;
  - I1 is five impact runs at 1.7–2.6 times the pair law's step count, and the R/32 runs are about 11–13 GB each.

## Amendment 1 (2026-12-06, modeller; answers WSL A's preflight 2c83e3d, before any engine code or run)

*Found by WSL A:*
- **I0 as written tests plastic collapse, not the interface.** The §53 blocks are perfectly plastic (300 MPa), and
  F₁/A_∩ is 1.14 GPa (A05) and 1.23 GPa (U05). Freed laterally, the upper block would flow. §53's stretch also makes
  the actual overlap 1.69 A_∩.
- **Stiffness-slot bug in `cs13-facet`** (`hvi_facet.F90`, `stiff`, lines 270–295; confirmed by the modeller in the
  source). The second facet's terms are dropped silently once mp slots are full, so its particles can lose their
  time-step bound. The first loop has no bound check, so 16 weights per vertex would also write past the array.
  §56 never reached the limit.
- **The sphere is not a staircase:** its outer particles sit on radius R − s/2. The spec's wording in §1 is wrong.
  The embedded skin is unchanged.
- **The B decks start with the skin overlapping the substrate** at one point by 0.030 / 0.015 / 0.0077 s (R/8 / R/16
  / R/32). The J decks start with a gap.

*Amended (adopted; spec text above unchanged):*
1. **I0 = WSL A's option 1, judged on force.**
   - Deck: the §53 A05 and U05 decks, with their lateral (x, y) prescribed motion and stretch kept. The z motion is
     free for every particle of both blocks; the lower block's bottom layer is fixed in z. The §53 force ramp to F₁
     goes on the upper block's top layer, with no /RLINK.
   - **Judged:**
     - reaches t_end with dt ≥ 0.2 of the initial dt;
     - energy residual ≤ 0.02 of the work input;
     - the **total facet normal force**, averaged over the last 20 % of the hold, within 5 % of F₁.

     A force balance needs no area, so the stretch question does not arise. Traction per reference area is reported.
2. **I0-M (added):** the same two decks with the upper block's skin built by the sphere's construction (MLS,
   N = 16), so that the interpolation used in I1 is tested on free particles before any impact. Same rule. I0 is
   therefore four runs, and all four must pass before I1.
3. **Engine changes allowed:**
   - mw = 16 and mp ≥ 6 mw (96);
   - **a slot overflow anywhere in the facet code is a hard stop with a message, never a silent drop;**
   - an output-only contact-force and contact-area record.

   New check **M3:** the corrected build reproduces §56's FU05 and FO025 rows to round-off (neither reached the old
   limit), and pair mode stays byte-identical to cs12 (M1 of §56 repeated).
4. **The B-deck initial overlap is accepted and reported:** the initial penalty energy, and its share of the energy
   residual. Decks are not moved.
5. Prediction (§7) unchanged; I0-M passes: 0.6.

## Amendment 2 (2026-12-07, modeller; answers WSL A §57.1, before any I0 or I1 run)

*Found by WSL A:* the §56 decks have corner vertices with up to 8 weights, so a facet pair needs up to 32 stiffness
slots. The old mp = 24 silently dropped up to 8 coefficients of the second facet in `stiff`, and §56's time step
rested on that. The corrected build (a9d2b18b4) keeps them, so dt is 0.65 % (FU05) and 1.0 % (FO025) smaller from
cycle 0, and M3b cannot reproduce §56 to round-off. No out-of-bounds write occurred in §56: the first loop stayed
within 16 slots.

*Amended (adopted):*
1. **M3b is replaced by a §56 rerun on the corrected build.** All 14 §56 coupon decks are rerun on a9d2b18b4,
   unchanged, with the same scripts and rows (`facet_coupon_rerun_{runs,verdict}.csv`). The run rows are committed
   before any ratio.
   - **M3b′ passes** if every run is valid and every judged ratio (ρ_A, ρ_W, τ, C3) is within 5 % of 1, i.e. the §56
     verdict holds on the corrected code.
   - **Reported:** each ratio's change against §56, and dt against §56.
   - **If M3b′ fails, stop.** §56's pass is then withdrawn and the modeller re-judges.
   - No test-only switch for the old truncation is built.
2. **I0 decks:** z is held as in §53 until t_ps = 11 ns (the end of the stretch) and is free from t_ps on, for
   every particle of both blocks, with the lower block's bottom layer fixed. WSL A's reading is confirmed. The F₁
   ramp starts at t_ps, as in §53.
3. The I1 decks as written (only the sidecar lines and facets.txt differ from the base) are accepted; commit them
   as rows with the card-level diff before any run.

## Results so far (2026-12-07, cloud, from WSL A's rows; §57.2, build a9d2b18b4)

Recomputed by the modeller from the committed rows. Both agree with WSL A.

**M3b′ passes** (`facet_coupon_rerun_{runs,verdict,vs56}.csv`). All 14 §56 decks are valid on a9d2b18b4, and the
largest |ratio − 1| over ρ_A, ρ_B, ρ_W and τ is 4.1·10⁻⁴ (ρ_W of FA1). Against §56, ρ_W moves by at most 6·10⁻⁴ and dt_min
by −5.6 % (FA05) to +0.8 % (FC025). **§56's pass stands on the corrected build.**

**I0 fails in all four runs** (`facet_impact_{runs,i0_judged,verdict}.csv`). Every run reaches t_end; every run
fails all three limits:

| run | dt_min / dt_first (≥ 0.2) | R_max / W_in (≤ 0.02) | F̄_n / F₁ (1 ± 0.05) |
|---|---|---|---|
| I0-A05 | 0.080 | 0.408 | 0.525 |
| I0-U05 | 0.062 | 0.469 | 0.529 |
| I0M-A05 | 0.076 | 0.443 | 0.436 |
| I0M-U05 | 0.058 | 0.443 | 0.436 |

By §2, I1 is not run.

**Modeller's reading.** The failure says nothing about the facet interface either way. It comes from the I0 deck, and
the deck is the modeller's (amendments 1 and 2):
- **The load.** Amendment 1 changed the judged quantity to the total force, but kept F₁ = 4.11·10⁻² N. That is still
  1.1–1.2 GPa on blocks that yield at 300 MPa, so the free blocks collapse plastically (ε_p up to 8.7, det F down to
  0.29). This is the very finding amendment 1 answered, and the answer did not remove it. The modeller's error.
- **The release.** Amendment 2 kept §53's lateral stretch (ε_p 0.17 before any load) and freed z at t_ps. The stored
  energy then goes into z motion: about 3.6·10⁻⁷ J of kinetic energy, six times the whole load work. The residual
  peaks 0.1 ns after the release. At that point the contact energy is about 10⁻³⁵ J, i.e. no facet pair is engaged.
- **The time step.** dt_min falls during the ramp, in a step with no active facet pair. The facet time step's own
  minimum stays about 9 times above the engine minimum. So the collapse is in the bulk, not in the contact
  stiffness.
- **The force.** F_n swings between 0 and 3.7–4.7 F₁ in the window, so the blocks separate and collide again. With a
  2 ns ramp and a 4 ns hold, a free, unloaded system cannot settle.
- The F2 skin (weights 1.5 / −0.5) and the MLS skin (−0.21 to 1.31) fail alike. Nothing here singles out the negative
  weights.

**Status:** the I0 rung as frozen has **failed**, and the failure is recorded. The question I0 was meant to answer
(is the facet build stable on free, deforming bodies under load?) **is still open**. What happens next is Peter's
decision; see amendment 3 (draft) below.

**Against the prediction (§7):** I0 passes (0.7): no. I0-M passes (0.6): no. The I1 predictions are not tested.

## Amendment 3 (2026-12-07, modeller; adopted by Peter: "Do amend 3 and the task")

Written after the I0 rows were read. It does not change any limit; it changes only the load and kinematics so that the
deck tests the interface and not plastic collapse. The I0 fail above stays recorded.

**I0′, quasi-static elastic free press.** Same §53 A05 and U05 geometry and material, same `facets.txt` skins (F2,
and MLS for I0′-M). Four runs, as before.
1. **No stretch.** Remove the §53 stretch cards. The blocks start at face gap 0: the skins touch, with no overlap.
2. **Constraints:**
   - the lower block's bottom layer is fixed in x, y and z;
   - the upper block's top layer is fixed in x and y, and its z is free (this removes the lateral rigid-body modes);
   - every other particle is free in x, y and z, from t = 0.
3. **Load:** a total force of F₁′ = 30 MPa × A_∩ on the top layer, split equally per particle. That is 0.1 of yield:
   1.080·10⁻³ N for A05 (36 µm²) and 1.003·10⁻³ N for U05 (33.445363 µm²).
4. **Ramp:** a half-cosine, F(t) = ½ F₁′ (1 − cos(π t/t_r)), tabulated in /FUNCT at ≥ 200 points.
   - t_r = 4 T₁, where T₁ = 4 L / c_L is the fundamental period of the 8 µm stack, with c_L taken from the card. WSL
     A states T₁ in the preflight. This keeps the dynamic overshoot to about 1–2 % of F₁′.
   - Hold 2.5 T₁ after the ramp; t_end = t_r + 2.5 T₁.
5. **Judged:** as amendment 1: dt ≥ 0.2 of the initial dt, energy residual ≤ 0.02 W_in, and mean total facet normal
   force over the last 20 % of the hold within 5 % of F₁′. All four runs must pass before I1.
6. **Reported:**
   - ε_p,max (expected 0; anything above 0 is reported against the 300 MPa yield);
   - the facet and bulk time-step minima;
   - **I0′-P:** A05 in `pair` mode (aligned, the case where the pair law works), as a bulk reference for dt and the
     residual. Not judged.
7. **Prediction:** all four pass, 0.6. If anything fails, it is the residual (a small absolute W_in, of order
   10⁻¹² J): 0.6.

**Alternatives for Peter:**
- **(b)** Skip I0 and go straight to I1, whose §30 validity checks then carry the stability question. This saves one
  short step but risks 5 large runs, with the R/32 runs at about 11–13 GB each.
- **(c)** Stop the facet-impact line here. The modeller does not recommend this, because nothing has yet been
  learned about the interface in an impact.

The modeller recommends amendment 3: four runs of about a minute each.

**Adopted 2026-12-07 (Peter), as drafted above, with these implementation notes (none changes a limit):**
- **Order:**
  1. a preflight, committed before any deck: T₁ and c_L from the card with file:line, t_r, t_end, the half-cosine
     table, the shift that brings the skins to face gap 0, and the constraint groups;
  2. the I0′ decks, with a card-level diff against the I0 decks of 50c7cc8;
  3. I0′-P;
  4. the four I0′ runs, each run row committed before any force is read;
  5. judged rows;
  6. **only if all four pass, I1** as in §2–§3 (the decks of 837f2c1, unchanged).
- **Initial face gap:** measured on the skins at t = 0, it must be 0 to 10⁻⁹ µm. It is reported for both skin types.
- **The energy residual** uses the same definition as §57.2, and W_in is the work of the top-layer load.
- **Rows:** `facet_impact_i0p_{preflight.md,decks.csv,deck_diff.md,runs.csv,judged.csv}`. `facet_impact_verdict.csv`
  gets the I0′ rows added. The I0 rows stay as they are.
- **Write-up:** §57.3, then §57.4 for I1 if it runs.
- **If I0′ fails,** stop and report. There is no further I0 amendment without Peter.

## I0′ result (2026-12-07, cloud, from WSL A's rows; §57.3)

**I0′ passes in all four runs.** Recomputed by the modeller from `facet_impact_i0p_{runs,judged}.csv`; the result
agrees with WSL A. The preflight gives c_L = 5907.65 m/s, T₁ = 5.4167 ns, t_r = 21.667 ns and t_end = 35.209 ns. The
initial skin gap is 1.0·10⁻¹¹ µm.

| run | dt_min / dt_first | R_max / W_in | ε_p,max | F̄_n / F₁′ |
|---|---|---|---|---|
| I0′-A05 (F2) | 0.836 | 1.4·10⁻⁴ | 0 | 1.00027 |
| I0′-U05 (F2) | 1.000 | 1.5·10⁻⁴ | 0 | 1.00036 |
| I0′M-A05 (MLS) | 0.915 | 1.4·10⁻⁴ | 0 | 1.00031 |
| I0′M-U05 (MLS) | 1.000 | 2.8·10⁻⁴ | 0 | 1.00053 |

The pair reference I0′-P is reported only: R/W_in 3.6·10⁻³ and −f_z1/F₁′ 1.0074.

**Reported:**
- In facet mode the engine time step is limited by the contact on 99–100 % of records.
- The facet runs' dt_min is 0.42–0.71 of the pair reference's (bulk-limited) 1.18·10⁻¹¹ s, the same range as on the
  §56 coupons.

**Reading:** on free elastic blocks below yield, both skins (F2 weights 1.5 / −0.5; MLS −0.21 to 1.31) are stable and
balance the load to 0.05 %. This holds aligned and under 9.6° rotation. It does not show stability under large
deformation or at impact speed; I1 tests that.

**Against the prediction (amendment 3):** all four pass (0.6): yes. The predicted failure mode, the residual, did not
occur.

**I1 is released** by amendment 3, but WSL A stopped on a definition question (§57.3): §3's "§30 validity checks
(mass, energy residual as §30)" names no limit, and §30 has none. This is the modeller's drafting error. See amendment
4.

## Amendment 4 (2026-12-07, modeller; adopted by Peter: "Adopt"; answers WSL A §57.3 before any I1 run)

**I1 run validity**, decided per run before any e is read. The limits are those already used for TLSPH impact runs:
the §46 dissipation sweep (spec `dissipation-sweep-2026-11-29.md`) and the body-mass check of §55.
1. Normal termination, and 2.0 D/V reached.
2. Body mass unchanged (m_body / m_deck = 1 to round-off), as §55.
3. The energy balance B (`tl_cal5_survival.energy`, which includes E_c and W_d) stays within **0.98–1.02 at every
   record**.
   - The pair-law runs on the same meshes meet this: θ0 B max is 1.018 / 1.009 / 1.011 at R/8 / R/16 / R/32 (§46,
     §45), and the §30 off rows have B_end 1.009–1.011.
4. No particle speed above **3 V** at any frame. The pair law's maximum is 1.13 / 1.46 / 1.99 V.
5. **Which runs can fail the rung.** An invalid B16, B32, J16 or J32 run (the runs that enter Q1 and Q2) fails the
   rung. An invalid B8 is reported with its reason and gives no e. |e_B8 − e_B16| is then not reported, and the rung
   is not failed.
6. **Reported:**
   - B max and min;
   - |v|max / V;
   - the B-deck initial penalty energy and its share of KE₀ (amendment 1 item 4);
   - wall time and dt against the pair law.

This replaces "with the §30 validity checks (mass, energy residual as §30)" in §3. Nothing else changes.

## I1 result and verdict (2026-12-10, cloud, from WSL A's rows; §57.4)

**Registration removed, drift unchanged.** Recomputed by the modeller from `facet_impact_i1_{runs,judged,verdict}.csv`;
it agrees with WSL A. All five runs are valid per amendment 4: B within 1.00000–1.00208 and |v|max ≤ 2.06 V. B32 and
J32 are from attempts 2 and 3. Attempt 1 of B32 stopped at t = 0 under the harness's 20 GB memory cap, and Peter chose
WSL A's option (b): rerun with §30's R/32 settings. J32 attempt 2 was stopped by a Windows reboot.

| mesh | facet e | pair e | facet − pair |
|---|---|---|---|
| B8 | 0.076572 | 0.093630 | −0.01706 |
| B16 | 0.063897 | 0.064927 | −0.00103 |
| J16 | 0.063397 | 0.061932 | +0.00147 |
| B32 | 0.069245 | 0.057121 | +0.01212 |
| J32 | 0.068274 | 0.057374 | +0.01090 |

- **Q1:** E_f = |e_J16 − e_B16| = 0.00050 (≤ 0.0016; pair law 0.0030), so **registration is removed**. Reported: at
  R/32, |e_J32 − e_B32| = 0.00097.
- **Q2:** D_f = |e_B16 − e_B32| = 0.00535 (> 0.0047; pair law 0.0078) and D_Jf = 0.00488 (pair law 0.0046), so the
  **drift is unchanged**. D_f is 0.69 of the pair step, against the 0.6 limit.
- **§4 branch: removed / unchanged.** The interface is no longer the problem; the remaining drift is in the TLSPH body.
  Facet contact is kept for bonding. Rebound convergence needs a bulk investigation, which is a separate decision.
  Peter decides each. The solver does not supply e₀(V): e₀ stays HG2018b (DECISIONS 2026-12-06).

**Against the prediction (§7):**
- registration removed (0.5): yes;
- drift unchanged (0.6): yes;
- facet e_B16 within 10 % of 0.0649 (0.5): yes, −1.6 %;
- I0 passes (0.7): no. That was the deck (§57.2); I0′ passed.

**Modeller's reading (reported quantities; no label depends on it):**
1. **The contact history converges with facet contact.**
   - a at A019 is 12.86 / 12.78 / 12.78 µm (B8 / B16 / B32); B16 and B32 differ by 0.04 %. With the pair law it is
     11.50 / 12.23 / 12.58.
   - The peak contact force moves by −1.7 % from B16 to B32.
   - So whatever moves e from R/16 to R/32 is not in the contact radius or the force up to the peak.
2. **e is not monotone in the mesh, and the drift's sign has reversed** against the pair law (B8 0.0766, B16 0.0639,
   B32 0.0692). With the pair law, part of the drift was registration, and it pushed e down with refinement. With
   that removed, the bulk's own trend shows, and it rises.
3. **Bulk numerical dissipation is large next to the rebound energy.**
   - W_hg at the end is 0.086 / 0.062 / 0.041 of KE₀ (B8 / B16 / B32), while the rebound energy e² is only about
     0.004–0.006 of KE₀.
   - The hourglass work changes by 0.021 KE₀ from R/16 to R/32, about 5 times the whole rebound energy.
   - So a small shift in where bulk dissipation goes can move e by the size of the drift. This is a candidate, not a
     finding. §46 found e(off) not dissipation-driven, but under the pair law with registration in it.
4. **Penalty energy does not explain the rise.** The stored penalty energy E_c,max is 0.0016 / 0.00067 / 0.00029 of
   KE₀, scaling with s (k_p ∝ 1/s). Returned to the rebound, it would make e fall with refinement, not rise.
5. **Cost:** the time step is 0.34–0.41 of the pair law's, and the wall time 1.4–2.7 times as long.
6. **Not shown:** anything about bonding. The activation-rule fix (§6) is still a prerequisite for bonded impacts.

Recorded in solver-facts.md and multi-particle-tried.md (the drift part).
