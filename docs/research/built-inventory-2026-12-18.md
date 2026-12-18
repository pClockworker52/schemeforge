# What we have already built (inventory, 2026-12-18)

Why this exists: on 2026-12-18 the modeller proposed a "boundary-consistent integration" as if it were new, and then
found it had been built, tested and parked in November (VCI, VCIMR; §23–§24). This list is meant to stop that from
happening again. **Before proposing a method, search this file, solver-facts.md, DECISIONS.md and the fork's
`hvi/CHANGELOG.md`.**

Sources checked: the engine key list of `hvi_mod.F90` on `cs16-hgvisc` (61 keys), fork branches not merged into
`cs16-hgvisc`, the fork's `hvi/` notes and proposals, DECISIONS entries that park, drop or retire something, and
solver-facts. Facts below cite where they are recorded. "Status" is the state of the record, not a new judgement.

## A. Boundary and surface treatment (relevant to route 1(b) now)

| What | Where | Status | Relevance now |
|---|---|---|---|
| **VCI and VCIMR** (`tl.vci`, `tl.vci_mr`): test-side correction from skin area vectors S_I; VCIMR restores momentum by a per-body uniform force | engine at 2bcd9546b and cs16; §23.2, §24; `hvi/VCI-DESIGN.md` | built; parked 2026-11-24 with the route; **in use again (Stage 1, §72)** | the fix itself |
| **BCT** (`tl.bct`, `tl.bct_guard`, `tl.bct_rule`): boundary-consistent *traction*, spreads a wall load over particles in proportion to B_k·n | §20–§21; solver-facts §3; SPEC-TL-b 4.3 | built; off since §20.5 | **the earlier boundary fix, and how it failed:** exact only for a uniform load on a flat face; rim loads 2–3× on small or changing patches; feeds energy with the kinematic wall (B 1.135 at R/32, 20.4 at R/16). Stage 2 of 1(b) should test exactly these: a changing patch and the energy balance |
| F1 / F2 fitted faces (shifted, light top layers) | §23.2 | F2 frozen and in use until now; F1 out (0.087) | F2 is what 1(b) replaces (Q3) |
| Kernel completion across a TL contact (partner particles in force, F and K) | §43, static Python | Stage A fails (0.22 / 0.31 for spacing mismatch, 0.23 at 3:1 stiffness) | a contact-side alternative; closed for unlike spacings |
| `surface.analytic`, `surface.normal = nanson`, `surface.area`, `surface.detect`, `contact.gap` | CHANGELOG (2026-11-09 on) | pair-contact era surface detection | superseded by the facet skin; no use expected |
| `tl.cond_max` (30), `tl.smin_min` (0.025): guards on the correction matrix | SPEC-TL 3.11 | defaults, never varied in a spec | not checked whether they ever trigger on I1; worth one look in the Stage 2 preflight |

## B. Usable for the step back (reduced-order route)

| What | Where | Status | Relevance |
|---|---|---|---|
| **κ table (switch radius)** from quads at R/256: converged for Al800, Al1000, Cu500, Cu700, Ni600 (κ 1.02–1.17); Cu900, Ni800 not converged | §54; `switch2_*.csv` | done, table branch | a ready kinematic input for the reduced-order model |
| Switch radius a_c from a fitted a(t) converges (2.35 % / 2.88 %) | switch-check-2026-11-18.md | done, thin margins | same |
| CS-20c scoring script (`scripts/ring_k_fit.py`, censored fit) | CS-20c spec | ready | waits on the 11 held-out PDFs |
| Rebound law: Thornton (1997) judged, predictions committed (`e0_law_predictions_2026-12-05.csv`, `scripts/e0_law_predict.py`) | DECISIONS 2026-12-05 | done; WSL B b22 (HG2018a/b e(V)) | e₀(V) input for a capture rule |
| Reduced-order capture rule, spec 1 | multi-particle-tried.md | on hold: ill-posed with a_f = R (Γ needed rises with V) | needs an a_f(V) source; κ table may be it |
| Quad host (2D axisymmetric, Isolid 17) | solver-facts §1 | valid elastic reference (≈ 1 %); plastic Al–Al mesh fails at the jet root (≤ 0.035 t_p at R/256) | kinematics early in contact only |
| Per-particle energy output (`out.energy`, branch `energy-out`, f01cf5b7) | §45 | **not merged into cs14 / cs16** | energy budgets need it re-merged |

## C. Ready or nearly ready for upstream and the methods paper

| What | Where | Status |
|---|---|---|
| **Quad temperature output fix** (`dfuncc.F`: animation TEMP = Gauss-point mean of `LBUF%TEMP`) | branch `quadtemp`, 078380a0f; T-A0 55/55 | output only, small; the tier-1 upstream candidate named in HANDOFF goal 1 |
| Facet-overlap contact (`contact.mode = facet`) | cs13-facet f3d4feb90; §56–§57 | flat coupons exact (ρ_A = 1); registration removed on impacts |
| Point bond rule (`bond.rule = point`) | §58 | ρ_A 0.990–1.021 on the closing press |
| Arena 2 judge (contact-v1.0): plane-strain third-medium contact with exact references, incl. Hertz (C2) | `docs/judge/contact_spec.md`, Gate 6 | tagged; **not yet checked** whether a C2-type Hertz case can serve as the methods paper's outside benchmark |

## D. Ideas recorded but never run, or run and closed

| What | Where | Status |
|---|---|---|
| Partner-aware contact (Peter's idea: a body receives a simplified model of its partner) | fork `hvi/NOTE-2026-11-26-partner-aware-contact.md` | idea note and three toy probes; no solver run |
| Edge resultants around the contact edge (proposal B) | §42 | run; negative (G1 fails) |
| Hot-spot edge metric | fork proposals 2026-11-25 / 26 | dropped (DECISIONS 2026-11-26) |
| Applied-traction twin of G1 | fork proposal 2026-11-26 | not approved |
| Hourglass forms: E spring α, `tl.hg_plastic`, `tl.hg_form = viscous` | §63–§66, §69 | all tested; route closed |

## Maintenance

Add a row when something is built, parked or dropped; mark it when it is picked up again. The modeller updates this
file in the same commit as the DECISIONS entry.
