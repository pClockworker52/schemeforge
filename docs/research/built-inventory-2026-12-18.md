# What we have already built (index, 2026-12-18)

An index, not a register. It says what exists, where it is recorded, its status and why it might matter now.
**Numbers live only in solver-facts.md, the verification log and the results rows;** follow the pointer for them.

Why this exists: on 2026-12-18 the modeller proposed a boundary-consistent integration without first finding that
VCI and VCIMR had been built and parked in November. **Before proposing a method, search this file, solver-facts.md,
DECISIONS.md and the fork's `hvi/CHANGELOG.md`.** Added 2026-12-22: also search the ledger multi-particle-tried.md, the
`scout/` triages and length-scale-note-2026-11-20.md. The same holds for ideas and arguments in notes and briefs, not only
for specs: heat conduction and the physical length were both presented again that day as if they were open.

Status words: **in use**, **parked** (can be picked up), **closed** (tested, negative or superseded), **ready**
(built, not yet used for its purpose), **idea** (never run in the solver).

## A. Boundary and surface treatment

| What | Where | Status | Why it matters now |
|---|---|---|---|
| VCI and VCIMR (`tl.vci`, `tl.vci_mr`) | §23.2, §24; solver-facts §3; fork `hvi/VCI-DESIGN.md` | route 1(b) done: Stage 1 passed (§72); Stage 2 failed at R1 (§73, §74), continued, VCIMR selected (§75); Stage 3 moves only (§76) | methods result; not the drift's cure |
| BCT, boundary-consistent traction (`tl.bct`, `tl.bct_guard`, `tl.bct_rule`) | §20–§21, §23.1; solver-facts §3 | closed | the earlier boundary fix; its failure modes (changing patches, energy) are what Stage 2 must test |
| F1 / F2 fitted faces | §23.2; solver-facts §3; §70 D3–D4 | F2 in use until 1(b) replaces it; F1 closed | |
| Facet vertex offset key (`contact.facet_offset`) | §72; branch `cs21-vciskin` | in use | needed for the sphere's radial offsets |
| Facet plane mask (`contact.facet_plane`) | §73; branch `cs22-facetplane` | built, S0 passed | closes the contact strip at the symmetry planes |
| Skin load on layer 1 only (K skin) | §71; solver-facts §3 | closed (moves only) | the deck-only realisation is reused by Stage 1 |
| Kernel completion across a TL contact | §43; solver-facts §3 | closed | a contact-side alternative |
| Pair-era surface detection (`surface.analytic`, `surface.normal`, `surface.area`, `surface.detect`, `contact.gap`) | fork `hvi/CHANGELOG.md` | closed (superseded by the facet skin) | |
| Correction-matrix guards (`tl.cond_max`, `tl.smin_min`) | SPEC-TL 3.11 | defaults, never varied | check in the Stage 2 preflight whether they trigger |
| Hourglass forms (E spring, `tl.hg_plastic`, `tl.hg_form = viscous`) | §63–§66, §69, §77; solver-facts §3 | closed (§77: α-ladder floor at α 1.25, no limit) | |

## B. Inputs for the step back (reduced-order route)

| What | Where | Status | Why it matters now |
|---|---|---|---|
| κ table (switch radius across speeds and materials) | §54; `switch2_*.csv` | ready | kinematic input. It cannot supply a_f(V) (corrected 2026-12-22): these quad runs stop at 0.02–0.08 D/V, long before the contact reaches its final radius |
| Switch radius from a fitted a(t) | switch-check-2026-11-18.md; solver-facts §1 | ready (thin margins) | same |
| CS-20c scoring (`scripts/ring_k_fit.py`) | CS-20c spec | ready | waits on the held-out PDFs |
| Thornton rebound law and its predictions (`scripts/e0_law_predict.py`) | DECISIONS 2026-12-05; WSL B b22 | ready | e₀(V) input |
| Reduced-order capture rule, spec 1 | multi-particle-tried.md | parked (ill-posed as written) | |
| Quad host (2D axisymmetric) | solver-facts §1 | ready as an elastic reference; closed for plastic Al–Al after early contact | |
| Per-particle energy output (`out.energy`) | branch `energy-out`; §45 | parked; not merged into cs14 / cs16 | energy budgets need it re-merged |

## C. Upstream and the methods paper

| What | Where | Status |
|---|---|---|
| Quad temperature output fix | branch `quadtemp`; solver-facts §1 | ready (the tier-1 upstream candidate) |
| Facet-overlap contact (`contact.mode = facet`) | §56–§57; solver-facts §3 | in use |
| Point bond rule (`bond.rule = point`) | §58–§59 | parked with in-solver bonding |
| Arena 2 judge with exact contact references, incl. Hertz | `docs/judge/contact_spec.md` | ready; not yet checked as an outside benchmark |

## D. Ideas and proposals

| What | Where | Status |
|---|---|---|
| Partner-aware contact (Peter's idea) | fork `hvi/NOTE-2026-11-26-partner-aware-contact.md` | idea (toy probes only) |
| Edge resultants around the contact edge (proposal B) | §42 | closed |
| Stronger rate hardening (viscosity) at 10⁷–10⁹ s⁻¹ instead of JC's C = 0.001 | scout/bond-triage-2026-12-22.md section 3 | idea (named in passing 2026-11-15, 12-14, 12-17; paper estimate only) |
| Friction before bonding, with bond strength growing with friction work | scout/bond-triage-2026-12-22.md; DECISIONS 2026-11-22 | idea |
| Thin slice of a cylinder on a block (plane strain, our TLSPH and contact), to reach R/64 | §78; thin-slice-check-2026-12-22.md | built and run (engine `cs23-facetmw` 6661b34ac, decks `ts_cs26.py`, plane-strain quad reference): not only the spring; overshoots the quads at 200 m/s |
| Stress points instead of the hourglass spring; first step: zero-energy modes of a small block with a free surface | host-brief and host-triage 2026-12-17; scout/bond-triage-2026-12-22.md | idea, never built; **not supported since §78**: a weaker spring makes the surface flow worse against the quads |
| Hourglass work against the outward surface flow (virtual work) | §78.18 | done on the slice: R/16 0.5–1.3, R/32 0.2–0.5 of the plastic power, against the flow (softening off) |
| Independent 2D reference without hourglass spring or tangling | scout/bond-triage-2026-12-22.md section 4; driver-check 2026-11-17 | idea; the 2D ALE element here fails Hertz (§5.4) |
| Hot-spot edge metric | fork proposals 2026-11-25 / 26; DECISIONS 2026-11-26 | closed (dropped) |
| Applied-traction twin of G1 | fork proposal 2026-11-26 | closed (not approved) |

## Maintenance

Add a row when something is built, parked or dropped; change its status when it is picked up or closed. Do it in the
same commit as the DECISIONS entry. Never add numbers here.
