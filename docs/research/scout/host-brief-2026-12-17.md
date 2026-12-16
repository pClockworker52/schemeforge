# Host brief: the substrate surface layer in TLSPH (2026-12-17; final, Peter: "Send as drafted")

For Peter. Two prompts for Gemini and Astra, in the two-pass form of `scout-brief-2026-12-02.md`:
1. Paste **PASS 1** into a fresh conversation and wait for the answer.
2. Paste **PASS 2** into the same conversation.
3. Save both answers verbatim as `docs/research/scout/<model>-2026-12-17.md`. The modeller triages them against
   `multi-particle-tried.md` and checks every claim we would act on against its cited source.

**Anchoring:** pass 1 gives the set-up and the test results as facts. It leaves out our candidates (stress points, a
reduced-order step back), our reading that "the hourglass route is closed", and the outcome rules of our checks.
Pass 2 hands them over and asks for a grade against the reviewer's own list.

**Blind check:** simulation results and solver facts only. No cold-spray paper, author, DOI or measured value. The
only references are numerical-method sources already named in our solver specs (TLSPH paper, LAMMPS SMD source).

## PASS 1 — paste everything between the two lines below

---

You are asked for an independent diagnosis of a numerical problem, and for options. Be critical; I want the problem
understood, not reassurance. We are a small project: one modeller, simulations on a workstation, published literature
as data.

**Rules for the answer:**
- Mark each claim as **[source]** (with a reference and a link if you have one), **[inference]** or **[guess]**. Say
  where you are unsure, and say if you are unsure a reference exists.
- Do not call anything novel; if you know a published relative, name it.
- Give odds where asked.
- At most about 1500 words.

### Set-up

- **Problem:** an aluminium sphere (radius R = 10 µm) hits a flat aluminium substrate at 600 m/s, normal incidence.
  Quarter model with two symmetry planes. Johnson–Cook plasticity with thermal softening (melting at the melt
  temperature), Grüneisen equation of state, adiabatic (no heat conduction).
- **Solver:** an explicit Total-Lagrangian SPH code (reference configuration never updated). Kernel gradients are
  corrected with the usual correction matrix; F, stress and forces follow the standard TLSPH formulation (Ganzenmüller
  2015, CMAME 286). Stress is evaluated **at the particles only** (collocated nodal integration). A Monaghan-type pair
  viscosity in the form of the LAMMPS SMD code acts between reference neighbours.
- **Hourglass control (baseline):** the penalty form of Ganzenmüller's eq. 32: for each reference pair, the error of
  the linear prediction along the pair line, times α E, with E = **Young's modulus** for all particles, α = 5 in that
  paper's form.
- **Lattice:** simple cubic, spacing s = R/8, R/16, R/32. The substrate's top two particle layers are shifted to give a
  flat face: layer centres at depths 0.5 s and 1.554 s, then 2.554 s, 3.554 s …; the top two layers carry reference
  volumes 0.71 s³ and 0.89 s³.
- **Contact:** triangulated surface skins on both bodies (built from the particles), exact polygon-overlap contact,
  frictionless, penalty stiffness ∝ 1/s. No bonding in any run below.
- **Measure:** the radial displacement u_r of the substrate surface at rebound onset (about 23 ns), averaged in radial
  bins of 0.05 R; "one refinement step" is the change from R/16 to R/32.

### Results (all our own simulations)

1. **Converges with refinement:** the contact radius history, the contact edge position and separation times, the peak
   contact force (within 2 %).
2. **Does not converge:** the substrate surface moves radially outward by about 0.1 R more at each halving of s
   (at 0.6 R: 0.20 / 0.31 / 0.42 R at R/8 / R/16 / R/32). The sphere's surface changes by at most 0.03 R. The excess is a
   surface layer about 4–6 finer spacings deep. The rebound coefficient also drifts (0.077 / 0.064 / 0.069).
3. **Hourglass amplitude:** at R/16, α = 2 and α = 10 move the substrate surface by 1.1 and 0.9 refinement steps,
   in opposite directions. The surface displacement follows the product α·s: R/16 at α 10 matches R/8 at α 5, and R/16
   at α 2.5 matches R/32 at α 5 (residuals 0.2 and 0.16 of a refinement step).
4. **Other sensitivities at R/16:** contact penalty ×0.5 / ×2 and swapping master and slave: negligible (≤ 0.02 of a
   step). A different substrate skin construction (moving-least-squares instead of the flat one): 0.5 of a step.
   Thermal softening off: 0.2 of a step.
5. **Contact type:** with a different contact (pairwise particle–particle penalty forces, no skins), the same surface
   excess grows at 0.7 of the rate and in the same direction.
6. **Yield-stress hourglass modulus** (E replaced by the particle's current flow stress once plastic, as the paper
   proposes): substrate surface particles reach zero flow stress by 10 ns (consistent with melting; temperature not
   read), and the run's time step collapses at 14 ns. With thermal softening switched off the run is stable, but the
   top three substrate layers become disordered: the mean departure of a particle's displacement from a linear fit of
   its neighbours' (within 2 s) is 0.50 s, against 0.055 s with the Young's-modulus spring.
7. **Nature of that disorder:** neighbouring particles within a layer depart in the same direction (correlation +0.69;
   a zig-zag hourglass mode would give a negative value); adjacent layers are only weakly correlated (+0.04; the top
   layer slightly against the second, −0.06). The departure grows steadily in time, with no sign changes.
8. **Viscous hourglass force for plastic pairs** (the form in the LAMMPS SMD code: once a pair's plastic strain exceeds
   10⁻³, a damping force proportional to the pair-line velocity and the relative error, active only while the error
   grows; softening on): stable, but the same disorder measure is 0.28 / 0.19 / 0.13 s at amplitude 5 / 10 / 20 (limit
   we set: 2 × 0.058). The disorder is again coherent within layers (+0.89 to +0.95). The rebound coefficient at R/16
   rises from 0.064 to 0.090.

### Questions

1. **Diagnosis.** What is most likely going on in the substrate surface layer? Rank 3–5 explanations, numerical or
   physical. For each: the mechanism, the cheapest diagnostic (on existing output if possible), and your odds.
2. **Physical or numerical?** Could the layer be a resolved physical feature (for example shear localisation in a
   softening material with no intrinsic length), so that no stabilisation should remove it? What would set its
   thickness physically, and how would one tell the two apart in a simulation?
3. **Options.** 3–6 ways to obtain a mesh-converged substrate surface response, or to work without one. For each:
   the method; prior art (kind of paper, references with links); what it costs in an explicit TLSPH host like ours;
   a kill test that would rule it out early; your odds.
4. **What could mislead us** in the tests above (the measures, the choice of rebound onset, the symmetry planes, the
   shifted surface layers, anything else)?

**Context on what the work is for:** (a) a single-impact model whose predictions are scored blind against measured
data; (b) later, substrates built from particles (powder beds, coatings), with the same solver family.

---

## PASS 2 — paste into the same conversation after its pass-1 answer, everything between the two lines below

---

Thank you. Now our own candidates, which we held back so as not to steer your first answer. Grade them against your
list. Same rules: [source] / [inference] / [guess], links, odds, at most about 1000 words.

**Our current reading:** we have tried three hourglass forms (Young's-modulus spring, yield-stress spring, viscous form
at three amplitudes). The stiff spring holds the layer but appears to set its flow (the α·s scaling); the physically
scaled forms let the layer disorder. We read this as: within penalty hourglass control, there is no setting that both
holds the plastic surface layer and leaves its flow to the material. That reading could be wrong.

**Candidate A: stress points.** Add a second set of integration points between the particles (stress points in the
sense of the SPH literature that introduced them against tensile instability and zero-energy modes), so that no
hourglass force is needed. Our design spec listed this as the alternative when the penalty form was chosen. Cost for
us: a new point set with its own kinematics, stress update and forces, behaviour at free surfaces, symmetry planes and
next to the contact skins; the full verification ladder again; weeks of work.

**Candidate B: step back.** Stop asking the solver for interface-local quantities. Use only what converges (contact
radius history, contact timing, the area that comes into contact) and take the interface physics from measured data,
in a reduced-order model scored blind.

**Questions:**
1. Where do A and B sit against your own options? Is one of yours better than both?
2. **On A specifically:** do stress points address a *coherent* plastic surface-layer motion like ours, or only
   zero-energy (zig-zag) modes? What is known about stress points at free surfaces and contact boundaries in SPH or
   TLSPH, including published failures? Is there a TLSPH implementation with stress points we could compare against?
3. The cheapest test that would kill A before a full build.
4. Is our reading above (no penalty hourglass setting does both) justified by the results, or is a setting or form we
   did not try likely to work? Name it, with your odds.
5. With four weeks of one person's time, what would you do?

---
