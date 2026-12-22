# Bond brief: a converged local bond in 3D (2026-12-22; draft for Peter)

Two prompts for Gemini and Astra, in the two-pass form of `host-brief-2026-12-17.md`:
1. Paste **PASS 1** into a fresh conversation (memory off, if the tool has it) and wait for the answer.
2. Paste **PASS 2** into the same conversation.
3. Save both answers verbatim as `docs/research/scout/<model>-2026-12-22.md`. The modeller checks them against
   `multi-particle-tried.md`, and checks each source before we act on it.

**Anchoring:** pass 1 states the physics, the target and the limits. It says that a direct attempt failed, but not which
solver we use, what we suspect or what we tried. Pass 2 hands over all of that, with our impossibility argument to attack.

**Blind check:** no cold-spray paper, author, DOI or measured value is named. The ring pattern is described
qualitatively, as in the 2026-12-02 brief. No ring-radius rule is mentioned (CS-20c is sealed).

## PASS 1 — paste everything between the two lines below

---

I am looking for new ways into a hard problem at the border of mechanics, numerics and materials physics. Ideas from
outside those fields are welcome. Be critical and concrete. If you think the goal is impossible, say so and argue it.

**The physical problem**
- A metal sphere (10–30 µm across) hits a flat metal surface at several hundred m/s. Below a critical speed it bounces
  off; above it, it stays bonded. The contact lasts some tens of nanoseconds.
- Both bodies deform strongly and plastically (local strains above 1). They heat by plastic work and soften as they
  heat.
- Both surfaces carry a brittle oxide film a few nanometres thick. Clean metal must meet clean metal to bond.
- After the impact the bonded area is typically a ring: the centre of the contact stays unbonded. Near the contact edge,
  material is squeezed outwards at high speed.
- On rebound the interface is pulled in tension. Part of the bond may tear, or all of it.

**The goal: a bond that is computed locally and has converged**
1. The bonded patch stops changing as the resolution is refined.
2. It does not depend on numerical parameters or on the arrangement of the grid or particles.
3. Whether a point bonds depends on what happens near that point, over a physical distance and not a grid distance.
4. It is not trivial: there is a critical speed, and above it part of the contact stays unbonded.
5. It works in three dimensions with both bodies deformable, because later many particles will land on each other and
   build up a deposit.

**The limits**
- One modeller, one workstation. The finest affordable 3D resolution is about 1/32 of the particle radius (0.3 µm for
  a 10 µm radius), at 10–20 hours per impact. We can change the code or use another one.
- Published literature is our only data. We have no laboratory.

**What we already know:** the direct attempt (simulate the impact in 3D and let points bond when local conditions pass a
threshold) has not given a bonded patch that is independent of the resolution. I will give you the details after your
first answer, so that they do not steer it.

**Questions**
1. **The core difficulty.** In your own words, what makes this hard? Which parts are physics, which are mathematics, and
   which are only numerics?
2. **Ideas.** Give 6–8 routes to the goal that differ in principle, not in detail. At least three must come from outside
   computational solid mechanics, and at least one must change *what the unknown is* instead of how it is computed. For
   each:
   - the idea in two sentences, and the field it comes from;
   - why it could avoid the difficulty you named;
   - its closest published relative;
   - the cheapest test that would kill it, ideally days of work and not a full 3D impact;
   - your odds that it reaches the goal, and the main risk.
3. **Is it impossible?** Give the strongest argument that no method can reach goals 1–5 within the limits, then the
   strongest argument against it. Which one do you believe, and what would settle it?
4. **The question behind the question.** Is any of the five goals badly posed? If so, what should replace it?

**Rules**
- Mark each claim **[source]** (with reference and link), **[inference]** or **[guess]**. Say if you are unsure that a
  reference exists.
- Do not call anything novel; name the closest relative.
- Do not quote measured values (critical speeds, bonded radii, rebound speeds, bond strengths) from specific papers. We
  keep some papers unread as a test set. Naming the kind of measurement is fine.
- At most about 1800 words.

---

## PASS 2 — paste into the same conversation after its pass-1 answer, everything between the two lines below

---

Thank you. Here is what I held back: what we did, what happened, and our own argument about impossibility. Same rules as
before, at most about 1500 words.

**What we use.** An explicit 3D Total-Lagrangian SPH code: particles carry stress, neighbours are fixed in the reference
configuration, and a penalty "hourglass" spring with Young's modulus suppresses zero-energy modes. Aluminium on
aluminium, 600 m/s, radius 10 µm. Johnson–Cook plasticity with thermal softening, **no heat conduction**. Contact
between triangulated surfaces with exact overlap, frictionless.

**What converges:** contact radius over time, contact timing, peak force, energy balance, elastic impact against Hertz.
The area that ever touches also converges.

**What does not:** the outward flow of the substrate surface under the particle (it grows by about a third from R/16 to
R/32), slip and opening between the surfaces, and which bonds survive the rebound.

**What we tried**

| Approach | Outcome |
|---|---|
| 2D axisymmetric finite elements | mesh collapses at the contact edge, earlier when refined |
| Ordinary (updated) SPH with a cohesive bond | fails basic contact and bond tests |
| Heat conduction, tested on 3D bricks against a twin without it | refuted: the edge degrades with refinement either way; the runs stopped within a few ns |
| Thermal softening switched off completely in the particle code | most of the drift stays, so conduction, which can only weaken softening, is a weak lead for us |
| Bonding by thresholds on surface stretch and pressure | bonds the centre first; no threshold gives a ring |
| Non-local or averaged drivers (plastic work near the edge, pressure times slip, averaged stretch) | none converges |
| Cohesive laws of several strengths, with and without sticking | bond survival depends on the resolution |
| Bond law that reads only the normal opening | the opening itself does not converge |
| Differences between paired runs (bond on and off, target soft and hard) | errors do not cancel reliably |
| Other hourglass forms (yield-stress based, viscous) | the surface layer becomes disordered |
| Weaker spring at fixed spacing | the flow keeps growing, then our disorder limit stops the series |
| Three different treatments of the free surface | each shifts the flow; none reduces the change per refinement |
| Rebound-energy model with measured rebound and a fixed contact radius | predicts bonding below a speed, not above |

Never run by us: material point method, Eulerian or ALE codes, peridynamics, stress points, interface friction, and an
impact with heat conduction in the particle code.

**A clue.** The surface flow depends on spring stiffness times spacing: halving either has nearly the same effect. The
data so far fit a curve with a finite limit and a logarithm without one about equally well.

**Our argument about impossibility**
1. *Point values are not needed.* If a point bonds where a local quantity q exceeds q*, the wrongly classified area is at
   most the area where |q − q*| ≤ η plus the mean error of q divided by η, for any η > 0. So convergence of q in the
   mean is enough, unless q sits at the threshold over a finite area or the bond changes the motion.
2. *Our present model cannot be fully resolved at our spacing.* We linearised simple shear with softening. Without rate
   dependence or conduction, disturbances grow without bound as the wavelength shrinks. With Johnson–Cook's weak rate
   dependence, growth is bounded but strong down to tens of nanometres and below.
3. *But that is not a general proof.* (It only blocks the proof. We do not regard conduction as a cure; see the table.)
   With aluminium's conductivity the peak growth drops by a factor of about 90 to 300, to
   roughly a 4-fold growth over the whole contact. At average strain rates (6·10⁷ per second) the strongly active
   wavelengths lie above about 0.6 µm, twice our finest spacing. At 10⁹ per second they reach down to 0.14 µm.
4. *So* we can argue against the adiabatic model, but not against a converged local bond in general.

**Questions**
1. **Attack the argument.** Is any step wrong or incomplete? Does the picture change with elasticity, high pressure, the
   moving contact edge, frictionless sliding or 3D effects?
2. **Can it be closed?** Is there a theorem, or a realistic path to one, showing that *no* model with a physical length
   we can resolve satisfies goals 1–5? Or can you sketch one example that does?
3. **Your ideas again.** Which of your pass-1 ideas does the table rule out, which are variants of a row, and which
   survive? Add any idea that the clue or the argument suggests.
4. **Your best survivor.** Set out its cheapest decisive test: the reduced problem, what is measured, which result kills
   it, and the effort in days. Then say whether it could live in our particle code or needs another solver.
5. **Your verdict.** Give your odds that a converged local bond is reachable (a) in our particle code, (b) in any 3D code
   on one workstation. What single result would make you tell us to stop?

---
