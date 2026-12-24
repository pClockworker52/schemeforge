# Triage of the bond-brief answers, 2026-12-22 (modeller)

Answers: [gemini-2026-12-22.md](gemini-2026-12-22.md) (sections 1–4) and [astra-2026-12-22.md](astra-2026-12-22.md) (sections
6–7). **Joint result and proposal: sections 8–9**; section 5 was written before Astra and is superseded.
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

## 5. What I would do (before Astra; superseded by section 9)

1. Wait for Astra before drafting any spec.
2. First check on paper: find measured aluminium flow stress at 10⁶–10⁹ s⁻¹ (not cold spray). Kill the viscosity idea if the
   increase at 6·10⁷ s⁻¹ is below about 50 MPa.
3. Keep the softening-off run at R/32 as the test for the stopping rule, with the narrower conclusion of note section 6.
4. Look for a 2D code with frictionless sliding and no spring; without one, Gemini's best survivor cannot start.

## 6. Astra: the routes

Blind check: one held-out paper is cited with its conclusion, no value; already exposed, logged under B4. The other sources are
**unchecked**, except that two abstracts match the claim made: Xiao & Belytschko (stress points and rank deficiency) and
Bigoni et al. 2018 (sliding interfaces).

| Route | Astra after pass 2 | Label | Why |
|---|---|---|---|
| A. contact impulse from the interior | downgraded | variant of the layer and interior measures (§42, §45) | says nothing about opening |
| B. oxide carried and expelled at the rim | suspended | untried (hunch CS-10 has an expulsion cost, no transport) | needs the drifting surface flow |
| C. distribution of unresolved contact states | suspended | untried | the mean itself is not converged |
| D. bonds as pairs of material points | "largely redundant" | **built** (bond points, §57–§59) | as Astra says |
| E. law for the moving contact edge | survives | **variant of CS-20; its key input was measured and fails**, section 7 | |
| F. layer with its own physical thickness | downgraded | closed route | as Gemini 1 |
| G. survival as crack growth | survives conditionally | untried (crack-front form named as an idea 2026-12-06) | opening at rebound is its input, section 7 |
| Stress points instead of the spring | **best survivor** | untried; proposed 2026-12-17, ranked low then | |
| Thin extruded cylinder as test bed | first step | **untried** (a 2D strip was proposed 2026-12-17) | section 9 |

## 7. Astra: checks against our record

**Its constructive law (bond where the contact edge has slowed below the sound speed over a distance ℓ, and enough energy
arrives).** The algebra is right: r > R V/c + ℓ/2. But it does not avoid the surface flow, as Astra claims:
- It uses the first-contact time T(X) of each substrate material point. **We measured exactly that, and it is not converged**
  (§61.12: 0.18 and 0.14 from R/16 to R/32), because the drifting flow carries the material to a different place first.
- Where the edge is *in space* does agree across meshes (§61.8). That form of the law is the switch radius of CS-20.
- At 600 m/s, R V/c is 0.11 R. The rings used to calibrate CS-20c sit 2 to 3.5 times farther out; CS-20 explains that by
  outward stretching, and the stretch does not converge (§49). The alternative is to fit ℓ (about 0.4 R), which is then a
  free number.
- Keep it away from CS-20c's sealed test.

**Its cheap survival test (compare the mean opening between meshes).** Computed from the committed rows
(`interface_kinematics_bins.csv`, γ 0.2, bins 0–18, bond off; **reported, post hoc, not judged**):

| After rebound starts | Mean opening B16 → B32 | Signed change | Mean absolute change |
|---|---|---|---|
| 5 ns | 0.015 → 0.031 µm | +0.016 µm (52 % of B32) | 0.016 µm |
| 10 ns | 0.143 → 0.140 µm | −0.004 µm (3 %) | 0.011 µm (8 %) |

Early on, the whole surface shifts the same way, so **no averaging over area can repair it**, and 0.016 µm is close to the
failure opening of 0.02 µm we used. Later the mean agrees. A stronger bond that fails later is therefore less exposed; a small
shift in the rebound time could explain part of the early gap (not checked).

**Its test for the spring.** Half of the kill condition is already answered: cases with equal α·s do agree, three times in 3D
(§64: 0.199 and 0.158; §77: 0.129; limit 0.25). New is the direct measure: how much work the spring does against the outward
flow. A spring can cost little energy and still hold the surface back.

**Its "most informative missing run", R/32 with the weaker spring,** is L32-2.5, stopped at Peter's request on 2026-12-22 at
0.35 D/V because the class was already fixed. An older relative (α 2 with low viscosity, pair contact) failed its energy
balance (§47); on the present contact, α 2.5 at R/16 is clean (1.0014).

**Its points on our argument** are all accepted, and the note is corrected: short spikes and maximum-type laws; growth is not
yet non-convergence; two particles per wave is only the sampling limit; softening off is not a strict bound on conduction;
elasticity does not rescue the softening model (checked, same growth).

## 8. Both together

| Question | Gemini | Astra |
|---|---|---|
| Can a theorem close it? | no | no |
| Main suspect | the spring | the spring; then the moving edge; softening third |
| New bond laws now? | not before the motion is trusted | suspend |
| Material length, conduction | out | low priority |
| Best survivor | drop the spring: 2D Eulerian or ALE | drop the spring: stress points |
| First test | 2D ladder in another code | thin slice in our own code |
| Odds: our present code / our code with a new integration / any 3D code | 10–15 % / – / 45–55 % | 5 % / 20 % / 35 % |
| Goals | averages; survival may be nonlocal | same, plus three separate fields: fresh contact, ever bonded, survived |

The odds are guesses, not measurements. The agreement carries less weight than it looks, because both read the same brief and
our diagnosis was in pass 2. Still, neither found a bond law that avoids the unconverged motion.

## 9. Proposal (nothing decided)

**Spec drafted the same day at Peter's request:** [../thin-slice-check-2026-12-22.md](../thin-slice-check-2026-12-22.md). It
replaces the figures below: three layers are enough, so R/64 costs about a third of the estimate here.

**Stop inventing bond laws for now, and settle the motion on a thin slice first:** a cylinder instead of a sphere, a few
particle layers thick, between two symmetry planes. Same solver, same contact, no bond.

- **Why:** the slice needs far fewer particles, so it reaches R/64, which 3D cannot. Estimate with 8 layers and our block
  size, scaled from B32 (1.24 million particles, 20.6 h):

| Slice | Particles | Time |
|---|---|---|
| R/16 | 0.025 million | minutes |
| R/32 | 0.10 million | about 2 h |
| R/64 | 0.40 million | about 13 h |
| R/128 | 1.6 million | over 100 h, not planned |

- **Runs:** R/16, R/32, R/64; two or three spring strengths; softening on and off.
- **Independent check:** the same slice on 2D quads (no Eulerian code needed), at a speed low enough for the quads to survive.
  This is the reference Gemini and the outside review ask for.
- **What it decides:** whether the surface flow has a limit at all, and whether the spring hides it. Still drifting at R/64 with
  the spring separated: strong reason to stop on this host. Settling: remove the spring (stress points), then go to 3D.
- **Limits:** a cylinder is not a sphere. A good slice does not prove the 3D case.
- **To check before a spec:** two parallel symmetry planes with TLSPH and the facet contact in one deck; plane-strain quads with
  our material card; how thin the slice may be.
- The 3D softening-off run at R/32 (11–21 h) waits for the slice. Stress points wait too, except the paper check of
  zero-energy modes.

## 10. Route 9, first check on paper (2026-12-23, asked by Peter: is this a material data gap?)

Two sources read in full text (neither on a blind list, no critical velocities used); the rest is abstracts or our own rows.

| Source | Pure aluminium | Our card (P-HG-Al), cold |
|---|---|---|
| Cai et al., arXiv 2210.14976, Fig. 6b (single crystal, micro-impact; read off the figure) | hardness about 0.27 GPa at 10⁻² s⁻¹, 0.4 at 10⁴, 0.8–1.7 at 10⁷; flat above 360 m/s | hardness/3 at the plateau (about 1.6 GPa) is about 530 MPa; card 433 / 503 MPa at strain 0.3 / 1 |
| Grunschel et al., OSTI 972425, Table 1 (pressure–shear, room temperature, 1.2·10⁶ s⁻¹) | peak shear stress 230 MPa, i.e. about 400 MPa equivalent | same range |
| HG2018b rebound (our rows, 550–650 m/s, 14 shots) | median e 0.069 (0.051–0.090) | 0.057–0.069 on R/32, no bond, not converged |

- **The gap is real, but it is in the rate dependence, not clearly in the level.** C = 0.001 gives +1.8 % at 6·10⁷ s⁻¹; measured hardness rises
  several-fold from quasi-static. The card reaches a similar strength through strain hardening instead.
- **No flow stress of pure aluminium was found above about 3·10⁷ s⁻¹**, where the contact edge works. An extrapolation is not data.
- **It cannot explain the 200 m/s gap of §78:** slice and quads use the same card.
- **More strength alone does not give a limit:** the slice with softening off has the same class (§78.14). Whether rate dependence smooths the flow is
  untried. Section 3's case against stands.
- Hardness/3 is a rule of thumb (INFERENCE); Cai et al. attribute part of the rise to dislocation density, not rate alone.
- **Status of the kill rule (section 5 item 2, below about 50 MPa):** not killed, not confirmed at our rates.

## 11. Second review, after the slice (§78) and the strength data (2026-12-23, asked by Peter)

Both answers re-read in full against the record. Sections 1, 6, 8 and 9 are the state before §78. Odds are judgement, not measurement.

| Route (G Gemini, A Astra) | Then | Now | What changed it |
|---|---|---|---|
| Remove the spring: stress points (A), other solver (G8) | best survivor | **down** | weakening the spring moves away from the quads at 200 m/s. Not refuted: stress points also change the integration, which a weaker spring does not test |
| Independent spring-free 2D reference (G) | not possible as proposed | **partly done** with quads | it converges at 200 m/s only (0.038); 0.110 at 300, collapse on R/128 at 400 |
| Moving edge as a hard limit (A, second suspect) | open | **up** | two different methods both get worse with speed |
| High-rate resistance (G9) | undersold | **up, untested** | the gap in the card is real (section 10); it acts directly on steep velocity differences |
| Friction before bonding (G3) | untried | **up, untested** | frictionless sliding leaves the edge without shear resistance; also named by the outside review |
| Thin layer model fed from depth (G2, G6) | input failed | **slightly up** | the *displacement* at 1.5–4 µm depth hardly depends on the spring (1–4 % on R/32 below 2 µm) and changes 2–7 % from R/32 to R/64 (softening off). Plastic work and slip history there did not converge (driver check 6.2). Its inner law still needs G9 and G3 |
| Moving-edge law (A-E) | variant of CS-20 | unchanged | its first-contact time per material point does not converge (§61) |
| Crack growth for survival (A-G) | conditional | unchanged | needs the opening at rebound |
| Bond as material pairs (A-D) | built | unchanged | |
| Oxide transport (A-B), state distributions (A-C) | suspended | unchanged | need the surface flow |
| Interior impulse (A-A), material length (G1, A-F), oxide by stretch (G5), phase field (G7), shock radius (G4) | closed or variant | unchanged | |

**Astra's kill rule for the spring explanation** (drift persists while the projected spring resistance is negligible, *and* equal α·s cases
disagree): the second half is met (C 0.47 / 0.67), the first is not (spring power still 0.19–0.52 of plastic power on R/32, softening off).
**Astra's stopping result** needs two verified methods that agree on a fine reduced impact. We have two that disagree.

**The question the answers now point to:** does the *problem* have a well-behaved edge flow at all with frictionless contact and almost no rate
resistance? Neither the spring nor our code has to be involved to ask it.

*(Later the same day: draft spec in [../friction-rate-check-2026-12-23.md](../friction-rate-check-2026-12-23.md). "Need no build" below is wrong for
friction: the solver's 2D friction routine is faulty and needs a small repair, see section 1 there.)*

**Proposal (nothing decided, no spec): ask it on the 2D quads.** They have no spring of this kind, need no build, and take at most about 26 min
per run on R/128 (rows of §78).
- **Cases:** as now; with friction; with strong rate resistance (level held at the average rate); both. Speeds 200–600 m/s, R/32–R/128.
- **Also read:** the depth profile of the existing 200 m/s runs (the open first step of the diagnosis).
- **If a case converges where today's does not:** the missing physics is the lead; next the same on the slice.
- **If none does, even with bracketing values:** the edge flow does not settle on a second method either. That is a reason to stop resolving the
  bond directly with any of our methods, not only SPH.
- **It does not explain** the 44–74 % gap at 200 m/s; code and quads share all physics there.
- **To check before a spec:** friction on the quads' TYPE5 contact, how to give a rate law stronger than JC's logarithm, whether the R/128
  collapse is the element or the flow, sources for both values.
- **Odds:** some case converges at 400 m/s or above, 35 %; that this ends in a converged local bond, about 10 %.

## 12. After the 2D check (§79, 2026-12-23)

- **Friction before bonding (G3): down.** Full sticking does not make the edge flow settle at 300 or 400 m/s. It may still matter for other reasons.
- **High-rate resistance (G9): up, still open.** With D = 10⁷ s⁻¹ flow, stretch and slip hardly depend on the mesh, but the flow is a quarter to a third of today's.
- **Moving edge as a hard limit (A):** the failure of today's model is confirmed as a matter of speed on the quads; a rate term removes it at 300 and 400 m/s at a smaller flow.
- Details and the post-hoc comparison: ../friction-rate-check-2026-12-23.md, Result.

## 13. After the rate speed check (§80, 2026-12-23)

- **High-rate resistance (G9): the first addition with which flow, stretch and slip settle at 600 and 800 m/s,** on quads, softening off, with a law that grows beyond the data. Capped where
  the data stop it fails. It now depends on evidence for the strength at 3·10⁷ to 1.4·10⁸ s⁻¹.

## 14. After the heat check (§81, 2026-12-24)

- **High-rate resistance (G9): survives heat** at 600 and 800 m/s on quads, even when heat weakens the rate part too. Largest temperature 733 K, no melting.
- **Left open:** the particle code (frozen check, §82), then the evidence for the strength (before any comparison with experiments), a sphere, a bond.

## 15. After the particle-code rate check (§82, 2026-12-24)

- **High-rate resistance (G9): carried over to our particle code.** On the thin slice it settles on the quads' edge flow at 600 and 800 m/s, and the hourglass spring no longer decides.
- **Left open:** heat on the slice, a sphere, the bond itself, the evidence for the strength.

## 16. After the particle-code heat check (§83, 2026-12-24)

- **High-rate resistance (G9) with heat: holds in the particle code too,** on the thin slice at 600 and 800 m/s.
- **New weakness for a bond:** temperature and plastic strain of the outermost particle layer are too high. A bond rule must not read them there.
- **Left open:** a sphere, the bond itself, the evidence for the strength.
