# Alignment check, 2026-12-05: does lattice registration drive the rebound drift? (frozen)

Status: **frozen 2026-12-05 (Peter: "add the jitter variant and freeze both"), as drafted in 2deaf70 plus variant J
(this commit).** Nothing below had been run or computed at the freeze.
`kind = check`; no hunch, no budget slot.

**Why.** The no-bond rebound e(off) does not converge: 0.0936 / 0.0649 / 0.0571 at R/8 / R/16 / R/32 (§30). §51–§53
showed that the hvi pair contact's load-carrying and bonded area depend on how the two lattices line up, by up to
about 20× in load under a kinematic press (§52). In an impact the particle and substrate lattices meet at a different
local registration on every mesh. **Reading to test:** registration is a driver of the e(off) drift. If it is, a
facet-type contact (parked, DECISIONS 2026-12-04) could fix rebound as well as bonding, and the solver could supply
e₀(V) for the reduced-order model. If it is not, the facet contact would not give a usable e₀(V).

## 1. Runs

- **Base:** the §30 off deck (quarter model, §26 survival keys, CS-18b TL keys, BCT off, F2, stfac 3, P-HG-Al, 600 m/s,
  θ0, to 2.0 D/V, bond `none`), engine `38639859c` (bond `none` is neutral, solver-facts §4).
- **Variants** (particle lattice only; substrate lattice, particle radius, speed and all keys unchanged):
  - **H:** particle lattice shifted laterally by (s/2, s/2) before the sphere is cut;
  - **D:** particle lattice rotated by 45° about the impact axis before the sphere is cut.
  - **J (jitter, Peter 2026-12-05):** particles of the particle body within 2 s of its surface (reference
    configuration) displaced by independent uniform offsets in [−0.2 s, 0.2 s] per component, drawn with Python
    `random.Random(20261205)` in a fixed particle order stated in the preflight; clipped so that no particle comes
    within 0.25 s of a symmetry plane. Interior particles unchanged. Question: does an irregular surface turn the
    coherent (moiré) registration into local noise that averages out?
  H and D keep the mirror symmetry of the quarter model's planes x = 0 and y = 0; J keeps it through the clip (to be
  confirmed in the preflight; if a variant breaks it, stop and ask). The smallest particle distance per variant is
  reported.
- **Meshes:** R/16 judged; R/8 reported; J also at R/32 (reported). Runs: B16 (base rerun, M0), H16, D16, J16, H8,
  D8, J8, J32.

## 2. Quantity

e = particle centre-of-mass z-velocity at the last time-history output / V, as §30. Base values: §30 rows (R/8
0.0936, R/16 0.0649, R/32 0.0571).

## 3. Rule (on R/16)

E = max(|e_H16 − e_B16|, |e_D16 − e_B16|, |e_J16 − e_B16|); mesh step D = |e(R/16) − e(R/32)| = 0.0078 (§30).
- **E ≥ 0.5 D (0.0039): registration is a driver** of the drift.
- **E ≤ 0.2 D (0.0016): not a driver.**
- Between: Peter decides.
**Not determinable** if M0 fails or a variant breaks the symmetry or the particle mass changes by more than 1 %.

**Reported only:** **the jitter mesh step |e_J16 − e_J32| against the base step 0.0078** (does irregularity shrink the
drift); the R/8 variants (against D₈,₁₆ = 0.029); particle mass and particle count per variant; a(t) at
A019; the peak contact force; e at the record nearest 1.0 D/V.

## 4. Model check

- **M0:** B16 reproduces §30's R/16 e(off) = 0.0649 to round-off (same deck on `38639859c` with bond `none`; if the
  §30 binary is needed instead, the preflight says why).

## 5. Outcome rule (fixed before any run)

- **Driver:** the facet-type contact becomes a candidate again, now for rebound and bonding; Peter decides whether to
  draft it. Option 1 (restitution law) continues in parallel.
- **Not a driver:** the facet contact stays parked; e₀(V) for the model comes from option 1 or data.
- Either way recorded in solver-facts.md.

## 6. Prediction (modeller, before any run)

- Driver (E ≥ 0.0039): 0.4; not a driver (E ≤ 0.0016): 0.35.
- |e_H16 − e_B16| > |e_D16 − e_B16|: 0.5.
- Jitter mesh step |e_J16 − e_J32| smaller than 0.0078: 0.35.

## 7. Who does what

WSL A after the freeze: preflight (lattice builder options for shift and rotation, symmetry, particle mass and count
per variant, deck diff), M0, runs, rows `align_{decks,runs,verdict}.csv`, write-up §55. Cost: R/16 runs of §30 size,
a few hours for R/8–R/16; J32 is a full R/32 run (§30 size, 11–13 GB).

## Amendment 1 (2026-12-05, before any deck or run; WSL A preflight Q1–Q3, coldspray/opencourant-sph cd7fbe9)

*Found by WSL A (lattice arithmetic, no run):* in the quarter model every lattice must have its lateral coordinates at
(k + ½) s; H and D put rows of points on the symmetry planes (796 / 562 at R/16), which the TL engine rejects
(`tl_mod.F90:266`), and dropping them removes one row along each plane (−9.5 % / −6.6 % particles). The spec's
symmetry claim for H and D was wrong. J keeps the symmetry (the clip never acts).

*Amended reading (modeller, adopted):*
- **H and D as full models** (WSL A's option (a)): no symmetry planes, substrate 7R × 7R, everything else as the §30
  off deck. Plus a **full-model base B16f**. Runs: B16f, H16f, D16f (judged), B8f, H8f, D8f (reported; measured first
  for time and memory).
- **New model check M0f:** |e_B16f − e_B16| ≤ 0.0016 (full and quarter agree within the not-a-driver band). If it
  fails, H and D are reported, not judged (the difference is itself a symmetry-plane effect and is recorded), and E
  uses J alone.
- **E** = max(|e_H16f − e_B16f|, |e_D16f − e_B16f|, |e_J16 − e_B16|); thresholds unchanged (0.0039 / 0.0016).
- **J (quarter model, as frozen), readings confirmed:** the surface is the sphere of radius R about the conform centre
  (1392 particles at R/16); **the body is re-lifted** after the jitter so its lowest particle is again at the base
  z_low (the unlifted body would start 0.81 s from the substrate, i.e. inside the contact range).
- **Mass clause:** the **total particle-body mass** within 1 % of the base; per-particle mass is also unchanged in
  every variant now run (reported).

## Results (2026-12-05, cloud, from WSL A's rows; verification §55)

Checked by the modeller against `align_{runs,quantities,verdict}.csv`. All ten runs valid (normal termination, t_end,
body mass unchanged). M0: B16 = §30 to the last digit (0.064927). M0f: |e_B16f − e_B16| = 5·10⁻⁶.

| Run | e | Δ to its base |
|---|---|---|
| B16 (quarter) / B16f (full) | 0.06493 / 0.06493 | — |
| H16f | 0.06334 | −0.00159 |
| D16f | 0.06319 | −0.00174 |
| J16 | 0.06193 | −0.00299 |

**E = 0.00299: between the bands (0.0016 < E < 0.0039). Peter decides.**

Reported: every misregistered R/16 run lies **below** the aligned base, towards the R/32 value (0.0571). Jitter mesh
steps: J8 0.0966 → J16 0.0619 → J32 0.0574; |e_J16 − e_J32| = 0.0046 against the base 0.0078 (smaller), but
|e_J8 − e_J16| = 0.035 against the base 0.029 (larger); J still fails the §25 rule at R/16–R/32 (8 %). R/8: H8f −0.0064,
D8f +0.0001, J8 +0.0030 against D₈,₁₆ = 0.029.

**Reading (not a verdict):** registration moves e by about 20–40 % of the R/16→R/32 step; the aligned base is the
outlier at R/16. That is a real share of the drift but not most of it.

**Against the prediction (§6):** driver (0.4): no; not a driver (0.35): no (between); |H| > |D| (0.5): no; jitter step
smaller than 0.0078 (0.35): yes.
