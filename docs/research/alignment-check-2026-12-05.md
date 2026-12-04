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
