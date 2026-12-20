# VCI rung check, 2026-12-18: does the boundary-consistent host stay stable, conservative and correct in motion, and which form goes to the impact? (frozen)

Status: **frozen 2026-12-18 (Peter: "Freeze"), as drafted in a9ee3d8.** `kind = check`. Stage 2 of the route 1(b) plan
(`docs/plans/2026-12-18-boundary-fix.md`). Stage 1 passed (§72). No hunch, no budget slot. Nothing below has been
computed.

## Why

§72 showed that with VCI and one facet set per body a uniform stress is exact, statically. Three things are untested:
1. **The contact facets miss a ½ s strip along the symmetry planes** (§72.1 item 6), right through the impact axis.
2. **Motion.** VCI's operator is unsymmetric (VCI-DESIGN §5) and loses momentum away from uniform stress (§6). The
   earlier boundary fix, BCT, was exact statically and failed in motion: on small or changing patches and by feeding
   energy (§20–§21; inventory).
3. **VCI or VCIMR.** Both are exact on closed bodies (§72), so only a dynamic test can choose.

Engine: `cs21-vciskin` 66a438cb6 (§72), or a successor that adds only what S0 needs.

## S0. Close the strip at the symmetry planes

**Requirement (the realisation is the preflight's):**
- the contact facets of each quarter body cover its physical surface up to the planes x = 0 and y = 0;
- a vertex on a plane stays on that plane under any motion: its plane-normal coordinate is 0, its other coordinates
  follow its particle (the mirror-pair mean of the particle and its image);
- the plane-normal component of the contact force at a plane vertex is not applied (it is the symmetry reaction);
- S_I is recomputed from exactly these contact facets, a plane vertex's share going to its particle.

**Checks (stop on a failure):**
- **S0a, area:** the contact facets' reference area equals the quarter's physical face areas (substrate within 10⁻¹²;
  sphere reported against πR², a polygon deficit).
- **S0b, kinematics:** under a general uniform deformation x = F X (the §72 shear, uniaxial and hydrostatic F), every
  plane vertex stays on its plane (10⁻¹² s) and every vertex equals F X_v within 10⁻¹² s.
- **S0c, static:** the §72 T2 and T3 quarter cases (uniaxial, hydrostatic, the amendment-1 deviatoric state) and C0,
  rerun with the new S_I, at R/8, R/16, R/32: consistent by §72's rule (all three measures ≤ 0.01). Shear stays on the
  full body as amendment 1.
- **S0d, neutrality:** if S0 needs engine code, a new branch, committed and pushed before building; T-A0 55 / 55 and
  N0′-type neutrality with the keys off.

## R1. Coupons

The thirteen §56 coupons (as §71 K2), each block a plain lattice with the S0 skin and VCI on. Judged: every run valid,
ρ_A and ρ_W within 10⁻³ of §56.

## R2. Elastic free press (the §57.3 I0′ decks)

A05 and U05, plain-lattice blocks, S0 skins on both, in three modes: VCI, VCIMR, VCI off. Loads, ramp, hold and
constraints as §57.3 (amendment 3 of the facet-impact check).

**Judged per run (as §57.3):** dt ≥ 0.2 of the initial dt; energy residual ≤ 0.02 W_in; mean total facet normal force
over the last 20 % of the hold within 5 % of F₁′.

**Reported:** ε_p,max; the layer forces in the centre columns over the hold against P·S_I (the dynamic analogue of
§72); the net VCI force.

## R3. Elastic impact (the patch that grows and shrinks)

**Deck:** the I1 geometry (quarter, R = 10 µm, B lattice for the sphere, plain lattice for the substrate, S0 skins),
both bodies **elastic** (the I1 cards with yield raised so that ε_p stays 0; the preflight names the cards),
**V = 50 m/s**, to separation plus 10 ns or 2.5 t_H, whichever is later (Hertz: t_H ≈ 32 ns, a_max ≈ 0.23 R, p₀ ≈
5.8 GPa, about 0.08 E; a_max is about 3.7 s at R/16). R/8, R/16, R/32; modes VCI and VCIMR (judged), off (reported).

**Judged per run (a form passes R3 only if every run of that form passes):**
- **validity:** normal termination; mass unchanged; no particle above 3 V; dt min ≥ 0.2 of the initial dt;
- **energy:** |B − 1| ≤ 0.02 at every record, B including the VCI work;
- **momentum (plain VCI):** the net VCI impulse in z, |∫ Σ_I f_vci,z dt|, ≤ 2 % of the contact impulse at R/16 and at
  R/32, and its R/32 value ≤ 0.6 × its R/16 value (VCI-DESIGN §7 item 3, moved one mesh coarser). For VCIMR this is
  round-off by construction and is reported.

**Reported:**
- against Hertz (sphere on a half-space; the substrate is finite, 3.5 R × 3.5 R × 3 R, so wave reflections enter):
  contact time, peak contact force, a_max, e;
- the same from the VCI-off runs and from the current host (F2 substrate and its skin, MLS sphere skin) at R/16;
- the counts of particles where `tl.cond_max` or `tl.smin_min` act (inventory item);
- the contact force on particles without S_I (zero by construction; checked).

## R4. Plastic smoke run (validity only)

The I1 B16 deck at 600 m/s with the plain substrate lattice, S0 skins and each form that passed R2 and R3, to 0.5 D/V.
Reported: the I1 validity quantities and the guard A_hg. **No u is read.** It is there to catch a failure before
Stage 3, not to judge anything.

## Selection rule (fixed now)

- A form passes Stage 2 if it passes R2 and R3.
- **Both pass → plain VCI** (local; VCIMR adds a non-local body force).
- One passes → that one.
- None passes → Stage 2 fails.

**Stage 2 passes** if S0 and R1 pass and at least one form passes R2 and R3.

## Outcome (Peter decides)

| Result | Next |
|---|---|
| pass | Stage 3 spec (judged I1 impact, R/8–R/32) with the chosen form |
| S0 fails | the strip construction needs another realisation: stop and ask |
| R2 or R3 fails for both forms | VCI-DESIGN §7 stop criteria apply; Peter decides between a repair, the step back, or closing 1(b) as a static methods result |

## Self-attack

- **50 m/s elastic is not the impact.** It tests a growing and shrinking patch, energy and momentum under a non-uniform
  stress, which is where BCT failed. It does not test plasticity, jetting or large surface rotation; R4 only smoke-tests
  those.
- **Hertz is reported, not judged.** The finite block and both bodies' deformability move the numbers; using them as a
  limit would judge the geometry, not VCI.
- **The constant facet offsets** do not rotate with the surface. At 50 m/s the surface rotation is small; in the impact it
  is not. Reported in Stage 3.
- **The momentum rule is moved from R/32 → R/64 to R/16 → R/32** because R/64 is out of reach. Plain VCI failed the
  R/64 rule in §23 (drift grew 2.4 ×), so a fail here is plausible; VCIMR is the fallback built for exactly that.

## Prediction (modeller, before any computation)

S0 passes 0.8; R1 0.9; R2 0.85; R3: plain VCI passes 0.45, VCIMR 0.6. Stage 2 passes 0.6 (as the plan). Chosen form,
given a pass: VCIMR 0.55, plain VCI 0.45.

## Who computes

WSL A, in order: preflight (S0 realisation, R2 and R3 decks and the elastic cards, the B and momentum bookkeeping
with VCI work, run costs), committed before any code or run → S0 (code if needed, then S0a–S0d) → R1 → R2 → R3 (each run
row committed before its quantities are read) → selection → R4 → write-up **§73**: deviations first, checks, judged
tables, selection, outcome row, predictions against results, what was read. Push and stop.

Blind rules hold: simulation output only, nothing from `~/.schemeforge/`, CS-20c sealed.

## Amendment 1 (2026-12-18, modeller, pre-data; questions Q1–Q4 from WSL A at preflight a4f0e8f)

Adopted by the modeller as pre-data definition fixes and reported to Peter. Nothing in S0b, R2 or R3 had been
evaluated.

1. **S0b with constant offsets (Q1; the modeller's error).** With x_v = W_v x_p + d_v and a constant d_v, a vertex
   under x = F X sits at F X_v − (F − I) d_v, about ε |d_v| from F X_v. The frozen "x_v = F X_v within 10⁻¹² s"
   cannot hold for the construction the spec itself fixed. **Judged instead:** x_v = W_v (F X_p) + d_v within
   10⁻¹² s, and every plane vertex on its plane within 10⁻¹² s. **Reported:** max |x_v − F X_v| / (ε s).
2. **S0b shear (Q2).** On the quarter with images, S0b uses the plane-compatible states (uniaxial, hydrostatic, the
   §72 amendment-1 deviatoric state); simple shear runs on the full body (four copies), as for S0c.
3. **R3 momentum rule (Q3).** Judged per body (sphere and substrate, each separately), as §23
   (`tl_cal5_skin.vci_drift`): max_t |p_drift,z(t)| / |Δp_z − p_drift,z,end| ≤ 0.02 at R/16 and at R/32, and the R/32
   value ≤ 0.6 × the R/16 value. This is stricter than the frozen wording (net, end value) and replaces it.
4. **R2 residual (Q4).** The VCI work enters the §57.3 energy residual as it enters B (preflight P5). The residual
   without it is reported.

## Results (2026-12-18, §73; rows to 19ae6b6, verified by the modeller)

Verified from the committed rows: the 43 S0 rows with a numeric limit recompute with no mismatch (worst 4.4·10⁻¹⁶
against 10⁻¹²); the 15 judged S0c patch cells are consistent (worst 2.7·10⁻¹¹); R1 recomputes as 3 of 13 (pass =
valid and |Δρ_A| ≤ 10⁻³, and |Δρ_W| ≤ 10⁻³ for the C1 coupons).

**Stage 2 fails at R1** (prediction: Stage 2 passes 0.6, R1 passes 0.9). R2, R3, the selection and R4 were not run.

- **S0 passes:** the strip is closed (sphere facet area 0.9953 / 0.9988 / 0.9997 of πR² at R/8 / R/16 / R/32, against
  0.865 / 0.935 / 0.968 in §72); the construction, plane vertices, static recheck and neutrality all hold.
- **R1 fails:**
  - aligned blocks (FA, FC): ρ_A unchanged to 2·10⁻¹⁴; ρ_W moves by 1.2 / 1.2 / 0.8·10⁻³ (FA1 / FA05 / FA025), so FA1 and FA05 fail on ρ_W;
  - offset and rotated-lattice blocks (FO, FR): ρ_A and ρ_W fall, first order in s (FO |Δρ_A| 1.51 / 0.72 / 0.35 %, FR 0.64 / 0.32 / 0.16 %);
  - FU: ρ_A falls 0.62 / 0.60 % at both resolutions (not shrinking);
  - reported: bond patch counts change (FA1 186 against 327); C2 mean traction 3.8 % lower than §56.
- **Not separated:** R1 changes the skin (one weight with a constant offset instead of §56's 1.5 / −0.5) and turns
  VCI on at the same time. The rows cannot say which moves ρ. §71 K2 (one-weight lower skin, no offset, VCI off) kept
  |Δρ_A| ≤ 5·10⁻¹⁴.
- **Outcome row:** the table has no row for an R1 failure (modeller's omission). Peter decides.

## Continuation (2026-12-19, Peter: "Run R2 and R3"; after §73 and §74, before any R2 or R3 run)

A rule change after data, so Peter's. §74 showed that the coupons are fully kinematic: R1 tested only the skin's
geometry, and its failure says nothing about VCI.
- **§73's verdict stands:** Stage 2 failed at R1. R1 stays on record as failed.
- **R2, R3, the selection and R4 run** as written above, with amendment 1, on the §73 decks (engine `cs22-facetplane`
  e78eb43c1). Their limits are unchanged.
- **If a form passes R2 and R3**, it is chosen by the selection rule. Stage 3 (I1 without bonds) may then be drafted,
  with two items open:
  - the skin's edge loss in bonded area (§74), to be fixed before any run with bonds;
  - the coupon traction drop (−3.8 % / −1.9 % at s = 0.5 / 0.25 µm), reported beside Stage 3.
- **If neither form passes**, the outcome row "R2 or R3 fails for both forms" applies.
- **Added to R3's reported items:** the peak contact force and contact time of the S0-skin runs against the VCI-off
  runs at each mesh. VCI on against off isolates VCI; both runs carry the same skin.
- **Write-up:** §75.

## Amendment 2 (2026-12-19, modeller, pre-data; question Q5 from WSL A at continuation preflight b311c49)

Adopted as a pre-data definition fix and reported to Peter. No R3 momentum value had been judged.

**R3 momentum rule, substrate (Q5; the modeller's error in amendment 1).** The substrate is held at its bottom
(`/BCS` in every R3 deck), so its Δp_z includes the support's impulse, and amendment 1's denominator is not its contact
impulse. **Judged instead:** the substrate's max_t |p_drift,z(t)| is divided by the **sphere's** contact impulse
|Δp_z − p_drift,z,end| (the sphere is free in z; the contact forces are equal and opposite). The sphere's ratio, the
limits (≤ 0.02 at R/16 and R/32; R/32 ≤ 0.6 × R/16; each body) and everything else are unchanged. **Reported:** the
substrate ratio by amendment 1's formula.

## Results of the continuation (2026-12-20, §75; rows to 6d8ae91, verified by the modeller)

Verified from the rows: the R2 limits recompute 6 / 6; every R3 run of V and M is valid with |B_VCI − 1| ≤ 0.0059;
plain VCI's sphere drift is 0.0160 → 0.0121 (R/16 → R/32), a ratio of 0.760 > 0.6; the substrate (amendment 2) gives
0.0067 → 0.0011 (0.16); VCIMR's drift is at round-off (≤ 1.5·10⁻¹⁵). Selection recomputes as VCIMR.

- **R2:** both forms pass (and VCI off). The VCI work is 13–14 % of W_in in the press; the balance closes only with it
  counted (amendment 1 item 4).
- **R3:** VCIMR passes; plain VCI fails the momentum rule on the sphere (convergence 0.76, limit 0.6; both values
  under 2 %).
- **Selection: VCIMR** (prediction: VCIMR 0.55 given a pass; R3 plain VCI 0.45, VCIMR 0.6).
- **R4 (VCIMR, P16, 0.5 D/V):** valid; within about 1 % of the §72 V0′ runs, A_hg 0.0428 against 0.0433. W_vci is
  0.057 of KE0, as in V0′ (0.058).
- **Reported:** VCIMR changes the R3 peak force by ≤ 0.9 % and the contact time by ≤ 0.03 % against VCI off; against
  Hertz, the S0 runs give F_max 1.02–1.05 F_H and contact time 0.93–0.96 t_H (current host H16: 1.02, 0.975).
- **Outcome row (continuation):** a form passes R2 and R3, so the Stage 3 spec may be drafted with VCIMR. §73's
  verdict stands (Stage 2 failed at R1). Open: the skin's edge loss in bonded area (§74), the coupon traction drop,
  and the VCI work (5.7 % of KE0 in the plastic run) as a reported Stage 3 quantity. Peter decides.
