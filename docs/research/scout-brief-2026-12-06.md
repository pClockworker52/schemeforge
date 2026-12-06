# Scout brief 2: follow-up after four days of tests (2026-12-06; DRAFT for Peter)

For Peter. One prompt for the two scouts of 2026-12-02 (Gemini, ChatGPT; Fable skipped for cost). Paste it into the
**same conversation** as their earlier answers if it still exists; otherwise into a fresh one (the recap below is
enough to stand alone). Save each answer as `docs/research/scout/<model>-2026-12-06.md` or paste it to the modeller,
who logs any quoted measured value from a named paper as a B4 exposure and triages the ideas against
multi-particle-tried.md before anything goes to Peter.

**Blind check:** no held-out paper name, DOI or value; no author names of cold-spray literature sources (the one
contact-mechanics law is named by its standard reference). The numbers below come from our own simulations and from
exposed calibration data only. Checked before commit against the first authors and DOIs of the four split files.

## PROMPT — paste everything between the two lines below

---

This is a follow-up to a brief on modelling bonding in a single cold-spray particle impact (goal: bond or rebound,
the critical velocity v_cr and the ring-shaped bonded zone come out of the model, mesh-independently). Four days
ago you (or another model) proposed ideas. We tested the main ones. Below are the outcomes, then two questions and a
request to grade the earlier advice. Same rules as before: **no measured values from specific named papers** (name
kinds of papers and measurements instead; we keep a blind test set); no "novel" claims (name a published relative if
you know one); give odds.

### Recap of the set-up (for a fresh reader)

- Hosts: "quads" = 2D axisymmetric Lagrangian finite elements; TLSPH = Total Lagrangian SPH (our fork, particle body
  and substrate as two SPH bodies with a pair contact). Spacing s, particle radius R; meshes R/8 … R/256.
- What converges without bonding: the contact radius a(t) up to a switch radius a_c = κ R sin β_c,
  sin β_c = V/√(V² + C₀²), C₀ the bulk sound speed. Edge-local fields (pressure, strain, stretch at the contact edge)
  do not converge.
- An untested ring rule (frozen, its test set still sealed): the unbonded centre has radius r_in = k R sin β_c,
  k ≈ 2.7 from calibration papers.
- Bonding in TLSPH: a bond forms between a particle pair across the interface; each pair carries area s² and fails at
  a critical opening (cohesive law with energy G_c per area). Bonded impact responses did not converge with mesh.

### What we tested since, and what came out

| # | Test | Result |
|---|---|---|
| 1 | Pre-bonded flat patch, pulled apart (pure opening, G_c fixed), s = 1, 0.5, 0.25 µm, grids aligned or offset by half a spacing in both directions | Aligned: work = G_c A₀ to 0.1 % on every mesh. **Half-offset: booked bond area = 4.000 A₀ on every mesh** (each particle bonds its four diagonal partners; (2n − 1)² s² = 4 A₀); separation work 2.8 → 3.8 A₀ G_c, tending to 4. |
| 2 | Same faces, upper face rotated by 9.6° (registration varies across the face) | **Under-count:** only 5.6 % (s = 0.5) and 12.5 % (s = 0.25) of the facing particles bond; repulsive contact force 4–6 % of the aligned case. A "count the area once" share rule was designed and not built, since it cannot fix an under-count. |
| 3 | Load-driven press of the rotated block | Not determinable: the rigid block never settles. |
| 4 | Rebound (no bonding) of a TLSPH sphere at R/8, R/16, R/32, with the particle lattice misregistered against the substrate, and with random jitter (±0.2 s) of surface particles | Registration explains about 20–40 % of the mesh drift of the rebound energy; misregistered runs lie towards the finer mesh; jitter shrinks one step of the drift but does not converge it. Jitter is now our default. |
| 5 | Switch radius a_c in quads across speed and material (Al 500–1000, Cu 500–900, Ni 600–800 m/s; R/64–R/256) | Converged on 7 of 9 cases; κ 1.10–1.17, one case 1.02. |
| 6 | Standard elastic–perfectly-plastic restitution law (Thornton 1997, yield from plate-impact data) against 200 measured matched-pair rebound shots (Al, Cu, Ni) below v_cr | **Fails:** median predicted/measured e = 0.84 (Al), 0.59 (Cu), 0.81 (Ni); the law predicts too little rebound; measured e falls faster with V than V^(−1/4) for Al and Ni. |
| 7 | Closed-form capture rule Γ A_el ≥ ½ m (e₀ V)², e₀(V) a power-law fit to the measured rebound (exponent −0.38 Al, −0.33 Cu, −0.72 Ni), A_el = π R² (α_f² − (k sin β_c)²) with a fixed final contact radius α_f R = R | **Ill-posed:** the Γ needed for capture **rises** with V (Al: 15.5 J/m² at 300 m/s, 62.5 at v_cr, 161 at 1300), because the rebound energy grows and A_el only shrinks. A fixed Γ bonds below a speed, never above. A threshold needs A_el to grow faster than about V^1.24 (Al, Cu). |

Our reading: the interface position and area are not represented in the SPH host at all; they emerge from how two
particle lattices interlock, which varies over the interface and with the mesh. In the closed-form route, the energy
balance alone does not produce a threshold.

### Question A — the interface in a particle host

How do established particle codes (SPH, peridynamics, MPM, meshfree Galerkin) represent a contact or bonding
interface so that the contact force and the bonded area per physical area do **not** depend on the relative
registration of the two particle lattices? Give 3–6 options. For each:
1. the method and the kind of paper that introduced or tested it;
2. whether it is known to be registration-independent, and by which test (patch test, offset-grid test, rotated
   interface);
3. what it costs in a Total Lagrangian SPH host with explicit time stepping (surface reconstruction, extra
   neighbour searches, a level set, coupling to finite elements);
4. a kill criterion on our tests 1–2 (what result would rule it out);
5. your odds that it passes test 1 offset and test 2 within 5 %.

Also: is the registration dependence of pair contact in SPH a **known published result**? If yes, describe the kind of
paper (not values).

### Question B — what sets the speed threshold in a closed-form model

Test 7 shows that energy capture with a measured rebound and a fixed contact area gives no threshold. Which mechanism
makes bonding switch on with speed in a closed-form single-impact model, and which **one measurable quantity**
decides between them? Candidates we see (rank them, add others):
- geometric onset: the final contact edge overtakes the ring r_in(V) (needs the final contact radius against V);
- a dissipation term: the bonded and unbonded impacts differ in plastic or wave dissipation, so the rule is not an
  energy balance on rebound alone;
- a rate or temperature condition at the interface (e.g. jetting or oxide break-up) that switches the interface
  from non-bondable to bondable;
- the rebound itself is not the right energy to beat (e.g. elastic recovery at the interface rather than the whole
  rebound kinetic energy).

For each: the observable, the kind of paper that reports it, the kill criterion, your odds.

### Grade the earlier advice

For each of your main recommendations of 2026-12-02 (or, if you did not see them: "calibrating a bond law inside the
solver calibrates a mesh artefact", "single-splat bond maps first", "flattening cannot fix the ring constant",
"a reduced-order model plus later in-solver bonding", "a cheap prebonded-patch test of the cohesive work"), say in one
line: confirmed, refuted, or untested by the results above, and what you would now change. Say plainly where the
results surprised you.

Length: at most about 1500 words.

---
