# Handoff — 2026-12-01: R/32 θ5 check NOT DETERMINABLE (§47 merged); next step is Peter's (current state only)

Earlier versions: docs/handoff-archive.md (verbatim, 2026-11-21; track state at the pause, 2026-11-27) and git history.

**Start the next session with:** "Read docs/HANDOFF.md." Then read docs/STATUS.md (top), DECISIONS 2026-12-01
and the result sections of docs/research/sweep-r32-check-2026-11-30.md and dissipation-sweep-2026-11-29.md. Peter
chooses the next step.

Branch: `claude/exciting-fermi-qy077p` (`main` is behind; no instruction to keep it in step). Two sessions may write:
`git fetch` and fast-forward before every commit; never force-push.

## Current state: R/32 θ5 check NOT DETERMINABLE (§47 merged); next step open

- **§47** (DECISIONS 2026-12-01): the AL32off θ5 run is invalid (B max 1.0251 > 1.02); not determinable; nothing
  read. α 2 is not stable at R/32. Spec §6: no rerun at another setting.
- **Peter (2026-12-01) leans to option 3 (build on what converges) and 5 (length ℓ).** Drafted, nothing frozen:
  docs/research/softening-off-check-2026-12-01.md (the gate for ℓ) and docs/research/ac-hunch-scoping-2026-12-01.md
  (a_c hunch = CS-20 with k fixed; no unseen test data). Softening-off check MIXED (§48 merged, DECISIONS 2026-12-02):
  e between, substrate E_int not softening-driven; e's absolute step only 20 % smaller. **ℓ path CLOSED** (Peter,
  DECISIONS 2026-12-02).
- **Ring radii (approved 2026-12-02; WSL B task b15):** extract r_in from exposed ring sources (Panova &
  Schuh 2024, Tang 2024/2025, Bae 2008, King 2010, Li 2026) as calibration for CS-20's k, plus a title-only search
  split before opening. **Merged 2026-12-02;** split data/ring_split_2026-12-02.csv (13 held out, 23 calibration).
  In-sample k ≈ 2–3 (up to 5.6) vs simulated 1.13 (ac-hunch-scoping, calibration reading).
- **Ring-k rule result (2026-12-02): SCATTERS** (σ̂ 0.60 vs 0.25, median 3.77; every variant above the bar).
  Peter chose an ex-post calibration group (C1–C3: Panova + Tang, k̂ 2.60). **CS-20b REGISTERED**
  (frozen 2026-12-02; count 3 of 5). **Result: NOT TESTABLE** (b17: 6 of 13 screened, none passes
  C1–C3). Proposal to Peter: park it.
- **Calibration data (DECISIONS 2026-12-01):** B1 waived for calibration; held-out split frozen
  (data/calibration_split_2026-12-01.csv: 8 calibration, 5 held out, never opened until a prediction is frozen).
  WSL B task b14 merged (12 v_cr rows `C-…`, 2 ring bounds; leak scan clean). Next: Peter decides on drafting the a_c
  route R-b hunch on these rows.

- **Sweep result** (DECISIONS 2026-11-30; spec result section): θ_min = θ5 (α 2, q1 0.01). e(off) **not
  dissipation-driven** (drift 0.44 → 0.38); substrate E_int **between** (drift halves to 3.2 %, but R/16 overshoots the
  R/32 θ0 baseline, which carries θ0's dissipation); ΔE_sub(2.5) between. Only α = 2 is stable on both meshes.
- **r2 result** (§45): nothing converges at the interface layer; the global impact (e, a) does not converge.
- **Options put to Peter (2026-11-30):** (A) one R/32 run at θ5 (about 10 h) under a short frozen spec, to give
  substrate E_int a matching baseline; (B) stop the TLSPH convergence line for rebound and interface quantities and
  choose what replaces it (e.g. Phase 7); (C) not recommended: adopt α 2, q1 0.01 as the impact default.
- **Peter chose A (2026-11-30).** Spec frozen (shrink clause kept); result above.
- WSL A keeps `~/oc_runs/hvi_sweep` (19 GB) and the §45 `out.energy` files until Peter decides.
- **Parked convergence survey:** candidates and rule below; premise weakened by the global drift.

- **Peter's priority** (DECISIONS 2026-11-28): "Finding something that converges has priority now."
- **CS-25 done:** undetermined, because the judged rows H20-04/05/07 have no v_cr window (drafting error); parked.
  Reported: reversal symmetry fails (0.711, 0.764). Count 2 of 5.
- **Procedure:** Peter declined changes (2026-11-29: "no change of procedure"); the proposed presence check and
  the pre-freeze rule for open facts are not adopted.
- **Known about convergence (record):** a(t) converges; annulus plastic work, pressure-slip history, ring stretch,
  v_edge and ring Y do not (driver check); e(off) drifts 14 % R/16 -> R/32 (§30); the edge field is singular
  (problem-formalism §2(c)); lesson of 2026-11-24: build criteria from finite (energy-type) quantities.

## State in brief (2026-11-28)

- **Phase 6: Gate 6 PASSED** (2026-11-27). Judge contact-v1.0 (6eef4c9, tag); Target D pre-registered (a722ef0).
  - The step 7 rediscovery shortfall is recorded: calibration K1 rediscovered 0 of 2 zoo media and filled 19 archive
    cells.
  - Six Target D hunch drafts sit in ledger/drafts/d7_*, not registered. Hunch 1's text needs a fix: its term also
    acts in biaxial tension.
  - **Phase 7 (search in Arena 2) not started.**
- **Repository clean-up done** (docs/reports/2026-11-27-repo-cleanup.md): `coldspray/*` branches deleted except
  `coldspray/opencourant-sph` (recreated for WSL A results).
- **Cold spray UNPAUSED** (DECISIONS 2026-11-27); resume conditions of 2026-11-24 still unmet.
  - Kernel completion, Stage A: **both forms fail** (§43). No Stage B.
  - **CS-24 refuted** (post hoc; DECISIONS 2026-11-28): substrate effusivity does not order the mismatched pairs.
    Heated-substrate shifts are 2.6–5× the thermal-partition prediction.

## Sessions and open tasks

| Session | Where | Open task |
|---|---|---|
| Cloud (modeller) | schemeforge, `claude/exciting-fermi-qy077p` | Peter: freeze/register CS-20c (retiring CS-20b); merge b18 (source index) when WSL B pushes |
| WSL A | fork `sph-hvi-contact` `energy-out` (new, from `27e53d5f0`); results to `coldspray/opencourant-sph` | task 2026-12-02-a (delete §46–§48 raw files) |
| WSL B | branch `coldspray/sources-index` | task 2026-12-02-b18 (source index) |

## Open for Peter

- The next task under the convergence priority.
- The proposed presence check before a freeze.
- Later: Phase 7 (Arena 2 search) vs further cold-spray work.
- Small open items:
  - the B4 exposure log entry for the Tang 2024 snippet (details with the desktop session);
  - hunch-preview hunch 1's mechanism text.

## Hunch budget

**3 of 5:** CS-10, CS-17, CS-20b.
- Parked: CS-25 (2026-11-28, not scorable), CS-20 (2026-11-24), CS-14/14b.
- Supported: CS-22b (§31; caveat DECISIONS 2026-11-23).
- Retired: CS-12.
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
| Solver facts (read first) | docs/research/solver-facts.md |
| Decisions | docs/DECISIONS.md (index: `python scripts/decisions_index.py`) |
| Solver log §1–§48 (§49 next) | docs/research/opencourant-verification.md; rows in docs/research/opencourant/results/ |
| Hunches | coldspray-hunches.md (index); recent: cs22b (supported), cs23 (refuted) |
| Checks | driver-check-2026-11-17.md, switch-check-2026-11-18.md, softening-check-2026-11-20.md, tlsph-temperature-check-2026-11-21.md, slip-check-2026-11-22.md, band-check-2026-11-24.md (frozen) |
| Ladders (frozen) | sph-contact-ladder.md, sph-tlsph-ladder.md, sph-tlsph-b-ladder.md |
| Multi-particle brainstorm | multi-particle-spec.md, multi-particle-tried.md, multi-particle-brainstorm-2026-11-18.md |
| Readings | data/ge2026_reading.md, data/tang2024_reading.md, data/bonding_methods_reading.md, data/boundary_integration_reading.md, data/profizi2016_reading.md |
| Tasks | docs/research/tasks/wsl-a.md, wsl-b.md |
| Problem as equations (working note) | docs/research/problem-formalism.md (checks: scripts/formalism_check.py) |
| Archives | docs/handoff-archive.md, docs/status-archive.md |
