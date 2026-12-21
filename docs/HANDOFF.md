# Handoff — 2026-12-21: review preparation; α-ladder check running (current state only)

Earlier versions: docs/handoff-archive.md (verbatim copies, the latest from 2026-12-21) and git history.

**Start the next session with:** "Read docs/HANDOFF.md." Then read **docs/REVIEW-BRIEF.md** (orientation: goals,
rules, what converges, what was tried, open questions), docs/STATUS.md (top) and the newest DECISIONS entries.

Branch: `claude/exciting-fermi-qy077p` (`main` is behind; no instruction to keep it in step). Two sessions may write:
`git fetch` and fast-forward before every commit; never force-push. WSL results arrive on `coldspray/opencourant-sph`
and are merged into this branch, then verified from the committed rows.

**Background goals (Peter, 2026-12-13):**
1. **Upstream contributions to OpenCourant, in tiers:** small bug fixes first (for example element-temperature output,
   `quadtemp`); the facet contact interface once it is stable for free bodies, passes an outside benchmark and is clean
   of schemeforge keys; the bond rule only once bond failure converges.
2. **Paper 1 (methods):** a registration-free facet contact and point bond rule for TLSPH.
3. **Paper 2 (physics, the main goal):** a bonding prediction scored against held-out data under the sealed rules.

## Current state (2026-12-21)

- **Route 1(b) (boundary fix) is done** (§72–§76): VCI makes a uniform stress exact; VCIMR conserves momentum in
  motion; on the I1 impact the new host moves u by about one refinement step but keeps the step (D 0.97). A methods
  result, not the cure. Open: the S0 skin loses bonded area at the patch edge (§74).
- **Running:** the α-ladder check (frozen in 380efd9; WSL A task 2026-12-21-a; §77). Does u level off as the hourglass
  spring weakens (α·s → 0)? Classes: floor / collapse breaks / levels off / keeps going / partial.
- **Review preparation:** docs/REVIEW-BRIEF.md is a draft; it is finalised with §77's result before the outside review.
- **Next (Peter):** after §77, the review; the reduced-order model as the physics route (needs a_f(V), G_c data and the
  CS-20c PDFs).

## Sessions and open tasks

| Session | Where | Open task |
|---|---|---|
| Cloud (modeller) | schemeforge, `claude/exciting-fermi-qy077p` | merge and verify §77; finalise REVIEW-BRIEF |
| WSL A | fork `sph-hvi-contact`; results to `coldspray/opencourant-sph` | 2026-12-21-a (α-ladder check, §77) |
| WSL B | — | none open |

## Open for Peter

- The 11 held-out PDFs for the CS-20c test; the calibration PDFs not yet obtained (pdf-wishlist-2026-12-04.md).
- The upstream `quadtemp` fix (goal 1, tier 1).
- Later: Phase 7 (Arena 2 search) against further cold-spray work.

## Hunch budget

**3 of 5:** CS-10, CS-17, CS-20c.
- Parked: CS-26 (2026-12-14, opening does not converge), CS-25 (2026-11-28, not scorable), CS-20 (2026-11-24), CS-14/14b.
- Supported: CS-22b (§31; caveat DECISIONS 2026-11-23).
- Retired: CS-20b (2026-12-02, superseded by CS-20c), CS-12.
- Refuted: CS-24 (2026-11-28, post hoc), CS-23 (§39), CS-22 part 1 (§30), CS-21 part 1 (§28), CS-18b (§20).

Index: docs/research/coldspray-hunches.md.

## Rules that must not be broken

- **Blind test** (coldspray-blind-literature.md, B1–B6): leak-scan every WSL B branch; post-hoc numbers labelled.
- **Frozen files are never edited** (hunches, ladders, specs): verdicts and amendments are dated sections or
  DECISIONS entries, post hoc where results were seen.
- **Process:** predictions committed before runs; rows only from committed binaries; stop rules apply; no tuning
  after a freeze; externally killed runs are rerun, not counted (DECISIONS 2026-11-21).
- **Before any freeze:** check every output quantity, parser key and placeholder against solver-facts.md; list any
  that are not covered as "never read/used before" (coldspray-procedure.md).
- **Iron rules** (CLAUDE.md): never "novel"; record negative results; no invented values; float64.
- **Fork:** Siemens-licensed files stay byte-identical (`hvi/scripts/check_untouched.sh`); PDFs never committed.

## Key files

| What | Where |
|---|---|
| Orientation for a new reader (read first) | docs/REVIEW-BRIEF.md |
| Solver facts | docs/research/solver-facts.md |
| What is already built, parked or dropped (search before proposing a method) | docs/research/built-inventory-2026-12-18.md |
| Decisions | docs/DECISIONS.md (index: `python scripts/decisions_index.py`) |
| Solver log §1–§76 (§77 running) | docs/research/opencourant-verification.md; rows in docs/research/opencourant/results/ |
| Hunches | coldspray-hunches.md (index); recent: cs20c (open), cs20b (retired, not testable) |
| Checks | driver-check-2026-11-17.md, switch-check-2026-11-18.md, softening-check-2026-11-20.md, tlsph-temperature-check-2026-11-21.md, slip-check-2026-11-22.md, band-check-2026-11-24.md (frozen) |
| Ladders (frozen) | sph-contact-ladder.md, sph-tlsph-ladder.md, sph-tlsph-b-ladder.md |
| Multi-particle brainstorm | multi-particle-spec.md, multi-particle-tried.md, multi-particle-brainstorm-2026-11-18.md |
| Readings | data/ge2026_reading.md, data/tang2024_reading.md, data/bonding_methods_reading.md, data/boundary_integration_reading.md, data/profizi2016_reading.md |
| Tasks | docs/research/tasks/wsl-a.md, wsl-b.md |
| Problem as equations (working note) | docs/research/problem-formalism.md (checks: scripts/formalism_check.py) |
| Archives | docs/handoff-archive.md, docs/status-archive.md |
