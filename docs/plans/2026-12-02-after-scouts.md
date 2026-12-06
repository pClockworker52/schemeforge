<!-- Approved by Peter in chat 2026-12-02 (plan mode, ExitPlanMode); copied verbatim from the session plan file. -->

# Plan: after the scouts (Gemini, ChatGPT; Fable skipped for cost) — 2026-12-02

## Context

The condensed problem (docs/research/problem-condensed-2026-12-02.md) and formalism §5 went to two outside models
with the two-pass scout brief. Both answers are in hand (Gemini filed: docs/research/scout/gemini-2026-12-02.md;
ChatGPT uploaded, not yet filed). Peter: file the ChatGPT passes, skip Fable, then write a plan.

**What the scouts agree on (2 of 2):**
- **Calibrating on integral observables fixes identifiability, not mesh dependence.** δ_c tuned inside the TLSPH host
  at one mesh calibrates an artefact (Gemini §4; ChatGPT "Where I disagree"; ChatGPT check: the R/16 → R/32 step in
  e_off² is about 23 % of the R/16 rebound energy, so any in-solver adhesion signal must beat that).
- **L2 first** (single-splat bonded-area map + load on the same splat). **L3 (flattening) cannot fix k**: ChatGPT
  gives a one-parameter family of order-preserving radial maps with the same flattening ratio and different
  φ(a_c). **L5, L6 dropped; L4 only conditionally; L7 promote if a matched series exists.**
- **L1 (rebound drop) is an energy-budget check, not a G_c measurement** by itself (needs a no-bond reference, the
  fractured area, other energy channels).

**What each adds:**
- Gemini: split the work into a **reduced-order model** (converged a(t), a_c → CS-20c ring → energy rule with an
  independent G_c), mesh-independent by construction, and **R2 in the solver**, blocked by the host. New observables:
  L8 crater depth / rebound below v_cr (host validation); L9 v_cr against impact angle.
- ChatGPT: **G_c from interfacial crack growth** (compliance method: G = (P²/2) dC/dA on a microcantilever /
  wedge / peel of a matched interface), the only proposed observable that measures work per new crack area;
  **a cheap first simulation test**: does the bond law dissipate G_c·A₀ on a prebonded patch, independent of
  spacing, grid offset and neighbour-list padding (eq. 12 gives each pair area s² and breaks a bond when the pair
  leaves the list); **substrate markers** to separate formation radius from radial transport; a capture rule
  G_c A_elig(V) ≥ ½ m (e₀ V)² as a later cross-check; a bilinear law needs a second traction datum besides G_c.

## Recommended plan

### Step 0 — record (cloud, now)
- File the ChatGPT answer verbatim as `docs/research/scout/chatgpt-2026-12-02.md`, with a modeller's triage section
  (B4 exposure check: two links, both general numerical/fracture methods, no cold-spray values → nothing to log;
  disposition of its six ideas against multi-particle-tried.md; verify its e_off² arithmetic from §30 values).
- `docs/research/scout/synthesis-2026-12-02.md`: agreement table, the reduced-order/R2 split, the ranked
  observables (L2, crack-growth G_c, L7, L8, markers; L1 as budget check; L3/L5/L6 dropped as calibration).
- Update problem-condensed §6/§7 with a dated "after the scouts" section (no rewrite of the earlier text).
- DECISIONS entry, STATUS, HANDOFF. Commit, push.

### Step 1 — simulation check: cohesive work on a prebonded patch (WSL A; spec first, Peter freezes)
- Spec `docs/research/cohesive-work-check-2026-12-0x.md`, `kind = check`, no hunch slot. ChatGPT's "first test":
  two elastic TLSPH blocks, BCT off, one flat prebonded patch of reference area A₀, pure-opening cohesive law with
  fixed G_c; spacings s, s/2, s/4; aligned and half-cell-shifted skins; judged W_cohesive/(G_c A₀) within 5 % on all.
  Second item: compressed slide-and-reopen at two neighbour-list paddings, lost bonds and work compared.
- Facts check against solver-facts §3 (bond law eq. 12, `bond.stick`, interface file fields, the D-3 bonded-block
  rung of §26 as the existing pattern to reuse); list any never-read output.
- Outcome rule fixed before runs: pass → pair representation stays, effort goes to the independent G_c; fail →
  persistent-area prototype becomes a candidate (Peter decides).

### Step 2 — literature title search b20 (WSL B; task written now, starts on Peter's go)
Title-only, as b13 / b15 / b19 (Crossref, drop every DOI already in sources.csv inside the script, nothing opened).
Strata, one `target` column:
- **T-L2** single-splat adhesion / pull-off / shear tests with a bonded-area map on the same splat;
- **T-Gc** interfacial fracture toughness of cold-spray or impact-bonded interfaces with crack growth
  (microcantilever, wedge, peel, DCB);
- **T-L7** single-particle impacts across controlled oxide thickness with interface maps or rebound;
- **T-L8** single-particle rebound coefficient / crater depth below v_cr (LIPIT, micro-ballistic);
- **T-mark** registered surface markers or features across the interface (formation vs transport);
- **T-L1** rebound coefficient across v_cr (budget check only).
Then the modeller leak-scans and splits by DOI hash per stratum (pattern `scripts/ring_split_2.py`) before any is
opened. Calibration thirds may be opened for method screening; held-out thirds stay closed.

### Step 3 — CS-20c test (unchanged; waits on Peter)
Peter gathers the 11 held-out PDFs (7 from ring_split_2026-12-02, 4 from ring_split_2_2026-12-02). WSL B screens
W1–W3 from methods and captions first (b17 pattern), then extracts; modeller scores by the frozen rule
(scripts/ring_k_fit.py censored fit). CS-20c stays sealed until then.

### Step 4 — reduced-order model, only after Steps 1–3 deliver
Draft (not register) a reduced-order bonding model: converged kinematics (eq. 15–16), CS-20c ring for the eligible
area, an energy capture rule with G_c from T-Gc data, e₀(V) from T-L8 data; training and held-out sources named before
any value is read. Registration would take hunch slot 4 of 5 and needs Peter. No solver bond-law calibration (R2)
until the host's e(off) drift is understood.

## Not in the plan (scouts' ideas dropped or parked, recorded in the synthesis)
G1/G5/G6 and ChatGPT 6 (hardness) — tried or variants with low revised odds; ChatGPT 2 (first-contact wave precursor)
— variant of CS-20, 20 %; ChatGPT 3 (two-sided ejection) — 15 %, park; L9 angle — note only, no stratum unless Peter
wants it.

## Files
- New: docs/research/scout/chatgpt-2026-12-02.md, docs/research/scout/synthesis-2026-12-02.md, the Step 1 spec,
  `scripts/ring_split_3.py` (later, Step 2 split; copy of ring_split_2.py with a `target` stratum).
- Edited: docs/research/problem-condensed-2026-12-02.md (dated section), docs/research/tasks/wsl-a.md, wsl-b.md,
  docs/DECISIONS.md (+ `scripts/decisions_index.py`), docs/STATUS.md, docs/HANDOFF.md.

## Verification
- Step 0: blind check of the filed answers (search held-out first authors / DOIs from the three split files: 0 hits
  expected); `python scripts/decisions_index.py`; `git status` clean after push.
- Step 1: spec model checks before runs; Peter freezes; WSL A commits script before data; modeller recomputes the
  verdict from the committed rows (as done for §49).
- Step 2: leak scan of b20 against all held-out lists and sources.csv before the split; split committed before
  opening.
- Gates: every freeze and every hunch registration is Peter's.
## Update 2026-12-04
Step 1 failed (§51) and its follow-ups (count-area-once, pre-checks U and F, §52–§53) showed the pair contact itself is
registration-dependent. In-solver bonding is parked (DECISIONS 2026-12-04). Step 4 starts now as a skeleton draft
(rom-draft-2026-12-04.md); Steps 2–3 feed it (b20 split done; b21 prepared; CS-20c PDFs pending).
