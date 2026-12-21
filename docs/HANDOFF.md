# Handoff — 2026-12-02: CS-20c registered; options for its test prepared; next step is Peter's (current state only)

Earlier versions: docs/handoff-archive.md (verbatim, 2026-11-21; track state at the pause, 2026-11-27) and git history.

**Start the next session with:** "Read docs/HANDOFF.md." Then read docs/STATUS.md (top),
**docs/research/cs20c-options-2026-12-02.md** (the options to put to Peter), docs/research/coldspray-hunch-cs20c.md
and the DECISIONS entries of 2026-12-02. Peter chooses an option.

Branch: `claude/exciting-fermi-qy077p` (`main` is behind; no instruction to keep it in step). Two sessions may write:
`git fetch` and fast-forward before every commit; never force-push.

## Current state (2026-12-02)

**Background goals (Peter, 2026-12-13; not a plan, keep in view when choosing next steps):**
1. **Upstream contributions to OpenCourant, in tiers.**
   - Small bug fixes first, for example element-temperature output (`quadtemp`).
   - The facet contact interface once these hold: it is stable for free bodies, it passes an outside benchmark, and it
     is clean of schemeforge keys. Read the contribution rules and contact the maintainers early.
   - The bond rule only once bond failure converges.
2. **Paper 1 (methods): a registration-free facet contact and point bond rule for TLSPH.** It needs:
   - a resolved or explained bond-failure convergence;
   - an outside benchmark (for example an elastic sphere impact);
   - a prior-art and referee label;
   - the rebound drift characterised.
3. **Paper 2 (physics): a bonding prediction scored against held-out data** (CS-20c or a successor) under the sealed
   rules. This is the main goal.

**Newest (2026-12-17, §70, diagnostic week; verified):** outcome row "D3 defect". Under a uniform stress the F2
substrate layers carry the surface load as 1.011 / −0.011 on layers 1 / 2, but the F2 skin hands contact loads to them
as 1.474 / −0.474 (E_vw 0.48; plain cubic surface 0.022). The reviewers' curvature-drag diagnosis is not confirmed
(D2 |Q| 0.0036 against 0.1). D1: viscous runs mixed, G16 scattered ("smooth" unreachable with 0.05 R bins). D4: 0.454 s
missing per column. D5 neither (S 0.063 / 0.129). Static, elastic tests: the defect's share of the impact excess is
not measured. **Next (Peter):** a skin/integration repair at the F2 surface (Hillman 2014 relative, or skin weights
that follow the operator), or the step back (reduced-order route); the step-back preparation may start in parallel.
WSL A: no open task.

**Update (2026-12-21, later):** α-ladder check (does u level off as the hourglass spring weakens?) frozen as drafted
in 380efd9; WSL A task 2026-12-21-a open (§77).

**Before (2026-12-21, §76, verified):** route 1(b) Stage 3 **moves only**. The boundary-consistent host (plain
lattice, S0 skins, VCIMR) lowers u at R/16 by about one refinement step (S_V 0.99, against refinement) and keeps the
R/16 → R/32 step (D_V 0.97; VCI off 0.98). It is the third boundary treatment that keeps the step (F2, K skin §71,
this), so the drift is in the bulk plastic flow, not at the boundary. Route 1(b) is a methods result. **Next (Peter):**
the step back (reduced-order model) as the physics route; whether route 1(b) goes into the methods paper or upstream.

**Before (2026-12-20, later):** Stage 3 (VCI impact check) frozen as drafted in 1aeb741 / fdc8e3e; WSL A task
2026-12-20-a open (§76).

**Before (2026-12-20, §75, verified):** route 1(b) Stage 2 continued: R2 passes for both forms; in R3, plain VCI
fails the momentum rule (sphere drift converges 0.76 per halving, limit 0.6) and VCIMR passes. **VCIMR selected**; the
plastic smoke run is valid. §73's verdict stands. Open: the skin's edge loss in bonded area (§74), the coupon traction
drop; the VCI work (5.7 % of KE0 in the plastic run) to be reported. **Next (Peter):** Stage 3 spec (I1 without bonds,
VCIMR, R/8–R/32).

**Before (2026-12-19, later):** Peter: continue Stage 2 with R2, R3, the selection and R4 (spec section
"Continuation"); R1 stays on record as failed. WSL A task 2026-12-19-c open (§75).

**Before (2026-12-19, §74, verified):** the R1 failure is the S0 skin's alone, and it is geometric: the coupons are
fully kinematic (every node prescribed), so they could never test VCI (modeller's error in the Stage 2 spec). The
skin loses bonded area only in a 1 s band at the overlap edge and lowers the coupon contact traction by 3.8 % / 1.9 %
at s = 0.5 / 0.25 µm. VCI in motion is untested. **Peter decides:** R2–R3 now with R1 on record as failed (skin edge
fix before any bonded run), or the skin fix first.

**Before (2026-12-18, later):** the R1 separation check (skin or VCI?) is frozen as drafted in 5dd16df; WSL A task
2026-12-19-b open (§74).

**Before (2026-12-18, §73, verified):** route 1(b) Stage 2 **fails at R1**. The strip closure (S0) passes. On the
§56 bond coupons, 3 of 13 stay within 10⁻³: blocks with offset or rotated lattices lose bonded area first order in s
(1.5 % at s = 1 µm), FU 0.6 %. The skin change and VCI were switched on together, so the cause is not separated.
R2–R4 not run. The spec has no outcome row for this: **Peter decides** (separating diagnostic, continue to R2–R3
with R1 on record as failed, or the step back).

**Before (2026-12-18, §72, verified):** route 1(b) Stage 1 passes: with VCI and one facet set per body, a uniform
stress is exact on slab, substrate block and sphere (21 / 21 cells). For Stage 2: the contact facets must reach the
symmetry planes (½ s strip missing); engine `cs21-vciskin` 66a438cb6. Stage 2 (VCI rung check) frozen as drafted in a9ee3d8;
WSL A task 2026-12-19-a open (§73).

**Before (2026-12-18, later):** Peter chose route 1(b) (plan `docs/plans/2026-12-18-boundary-fix.md`; Q1–Q4
accepted). Stage 1, the VCI static check, is frozen (as drafted in dda2f23); WSL A task 2026-12-18-c open (§72).

**Before (2026-12-18, §71, verified):** skin-weight check **moves only**. The K skin lowers the substrate surface
displacement at every mesh (K / B 0.69 / 0.74 / 0.78), but the R/16 → R/32 step stays (D_K 0.94). The mismatch is real,
not the drift's cause. Reported post hoc: e(off) with K 0.0717 / 0.0441 / 0.0453. Next (Peter): 1(b) or step back.
WSL A: no open task.

**Before (2026-12-17, later):** Peter froze the skin-weight check (`skin-weight-check-2026-12-17.md`, as drafted in
df85ba6): the substrate skin hands contact loads to layer 1 only; K8 / K16 / K32. WSL A task 2026-12-18-b open (§71).

**Before (2026-12-16, §66):** with thermal softening off, the yield-stress hourglass spring runs validly, but the substrate surface layer disorders (guard 9.1× the E-spring baseline). So melting was not the reason §65 failed. Together with §63–§65: at R/16 this TLSPH host either holds the surface layer with a stiff numerical spring that sets its flow (α·s), or lets it disorder with the physically scaled spring. WSL A has no open task. The guard-meaning check (noise or sharp layered shear; zero compute, post hoc) is drafted (`guard-meaning-check-2026-12-16.md`) and is frozen (1074c39); WSL A task 2026-12-16-a is open (§67). WSL A stopped on a cutoff miss (the layer 1–2 gap is 1.054 s, over the 1.05 s cutoff); amendment 1 adopted (Peter): cutoff 1.06 s, judged on it. **§67 result: mixed** (verified): G16's disorder is a coherent, growing pattern (C_in 0.689), not zig-zag noise, and not a clean slide of the surface layer on layer 2 (C_cross 0.036; layers 1–2 −0.061). Task closed; WSL A has no open task. Open for Peter: a viscous hourglass form, a step back on the host, or a pair-law surface-flow comparison (post-processing; does the excess predate the facet contact — §41/§45 suggest yes). **§68 result: host** (verified): with the old pair-law contact the substrate surface excess still grows 0.725 as fast as with the facet contact, same direction. So it belongs mainly to the TLSPH substrate (hourglass spring), was in every pair-law result since §26, and a TLSPH particle substrate would inherit it. Task closed; WSL A has no open task. Open for Peter: a viscous hourglass form, or a step back on the host. The viscous hourglass check is frozen (as drafted in 4c37bdc). **Result (2026-12-17): V16 valid but the guard fails** (A_hg 4.8× the E-spring baseline; not cap-limited). So none of the three hourglass forms holds the plastic surface layer without setting it, and the hourglass route is closed. §69 pending (task 2026-12-17-a open). Peter reopened one question (amendment 2): stronger viscous amplitude (α_v 10, 20). **Both fail** (guard ratios 3.30 / 2.19; limit 2). §69 merged and verified; task closed; WSL A has no open task. **The hourglass route is closed.** The question on the table: step back on the host (reduced-order route), or a stabilisation of another kind (stress points). Before choosing, Peter sent the two-pass host brief (`scout/host-brief-2026-12-17.md`) to Gemini and Astra; answers filed and triaged (`scout/host-triage-2026-12-17.md`). Both reviewers: the stiff spring resists surface curvature; our disorder guard is circular, so the §65/§66/§69 guard failures need a qualification; one diagnostic week before choosing; step back first for the physics goal. The diagnostic week is frozen (`diagnostic-week-check-2026-12-17.md`, as drafted in c91345a, D5 kept); WSL A task 2026-12-18-a is open (§70). Also open: a viscous hourglass form, or a step back on the host.

**Before (§65):** the hourglass yield-stress switch fails on H16. The run collapses at 0.41 D/V after substrate particles reach zero flow stress (from 10 ns; melting inferred), which leaves them with no hourglass resistance. Nothing was judged. The modeller's reading is that the adiabatic host has no physical resistance for near-molten substrate material, and in the earlier runs only the numerical spring held it. The modeller corrected the reading: melting explains why the switch broke, not the surface excess. The softening-off switch check is drafted (`softoff-switch-check-2026-12-15.md`) and is frozen (3e5caab); WSL A task 2026-12-15-a is open (§66).

**Before (§64):** the α·s collapse check holds (P1 0.199, P2 0.158). The substrate surface flow depends on the hourglass coefficient and the spacing mainly through α·s: halving s acts like halving α. This was not blind, and it shows the scaling, not the mechanism. WSL A has no open task. The key-gated yield-stress hourglass switch check is drafted (`hourglass-yield-switch-check-2026-12-14.md`) and is frozen (f7826f1); WSL A task 2026-12-14-d is open (§65).

**Before (hourglass reading):** `hourglass-reading-2026-12-14.md`. On our LAW4 decks the hourglass spring keeps Young's modulus in plastic zones; the intended switch to the yield stress is coded for LAW2 only. The modeller's hypothesis is that refinement weakens this over-stiff resistance just as lowering α does, which fits §63's sign and size. The α·s collapse check is drafted (`alpha-s-collapse-check-2026-12-14.md`, zero compute, not blind: the values already seen are listed) and is frozen (c625f2f); WSL A task 2026-12-14-c is open (§64). The key-gated LAW4 switch at R/16 and R/32 (a new build) would follow if the collapse holds.

**Before (§63):** the substrate sensitivity check is done (§63). At R/16, the hourglass strength `tl.hg_alpha` moves the substrate surface by about one full refinement step either way (α 2: +1.14, α 10: −0.89). The MLS substrate skin holds it back by half a step. Softening off is partial (0.23). Contact stiffness and the master swap do nothing. WSL A has no open task. For Peter: which follow-up (hourglass first, starting with a zero-compute source reading, or V1 at R/32), and whether heat conduction is pursued (the spec had no row for a partial V5).

**Before (2026-12-14, later):** the retrospective law check is done (§62, row 4). The facet host does not give converged normal opening after rebound, nor converged slip after unloading, so no bond law that reads them (iso, opening-only, gated) can be judged at R/16–R/32. Bond-law work pauses. The refinement excess sits in a substrate surface layer 4–6 spacings deep ("mixed"). WSL A has no open task. On the table for Peter: which host diagnosis (substrate surface layer: F2 skin, hourglass control, penalty k; an isothermal no-bond run; heat conduction in the fork; or step 2, data), CS-26 is parked (Peter, 2026-12-14; budget 3 of 5). Peter chose the substrate surface layer route: the substrate sensitivity check is frozen (2adce9a; `substrate-sensitivity-check-2026-12-14.md`), and WSL A task 2026-12-14-b is open (§63).

**Before (2026-12-13/14):** the bonded-impact check is done (§59). Activation converges, but bond survival does not: failure falls with refinement and carries the R/16 lattice difference, so Q1 "persists" and Q2 is "not converged". WSL A has no open task. The bonded-failure diagnostic is done (§60). The R/16 rim fails by tangential slip of about δ_c after rebound, so A_end at the rim is a threshold outcome. C32 is held. Step 1, the interface-kinematics check, is done (§61): slip does not converge on the facet host, and the error is in the substrate surface layer (lattice-free; about 0.1 R per refinement). CS-26 (opening-only) is registered, not frozen. Both outside reviews say not to freeze it as written (`scout/cs26-review-triage-2026-12-14.md`). The retrospective law check is frozen (a5f399d), and WSL A task 2026-12-14-a is open (§62); its §5 table decides how CS-26 is redrafted.

Open for Peter:
- heat conduction in the TLSPH fork (never assessed; outside the 2026-11-05 stop rule);
- step 2 (data constraining the law).

**Before (2026-12-10, end):** the bonded-impact check is frozen; WSL A task 2026-12-10-b is open (§59, about 45 h of runs). Next: merge and verify §59.

**Before (2026-12-10, late night):** the facet bond-rule check passes (§58), so the `point` rule is the facet bond rule. WSL A has no open task. Next: the bonded-impact check draft (modeller), then Peter's freeze.

**Before (2026-12-10, later+):** the facet bond-rule check is frozen; WSL A task 2026-12-10-a is open (§58). Next: merge and verify §58.

**Before (2026-12-10, later):** Peter chose the bonded-impact route. The facet bond-rule check is drafted (docs/research/facet-bond-rule-check-2026-12-10.md) and waits for Peter's freeze. Then the modeller writes WSL A task 2026-12-10-a (§58).

**Before (2026-12-10):** the facet-impact check is done (§57.4). Registration is removed, the drift is unchanged, and the contact history converges, so the drift is in the TLSPH body. WSL A has no open task. The question on the table, for Peter: a bulk-drift spec, the activation-rule fix plus a bonded-impact spec (this unparks in-solver bonding), or neither. Still open on Peter's side: the CS-20c PDFs, the b20 and b23 calibration PDFs, and the kept run directories (now including the facet-impact run directories; size not reported).

**Before (2026-12-07, night):** amendment 4 adopted; WSL A runs I1 (§57.4). Next: merge and verify §57.4 by spec §3–§4.

**Before (2026-12-07, evening):** I0′ passes, 4 of 4 (§57.3). I1 waits on amendment 4 (draft in the spec), the I1 validity limits. Peter decides; WSL A then runs I1 (task items 6–7, §57.4).

**Before (2026-12-07, later):** Peter adopted amendment 3. WSL A task 2026-12-06-b is reopened with item 5′ (I0′, results in §57.3; I1 only if all four I0′ runs pass). Next: merge and verify §57.3.

**Before (2026-12-07):** §57.2 merged. M3b′ passes, so §56's coupon pass stands on the corrected build a9d2b18b4. I0 (free press) fails in all four runs, from its deck (load about 4 × yield, stretch released in z; the modeller's amendments 1–2), not from the interface; I1 not run. Question on the table: amendment 3 (draft in facet-impact-check-2026-12-06.md: elastic, quasi-static I0′, four runs of about a minute), or straight to I1, or stop. WSL A task 2026-12-06-b stopped, waiting on Peter.

**Before (2026-12-06):** rebound-law check fails (Thornton too low; Cu 0.59). Peter: e₀(V) = measured HG2018b e(V) (calibration); v_cr tests now the non-HG2018b rows (Al, Cu; Ni none). Model spec 1 (rom-spec-2026-12-06.md) ill-posed in preflight, closed (Peter). Scout round 2 filed and synthesised; facet-coupon check PASSED (§56); facet-impact check frozen, WSL A task 2026-12-06-b open (§57). Paths: schemeforge at /mnt/c/Users/peter/schemeforge; fork ~/sph-hvi-contact; runs ~/oc_runs. The fork is readable from the cloud session (pClockworker52/sph-hvi-contact, attached); f01cf5b79 provenance caveat open ; b23 merged and split (10 held out / 19 calibration; screening needs PDFs). DECISIONS and wsl-b.md were truncated 2026-12-03 to 2026-12-06 and are restored (DECISIONS 2026-12-06, Repair).

**Newest (2026-12-05):** facet contact parked; jitter default for TLSPH decks; rebound-law check: Thornton predictions committed, WSL B b22 extracts measured e(V) (HG2018a/b), then the modeller judges.

**Newest (2026-12-04, b21):** screening merged; the model lacks a metal-on-metal e₀(V) and has G_c for one alloy only (White2019). Peter decides the route (see DECISIONS).

**Also (2026-12-04, end):** switch-radius check 2 done (§54): κ table for the model (5 of 7 converged). WSL A has no open task.

**The question on the table (newest, 2026-12-04, night):** in-solver bonding is parked (Peter, option 3). Reduced-
order model skeleton drafted (docs/research/rom-draft-2026-12-04.md, two open questions). Peter's to-dos: the 20 b20
calibration PDFs (WSL B b21, prepared) and the 11 held-out CS-20c PDFs; decide on the kept run directories (~12 GB on
WSL A plus §45's ~11 GB).

**The question on the table (newest, 2026-12-04, evening):** pre-check F not determinable (§53): a rigid
misregistered block never settles; reported f_F 0.28 (s = 0.5 µm) / 0.57 (0.25 µm), never ≥ 0.66. Peter chooses:
facet bond + facet contact spec; a deformable-face check; or park in-solver bonding (R2) and start the reduced-order
model (plan Step 4). WSL A run directories kept (§50–§53, about 12 GB).

**The question on the table (newest, 2026-12-04, later):** pre-check U confirms the under-count (f 0.056, §52):
the pair law's bonded area runs from a few % to 4× with registration. Count-area-once not built. Peter chose pre-check F
first (amendment 2, load-driven press; WSL A task 2026-12-04-b, §53); its f_F scopes the facet work (bond only, or bond
and contact). WSL A run directories kept (§50/§51 8.5 GB, §52 1.5 GB).

**The question on the table (newest, 2026-12-04):** count-area-once suspended at preflight (spec errors; the r < s
activation also under-counts where registration varies, model 8/144 bonded at 9.6°). Amendment 1: WSL A task
2026-12-04-a, engine pre-check U (two runs, no code); its fraction f picks facet-type spec (f < 0.5), amendment 2
(f ≥ 0.9) or Peter.

**The question on the table (newest, 2026-12-03, late):** count-area-once bond spec drafted
(docs/research/count-area-once-2026-12-03.md, not frozen); **Frozen 2026-12-03** (36c702b); WSL A task 2026-12-03-c open,
results in §52. b20 merged and split (10 held out / 20 calibration).

**The question on the table (newest, 2026-12-03, night):** the cohesive-work check **fails** (§50–§51; DECISIONS
2026-12-03): the pair bond books 1× G_c A₀ on aligned grids and exactly 4× on half-shifted grids, and the work done
follows (2.81 / 3.48 / 3.75 → 4). Peter decides whether to design a count-area-once prototype. WSL A run directories
(8.5 GB) kept. Older items below.

**The question on the table (newest, 2026-12-03):** cohesive-work check §50 is **not determinable** (O1 invalid by its
pre-pull residual; deck approach too fast). Reported: offset grids bond (2n − 1)² pairs against n² aligned, so the bonded
area is overcounted ×3.4–3.7 (→ 4). Peter chose the rerun: amendment 4 in the spec; WSL A task 2026-12-03-b open (§51; merge and recompute ρ from the rows).
WSL A run directories (3.6 GB) kept.

**The question on the table (latest):** the plan after the scouts (docs/plans/2026-12-02-after-scouts.md, approved).
Step 1 (docs/research/cohesive-work-check-2026-12-02.md) is **frozen** (db912c8; DECISIONS 2026-12-03) and WSL A
task 2026-12-03-a is open: merge §50, recompute the verdict from the rows. WSL B task b20 is released (title search, six strata): leak-scan and split per target before opening. Peter to: (3) gather the 11 held-out PDFs for CS-20c
(ring_split_2026-12-02 held_out not screened in b17, and ring_split_2_2026-12-02 held_out). Scout answers and
synthesis: docs/research/scout/. Fable was skipped (cost).

**Earlier on the table:** what next, now that CS-20c option E has **failed** (stretch check, §49, merged;
DECISIONS 2026-12-02 "Stretch check fails"): particle-skin λ at a_c 1.317 / 1.475 / 1.662, not converging. CS-20c waits
for its literature test (b19 open; the 7 closed papers if Peter gathers them). Open: delete the §45 files (~11 GB)? WSL B task b19 (option B) is **released**.

**How we got here (convergence priority of 2026-11-28; every line recorded as a negative or open result):**
- TLSPH convergence: interface energies do not converge (§45); the damping sweep is mixed (§46); R/32 at low damping
  is invalid (§47); softening off shows thermal localisation carries at most about a fifth of the drift (§48), so the
  **ℓ path is closed** (DECISIONS 2026-12-02). Only a(t) and the switch radius a_c (2D quads) converge.
- **Calibration data unblinded** (DECISIONS 2026-12-01): B1 waived for calibration; held-out splits frozen before
  opening: v_cr (data/calibration_split_2026-12-01.csv: 8 calibration, 5 held out, still closed) and ring radii
  (data/ring_split_2026-12-02.csv: 23 calibration, 13 held out).
- **Ring constant k scatters** across sources (σ̂ of ln k 0.60 vs 0.25; ring-k-rule-2026-12-02.md; figure
  docs/research/figures/ring-k-scatter-2026-12-02.png). Whole-interface methods sit at k ≈ 2–3.4, single sections
  scatter (figure ring-k-all-2026-12-02.png).
- **CS-20b** (k 2.60, criteria C1–C3) was **not testable** (b17: 6 of 13 held-out ring papers screened, none passes) and
  is **retired**. The 6 opened held-out ring papers are now calibration (ex-ex-post).
- **CS-20c registered** (W1–W3, k 2.72; ex-ex-post). Its test sources are not yet gathered: the 7 never-opened held-out
  ring papers (Peter to obtain) and/or new candidates from b19.
- **Source index:** docs/research/data/sources.csv (170 sources; may-open / held-out status, files, tasks, rows). Every
  WSL B task updates it in the same commit as its data.

**Hazards:** do not open `coldspray-papers/HELDOUT_*` or the zip `Fw_ Antw_ [EXTERN] Fw_ Papers, please.zip` (may hold
Reddy 2022, held-out v_cr). Leak-scan every WSL B branch against both held-out lists before merging.

**Still open for Peter (older):** CS-25 parked; the B4 exposure log entry for the Tang 2024 snippet; hunch-preview
hunch 1's mechanism text; Phase 7 (Arena 2) vs further cold-spray work; the §45 `out.energy` files on WSL A
(~11 GB, kept).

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
| Cloud (modeller) | schemeforge, `claude/exciting-fermi-qy077p` | Peter's choice among the CS-20c options (cs20c-options-2026-12-02.md) |
| WSL A | fork `sph-hvi-contact` `energy-out` (new, from `27e53d5f0`); results to `coldspray/opencourant-sph` | 2026-12-03-a (cohesive-work check) open. §45 `out.energy` files kept until Peter decides |
| WSL B | — | b19 closed (merged, split); b20 open (released 2026-12-03) |

## Open for Peter

- The next task under the convergence priority.
- The proposed presence check before a freeze.
- Later: Phase 7 (Arena 2 search) vs further cold-spray work.
- Small open items:
  - the B4 exposure log entry for the Tang 2024 snippet (details with the desktop session);
  - hunch-preview hunch 1's mechanism text.

## Hunch budget

**3 of 5:** CS-10, CS-17, CS-20c.
- Parked: CS-25 (2026-11-28, not scorable), CS-20 (2026-11-24), CS-14/14b.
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
| Solver facts (read first) | docs/research/solver-facts.md |
| What is already built, parked or dropped (search before proposing a method) | docs/research/built-inventory-2026-12-18.md |
| Decisions | docs/DECISIONS.md (index: `python scripts/decisions_index.py`) |
| Solver log §1–§48 (§49 next) | docs/research/opencourant-verification.md; rows in docs/research/opencourant/results/ |
| Hunches | coldspray-hunches.md (index); recent: cs20c (open), cs20b (retired, not testable) |
| Checks | driver-check-2026-11-17.md, switch-check-2026-11-18.md, softening-check-2026-11-20.md, tlsph-temperature-check-2026-11-21.md, slip-check-2026-11-22.md, band-check-2026-11-24.md (frozen) |
| Ladders (frozen) | sph-contact-ladder.md, sph-tlsph-ladder.md, sph-tlsph-b-ladder.md |
| Multi-particle brainstorm | multi-particle-spec.md, multi-particle-tried.md, multi-particle-brainstorm-2026-11-18.md |
| Readings | data/ge2026_reading.md, data/tang2024_reading.md, data/bonding_methods_reading.md, data/boundary_integration_reading.md, data/profizi2016_reading.md |
| Tasks | docs/research/tasks/wsl-a.md, wsl-b.md |
| Problem as equations (working note) | docs/research/problem-formalism.md (checks: scripts/formalism_check.py) |
| Archives | docs/handoff-archive.md, docs/status-archive.md |
