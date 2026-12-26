# Review brief: the cold-spray track of schemeforge (2026-12-22)

Status: **written by the modeller, 2026-12-22, for an outside review by a fresh model; includes §77.** Peter reads
it before the review starts. Every number here has a § (section of
`docs/research/opencourant-verification.md`) or a DECISIONS date beside it. Read this file first, then the primary
sections it points to. Nothing in it replaces them.

## 1. Goal, roles and rules

**schemeforge** itself is an AI-swarm search for numerical scheme components (PLAN.md; Phase 6 passed its gate on
2026-11-27, Phase 7 not started). **The cold-spray track is a side track** that grew into the main work since November:
can a particle simulation predict when and where a cold-sprayed metal particle bonds to its substrate?

**Goals (Peter, 2026-12-13):**
1. **Upstream contributions** to the OpenCourant solver: small fixes first, then the facet contact interface.
2. **A methods paper:** a registration-free facet contact and bond rule for Total Lagrangian SPH (TLSPH).
3. **A physics paper (the main goal):** a bonding prediction scored against held-out measurements under sealed rules.

**Roles:**
- **Peter** decides: freezes specs, registers hunches, changes rules after data.
- **The modeller** (a cloud Claude session) writes specs and hunches, verifies every result from the committed rows
  and records it.
- **WSL A** (a Claude session on Peter's machine) runs the simulations.
- **WSL B** does literature search and extraction.

**Rules that shape everything** (CLAUDE.md, `docs/research/coldspray-procedure.md`):
- **The judge decides.** Every claim cites a run.
- **Every check is a frozen spec:** the rule, the classes and the modeller's prediction are fixed before any run.
  Definitions may be fixed before data (amendments); rules are changed after data only by Peter.
- **Negative results are recorded** (`docs/research/multi-particle-tried.md`).
- **No result is called novel.** Labels: rediscovery / variant of X / plausibly new (referee only).
- **Hunches are budgeted:** at most 5 registered.
- **Blind rules:**
  - held-out papers stay closed until a model is frozen;
  - no held-out names, DOIs or values go to outside models;
  - the ring test CS-20c is sealed;
  - nothing is read from `~/.schemeforge/`.

  **A reviewer must keep these too.**

## 2. The physical question

A metal particle (about 10–30 µm) hits a substrate at several hundred m/s. Above a critical velocity v_cr it sticks;
below it, it rebounds.

**What experiments show** (qualitatively; numbers only from calibration papers):
- the bond forms in a **ring**: bonded near the rim of the contact, unbonded under the particle's south pole;
- bonding is linked to strong shear and an outward material jet at the contact edge, which removes surface oxide.

**What a model must deliver:** v_cr, and the ring's inner and outer radius, for a given material pair, size and speed.
These are scored against held-out papers, split by DOI hash before anything is opened.

## 3. What we can simulate now

**Host:** the OpenCourant solver, through our fork `sph-hvi-contact`. The model:
- TLSPH particles;
- a facet contact interface (`cs13-facet` and successors);
- the I1 no-bond deck: P-HG-Al, 600 m/s, quarter model, R = 10 µm;
- meshes R/8, R/16, R/32 (particle spacing s = R/8 … R/32). R/64 is out of reach.

| Quantity | State | Where |
|---|---|---|
| Run stability, energy and momentum balance | good: \|B − 1\| ≤ 0.006, momentum conserved with VCIMR | §75, §76 |
| Elastic impact (50 m/s) against Hertz | close to Hertz on every mesh: peak force 1.02–1.05 F_H, contact time 0.93–0.96 t_H | §75 |
| Contact geometry (facet overlap) on test blocks | exact on every grid registration | §56 |
| Contact radius at rebound | about 1.25–1.28 R on every mesh and host at the default spring; but it falls 1.279 → 1.217 R as the spring is weakened at R/16, so it is not spring-free | §76, §77 |
| Bond activation area (where bonds form) | converged and registration-free | §59 |
| 2D switch radius a_c (onset of the jet), κ | converged in 5 of 7 cases, κ 1.02–1.17 | §54 |
| Rebound coefficient e (no bond) | drifts on the old host; R/16 and R/32 close on the new one (0.045 / 0.048) | §57.4, §76 |
| **Substrate surface flow u(b)** (radial displacement under the particle) | **not converged**: R/16 → R/32 changes it by about a third, with no sign of levelling | §61, §71, §76 |
| Interface slip and opening | not converged | §61, §62 |
| Bond failure (what survives rebound) | not converged; a threshold effect at the rim | §59, §60 |
| Ring shape from the in-solver bond criterion | wrong: the criterion peaks at the pole and bonds the centre first; no thresholds give a ring | §26 |
| Bond parameters (G_c, δ_c, activation thresholds) | placeholders, not measured | solver-facts §4 |

**In one line:** the impact runs robustly, but the interface flow that bonding depends on does not converge with
refinement, so no in-solver bonding prediction can be defended.

## 4. What was tried, grouped by hypothesis

The full ledger is `docs/research/multi-particle-tried.md`; the § numbers lead to the evidence.

**Solvers and hosts:**
- 2D axisymmetric Lagrangian FE: the mesh collapses at the jet root (§8).
- Collocated SPH with contact and a cohesive bond: fails Hertz and the bonded bar (§14–§15).
- TLSPH, chosen in November (§16 on).
- Read, never run: Eulerian / ALE, MPM, peridynamics and updated-Lagrangian SPH.

**Edge physics as a regulariser:**
- heat conduction: refuted at reachable resolution (§11–§13);
- a physical length scale: stopped, because the solver has no host for it without code (§40, DECISIONS 2026-12-02);
- thermal softening off: mixed; it does not remove the substrate drift (§48).

**Bond laws in the solver:**
- Bay-type activation: centre first, no ring (§26).
- Outer drivers: none converges (§27).
- δ_c ladders: CS-22b supported at 30× δ_c (§31); with sticking bonds (CS-23) the rebound difference does not converge
  (§37–§39).
- Pair bonds miscount area on misregistered grids (§50–§52), which led to the facet interface (§56, §58).
- Bonded impact: activation converged, failure not (§59–§60).
- Opening-only law (CS-26): parked, because the opening it reads does not converge (§62).

**Surface drift of the substrate** (the current bottleneck):
- **Registration:** 20–40 % of the rebound drift; jitter did not converge it (§55). The facet contact removed
  registration, and the drift stayed (§57.4).
- **Sensitivity (§63):** the hourglass stiffness α and the skin construction move u as strongly as the mesh; contact
  stiffness does not.
- **α·s collapse (§64):** u depends on α·s, so refining acts like weakening the hourglass spring.
- **Other hourglass forms:**
  - yield-stress spring: a time-step collapse with softening on (§65), a disordered surface with softening off (§66);
  - the disorder is not plain noise (§67);
  - the viscous form fails its guard (§69).
- **α-ladder (§77):** weakening the spring at R/16 (α 5 → 2.5 → 1.25) moves u by nearly the same amount each halving
  (ratio 0.90, reported), with no sign of a limit; at α 0.625 the hourglass-mode guard fails (2.58×). Class "floor".
- **Contact side:** the pair law against facet contact makes no difference to the drift (§68).
- **Three boundary treatments**, none of which shrinks the step:

  | Boundary treatment | Remaining R/16 → R/32 step (old host = 1) | Where |
  |---|---|---|
  | F2 layers and skin (the old host) | 1 | — |
  | Skin following the solver's load path (K skin) | 0.94 | §70–§71 |
  | Plain lattice + skin on the physical surface + VCIMR | 0.97 (0.98 without VCI) | §72–§76 |

**Reduced-order route** (not in the solver):
- a closed-form rebound law (Thornton): fails for Cu (DECISIONS 2026-12-06);
- capture-rule spec 1: ill-posed, because the final contact radius was fixed (DECISIONS 2026-12-06);
- one ring constant k across sources: scatters on the calibration data (DECISIONS 2026-12-02).

## 5. Current understanding

**Facts** (each cited):
1. The surface-flow drift is not at the boundary: three boundary treatments keep the step (table above).
2. u scales with α·s at R/8–R/32 (§64). The spring keeps Young's modulus on plastic particles (solver-facts, `tl_sethg`).
3. Other hourglass forms disorder the surface (§65–§69).
3a. Weakening the spring moves u by almost the same amount per halving of α (ratio 0.90 on bins 0–16, reported) until
   the guard stops the ladder at α 0.625 (§77, class floor).
4. Contact radius, activation area, κ and the elastic response converge; flow, slip, opening and failure do not.
5. The largest plastic strain grows with refinement (ε_p,max 1.26 / 1.77 / 2.01 at R/8 / R/16 / R/32, §76).

**The modeller's interpretations** (not established; a reviewer may reject them):
- The drift is most likely set by the hourglass stabiliser, whose stiffness fades with s. §77 found no limit before the
  guard stops the ladder, so this host gives no converged surface flow at any usable α. (§77 does not prove the spring
  is the whole cause: weakening it also changes the solution in other ways, e.g. contact extent and plastic strain.)
- A converged in-solver bonding prediction is out of reach on this solver at affordable resolution.
- The physics paper should therefore go through a reduced-order model: kinematics from what converges, bonding from
  measured inputs (G_c, rebound e₀(V), a ring rule), scored on held-out data.

**The modeller's track record**, for calibrating trust: several specs had drafting errors, each caught and recorded.
Examples:
- R1 of §73 could not test VCI, because the coupons are kinematic;
- reduced-order spec 1 was ill-posed;
- the §59 bond law choice contradicted an earlier decision.

Each § ends with the modeller's prediction against the result.

## 6. Open questions and live options

1. **After §77 (floor):** is a spring-free in-solver formulation worth its effort, or is the in-solver surface flow
   closed for this project?
2. **The reduced-order model (no open spec):**
   - It needs a source for the final contact radius a_f(V). The simulated contact radius is a candidate, but §77 shows
     it moves about 5 % with the spring at R/16.
   - Measured G_c is thin: one alloy (AA7075), quasi-static.
   - The ring test CS-20c is registered and sealed and waits on 11 held-out PDFs.
   - Draft: `docs/research/rom-draft-2026-12-04.md`.
3. **In-solver formulations without hourglass springs** (stress points, MPM, updated-Lagrangian SPH): never run; a
   large effort.
4. **Methods paper and upstream:** what is ready (facet contact §56, VCI / VCIMR §72–§75), and what an outside
   benchmark needs.
5. **Bonding at the skin's patch edge:** the plain-lattice skin loses bonded area at the patch edge (§74). This is
   open if that host is used with bonds.

## 7. Where the evidence lives

| File | What |
|---|---|
| `docs/research/opencourant-verification.md` | the run log, §1–§76; each § = one frozen check: deviations, checks, judged table, prediction against result |
| `docs/research/<name>-check-<date>.md` | the frozen specs, with amendments and a Results section |
| `docs/research/opencourant/results/*.csv` | the committed rows; every number comes from these |
| `docs/research/solver-facts.md` | facts about the solver and host, each with its § |
| `docs/research/multi-particle-tried.md` | the ledger of approaches and their outcomes |
| `docs/research/built-inventory-2026-12-18.md` | what has been built in the fork and its status |
| `docs/DECISIONS.md` | every decision, dated, with an index at the top |
| `docs/research/rom-draft-2026-12-04.md`, `rom-spec-2026-12-06.md` | the reduced-order model |
| `docs/research/coldspray-hunch-cs20c.md` | the registered ring hypothesis (sealed test) |
| `docs/research/scout/` | earlier outside reviews and their triage |
| `docs/STATUS.md`, `docs/HANDOFF.md` | the current state |
| fork `sph-hvi-contact` (`hvi/`) | engine changes, decks and evaluation scripts |

**How to read one §:**
1. Read the title line (the class or verdict).
2. Read the "Outcome" list.
3. Read the deviations (what changed and why).
4. Read the judged table.

## 8. Questions for the reviewer

1. **Diagnosis.** Is the evidence in sections 3–5 enough to say that the surface-flow drift is not a boundary effect?
   What else could produce a refinement step that survives three boundary treatments?
2. **Stabilisation.** Is the α·s scaling more likely the hourglass spring's artefact, a resolved physical feature (a
   shear band or jet that refinement keeps sharpening), or something else? What test would tell them apart at R/8–R/32?
3. **Route.** Given what converges, is a reduced-order model the right route to the physics goal? Is there a better one
   that uses the simulation more, or less?
4. **Blind spots.** Which hypothesis or method was never tested and should have been? Check the ledger before
   proposing; label each proposal tried / variant of a tried one / untried.
5. **Process.** Are the frozen-spec rules helping or slowing the work? Where did they protect us, and where did they
   cost the most?
6. **Methods paper.** What is publishable now, and what minimum would make it so?

Please answer with evidence from the cited sections, separate what you know from what you infer, and keep the blind
rules.
