# VCI R1 separation check, 2026-12-18: is the §73 coupon loss caused by the new skin or by VCI? (frozen)

Status: **frozen 2026-12-18 (Peter: "Freeze"), as drafted in 5dd16df.** `kind = check`. A diagnostic after the
§73 R1 failure. It does not change §73's verdict (Stage 2 failed at R1) and has no hunch and no budget slot. Nothing
below has been run or computed.

## Why

§73 R1 changed two things against §56 at once:
1. **the skin:** a closed box skin per block, one weight per vertex, a constant offset to the physical surface (§56 used
   two-layer weights 1.5 / −0.5, with no offset);
2. **VCI:** turned on (`tl.vci`, plain form).

3 of 13 coupons stayed within 10⁻³ of §56. Shifted- and rotated-grid blocks lost bonded area, and the loss falls first
order in s (FO |Δρ_A| 1.51 / 0.72 / 0.35 %). The aligned blocks kept ρ_A to 2·10⁻¹⁴ but moved ρ_W by up to
1.2·10⁻³. The rows cannot say which change moves ρ.

The decision that depends on the answer:
- **skin:** VCI is cleared on the coupons, and the bond fault sits in the skin. The I1 impact runs without bonds, so
  Peter can weigh going on to R2 and R3 with R1 on record as failed.
- **VCI:** VCI itself changes a static-like bond response. That counts against route 1(b) before any dynamic run.

## Arms (the thirteen §56 coupons each, the §73 R1 decks as the base)

| Arm | Skin | VCI | Role |
|---|---|---|---|
| X0 | §73 S0 skin | plain VCI | §73 R1 as it stands; rows reused from §73, not rerun (one rerun in M0) |
| **X1** | §73 S0 skin | **off** (`tl.vci` key absent) | **judged: the separating arm** |
| X2 | §73 S0 skin | VCIMR | reported only |

All other deck content is byte-identical to the §73 R1 decks. Engine `cs22-facetplane` e78eb43c1, no code change.

## Model checks (before any arm run is read)

- **M0, reproduction:** FO1 and FA1 rerun with their §73 decks give ρ_A, ρ_W, ρ_B and the patch count of the §73 rows
  within 10⁻¹².
- **M1, deck diff:** every X1 deck differs from its X0 deck only by the removed `tl.vci` line in the sidecar (and the
  removed `vci.txt`, if the engine does not read it without the key); every X2 deck only by `tl.vci_mr`. Byte diff
  committed.

## Judged quantities and the class (fixed now)

Per coupon, as §73 R1 (§71 K2): ρ_A for all thirteen and ρ_W for the nine C1 coupons, against §56.

**The failing measures** are those with |ρ_X0 − ρ_56| > 10⁻³ in §73: 16 measures in total.
- ρ_W: FA1 and FA05;
- ρ_A and ρ_W: FO1, FO05, FO025, FR1, FR05 and FR025;
- ρ_A: FU05 and FU025.

For each failing measure, the skin's share of the §73 shift is

  q = (ρ_X1 − ρ_56) / (ρ_X0 − ρ_56).

**Class (the first that applies):**
1. **invalid:** any X1 run is not valid (as §73: normal termination, dt ratio, R_pre bound), or M0 or M1 fails. Stop
   and ask.
2. **skin:** every q is in [0.9, 1.1], so the skin carries the shift and VCI changes it by at most 10 %.
3. **VCI:** X1 passes §73's R1 rule on all thirteen coupons (every measure within 10⁻³ of §56).
4. **mixed:** anything else. The q table is the result.

Classes 2 and 3 exclude each other: the smallest failing shift in §73 is 1.15·10⁻³ (FA05 ρ_W), so q ≥ 0.9 leaves
every failing measure at least 1.04·10⁻³ from §56.

The 10 % band is a choice. It is narrow enough that "skin" means VCI is a small correction on the bond response, and
wide enough for the ρ_W scatter seen in §56 (§71 K2's VCI-off decks: |Δρ_W| up to 5.3·10⁻⁴ against §56).

## Reported (not judged)

- X1 and X2 against §56 and X0: ρ_A, ρ_W, ρ_B, patch counts, C2 mean traction, τ (FU).
- **Where the lost area sits** (X0 and X1, if the bond output carries positions; the preflight says): the share of the
  area missing against §56 that lies within 1 s of the patch edge.
- **The C2 traction drop** (§73: 3.8 % below §56): whether X1 keeps it. If it does, the skin also moves the contact
  pressure, which matters to the no-bond impact.

## Outcome (Peter decides)

| Class | Next |
|---|---|
| skin | VCI cleared on the coupons. Peter decides: continue R2–R3 with R1 recorded as failed (bond skin fix as separate work), or repair the skin first and rerun R1 |
| VCI | VCI changes the coupon response. Peter decides: route 1(b) repair, the step back, or closing 1(b) as a static methods result |
| mixed | the q table goes to Peter; no default |
| invalid | stop and ask |

## Self-attack

- **This is a rule asked after data.** It does not touch §73's verdict. It only splits the cause, and its class is fixed
  here before any X1 run.
- **X1 is not §56.** If X1 reproduces the loss, the cause is "the S0 skin", which is still two things: one weight and
  the constant offset. The separation stops there. A skin without the offset would move the facing faces by ½ s and
  change the coupon geometry, so it is not an arm.
- **The coupons are static-like presses with bonding.** A "skin" class clears VCI here, not in motion. R2 and R3 still
  test motion.
- **ρ_W on the aligned blocks** moves by about 10⁻³, close to the band. A "mixed" class driven only by FA1 and FA05 ρ_W
  is possible and would say little. The q table shows it.

## Prediction (modeller, before any computation)

skin 0.7, mixed 0.2, VCI 0.05, invalid 0.05. C2 traction drop kept in X1: 0.75.

## Who computes

WSL A, in order:
1. **Preflight**, committed before any run: the X1 and X2 decks and their byte diff; whether `vci.txt` is read
   without the key; whether the bond output gives positions for the edge share; run cost (§73 R1 took about 1 h per arm
   on 2 threads).
2. **M0 and M1:** rows committed.
3. **X1, then X2:** each run row committed before its ρ is read.
4. **Class by the rule above:** script committed before evaluation.
5. **Write-up §74:** deviations first, model checks, the q table, class, the reported items, the prediction against the
   result, what was read. Push and stop.

Blind rules hold: simulation output only, nothing from `~/.schemeforge/`, CS-20c sealed.

## Results (2026-12-19, §74; rows to 0668084, verified by the modeller)

Verified: the 26 X1 / X2 judged rows equal the §73 R1 rows in ρ_A, ρ_W and the patch count (no mismatch); q = 1.0 on
all 16 failing measures.

**Class: skin** (prediction 0.7), **but by construction.** Every node of every coupon deck has a prescribed velocity
in x, y and z (`/IMPVEL`), so no internal force, VCI included, can move anything: the X1 and X2 interface files are
byte-identical to §73's.

- **Modeller's error (twice):** the Stage 2 spec put R1 in as a VCI test, and this spec's self-attack did not see that
  kinematic coupons cannot see VCI. R1 was a test of the skin's geometry only.
- **What it shows:** §73's R1 failure is the S0 skin's alone. The missing bonded area lies entirely in the 1 s band at
  the overlap edge (edge share 1.000 on all 8 coupons with a failing ρ_A); on FO and FR it halves with s, on FU it
  does not (0.207 / 0.200 µm²). The C2 mean traction drop is −3.77 % at s = 0.5 µm and −1.91 % at 0.25 µm (§73 quoted
  only the first).
- **What it does not show:** anything about VCI in a deforming body. R2 and R3 are untested.
- **Outcome row:** "skin". Here "VCI cleared" means only "the coupons cannot implicate VCI". Peter decides.
