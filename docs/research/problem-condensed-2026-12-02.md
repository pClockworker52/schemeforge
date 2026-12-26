# The single-impact bonding problem, condensed (2026-12-02)

Status: **working summary for Peter, not a spec.** Requested in chat 2026-12-02: "condense the problem, with
everything that has been tried and why it failed … a direct description of the model and what has been tried."
Nothing here is new. Every number cites a section of opencourant-verification.md (§), a hunch file or a DECISIONS
entry. The equations are in [problem-formalism.md](problem-formalism.md) (updated the same day, §5 there). Labels as
in CLAUDE.md: no claim of novelty.

## 1. The question in one paragraph

A metal microparticle (R ≈ 5–25 µm) hits a substrate at several hundred m/s up to about 1.5 km/s. Above a critical velocity v_cr it stays
bonded; below it rebounds. Bonding starts in a **ring**: the centre of the interface keeps its oxide and stays
unbonded, the ring outside it bonds (B06 sections, Tang 2024/2025, Panova 2024; synthesis §1). We want a model in
which **bond or rebound comes out of the simulation**, so that v_cr and the ring are outputs, not inputs, and both
converge under mesh refinement. Two levels:
- **R1, closed form:** v_cr from material properties (Z6 and the CS hunches).
- **R2, in the solver:** a contact that bonds where the physics allows and then holds or breaks.

## 2. The model as it stands

| Part | What it is | Status |
|---|---|---|
| Bodies | Lagrangian continuum, Johnson–Cook plasticity (LAW4), Mie–Grüneisen EOS, adiabatic heating (formalism eq. 1–8) | verified against the source (§35) |
| Hosts | 2D axisymmetric quads (Isolid 17) to R/256; TLSPH (fork `sph-hvi-contact`) to R/32, 3D quarter model | quads fail at the jet root at about 0.034 t_p (§25); TLSPH runs to 2 D/V (§30) |
| Contact | penalty, repulsive only, **frictionless**, B = ρ₀C₀² (eq. 10–11) | verified (§35) |
| Bond law | cs12: bonds where g < 0, Y > Y′, p_n > p_E; cohesive, one damage variable, δ_c (G_c); option `bond.stick` (eq. 12) | **Y′, p_E, δ_c are placeholders** |
| Closed form v_cr | Z6: v_cr = α √(B/ρ), α = 0.15 | holds for pure metals (S1 0.171 vs 0.418 baseline; synthesis §1) |
| Closed form ring | CS-20c: r_in = k R sin β_c, sin β_c = V/√(V² + c²), k = 2.72 | registered, ex-ex-post, **untested** |
| Kinematics | contact radius a(t) and its switch radius a_c (edge speed = C₀) | **the only converged interface quantities** (switch-check; §45 Q1 shows a late a(t) drifts 2.9 % R/16→R/32) |

**The chain we are trying to close** (stretch-check spec, "Where this sits"): (1) a run without bonding gives the
kinematics; (2) a rule gives where bonding is allowed (the ring); (3) a run with bonding bonds only there and then
holds or breaks, so v_cr follows. Step 1 works for a(t) only. Step 2 has a candidate (CS-20c) with a fitted k.
Step 3 has a working mechanism (cs12) whose three thresholds are not fixed by anything.

## 3. What converges and what does not

| Quantity | Host | Converges? | Where |
|---|---|---|---|
| Hertz, elastic rebound, plateau stresses | quads, TLSPH | yes (≈1 %) | §3–§6, §22 |
| a(t) during penetration; switch radius a_c (fitted) | quads | yes (a_c 2.35 % / 2.88 %, thin margins) | switch-check |
| Raw edge speed da/dt | quads | no (0/7, 0/6) | driver-check §6.1 |
| Edge pressure, stretch Y − 1, plastic strain, temperature at the edge | quads | no; mesh fails earlier when refined | §8, §25, §32–§33 |
| Outer drivers (annulus plastic work, slip history, ring-averaged stretch) | quads | no | §27 |
| Paired differences of those drivers | quads | no (0–0.33 usable) | §28 (CS-21) |
| Rebound e(off) | TLSPH | no (0.094 / 0.065 / 0.057) | §30 |
| Rebound difference dR from bonding | TLSPH | no at any δ_c with sticking bonds | §39 (CS-23) |
| Interface-layer energies | TLSPH | no (substrate ΔE(2.5 µm) 4.9 / 7.6 / 10.1·10⁻⁸ J) | §45 |
| Surface stretch at a_c (particle side) | TLSPH | no (λ 1.317 / 1.475 / 1.662) | §49 |
| Surface stretch at a_c (substrate side) | TLSPH | borderline (meets the rule at 3 a_c, not at 4 a_c) | §49, reported only |

**Pattern:** whole-body and early kinematic quantities converge; anything evaluated **at or near the contact edge, or
near the particle's pole late in the impact**, does not. Formalism §2 gives the reasons: no length scale below R
(a), adiabatic softening from ε_p ≈ 0.37 (b), a crack-tip-like field at a bond boundary (c), integrals converge where
points do not (d).

## 4. What was tried, grouped by why it failed

### A. The edge field has no converged point values (the core obstacle)

| Tried | Result | Where |
|---|---|---|
| 2D quads, refine | jet-root mesh collapse, earlier when refined | §8, §25 |
| Heat conduction as the missing length | refuted: thermal length ≈ 0.7 µm at 5 ns is unresolvable; t_f still falls 22–37 % | CS-13c, §13 |
| Outer, non-local, paired drivers | none converges | §27, §28 |
| Physical length ℓ (nonlocal ε_p) | no zero-code host; band check intermediate | §40–§41 |
| Is the drift dissipation or softening? | damping sweep mixed (§46); R/32 at low damping invalid (§47); softening off: thermal localisation carries at most about a fifth of the drift (§48) → **ℓ path closed** | DECISIONS 2026-12-02 |
| Interface-layer energy as an integral | does not converge | §44–§45 |
| Stretch of surface material at a_c | does not converge on the particle side | §49 |

**Why:** the edge is a moving singular line (formalism §2(a)–(c)). The softening check (§48) says the drift is not
mainly thermal localisation, so a regularising length would not cure it. What drives the drift is not pinned down;
surface-layer error and numerical work are the remaining suspects (§41, §46).

### B. The host (SPH variants) could not be made accurate at the surface

| Tried | Result | Where |
|---|---|---|
| Kernel welding / native contact | weld has no interface; contact never bonds | CS-11, §10 |
| Collocated SPH + contact + cohesive bond; kernel-corrected S′ | Hertz and bonded bar fail; rebound falls with refinement | §14, §15 |
| TLSPH (CS-18), TLSPH + BCT (CS-18b) | refuted at T-S0, T-S1; BCT overloads small patches | §16–§21 |
| VCI and variants; fitted face | momentum gate fails or skin pressure worse | §23–§24 |
| Kernel completion across the contact | both forms fail (face error 0.22–0.31) | §43 |

**Why:** a particle method's outer layer carries a deficit (end layers 0.655 / 0.845 of the stress, §17, §22); fixes
that repair flat faces break on small or changing patches. The working host is TLSPH with BCT off (§20.5, §23.1),
with that deficit as a known limit.

### C. Bond laws produce effects that do not converge or do not give a ring

| Tried | Result | Where |
|---|---|---|
| Bay-type activation (stretch + pressure thresholds) | stretch peaks at the pole → the centre bonds first; **no thresholds give a ring** | §26 (CS-12 retired) |
| Forked bond response, every pair bonds (CS-22) | every bond fails on rebound, dR < 10⁻³ | §30 |
| δ_c ladder (CS-22b) | 30× "supported", but only with free slip under compression | §31 |
| Sticking bonds, same ladder (CS-23) | dR moves toward 0 with refinement at every δ_c | §39 |
| Illustration runs (Ti-6Al-4V) | bonds form in the crater phase; most break in spring-back | §26 |

**Why:** a pointwise threshold at a crack-tip-like boundary is mesh-dependent by construction (formalism §2(c)); the
bond response measured through the rebound inherits e(off)'s drift; and nothing fixes Y′, p_E, δ_c (§2(e)).

### D. Closed-form v_cr laws: one holds, the extensions fail or are untestable

| Hunch / model | Result | Where |
|---|---|---|
| Z6 sound speed | holds for pure metals; misses soft heavy metals (high) and Al alloys (low) | synthesis §1–§2 |
| CS-07 oxide raises v_cr | supported twice, oxide type confounded | B14, B06 |
| CS-08 particle strength; CS-16 substrate hardness | refuted | B10, B02 |
| CS-24 substrate effusivity | refuted (post hoc); heated-substrate shifts 2.6–5× the prediction | DECISIONS 2026-11-28 |
| CS-25 co-exposure by per-face compression | not scorable (judged rows NA); reversal symmetry fails | parked |
| CS-10 (strength + oxide), CS-17 (substrate hardening capacity) | open, no unseen data | hunch index |

**Why:** the missing term is not static strength or hardness (synthesis §3). It points at the interface (jetting,
hardening capacity, extrusion through oxide gaps), which R2 cannot yet resolve.

### E. The ring geometry: a rule with one fitted constant

| Tried | Result | Where |
|---|---|---|
| CS-20 (switch radius sets r_in) | parked: no unseen ring source | DECISIONS 2026-11-24 |
| k from the literature | scatters across sources (σ̂ of ln k 0.60 against 0.25, ring-k-rule; whole-interface methods sit at k ≈ 2–3.4; CS-20c calibration σ 0.22 on 6 particles) | ring-k-rule-2026-12-02.md |
| CS-20b (k 2.60) | not testable, retired | b17 |
| CS-20c (k 2.72, whole interface) | registered; test sets: 7 closed papers + 4 held out from b19 | coldspray-hunch-cs20c.md |
| k from simulation (stretch at a_c) | fail: not converged | §49 |

## 5. Free parameters and what could fix them

| Parameter | In | Fixed by now | Could be fixed by |
|---|---|---|---|
| α | Z6 | fitted (0.15) on matched LIPIT pairs | — (holds) |
| k | CS-20c | fitted on 6 particles | unseen whole-interface ring maps; or a measured stretch (see §6, flattening) |
| Y′, p_E | cs12 activation | placeholders | CS-20c if it holds (replaces both by "outside r_in") |
| δ_c or G_c | cs12 damage | placeholder; dR does not converge | a measured adhesion energy per bonded area (see §6, rebound / adhesion) |
| ℓ | not in the model | — | closed (§48) |
| β, γ | CS-10 | fitted on B10 | oxide and strength series (T3, dropped) |

**Counting argument (formalism §2(e)):** one v_cr per material cannot fix three or four bond parameters. Each
parameter needs its own kind of observation.

## 6. Literature peek: untested correlations that could fix a parameter (food for thought, not a plan)

Peter's examples (porosity ↔ radius, deposition efficiency ↔ rebound, cavitation test ↔ bonded face) and the
modeller's additions, each as: observable → parameter → why it might work → main risk.

| # | Correlation | Would fix | Reasoning | Risk |
|---|---|---|---|---|
| L1 | **Rebound coefficient e(V) just below and across v_cr** (LIPIT) | G_c (δ_c) | the drop of e² against the extrapolated no-bond trend is adhesion work per bonded area: ½mV²(e_off² − e²) ≈ G_c A_b | e(V) near v_cr is noisy; A_b needs the ring (CS-20c) |
| L2 | **Splat adhesion strength / bonded-area fraction against V** (LIPIT pull-off, splat shear, Tang 2025-type) | σ_B / G_c, and a check on k | strength ≈ σ_B × bonded fraction, bonded fraction = 1 − (r_in/a_f)²; two observables, one law | test methods differ; exposed sources |
| L3 | **Flattening ratio (splat diameter / particle diameter) against V** | the stretch λ, so k without fitting | if the unbonded centre stretches with the footprint, r_in / a_f is a constant set by a_c / a_contact at the switch | the stretch is not uniform (§26 pole, §49) |
| L4 | **Fracture surfaces after cavitation erosion or tensile tests of coatings** | k (whole-interface maps) | detached splats expose the whole underside: dimpled rim, smooth centre; a new W1 source type for CS-20c | coatings are multi-particle; V per particle unknown |
| L5 | **Deposition efficiency against mean velocity and the velocity / size distribution** | v_cr spread with size (Z8 exponent) | DE(V̄) is the fraction above v_cr(d); its slope gives the width | gas-dynamics model in between (Z14) |
| L6 | **Porosity against particle size or V** | particle–particle v_cr factor (Z12, 1.3) | porosity tracks the fraction of under-deformed particle contacts | many confounders (powder, nozzle) |
| L7 | **Unbonded centre against oxide thickness** at fixed V | the oxide term, CS-07 / CS-10 | a thicker oxide should widen the centre if cleaning is by jetting | needs a series in one paper |

The modeller would rank **L1, L3, L2** first: each targets one named free parameter with one observable, and L1 and
L3 are routinely reported. A search would follow the blind rules (B1–B6): titles first, split before opening.

## 7. Where this leaves the work

- R2 step 1 (kinematics) works only for a(t). Step 2 (CS-20c) waits for its test. Step 3 has three unfixed
  parameters and no converged response.
- The convergence priority (DECISIONS 2026-11-28) has now closed the ℓ path, the interface energies and the stretch.
  What is left that converges is kinematic and integral.
- So the most promising route is to **fix parameters from observations that are themselves integral or kinematic**
  (§6), not from local edge fields. That is a change of strategy from "make the edge converge" to "calibrate the
  bond law on integral observables and test it on others".
- Decisions for Peter are listed in STATUS / HANDOFF.

## 8. After the scouts (added 2026-12-02; sections 1–7 unchanged)

Two outside models (Gemini, ChatGPT) answered the two-pass brief; synthesis in
[scout/synthesis-2026-12-02.md](scout/synthesis-2026-12-02.md), plan in docs/plans/2026-12-02-after-scouts.md.
Changes to the reading above:
- **§7 corrected:** calibrating on integral observables fixes identifiability, not mesh dependence. δ_c tuned inside
  TLSPH at one mesh would calibrate an artefact (the e_off² step R/16 → R/32 is 22.6 % of the R/16 rebound energy).
  So the work splits into a **reduced-order model** (converged kinematics, the CS-20c ring, an energy capture rule
  with an independently measured G_c), mesh-independent by construction, and **R2 in the solver**, which stays
  blocked until e(off)'s drift is understood.
- **§6 re-ranked:** L2 first; G_c from interfacial crack growth (new, T-Gc); L7; L8 (rebound / crater below v_cr, new,
  host validation); registered markers (new); L1 only as an energy-budget check. **L3 cannot fix k** (a family of
  order-preserving radial maps shares the flattening ratio but not φ(a_c)); L5 and L6 dropped for calibration.
- **New cheap check:** does the bond law dissipate G_c·A₀ on a prebonded patch independent of spacing, grid offset
  and candidate-list release (extends §26 D-3).
