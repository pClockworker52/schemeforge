# Triage of the bond-brief answers, 2026-12-22 (modeller)

Answers: [gemini-2026-12-22.md](gemini-2026-12-22.md). **Astra: awaited.** Do not show this file or Gemini's answer to Astra.
Blind check on Gemini's text: no name or DOI from the split lists. All 27 citations were lost in the paste, so **no
[source] claim is checked.** Searched: ledger, inventory, solver-facts, DECISIONS, hunches, both brainstorm and scout folders,
length-scale-note, readings. "Untried" means untried in this project.

## 1. The routes

| # | Gemini's route | Gemini after pass 2 | Label | Why |
|---|---|---|---|---|
| 1 | material length plus cohesive energy | ruled out | variant of a closed route | length route closed 2026-12-02; bond note section 5a |
| 2 | thin 1D layer model at the contact, fed from about 1.5 µm away | survives, strengthened | **variant; its input already failed here** | Peter's wall-function analogy (length-scale-note section 6). Inputs: plastic work and slip history over 1.5 and 2 µm did not converge on quads (driver check 6.2); layer energies over 2.5 and 5 µm did not on TLSPH, with drift down to 0.5 R (§45) |
| 3 | bond maturity grown by slip | survives only with friction | variant (§27 slip driver, CS-12); **untried with friction before bonding** | without friction, slip does not converge (§61) |
| 4 | shock-detachment radius from the edge speed | alive | variant of CS-20 / the edge-speed switch | **contains an error**, section 2 |
| 5 | oxide cracking driven by surface stretch | ruled out | tried (§26) | bonds the centre first |
| 6 | coarse-grained law learned from very fine 2D runs | survives, strengthened | untried; same input risk as 2 | needs the reference of section 4 first |
| 7 | phase field on the interface | ruled out | dropped 2026-11-18 (brainstorm) | the driver does not converge |
| 8 | remove the Young's-modulus spring (stress points, MPM, Eulerian) | best survivor | known diagnosis (§64, 2026-12-17); replacement untried | |
| 9 | strong viscosity at very high strain rates | "likely below 0.3 µm" | **untried** | probably undersold, section 3 |

**Score:** three untried ingredients: friction before bonding, high-rate viscosity, an independent 2D reference (which 6 needs).

## 2. Its attack on our argument

| Point | Verdict |
|---|---|
| Convergence in the bulk does not give convergence of surface values | **correct**; added to the note |
| The lemma fails once the bond acts on the motion | correct; already N5, now stated at the lemma |
| Simple shear misses the moving contact edge, which can sharpen without softening | **correct and useful**; it corrects what the softening-off run can show (note sections 4 and 6) |
| No theorem can close the question | agrees with the note; argued, not proved |
| Edge speed da/dt "converges" because a(t) does | **wrong**: 0 of 7 and 0 of 6 points on our quads (driver check 6.1). Only a fitted a(t) works |
| The sketched example "satisfies goals 1–5" | not shown. Slip is zero at the centre by symmetry, so friction work does favour a ring; the critical speed and the convergence are asserted |

**On the goals.** Two suggestions are worth Peter's decision: apply "local" to bond *formation* only, since survival depends on
waves that cross the whole particle; and replace "independent of numerical choices" by "sensitivity below a stated limit that
shrinks with the spacing". Our C1 already measures an area, not single points.

## 3. Viscosity at high strain rates (route 9): worth a closer look, with care

Our card has almost no rate hardening (C = 0.001: +1.8 % at 10⁸ s⁻¹). Same linear shear analysis, softening on, no conduction
(`scripts/bond_scale_check.py`), at 6·10⁷ s⁻¹ and strain 0.5 / 1 / 2:

| Added viscosity [Pa s] | Extra flow stress | Length η/(ρV) | Fastest growth per ns |
|---|---|---|---|
| none | – | – | 5.24 / 12.74 / 17.05 |
| 0.016 | 3 MPa | 0.01 µm | 0.72 / 1.59 / 1.65 |
| 0.16 | 29 MPa | 0.10 µm | 0.09 / 0.18 / 0.18 |
| 0.5 | 90 MPa | 0.31 µm | 0.04 / 0.07 / 0.07 |
| 1 | 180 MPa | 0.62 µm | 0.03 / 0.05 / 0.05 |

- **Gemini's 10–100 nm means only 3–29 MPa of extra strength** at our rates. If the real increase is of order 100 MPa or
  more, the length is 0.3 µm or more: our finest spacing or coarser, and the growth is as low as with heat conduction.
- **Is the real increase that large? Open.** Abstracts only: pressure–shear tests on pure aluminium (OSTI 1776114, about
  10⁵ s⁻¹) attribute the rise to phonon drag; laser-shock tests on aluminium (Crowhurst et al., PRL 2011) report rates above
  10¹⁰ s⁻¹ at up to 43 GPa and a fourth-power law. No number for steady flow at 10⁷–10⁹ s⁻¹ was found.
- **How it differs from conduction and the material length:** those act only through softening, so the softening-off runs
  bound them. Viscosity also resists steep velocity gradients at the edge directly, so that bound does not apply.
- **Case against (do not call it a cure):**
  1. Our main suspect is the spring, and an extra 100–200 MPa does not remove a Young's-modulus spring.
  2. Two of the papers we read (one MPM, one SPH) used a strength model with high-rate hardening (PTW), and neither shows a
     converged interface.
  3. It changes the material, so rebound and shape have to be checked against data again.
  4. The table is linear, for simple shear, with a constant viscosity.

## 4. Gemini's decisive test: a 2D ladder without a hourglass spring

The aim is right: nobody has an independent reference for the plastic surface flow. That was already a reason for closing Track B
on 2026-11-17, and the outside review of today (step 3) asks for the same. As proposed it does not work yet:
1. **The named tool is unsuitable.** 2D ALE and Euler in OpenCourant/OpenRadioss fall back to the element that fails Hertz
   (about 5 times too stiff, §5.4), and the one ALE test lost 2 % of its energy (openradioss-setup 3.3).
2. **Contact may not match.** Common multi-material Eulerian codes let the two metals share one velocity in a mixed cell,
   which means no frictionless sliding (INFERENCE, general knowledge). Our runs are frictionless, so u(b) would not be
   comparable. The code must support a sliding interface.
3. **"4–6 days" assumes a working, verified tool.** We do not have one.

## 5. What I would do (proposal, nothing decided)

1. Wait for Astra before drafting any spec.
2. First check on paper: find measured aluminium flow stress at 10⁶–10⁹ s⁻¹ (not cold spray). Kill the viscosity idea if the
   increase at 6·10⁷ s⁻¹ is below about 50 MPa.
3. Keep the softening-off run at R/32 as the test for the stopping rule, with the narrower conclusion of note section 6.
4. Look for a 2D code with frictionless sliding and no spring; without one, Gemini's best survivor cannot start.
