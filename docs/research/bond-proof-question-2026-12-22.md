# Is a converged local bond possible? The question stated formally (2026-12-22)

Status: **working note by the modeller, for Peter; not a spec, no run.** Peter's request of 2026-12-22: state "is it
hopeless?" as a proof question. Numbers come from `scripts/bond_scale_check.py` unless a § is given (§ =
opencourant-verification.md). Marks: **PROVED** (short proof here), **LINEAR** (linear stability of a simplified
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

**Consequences:**
- If the mean error of q goes to zero, and q does not equal q* on a set of positive area, the bonded area converges.
  Singular values at an edge do no harm as long as they are integrable.
- **This corrects problem-formalism.md §2(c)**, which said that a pointwise threshold near a singular edge is
  mesh-dependent "by construction". It is not.
- Accuracy: if at most 2Mη of the area lies within η of the threshold, a mean error δ ≤ ε²/(8M) is enough. A
  uniform error up to ε/(2M) is also enough.
- **It does not rescue our present results.** Our surface-flow measure Σ W|Δu| is itself a mean error, and it does not
  shrink (§61, §76).

## 3. Five ways a proof of "no" could work

Each row is something a *direct* computation (one that resolves the fields) relies on. Proving that N1 or N2 fails for a
whole class ends direct computation for that class. N3–N5 are weaker: a failure there makes the result unreliable.

| # | Needed | If it fails | Where we stand |
|---|---|---|---|
| N1 | the model's equations are stable at short wavelengths | no method of any kind can converge | fails without rate dependence and conduction (section 4) |
| N2 | the shortest active length is affordable to resolve | converges in principle, not for us | fails for the adiabatic model; not shown to fail with conduction (section 4) |
| N3 | q is not flat at the threshold | the area flips with small errors | OPEN; §59's rim points sat at the threshold |
| N4 | the method's own errors vanish, and are small at affordable s | this method fails, others may not | OPEN; the spring error follows α·s (§64), and a limit is neither shown nor excluded (outside review 2.3) |
| N5 | feedback from the bond to the motion is stable | the result jumps between bonded and rebound | OPEN; expected close to the critical velocity |

## 4. The strongest argument we have, and where it stops

Thermal softening: beyond a plastic strain of about 0.37 our aluminium weakens as it shears (problem-formalism.md
§2(b)). Small disturbances then grow. The growth rate depends on what else the model contains.

**LINEAR** (homogeneous shear, frozen coefficients, P-HG-Al, rate 6·10⁷ s⁻¹, strain 0.5 / 1 / 2):

| Model | Fastest growth | Shortest strongly active wavelength | Verdict |
|---|---|---|---|
| no rate dependence, no conduction | grows without bound as the wavelength shrinks | none | N1 fails: no method can converge |
| **rate dependence, no conduction (our runs)** | 5 / 13 / 17 per ns | below 0.05–0.11 µm, down to the nm range | N1 holds; **N2 fails** (R/32 = 0.31 µm) |
| rate dependence and conduction | 0.06 / 0.06 / 0.05 per ns | about 0.6 µm; peak at 1.4–1.5 µm | N1 holds; about 2 s at R/32, borderline but reachable |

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
5. **Limits of the analysis:** one material, simple shear, no elasticity, no pressure. With conduction the growth rate is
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

**Why it is a weak lead all the same (inference):** conduction can only weaken thermal softening. Switching softening off
completely is the extreme case, and it left most of the drift. For the surface flow that was measured at R/16 only, not
as a refinement step.

## 5. Answer today

- **A proof that it is hopeless: no.** The strongest argument covers the adiabatic model only.
- **A proof that it is possible: also no.** Existence and uniqueness for 3D impact with contact and finite plasticity
  are, to the modeller's knowledge, open problems.
- **A universal "no" is probably false (reasoning, not proved).** A model with a physical length that we can resolve
  should be able to meet C1–C3. The harder question is whether such a model still describes the real bond, where the
  oxide film is nanometres thick. **No proof can answer that; only measurements can.**

So a proof is the most rigorous statement about *equations*. It says nothing about whether the equations are right.

## 6. Proposed stopping rule (for Peter to accept or change)

Stop bonding on the SPH host if either holds:
1. **Proof:** N1–N5 is shown to fail for every model that has a resolvable physical length, or
2. **Test:** a model that passes N1 and N2 on paper is run, and its mean surface-flow change still does not shrink from
   R/16 to R/32, with the spring's contribution separated. That needs a frozen spec first.

Until then the honest status is "not shown possible, not shown impossible".
