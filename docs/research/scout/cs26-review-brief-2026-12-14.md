# Review brief: an opening-only bond law for simulated cold-spray particle impact (2026-12-14)

Blind check by the modeller before sending:
- no held-out paper, DOI or measured value is named;
- no ring-rule or unbonded-centre prediction is included;
- the text below is self-contained.

Send everything between the lines unchanged to each reviewer, and file each answer verbatim as
`docs/research/scout/<model>-2026-12-14.md`.

---

You are reviewing a pre-registered test before it is frozen. Be critical. I want flaws found now, not reassurance.
Please answer the numbered questions at the end, each briefly and concretely. Say where you are unsure.

**Context.** We simulate a single micro-particle (aluminium, radius 10 µm, 600 m/s) hitting a flat aluminium
substrate.
- **Solver:** an explicit Total-Lagrangian SPH code (Johnson–Cook plasticity, Grüneisen equation of state,
  adiabatic, no heat conduction).
- **Contact:** a "facet" interface, meaning triangulated surface skins on both bodies with exact polygon-overlap
  contact. It is frictionless when pressed, with a penalty stiffness proportional to 1/spacing.
- **Bonding:** a cohesive point law. Material points on the substrate skin bond when in contact after a fixed
  switch-on time, then follow a bilinear traction–separation law. Peak traction σ_B equals the local flow stress.
  Damage reaches 1 at a critical opening δ_c.
- **δ_c values:** 3×, 10× and 30× a nominal 31 nm, i.e. 94, 313 and 938 nm. These are numerical choices, not
  calibrated.

**What we found so far** (each is a convergence check on meshes R/16 and R/32 and on two particle lattices: a regular
one and one with surface particles randomly jittered):
1. **The contact history converges, and so does the area that ever bonds** (lattice difference 0.1 %, mesh 2 %).
2. **The bonded area at the end does not converge with the original law,** in which the opening is
   √(g² + |δ_t|²) and tangential offset counts toward damage, including slip accumulated while pressed shut:
   - every bond fails at R/8, a rim annulus fails at R/16, and nothing fails at R/32;
   - the R/16 rim fails in tangential opening (|δ_t| ≈ 0.97 δ_c, normal gap ≈ 0.23 δ_c) after rebound onset;
   - the rim sits at the threshold, so small field differences flip points.
3. **Without any bond, the relative tangential slip between the two surfaces does not converge.** The ε measures
   below are weighted relative differences of radial-bin means:
   - the offset since first contact differs by ε ≈ 1.2 between R/16 and R/32, and the slip path length by ε ≈ 0.3;
   - the cause is on the substrate side: its surface material is carried radially outward about 0.1 R more per
     refinement, while the particle surface's motion barely changes (≤ 0.03 R);
   - the contact edge position and the separation times do converge;
   - an earlier, independent 2D finite-element attempt also found slip histories non-convergent.
4. **The rebound coefficient has an unexplained mesh drift of about 8 %** without any bond.

**The hypothesis (CS-26).** Use an opening-only bond law:
- traction and damage come from the normal gap alone, g⁺ = max(g, 0);
- there is no tangential bond traction, and tangential motion is neither stored nor counted;
- activation and the bilinear form are otherwise unchanged.

The physical motivation:
- **(a)** During bonding the interface undergoes adiabatic shear instability, so its shear strength collapses and
  slip meets little resistance and does not break the bond.
- **(b)** The bond is a metallurgical, material bond, and interface cracks are usually tougher in shear than in
  opening (G_IIc > G_Ic), so the rebound's normal opening is what tears it.

**Known simplification:** the hot layer cools within nanoseconds and regains shear strength, so during the rebound
the interface can carry shear (we saw a radial shear mismatch then). The law ignores this.

**The test:**
1. **Coupon checks first:**
   - a pure pull dissipates G_c A₀;
   - a pure slide gives zero force and damage;
   - with the key off, the code is unchanged.
2. **R/16, both lattices,** at all three δ_c.
3. **A δ_c is "determinable"** if 5–95 % of the ever-bonded area fails at R/16.
4. **R/32, both lattices,** for one determinable δ_c (A_end/A_ever closest to 0.5), only if the lattices already
   agree at R/16.

**Judged quantity:** per 0.05 R radial bin, the mean of min(κ_end, δ_c)/δ_c. κ is the largest normal opening, censored
at failure. We judge this continuous field rather than the bonded area, because a threshold amplifies small
differences.

**Rules:**
- **Supported:** ε ≤ 0.05 between lattices and between meshes at the chosen δ_c.
- **Refuted:** every determinable δ_c has ε > 0.10 between lattices, or the chosen δ_c has ε > 0.10 between meshes.
- **Inconclusive:** otherwise.

**Our predictions:** supported 0.25; lattice agreement 0.55; mesh agreement 0.35; if bonds fail, the centre fails
first 0.6.

**This was chosen after the results above were seen,** and the opening-only class is exactly the law class this
solver can still judge (because slip does not converge). We are aware this could be motivated reasoning.

**Questions:**
1. **Physics:** is "slip is free during bonding, and the bond breaks in opening" defensible for metallic particle
   impact at strain rates of 10⁸–10⁹ /s and times of tens of ns? What is the strongest argument against it? Is
   ignoring shear during the rebound fatal, or a reasonable first approximation?
2. **Prior art:** which published cohesive-zone or bonding models for cold spray, explosive welding or impact
   welding already use opening-only or strongly mode-dependent interface failure? Name the closest one or two, with
   the reference as precisely as you can. Say if you are unsure a reference exists.
3. **The test:**
   - Can it pass for the wrong reason, or trivially (for example, the opening field converging because it mostly
     tracks the converged contact history, or because of the censoring at δ_c)?
   - Can it fail for a reason unrelated to the law (the rebound drift)?
   - What would you change in the judged quantity or the rules, before freezing?
4. **The solver finding:** a substrate surface layer whose outward flow grows with refinement while the particle's
   does not. What are the likely numerical causes in TLSPH (surface-layer volumes, extrapolated surface skins,
   hourglass control, lack of an intrinsic length scale), and how would you diagnose it cheaply?
5. **Alternatives:** is there a better next step than this test, given that slip-based laws cannot be judged on this
   solver?

---
