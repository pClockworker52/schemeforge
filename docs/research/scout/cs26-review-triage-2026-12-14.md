# CS-26 outside review: modeller's triage (2026-12-14; Gemini and Astra filed)

Reviews:
- [gemini-2026-12-14.md](gemini-2026-12-14.md) (verbatim);
- [astra-2026-12-14.md](astra-2026-12-14.md) (verbatim).

Nothing is adopted until both are in and Peter decides. CS-26 stays registered and not frozen.

## Blind check and references (Gemini)

**Held-out scan.** Every name and DOI in the answer was checked against all split files in `docs/research/data/`
(`ring_split*`, `switch_split`, `calibration_split`, `param_split`, `ring_radii_heldout`). There are no held-out
hits.
- Manap 2019 is in `ring_split_2026-12-02.csv` as **calibration**; Gemini cites Manap 2011 and 2014, not 2019.
- Hassani-Gangaraj 2018 (HG2018a) and Profizi 2016 are already in `sources.csv` as read.

**Crossref** (api.crossref.org, 2026-12-14):

| Reference | DOI | Verified |
|---|---|---|
| Manap, Okabe, Ogawa 2011, Procedia Eng. | 10.1016/j.proeng.2011.04.190 | yes (title and authors match) |
| Yildirim, Fukanuma, Ando, Gouldstone, Müftü, J. Tribol. | 10.1115/1.4028471 | yes (issued 2014-10-03) |
| Camacho & Ortiz 1996, IJSS | 10.1016/0020-7683(95)00255-3 | yes |
| Profizi, Combescure, Ogawa 2016, C. R. Mécanique | 10.1016/j.crme.2016.02.001 | already in sources.csv |
| Hassani-Gangaraj et al. 2018, Acta Mater. 158 | 10.1016/j.actamat.2018.07.065 | already in sources.csv (HG2018a) |
| Manap 2014; Ortiz & Pandolfi 1999; Rahmati & Jodoin 2020; Hirmand et al. 2024 | not given | not checked |

**Closest relative, from our own reading** (`data/profizi2016_reading.md` §3–§4). Profizi 2016's adhesion has three
parts:
- the same Lagrange multiplier that stops penetration then resists **opening along the contact normal**;
- a pair breaks when the work over Δgap reaches G_c S_adh;
- the contact is frictionless.

That is essentially an opening-only law with no tangential bond traction. **CS-26's label should be "variant of
Profizi 2016 (normal-gap adhesion, frictionless), on a facet host"**, plus the Camacho–Ortiz β = 0 limit. The referee
confirms.

## Gemini's points, checked against our records

| Point | Check | Assessment |
|---|---|---|
| "Findings 2 and 3 contradict" | §61.14: at the rim, R/32 has *less* slip offset than R/16 (bins 16–18: 0.10–0.24 against 0.58–0.78 µm) and more at mid-radius. The larger substrate outflow at R/32 changes the *shape* of the slip profile. | **No contradiction.** Fewer rim failures at R/32 fit the smaller rim offset. The brief compressed this; §61 rows resolve it. |
| Counting slip under compression as damage was unphysical | DECISIONS 2026-11-22 said the same; CS-23 tested stick | **Agree.** This part of CS-26 fixes a known artefact. |
| (a): ASI is local, absent at the centre; ASI as a prerequisite is contested (HG2018a) | HG2018a is already in our labels (jetting without thermal softening) | **Agree, but it bears on activation more than failure.** CS-26 keeps the t_on gate, which bonds the centre by fiat (a known gap). |
| τ = 0 "double-counts" softening; σ_B = σ_flow(T) makes hot rim bonds weak | solver-facts row 102: σ_B falls with T, frozen at T_m | **Valid.** The constant-σ_B control is worth adopting. |
| Adiabatic is invalid: √(αt) ≈ 1 µm at 10 ns, and a band of width s cools in about 1 ns | see "Heat conduction: what we actually know" below (this row's first wording was stale) | The physics numbers are right. Conduction has **never** been available or tested on the TLSPH host. |
| (b) misapplied: G_IIc > G_Ic does not imply τ = 0; "greased bowl" | — | **Valid and the strongest argument against CS-26.** For a normal, axisymmetric impact the consequence is bounded, but it makes CS-26 a solver-feasibility test, not physics. |
| The judge flatters: censoring to [0, 1] with relative ε; the 5–95 % window is too wide | — | **Agree.** Use absolute error, a narrower window (20–80 %), and ε over partially damaged bins as a companion. |
| Passive tracer: q may only mirror unbonded lift-off | — | **Agree; important.** Adopt a feedback floor: the bond must change e or the normal impulse by a pre-set margin. Also run the same metric on the unbonded runs (zero compute). |
| Selection slack: no fallback rule | — | **Agree.** Fix the fallback order. |
| Bin coordinate unstated | §59 and §61 bin on the substrate **reference** radius | **Partly answered** (reference r, stated in §59). Adopt reporting a second binning by current radius at bonding. |
| Two meshes cannot prove convergence | known; R/64 unaffordable | Accepted as a limitation and stated in the label. |
| 8 % e drift → 16.6 % rebound energy, against a 5 % gate | §57.4: e 0.077 / 0.064 / 0.069; W_hg/KE₀ 0.086 / 0.062 / 0.041 | **Valid concern.** The judged threshold should be set relative to the unbonded floor of the same metric. Note that our hourglass work moves by 2–4 % of KE₀ between meshes, larger than the whole rebound energy (about 0.5 % of KE₀). §41 already named numerical dissipation the largest mesh drift. |
| Penalty chatter in κ = max g⁺ | k_p = 3 × 76 GPa / s: penetration at 4.6 GPa ≈ 13 nm (R/16) and 6 nm (R/32), against δ_c(3×) = 94 nm | **Plausible at 3×.** Adopt the coupon "compress, slide, release, pull" check, and report κ at the end and at a plateau. |
| Split slip into pre- and post-unloading on the unbonded runs, from existing arrays | §61's stored ray casts are per frame | **Agree; zero compute; the best idea in the review.** If post-unloading (rebound) slip converges, a decompression-gated mixed-mode law (Camacho–Ortiz, β sweep) becomes judgeable and is a better test than fixing β = 0. |
| Substrate drift causes; diagnostics (isothermal, u_r(z) profiles, hourglass gain, master/slave flip, penalty k) | §41 (surface-layer ε_p spike, no band narrowing); solver-facts row 57 (F2 layers) | Useful, ranked. A host diagnosis would be a separate check (option 1 of 2026-12-14). |

## Provisional reading (before Astra)

Gemini's verdict, "do not freeze as written", holds for the judge, not for the idea:
- the judge as drafted can pass trivially (censoring, passive tracer);
- the 5 % gate is tighter than the unbonded drift it rides on;
- there is a zero-compute check that should come first: the pre/post-unloading slip split, plus the same metric on
  the unbonded runs.

**Provisional proposal for Peter, after Astra:**
1. A zero-compute post-processing step on the §61 arrays:
   - slip split before and after local unloading, judged for convergence;
   - the unbonded floor of the opening metric.
2. Then either:
   - **CS-26 amended before the freeze**, with: absolute error, the 20–80 % window, a fixed fallback, a feedback
     floor, a threshold relative to the unbonded floor, constant-σ_B control runs, and the extra coupon checks; or
   - if rebound slip converges, a **β sweep** (Camacho–Ortiz decompression-gated law, β ∈ {0, 0.25, 1}) in place of
     the fixed β = 0. That would be a re-registration, so CS-26 would be retired and a new hunch drafted.
3. The isothermal toggle as a host diagnostic. The conduction question stays with Peter, since CS-13c refuted it on
   quads.

## Heat conduction: what we actually know (corrected 2026-12-14 after Peter's challenge)

My first wording above was stale on two points. The record:

| Host | Conduction | Source |
|---|---|---|
| 2D quads (OpenCourant) | **none at all**: `/HEAT/MAT` gives T ≈ 0 | solver-facts row 19, §11 |
| 3D bricks (OpenCourant) | works; matches erfc to 0.017 % | row 39, §11 |
| Collocated SPH (OpenCourant `/HEAT/MAT`) | first order, 2.5 % at s = 0.156 µm; a brick substrate with an SPH particle runs out of memory, or reaches about 9·10⁴ K | rows 39–40, §12 |
| **TLSPH fork (our current host)** | **adiabatic only**: particles heat by plastic work and Grüneisen compression and soften, with **no conduction implemented or tested** | row 75; nothing in the record |

**CS-13c** (heat conduction as a regulariser) ran on **3D bricks** at R/32 → R/48, not on quads. It was refuted:
- t_f still falls 22–37 %, and the edge ε_p rises 35–66 %;
- the record's reading was "the thermal length (≈ 0.7 µm at 5 ns) is too small to resolve" (row 42, §13).

**The stop rule** (DECISIONS 2026-11-05, parked 2026-11-07):
- It closed the *OpenCourant built-in* thermal protocols for CS-13. The only route left was "a JAX port with
  conduction", which was parked.
- It predates the TLSPH fork (CS-18, 2026-11-12). **Conduction inside our own TLSPH fork was never assessed.**
- The stop rule does not cover it. Whether to open it is Peter's decision.

**The isothermal toggle has already run on the TLSPH host** (§48, DECISIONS 2026-11-27; pair contact, AL off decks):
- with JC thermal softening off (T_m = 10²⁰), the R/16 → R/32 step of e(off) stayed at **0.80** of the baseline,
  and of substrate E_int at 0.82;
- the record's reading: "thermal softening carries at most a small part of the mesh drift on this host";
- that answers both reviewers' first diagnostic for the **rebound drift**;
- it has **not** been applied to the **substrate surface flow** (u_r) found in §61.

If §48's frames are kept, u_r at the contact edge could be read from them at zero compute. The caveat is that they
use pair contact, not facet contact.

**What changes:**
- "Adding conduction reopens CS-13" was wrong: it would be a new, never-assessed build in our own fork.
- §48 already weakens the "thermal localisation is the cause" ranking, at least for the rebound drift.
- Whether thermal softening drives the surface flow is open, and §48's runs may answer it cheaply.

## Astra's points (beyond Gemini's)

| Point | Check | Assessment |
|---|---|---|
| (b) is a category error: G_IIc > G_Ic is about shear *fracture* resistance, not shear *traction* | — | **Agree.** The CS-26 argument (b) should be dropped or rewritten. |
| Opening-only sliding replaces metallurgical neighbours, or breaks the gap geometry | facet point law: the partner is the upper facet fixed at activation, with barycentrics fixed (`hvi_facet.F90:425–436`) | The partner is retained, so the second horn applies: after large slip, g is measured to a far-away material point. State this, and report the slip at failure. |
| Why would a softened material keep tensile strength? | σ_B = σ_flow(T) falls with T (solver-facts row 102) | Consistent with Gemini; supports the constant-σ_B control. |
| Counterexample: equal censored means, 50 % against 0 % failed | — | **Decisive against a mean-of-censored judge.** The failed fraction per bin and the surviving area must be judged. |
| Selection on regular R/16 only; J and R/32 held out | — | **Adopt.** It is cleaner than "closest to 0.5". |
| Freeze the radial coordinate (initial substrate radius, reference area) | §59–§61 already bin on reference r | Adopt explicitly. |
| Tang, Ichikawa, Hassani 2025, PNAS (10.1073/pnas.2424355122) | Crossref verified; `sources.csv`: **exposed, may_open**; calibration role in `ring_radii_calibration.csv`; not held out. (Tang 2026, Acta Mater., **is held out** and was not cited.) | A real relative: centre tensile rebound damage by a cohesive model. Read before the freeze; it may be opened. |
| Non-invasive retrospective evaluation of the laws on the unbonded trajectories | §61 arrays: per-point, per-frame gap, partner and slip | **Agree; same direction as Gemini's zero-compute split. Do this first.** |
| A fourth law: zero shear while compressed, finite shear stiffness from unloading with a fresh reference, normal-only damage | — | A good candidate between CS-26 and Camacho–Ortiz. Its post-unloading slip must converge first (the Gemini split). |
| Depth profile of the extra u_r against z/s and z/R | frames hold all particle positions | **Zero compute; the most informative host diagnostic.** Adopt in the post-processing step. |

## Synthesis of both reviews (modeller, for Peter)

They agree on four things:
1. **Do not freeze CS-26 as written.** The judge can pass falsely (censoring, passive tracer, selection), and the 5 %
   gate sits on a drift of about 17 % in rebound energy.
2. **Physics argument (b) is wrong as stated.** τ = 0 is a modelling limit, not a consequence of G_IIc > G_Ic.
   CS-26 is at best a numerical limiting case. Its label is "variant of Profizi 2016"; Tang 2025 is a relative.
3. **Do a zero-compute step first,** on the existing no-bond arrays and frames:
   - the normal-opening history and its convergence;
   - slip split before and after local unloading;
   - the laws evaluated retrospectively without forces (isotropic, opening-only, and a gated mixed law);
   - the depth profile of the extra substrate u_r against z/s and z/R.
4. **Bonded area and its spatial distribution must come back into any judged criterion.**

**Proposal:**
- Keep CS-26 registered, not frozen.
- Write the zero-compute check as a frozen spec.
- Then redraft CS-26 or replace it, taking the reviews' rule changes, with Peter deciding which law (β = 0,
  Astra's fourth law, or a β sweep).
- The conduction-in-TLSPH question stays open for Peter.
