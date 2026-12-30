# Is a converged local bond possible? The question stated formally (2026-12-22)

Status: **working note by the modeller, for Peter; not a spec, no run.** Peter's request of 2026-12-22: state "is it
hopeless?" as a proof question. Numbers come from `scripts/bond_scale_check.py` unless a § is given (§ =
opencourant-verification.md). **Audited the same day against the full record (Peter's request); what the first version
missed is in section 7.** Marks: **PROVED** (short proof here), **LINEAR** (linear stability of a simplified
sub-problem), **OPEN**.

## 1. The question

**Setting.** Γ is the contact surface in reference coordinates and |·| is area. The bond field b(X) is 1 where the
bodies are still joined after rebound and 0 elsewhere. A *model* M is a set of continuum equations plus a bond law.
A *method* gives an approximation b_s at spacing s.

**Converged local bond**, for a tolerance ε. All five must hold:

| # | Condition | In plain words |
|---|---|---|
| C1 | there is a b* with \|{b_s ≠ b*}\| / \|contact\| → 0 as s → 0, and ≤ ε at an affordable s | the bonded patch stops changing with the mesh |
| C2 | b* does not depend on numerical choices (hourglass α, lattice, skin) | nothing non-physical decides the bond |
| C3 | b(X) depends only on the history of the fields within a physical distance ℓ_b of X, where ℓ_b does not depend on s | the bond is local |
| C4 | b* = 0 at some speed; at some higher speed the bonded and unbonded parts of the contact both have positive area | there is a critical velocity and an unbonded part |
| C5 | three-dimensional, both bodies deformable, and the result can be the next target | usable for build-up |

C4 is needed: "everything that touches is bonded" converges already (§59, contact-only activation) and says nothing.

**Affordable:** about R/32 for the quarter model (12–14 GiB, 11–21 h). R/64 needs about 100 GB (solver-facts).

> **Question Q.** Is there a model, a local bond law and a method that satisfy C1–C5?
>
> **To stop, prove "no".** That means showing it for *every* member of a stated class. **To continue, one example is
> enough.**

## 2. A useful fact: point values need not converge

**Lemma (PROVED).** Let the bond switch on where a local quantity q exceeds a threshold q*, with no feedback on the
motion. Let q_s be the computed quantity, and let areas be fractions of the contact. For every η > 0

    |{b_s ≠ b}|  ≤  |{ |q − q*| ≤ η }|  +  (1/η) ∫ |q_s − q| dA.

*Proof.* If b_s ≠ b at X, then q and q_s lie on different sides of q*. So either |q − q*| ≤ η, or |q_s − q| > η. The
area of the second set is at most ∫|q_s − q| dA / η (Markov). ∎

**Relatives in our own record.** The lesson behind it is not new here: "judge finite quantities, not point values at a
singular edge" (length-scale-note section 13, DECISIONS 2026-11-24), and §60 already says that a bonded area cannot
converge where the demand sits at the threshold. The lemma only adds the exact condition.

**Consequences:**
- If the mean error of q goes to zero, and q does not equal q* on a set of positive area, the bonded area converges.
  Singular values at an edge do no harm as long as they are integrable.
- **This corrects problem-formalism.md §2(c)**, which said that a pointwise threshold near a singular edge is
  mesh-dependent "by construction". It is not.
- Accuracy: if at most 2Mη of the area lies within η of the threshold, a mean error δ ≤ ε²/(8M) is enough. A
  uniform error up to ε/(2M) is also enough.
- **The mean error meant here is on the surface.** Convergence in the bulk does not give it: a surface value of a gradient
  can fail to converge although the volume mean does (point raised by Gemini, 2026-12-22; correct).
- **For a law that keeps the largest value ever reached** (as ours do), q is that maximum. A small error averaged over time is
  then not enough: a short spike can switch the bond on. The error of the maximum itself has to shrink (Astra, 2026-12-22;
  correct).
- **It says nothing once the bond acts back on the motion** (N5). Gemini names the case that matters: a small error at the
  rim can start an unzipping crack on rebound.
- **It does not rescue our present results.** Our surface-flow measure Σ W|Δu| is itself a mean error, and it does not
  shrink (§61, §76).

## 3. Five ways a proof of "no" could work

Each row is something a *direct* computation (one that resolves the fields) relies on. Proving that N1 or N2 fails for a
whole class ends direct computation for that class. N3–N5 are weaker: a failure there makes the result unreliable.

| # | Needed | If it fails | Where we stand |
|---|---|---|---|
| N1 | the model's equations are stable at short wavelengths | no method of any kind can converge | fails with softening but without rate dependence and conduction; **holds with softening off** (section 4) |
| N2 | the shortest active length is affordable to resolve | converges in principle, not for us | fails for the adiabatic softening model; not shown to fail with conduction; no such length with softening off (section 4) |
| N3 | q is not flat at the threshold | the area flips with small errors | fails for the one law we diagnosed: the R/16 rim sits at the failure opening δ_c (§59, §60); OPEN for others |
| N4 | the method's own errors vanish, and are small at affordable s | this method fails, others may not | OPEN; the spring error follows α·s (§64), and a limit is neither shown nor excluded (outside review 2.3) |
| N5 | feedback from the bond to the motion is stable | the result jumps between bonded and rebound | OPEN; expected close to the critical velocity. Raised before as bistability (brainstorm 2026-11-18, #5 and #9), which led to CS-22, CS-22b and CS-23: the bond response dR did not converge (§30, §31, §39) |

## 4. The strongest argument we have, and where it stops

Thermal softening: beyond a plastic strain of about 0.37 our aluminium weakens as it shears (problem-formalism.md
§2(b)). Small disturbances then grow. The growth rate depends on what else the model contains.

**Read this first: our own runs lean against this mechanism as the cause of the drift.** The band check found no shear band
that narrows with the spacing on TLSPH (§41), and softening off left most of the drift (§48, §63). problem-formalism.md
§5(i) already says that thermal localisation is not the main driver. So this section is about what the *equations* allow,
not a diagnosis of our runs.

**LINEAR** (homogeneous shear, frozen coefficients, P-HG-Al, rate 6·10⁷ s⁻¹, strain 0.5 / 1 / 2):

| Model | Fastest growth | Shortest strongly active wavelength | Verdict |
|---|---|---|---|
| no rate dependence, no conduction | grows without bound as the wavelength shrinks | none | N1 fails: no method can converge |
| **rate dependence, no conduction (our runs)** | 5 / 13 / 17 per ns | below 0.05–0.11 µm, down to the nm range | N1 holds; **N2 fails** (R/32 = 0.31 µm) |
| rate dependence and conduction | 0.06 / 0.06 / 0.05 per ns | about 0.6 µm; peak at 1.4–1.5 µm | N1 holds; about 2 s at R/32: only the sampling limit, so not really resolved |
| **softening off** (the model of §48) | none: every disturbance is neutral or decays | none | N1 and N2 hold without conduction and without any added length |

At a local rate of 10⁹ s⁻¹ (assumed for the edge) the conductive growth stays at 0.06–0.07 per ns, but the strongly active range
reaches down to 0.14 µm, below our finest spacing.

**What this supports:** with softening on and conduction off, as in all our TLSPH impact runs, fully resolved local fields
are out of reach at our resolution for any method that resolves them directly. In that sense the present model is a dead
end.

**Where it stops:**
1. **Conduction blocks the proof** (it is not a cure; section 4a). Growth falls to about 0.06 per ns, so a disturbance grows only about 4-fold over the 23 ns contact. A proof
   for all of SPH therefore cannot come from softening.
2. **Softening is not our main error today.** Switching it off moved the surface flow by only about 0.2 of a refinement
   step (§63). The spring moves it by more than one.
3. **Conduction is not a new lead (corrected 2026-12-22 after Peter's challenge); see section 4a.**
4. **Averages may still converge.** Unresolved bands do not prove that a mean over a physical distance fails, and by section 2
   a mean error is what counts.
5. **The moving contact edge is not in it.** Simple shear has no edge. Frictionless squeezing past a moving edge can make steep
   surface gradients without any softening (Gemini 2026-12-22; our own length-scale-note section 13 (B) says the same). So
   "N1 and N2 hold" for softening off means in simple shear only.
6. **Elasticity does not change the result** (Astra 2026-12-22, checked with our numbers: 5.24 / 12.74 / 17.05 per ns with and
   without it; softening off still shows no growth).
7. **Growth is not yet non-convergence** (Astra; correct). It also takes disturbances that feed the growth and reach the surface
   flow. So the verdict on the adiabatic model is a risk we cannot resolve, not a proof that it fails.
8. **Limits of the analysis:** one material, simple shear, no pressure. With conduction the growth rate is
   about as slow as the base flow itself, so frozen coefficients are only a rough guide there.

## 4a. What we already knew about heat conduction

The mechanism in section 4 is a **rediscovery**, in the literature and in this project. It is the hunch CS-13 of 2026-11-04,
and `coldspray-literature-interface.md` Q2 already lists the published stability analyses. Only the numbers for our
aluminium card are added here.

| When | What | Result |
|---|---|---|
| 2026-11-05, CS-13 (§11) | conduction on 2D quads | not testable: OpenCourant has none there |
| 2026-11-05, CS-13b (§12) | conductive bricks with an SPH particle | not runnable; conduction in ordinary SPH alone missed its 2 % limit (2.5 %) |
| 2026-11-05, CS-13c (§13) | bricks on bricks, conduction on against off, R/16 to R/48 | **refuted**: the edge fails earlier with refinement either way; the twins agree within 3.5 % |
| 2026-11-24 (§41) | does the shear band narrow with the mesh on TLSPH? | not at the resolved scale (verdict intermediate); the drift sits in the outermost layer |
| 2026-12-01 (§48) | softening off on TLSPH, R/8 to R/32 | mixed: the last step of e(off) stays at 0.80 of the baseline in absolute terms; relative to e(off) it falls from 0.137 to 0.079 |
| 2026-12-14 (§63) | softening off, surface flow, R/16 | 0.23 of a refinement step, "partial"; whether to pursue conduction was left to Peter |
| 2026-12-14 and 2026-12-17 | outside reviews | Gemini proposed it both times (17 Dec: 35 % alone); Astra gave it low odds |
| published (Ge 2026, Eulerian copper) | heat diffusion on, three meshes | runs called "almost identical" across meshes at 590 m/s, but peak strain still rises at every speed, with unrealistic melting at 1058 m/s |

**What is still untested:** conduction in our TLSPH code. CS-13c also stopped at mesh failure, within the first few ns, so
it never covered the whole contact.

**Why it is a weak lead all the same (inference):** conduction mainly weakens thermal softening. Switching softening off
completely is close to the extreme case (not a strict bound, since conduction also moves heat; Astra), and it left most of the drift. For the surface flow that was measured at R/16 only, not
as a refinement step.

## 5. Answer today

- **A proof that it is hopeless: no.** The strongest argument covers the adiabatic model only.
- **A proof that it is possible: also no.** Existence and uniqueness for 3D impact with contact and finite plasticity
  are, to the modeller's knowledge, open problems.
- **A universal "no" is probably false (reasoning, not proved).** A hardening model without softening has no unstable
  short waves at all, so nothing in section 4 forbids a converged result for it. The harder question is whether such a
  model still describes the real bond, where the oxide film is nanometres thick. **No proof can answer that; only
  measurements can.**
- **A model with a physical length is not the easy way out** that the first version of this note suggested. Section 5a.

## 5a. What we already knew about a physical length

Peter stopped this route on 2026-11-24 and closed it on 2026-12-02. The first version of this note rested on it without
saying so.

| When | What | Result |
|---|---|---|
| 2026-11-24 (§40) | does OpenCourant offer a material length? | no: `/NONLOCAL/MAT` acts on damage only and is ignored on quads and TLSPH; a build costs 7–8 task sessions on TLSPH |
| 2026-11-24 (§41) | does a band narrow with the mesh, as a missing length would imply? | no band narrows; verdict intermediate |
| 2026-12-02 (§48) | softening off, the most that a length against softening could achieve | most of the drift stays; Peter closed the route |

**The dilemma of the length (INFERENCE; uses second-hand band and grain sizes, length-scale-note section 11):**
- A length of one grain (about 2 µm) can be resolved at R/32, but the band it makes is several times wider, about the
  particle radius. It would smear the ring, which C4 needs.
- A length that gives the real band width would need a spacing near R/400, far beyond C1's "affordable".

So for models that rely on such a length, C1 and C4 pull against each other. This is the nearest thing to a "no" we have
for that class, but it is a scaling estimate for one form of the model, not a proof. **Not tested:** a length that smooths
only the strain spike in the outermost particle layer.

**Do the reasons for closing still hold (Peter's question, 2026-12-22)?** Mostly. Softening off is the upper bound of what a
length against softening can achieve, and most of the drift stayed. The weak spot: that was measured on rebound and energy,
on the older pair contact, never on the surface flow at R/32, which the converged-bond target depends on. So the length
itself is not worth retrying now. The softening-off run at R/32 (section 6) comes first: if the flow still drifts with the
spring separated, the closure holds; if it settles, reopening is justified.

So a proof is the most rigorous statement about *equations*. It says nothing about whether the equations are right.

## 6. Proposed stopping rule (for Peter to accept or change)

Stop bonding on the SPH host if either holds:
1. **Proof:** for every model that passes N1 and N2 at a length we can resolve, one of N3–N5 or C2–C5 is shown to fail, or
2. **Test:** a model that passes N1 and N2 on paper is run, and its mean surface-flow change still does not shrink from
   R/16 to R/32, with the spring's contribution separated. That needs a frozen spec first.

**The test in 2 is half done, and was proposed before.** The softening-off model passes N1 and N2.
- **Done:** §48 ran it at R/8, R/16 and R/32 on the older contact. The rebound settles better (last step 0.079 of its value,
  against 0.137 with softening), but the substrate energy does not (0.047 against 0.057). §63 read the surface flow at
  R/16 only.
- **Missing:** the surface flow at R/32 with softening off. The §48 files were deleted on 2026-12-02, so it needs new runs,
  about 11–21 h for R/32.
- **A cheaper version (2026-12-22, from Astra):** the same test on a thin slice of a cylinder, which reaches R/64. See
  scout/bond-triage-2026-12-22.md section 9. It would come first; the 3D run at R/32 only if the slice looks good.
- **Proposed already on 2026-12-17:** Astra ("repeat the softening-off experiment at R/32") and Gemini (softening off with a
  weaker spring, "a well-posed hardening model must saturate"). We filed both and did not take them up.
- **What it would decide:** if the flow still drifts there once the spring's contribution is separated, this host does not
  converge at a spacing we can afford even without softening, which is reason 2 to stop on it. **Corrected 2026-12-22 (after
  Gemini):** it would *not* show that the particle code is at fault. The edge flow itself could still be sharpening, and only
  an independent reference can tell the two apart. If the flow settles, the particle code can converge and the missing piece
  is the material model.

**Result of the slice (2026-12-23, §78):** "not only the spring". A weaker spring makes the surface flow worse against an independent
mesh at 200 m/s, and the excess sits in the top three to four particle layers. The test in 2 therefore did not end in "keeps
growing", but its premise failed: separating the spring does not leave a flow that settles. The 3D run at R/32 is not worth its cost now.

Until then the honest status is "not shown possible, not shown impossible".

## 7. Audit of 2026-12-22: what the first version missed

Peter asked for a check against the full record. Beyond heat conduction (section 4a):

| Missed | Already in the record | Changed |
|---|---|---|
| a resolvable physical length as the way out | stopped 2026-11-24, closed 2026-12-02 (§40, §41, §48) | sections 5, 5a, 6 |
| softening instability as "the strongest argument" | our runs lean against it as the cause (§41, §48, formalism §5(i)); length-scale-note §13 already criticised using it untested | section 4 opening |
| softening off as a model that passes N1 and N2, and its R/32 test | run in §48 without reading the surface flow; proposed by both outside models on 2026-12-17 | sections 3, 4, 6 |
| "judge averages, not points" | length-scale-note §13, DECISIONS 2026-11-24, §60 | section 2 |
| feedback between bond and motion | brainstorm #5 and #9, CS-22 to CS-23 | N5 |

**Holds after the audit:** the lemma and its proof, conditions C1–C5, the correction of problem-formalism.md §2(c), and the
answer "not shown possible, not shown impossible".

## 8. Where we stand, 2026-12-30 (assessment asked for by Peter, after §90; no new run)

| Condition | Slice (R/64) | Sphere (R/32 at most) |
|---|---|---|
| C1 stops changing with the mesh | borderline: last step 0.064 (§87), 0.075 (§88), 0.106 (§90), limit 0.10; total strength +4 % (§90) | not shown |
| C2 no numerical choice decides | met for the gradual strength on R/64 (0.067), not on R/32 (0.138) | failed on R/16 (0.505), R/32 not run |
| C3 local | yes | yes |
| C4 a speed below which nothing bonds; bonded and unbonded part above | second half yes; first half never tested with a stretch rule (all at 600 m/s) | not tested |
| C5 3D, usable as the next target | no (slice) | not reached |

**Main cause: the stretch at the surface is not accurate enough.** On §90's R/64 map (mean stretch 0.106, mean strength 0.56 over 0.85 R) a map step of 0.10 allows a mean stretch error of 0.0056, about **5 %**. Measured:

| Stretch against the independent 2D mesh, no bond, 600 m/s | R/16 | R/32 | R/64 |
|---|---|---|---|
| Slice (§82 / §83) | | | 0.045 / 0.056 |
| **Sphere (§84.7)** | 0.511 | **0.259** | about 100 GB, does not fit |

- So the slice sits at the edge of what is needed on R/64, which is why three checks ended close to the limit. The sphere is five times too inaccurate. **These numbers were known since 2026-12-25; the modeller did not do this sum before drafting the bond checks.**
- **The error sits in the outermost layer.** Sphere, R/32: temperature rise 0.43 to 0.48 off in the first layer, 0.02 to 0.05 in the second; plastic strain 0.18 to 0.21 against 0.03 to 0.04. Force, indentation and rebound are within 1 to 2 %.
- **Consequence for finer particles near the contact:** if the sphere's gap halves again, local R/64 gives about 0.13, not 0.05. Needed, but by this estimate not enough for a 10 % map; R/128 or a better surface layer would be. Extrapolated, not run.
- **Second cause: no reference with a bond.** The 2D mesh has only been run without one. So far a bonded result is compared only with itself on other meshes.
- **Third: the hold is not settled.** Gradual strength: R/16 torn, R/32 keeps 20 % (§90) or 69 % (modeller's trial), R/64 not run.
- **Not a cause, but a price:** the flow settles only with a strength law that keeps growing beyond the measured rates (§80). With the capped law even the 2D mesh does not settle at 600 m/s. The bond numbers are assumed as well.
