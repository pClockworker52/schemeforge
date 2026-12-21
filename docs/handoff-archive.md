# Handoff archive

Verbatim copy of docs/HANDOFF.md as it stood on 2026-11-21, before HANDOFF was reduced to current state only
(DECISIONS 2026-11-21, "Solver facts register"). Not maintained; git history holds every earlier version.

---

# Handoff — 2026-11-20: CS-22b frozen, waits on WSL A task 2026-11-20-a (cold-spray track; earlier versions in git history)

**Start the next session with:** "Read docs/HANDOFF.md and continue the cold-spray track." Then read the top of
docs/STATUS.md and the DECISIONS index. Branch: `claude/exciting-fermi-qy077p`. Procedure:
docs/research/coldspray-procedure.md (who writes where; tasks for the other sessions in docs/research/tasks/).

**First action (updated 2026-11-21, later): §32 merged (softening check stopped; quad temperature not written). WSL A does task 2026-11-21-a (quad temperature output, then the spec's verdict as §33), then resumes CS-22b (2026-11-20-a) on engine 27e53d5f0. Merge and judge §33 against softening-check-2026-11-20.md when pushed.** Then: check WSL A task 2026-11-20-a. Fetch `coldspray/opencourant-sph`. If pushed: merge with a merge
commit (diff only §31 and `results/tl_cs22b_*.csv`), recompute dR per δ_c from the rows with the §30 off runs, judge
against coldspray-hunch-cs22b.md (frozen 2026-11-20), and record in coldspray-hunches.md, DECISIONS and STATUS with
the author's predictions. If not pushed: the open items for Peter are R1–R3 and CS-20 parking.

**Session 2026-11-19/20 (cloud):** CS-22 scope note (5b3114a; the refutation covers the registered setting only).
CS-22b drafted (faac6d9) and **frozen 2026-11-20** (Peter: "Let's freeze"; DECISIONS 2026-11-20): δ_c ladder
3×/10×/30× (0.09375, 0.3125, 0.9375 µm), §30 off runs reused, lost-bond check, R/8–R/16 gate on |dR16| ≥ 0.01, at
most 3 R/32 runs. Track B stays open until CS-22b is judged. Hunch count 4 of 5.

**Session 2026-11-19 (cloud):** merged §30 (adf2319; WSL A task 2026-11-18-b, now closed). **CS-22 part 1 refuted**
(DECISIONS 2026-11-19):
- as frozen, by kill (a), on output artefacts only (header date, an uninitialised padding byte, round-off sums,
  `slip`); the motion and the interface fields are identical;
- under Peter's post-hoc A2 (comparison set amended) and R/32 retry, by kill (b): dR −1.0·10⁻⁴ / +4.8·10⁻⁵ /
  +7.1·10⁻⁴ at R/8/16/32, no signal and not converged. Every bond breaks on rebound (δ_c 31.25 nm, σ_B = σ_flow);
- e(off), reported only: 0.094 / 0.065 / 0.057.
Hunch count 3 of 5 (CS-10, CS-17, CS-20). WSL A has no open task.


**Session 2026-11-18 (cloud, later), in order:**
1. **Brainstorm** from multi-particle-spec.md alone, filtered against multi-particle-tried.md
   (multi-particle-brainstorm-2026-11-18.md, afd8f52 and later). 30 raw ideas; 8 kept; #9, the forked bond response
   (a synthesis of #2 paired runs and #5 rollback), added afterwards.
2. **CS-20** (subsonic-edge ring radius, zero-code; no unseen data source) and **CS-21** (paired differences on the
   §25 quad deck) registered (29a38e3).
3. **Peter: CS-12 retired; Track B reopened for the forked bond-response route only.** Local interface-state drivers
   stay closed, and the trigger run and VCIMR's D2 change stay dropped. **CS-22 frozen** (e0cf087), simplified to:
   - Al–Al at 600 m/s on TLSPH with cs12;
   - a fork at t_b = 0.5 t_p, after which every contacting pair bonds;
   - R/8, R/16, R/32 and 7 runs; R/64 is out of reach (about 100 GB estimated).
   The "obtainable data" part of rule 1 is waived for part 2 (the bistable band). The mesh study stays: Peter asked
   whether it could be skipped, and it is the decisive test.
4. **§28–§29 merged (a488f57):**
   - **CS-21 part 1 refuted.** No paired difference is usable (0–0.33 of points against 0.80), so pairing does not
     cancel the edge error on 2D quads.
   - **CS-22 not run.** cs12 refuses Y′ < 0, so the frozen bond setting could not be reached; this was a modeller's
     drafting error. Peter chose an **amendment before any run (A1, 8e6d95e)**:
     - Y′ < 0 allowed, with Y′ = −10⁶;
     - off-skin contacting particles bond;
     - p_E = 0 kept;
     - a `bond.t_on` key with default 0.
     The rule is unchanged. WSL A task 2026-11-18-b.
5. **Switch-radius check: PASS** (switch-check-2026-11-18.md; spec 7465e0f, result b6f23cc; zero-code on the §25
   a(t) rows). The switch radius a_c from a fitted a(t) = A t′^p converges: last step 2.35 % at 600 m/s and 2.88 % at
   500 m/s. Margins are thin, p alone drifts 6.5 % at 600 m/s, a_c is extrapolated, and the host is 2D quads.
   a_c/a_c,rigid ≈ 1.14. This makes the **contact map** (run 1's converged a(t) decides where run 2 bonds, leaving the
   centre out) a candidate trigger for CS-22 part 2, but only if part 1 passes and only on a host that resolves
   a_c ≈ 1.1–1.3 µm. Nothing is registered.
6. **Discussed in chat, not recorded at Peter's wish:** the wall-function (Fluent) analogy, and why it fails here.
   The first layer is the badly represented one (§22), no outer input converges (§27), there is no overlap layer at
   a separating edge, and there is no calibration data.

**2026-11-18: B06 scored** (coldspray-results-b06.md): v_cr 746 (native Al oxide) / 778 m/s (20 nm ZnO); Z6 S1 0.059 /
0.015 and the baseline 0.16 / 0.19, all out of domain; CS-07 supported by 1.5 m/s with the oxide-type confound;
CS-12 T1 not refuted (bonded middle annulus, unbonded centre; exposed); T3 untested (request dropped 2026-11-17).

**2026-11-17: Track B's interface-state route is closed** (DECISIONS "Track B interface-state route closed; reduced
route adopted"), as unverifiable with the references available to this project:
- §27: no outer or non-local driver is usable by the rule fixed in advance (driver-check-2026-11-17.md); only a(t)
  converges;
- §25: Y − 1 converges nowhere, even on 2D quads;
- §26: skin Y peaks at the pole.

The trigger run and VCIMR's D2 change are dropped. Kept: the verified elastic bulk results, `cs12` and VCIMR in the
fork, and the He/H₂ animation (illustration). WSL A has no open task.

**2026-11-17: §26 merged (9b03f79).**
- `cs12` is built on TLSPH and is neutral; D-3/D-4 pass.
- The Ti-6Al-4V survival check at 1584 m/s passes (material data second-hand).
- **Skin Y peaks at the pole**, so skin-Y activation bonds the centre first. With skin-Y activation no choice of
  thresholds gives a bonded ring.
- The illustration (fork `hvi/illustration/v2/`) uses Y′ 0.2 and δ_c 1 s, tuned for the picture. Its ring comes from
  central debonding on spring-back.

**2026-11-17, Peter:** **Track B continues** with `cs12` (Bay activation) on TLSPH; the skin feeds bond activation
(activation only); f_B is a running maximum, σ_B(t) = f_B·σ_flow(T). Illustration runs (`kind = illustration`) for
the homepage are outside the rules. Ti-6Al-4V, 20 µm, several particles per side, He/N₂ 1347 m/s against H₂/N₂
1584 m/s (Peter's nozzle model). Risk: TLSPH has survived only Al–Al at 800 m/s; the fallback for the animation is
Peter's existing OpenRadioss set-up.

**Draft caption for the new animation (for Peter):** "3D-SPH-Simulation (OpenRadioss-Fork, Total-Lagrange-SPH)
mehrerer Ti-6Al-4V-Partikel mit 20 µm Durchmesser auf Ti-6Al-4V, Schnitt durch die Mitte, links mit He/N₂
(1347 m/s), rechts mit H₂/N₂ (1584 m/s). Die Farbe zeigt die plastische Dehnung; markiert ist, wo die Oxidschicht
aufreißt. Die Aufprallgeschwindigkeiten stammen aus dem 1D-Düsenmodell bei gleichen Stagnationsbedingungen. Die
Bindung wird im Löser aktiviert, wo Oberflächendehnung und Kontaktdruck Schwellwerte überschreiten (Bay-Kriterium);
beim Zurückfedern löst sie sich in der Mitte. Schwellwerte und Bindungsgesetz sind für die Darstellung gewählt.
Illustration, nicht verifiziert und experimentell nicht validiert."

**2026-11-17: §24 and §25 merged (5ab274d; calibration, no verdicts).**
- **§25, the P3 probe on 2D quads.** Al–Al at 600 and 500 m/s, R/64–R/256. The finest mesh stops at about
  0.035 t_p (0.8 ns) on a collapsing block cell near the contact edge. Within that window:
  - p_n converges by the rule at 0.25 a and 0.5 a, but not at 0.75 a;
  - **Y − 1 converges at no disc**, and it rises steadily with refinement.

  Three readings, none ruled out:
  1. a reference-deck limit (collapse, contact tolerance);
  2. an ill-posed local quantity, because the model has no length scale;
  3. a start-up window.

  A remeshing or ALE reference host would test reading 1; a regularising length would test reading 2.
- **§24, the interface file and VCIMR.**
  - The interface file (v5) is complete. §23's open item (3) was partly wrong: only rigid-wall contact was missing.
  - VCIMR passes the VCI-DESIGN §8 gate within the time box: S = 0.132 against F2's 0.369. Sphere layer 2 is at
    0.90–0.95, against 0.63–0.65 for F2.
  - Its costs: skin p_n on the axis is +6.6 % at R/64 (F2: +3.6 %); |B − 1| = 0.026 at R/16 (outside the gate);
    the drift reading is unconfirmed (fork SPEC-TL-b §9.1).
  - It is recorded as the candidate (fork 310b21cb7); F2 stays frozen.
  - The trigger run (16-a item 4) is not run; it waits for the D2 decision.
  - A WSL VM ran out of memory during parallel R/64 runs; everything was rerun serially, and no result comes from a
    killed run.

**2026-11-16, odds review** (docs/research/odds-review-2026-11-16/, summary.md): two independent reviewers put the
trigger pass at 6–8 % and the whole chain at about 0.3 %, about ten times below the modeller's figures. Peter
(DECISIONS "After the odds review"):
- run the trigger as a bounded cost;
- run the P3 probe in parallel;
- prepare the reduced route: draft docs/research/reduced-route-plan.md, open for Peter (adopt now or on a trigger
  fire; which of R1–R3 leads).

**2026-11-16: §23 merged** (DECISIONS 2026-11-16 "After §23"):
- energy closes with BCT off (0.25 %); BCT on put energy in (B 1.135 / 20.4);
- BCT-off survival probe passes (trigger clause 3 not fired);
- VCI fails its committed momentum gate (drift 2.4× from R/32 to R/64); F2 chosen and frozen (S 0.369 vs lattice
  0.381, flat columns only);
- skin on T-S1 R/64: p_n +3.6 / +3.1 %, **Y − 1 13 % low** (33–37 % at R/32): the likeliest trigger failure;
- quad T-B2 reference missed U_ref ≤ 1.75 % (12 of 16). **Peter: accepted as is**, threshold 3.5 % + measured
  U_ref (post hoc); a momentum-restoring VCI is built (task 2026-11-16-a).

**Later on 2026-11-15:** WSL B b10 and b11 merged (5f7bf7d, 9d954b1; leak scans clean).
- **b11:** the TLSPH face-layer deficit is the integration-constraint failure of nodally integrated Galerkin
  meshfree methods (Hillman 2013; Chen et al. 2001): **rediscovery**. VCI is the known remedy (reference-frame
  correction; load through a surface quadrature; loses exact momentum).
- **D3 reopened (Peter, DECISIONS "D3 reopened after the boundary-integration reading"):** a VCI design note first,
  then one construction (fitted flat face or VCI) chosen by a committed criterion on non-trigger cases. The D4 host is
  "the one construction chosen and frozen in advance". If VCI is chosen, the skin carries the contact load, which
  needs Peter's approval at the trigger-run freeze.
- **b10 (track A):** B06 has two v_cr conditions (native Al oxide 4.5 nm; ZnO coating 20 nm), not a thickness
  series of one oxide type; B07 and B16 have no v_cr; B03 row same as published. Peter: merge only for now; the B06
  pre-registration and the T3 decision come later.

**Route review 2026-11-15 held** (DECISIONS 2026-11-15 "Route review 2026-11-15"; folder
docs/research/route-review-2026-11-15/: brief, inputs, reviewer packet, state-report copy, and reviewer-1.md and
reviewer-2.md verbatim). Peter's decisions:
- **D1:** the bond stays in the solver. Reason: the claim needs the bond's effect on rebound and v_cr. Both
  reviewers and the modeller had recommended one-way first.
- **D2:** p_n and Y are judged on a measurement-only skin, as 0.5 µm surface-disc averages. Depth-band stresses are
  reported only. 2D axisymmetric runs are for references only (SPH is 3D only). This amends 2026-11-14 item 4.
- **D3:** one bounded TLSPH attempt (BCT off, skin, a fitted flat face frozen in advance; amended later the same
  day: fitted face or VCI, see above), plus a BCT-off survival probe. Fallback: the reduced route (a build-up rule or the closed form, on track A).
- **D4, dead-end trigger** (full wording in the DECISIONS entry). It fires if any of these holds:
  - a p_n or Y − 1 surface average on T-B2 misses the quad reference by more than 3.5 % + U_ref at R/64;
  - such an average does not converge from R/32 to R/64;
  - the BCT-off survival probe fails.

  U_ref is the quad change from R/128 to R/256 and must be ≤ 1.75 % first. If the trigger fires, the project moves
  to the reduced route.
- **D5:** the order of work, as set out in WSL A task 2026-11-15-b and WSL B task b11.
- **D6:** two independent reviewers.

**Choices the modeller made in the tasks** (Peter may change them):
- the survival probe uses the §19.5 survival checks, with the energy balance reported but not judged;
- the fitted flat face and the skin are calibrated only on cases other than the T-B2 trigger deck (column, flat
  free surface, T-S1).

**The trigger run itself** (T-B2 with skin and fitted face at R/32 and R/64) is not yet a task. The modeller drafts
it from §23, with frozen binary, decks and predictions, and Peter approves the freeze.

**Earlier on 2026-11-14 and 2026-11-15** (details in DECISIONS and STATUS):
- CS-18b refuted at T-S1;
- §21: no BCT variant is clean;
- §22: the BCT-off rule was not met (4 of 20 / 6 of 20 averages within 3.5 %), which triggered the review.

## 1. The two tracks

**A. Single-impact data track** (unchanged since 2026-11-08):
- Step 1 for B06, B07 and B16 is merged (5f7bf7d). B06 measures v_cr in two conditions (native Al oxide; ZnO
  coating) and is not a thickness series, so it does not supply T3. B07 and B16 have no v_cr. B06 is frozen
  (c484494), step 3 is WSL B b12; the T3 measurement request was dropped (2026-11-17).
- B03 and B12 are merged as exposed (d67f72c).
- Open data hunches: **CS-10, CS-17, CS-20** (CS-12 retired 2026-11-18). Details: docs/research/coldspray-hunches.md.

**B. SPH host track:** a solver host for an interface (bonding) law. Peter's requirements (DECISIONS 2026-11-12,
amended 2026-11-14):
- particle shape, rebound and v_cr, and the interface state;
- 3D, with the bond acting in the solver;
- interface outputs judged as **averages over 0.5 µm**, point values at the edge reported only;
- since the route review 2026-11-15: p_n and Y measured on a measurement-only surface skin (0.5 µm surface discs),
  depth-band stresses reported only; a dead-end trigger is in force (DECISIONS 2026-11-15).

**Route state:**
- The interface-state route was closed on 2026-11-17 (no local driver converges).
- It was **reopened on 2026-11-18 for the forked bond-response route only** (CS-22; DECISIONS "Track B reopened for
  the forked bond response").

## 2. History of track B, in one table

| Step | Result | Where |
|---|---|---|
| No-fork dropped; private fork `sph-hvi-contact` (local `~/sph-hvi-contact`, Siemens files untouched, sidecar config) | | DECISIONS 2026-11-08 |
| Separable SPH–SPH contact, ladder 36c34bd plus Addendum 1 (140b84a) | the laws pass; **B-2, B-3 and D-1 FAIL**; S′ (ξ + order 1) not adopted | §14, §15 |
| CS-18: Total Lagrangian SPH (TLSPH), ladder 583912a | **refuted at T-S0** | §16, coldspray-hunch-cs18.md |
| T-S0 diagnosis | plateau offset = finite strain (the judge's linear reference); viscosity causes most of the rebound loss; TL end layers carry 0.655 and 0.845 of the true stress | §17 |
| Calibration before CS-18b | finite-strain references; thresholds 1.25 × quads or collocated SPH; LAMMPS viscosity; BCT (boundary-consistent traction) | §18 |
| Calibration part 2 | BCT implemented (end layers 0.9999); quad two-body Hertz; α = 5 with Q1 = 0.1; **survival probe passed** (Al–Al, 800 m/s, R/16 and R/32, to 1.0 D/V) | §19 |
| **CS-18b and its ladder frozen** (6f0786a) | rung runs: WSL A task 2026-11-14-a, results in §20 | DECISIONS 2026-11-14 |
| CS-18b core rungs | T-A0, T-S0, T-S0p pass; **T-S1 fails** (R/32 rebound 0.860, contact 5.3 % short; R/16 unstable): **refuted** | §20, DECISIONS 2026-11-14 |
| After the verdict | R/64 with BCT passes; R/32 with BCT off rebound 0.9988: BCT on curved patches is the cause; CS-18c next | §20.4–20.5, DECISIONS 2026-11-14 |
| BCT analysis and variant | diagonal scaling fails on small or changing patches (rim loads 2–3×); no variant clean; T-S1 peak reference 1.062 | §21, DECISIONS 2026-11-15 |
| BCT off at the 0.5 µm scale | rule not met (4 of 20 / 6 of 20 within 3.5 %); face-layer deficit with any point-loaded face | §22, DECISIONS 2026-11-15 |
| **Route review** | bond in the solver kept; skin-based p_n and Y; one bounded TLSPH attempt; dead-end trigger fixed | DECISIONS 2026-11-15 "Route review 2026-11-15" |

**Known limits of CS-18b, named before its freeze:**
- the conforming sphere's layer 2 stays 26–30 % low under BCT (a reported rung; fix later);
- the engine's wall-force output reads 1.485 × the transmitted force under BCT (metrics read the momentum rate);
- there is no TL internal energy (energy closure is reported only);
- the T-tension and T-D1 limit of 0.095 V rests only on the collocated welded bar, so it is loose (source in the
  ladder);
- the Ganzenmüller journal check is deferred, and required before the first claim.

## 3. Literature and reviews

- **Profizi 2016 and thesis** (F level): data/profizi2016_reading.md.
- **Bonding methods** (WSL B task b9, partial merged 51f1e6d): data/bonding_methods_reading.md.
  - Read: Dai et al. 2026 (F): updated-Lagrangian SPH, Lennard-Jones bond switched on at ε_p ≥ 1.4, no exact
    verification, flattening ratio still moving at d/80. Also Ren & Song 2022 and 2024, and the Khoei abstract.
  - Outstanding, in the background, not blocking: Ge 2026 (browser download by Peter) and Dai 2025,
    doi:10.1007/s00466-025-02714-1 (closed). Tang 2021 moved to task b11.
- **Boundary integration and patch tests** (WSL B b11, merged 9d954b1): data/boundary_integration_reading.md. The
  face-layer deficit is the Galerkin nodal-integration constraint failure (rediscovery); VCI is the known remedy;
  Tang 2021 verifies no Y or p_n.
  - **Lesson:** a literature step must sweep for competing methods.
- **Reviews:** sph-route-review-2026-11.md, with its critique, the meta-review supplied by Peter, and
  sph-route-expert-answers-check.md; route review 2026-11-15 with two independent reviewers
  (docs/research/route-review-2026-11-15/).

## 4. Hunch budget

**4 of 5:** CS-10, CS-17, CS-20, CS-22b.
- Retired: CS-12 (2026-11-18).
- Refuted: CS-22 part 1 (§30, 2026-11-19), CS-21 part 1 (§28, 2026-11-18) and CS-18b (T-S1, 2026-11-14).

## 5. Open for Peter

0. **New (2026-11-18), in order:**
   1. CS-22b frozen 2026-11-20 (resolved). After its verdict: if it fails, does Track B close again?
   2. Which of R1–R3 leads (reduced-route-plan.md), still open.
   2b. Physical length scale (length-scale-note-2026-11-20.md; Ge 2026 read, its ℓ is calibrated): pursue after
       CS-22b? First steps would be reading Chakrabarty & Song 2020 and Tang et al. 2024 (blind screen first) and
       finding a measured grain size or gradient length for an Al powder; a hunch only after that (budget 4 of 5).
   3. CS-20 has no unseen ring-map source, so it is a candidate for parking (its author gave 0.3 odds that a source
      appears within three months).

Older items (state of 2026-11-15; items 1–3 lapsed with the 2026-11-17 closure, kept for the record):

1. Track B is settled by the route review until the trigger run: nothing open for Peter until §23 arrives (the
   trigger-run task is drafted from §23 and frozen with Peter). If U_ref > 1.75 %, Peter decides how the reference
   is improved.
2. The E-1 gate draft (docs/research/sph-contact-e1-gate-draft.md): revise to skin-based p_n and Y as 0.5 µm
   surface-disc averages (D2), then thresholds and freeze. It applies only if a host passes its ladder.
3. Compute for E-1 at R/48 and finer (raised in chat; not recorded elsewhere at Peter's wish).
4. Track A items from 2026-11-08: judge v2, the CS-17 domain, the T3 extra items, Tiamiyu 2022, the Tang 2025 SI.

## 6. Sessions and branches

| Session | Where | Open task |
|---|---|---|
| Cloud (modeller) | schemeforge, `claude/exciting-fermi-qy077p` | — |
| WSL A | fork `sph-hvi-contact` branch `cs12`; results to `coldspray/opencourant-sph` | **2026-11-21-a** (quad temperature output + softening check, now), then **2026-11-20-a** (CS-22b, resume); 2026-11-20-b closed (§32 merged); 2026-11-18-b closed (§30) |
| WSL B | `coldspray/bonding-methods-reading` | b9 (remaining: Ge 2026, Dai 2025); b10 and b11 merged |

## 7. Rules that must not be broken

- **Blind test** (rules B1–B6, coldspray-blind-literature.md):
  - leak-scan every WSL B branch before merging;
  - post-hoc numbers are labelled.
- **Frozen files are never edited** (pre-registrations, hunch files, ladders): verdicts and amendments are dated
  sections or addenda, and post hoc where results were seen.
- **Process:**
  - stop rules apply;
  - predictions are committed before runs;
  - rows only from committed binaries;
  - the no-tuning rule applies after a freeze; before a freeze, calibration uses cases that are not rungs.
- **Iron rules** (CLAUDE.md): never "novel"; record negative results; no invented values; float64.
- **Fork:** the Siemens-licensed files stay byte-identical (`hvi/scripts/check_untouched.sh`); PDFs are never
  committed.

## 8. Key files

| What | Where |
|---|---|
| Decisions | docs/DECISIONS.md (index: `python scripts/decisions_index.py`) |
| Solver log, all sections §1–§30, §32 (§31 reserved for CS-22b, §33 next) | docs/research/opencourant-verification.md; rows in docs/research/opencourant/results/ |
| Multi-particle brainstorm | docs/research/multi-particle-spec.md, multi-particle-tried.md, multi-particle-brainstorm-2026-11-18.md |
| Driver and switch checks | docs/research/driver-check-2026-11-17.md; switch-check-2026-11-18.md (script scripts/switch_check.py) |
| Today's hunches | coldspray-hunch-cs20.md, coldspray-hunch-cs21.md (refuted), coldspray-hunch-cs22.md (frozen with A1) |
| Ladders (frozen) | sph-contact-ladder.md, sph-tlsph-ladder.md, sph-tlsph-b-ladder.md |
| Hunches | coldspray-hunches.md (index), coldspray-hunch-cs18.md, coldspray-hunch-cs18b.md, and the earlier CS files |
| Referee | sph-contact-referee-2026-11-11.md |
| Plan of the fork | sph-hvi-contact-plan.md (milestone 1) |
| Tasks | docs/research/tasks/wsl-a.md, wsl-b.md |
| Route review 2026-11-15 | docs/research/route-review-2026-11-15/ |

---

# 2026-11-27: cold-spray track state at the pause (moved verbatim from docs/HANDOFF.md; repository clean-up, DECISIONS 2026-11-27)

## State in brief

- **Track A (single-impact data):** R1 is at its end point (DECISIONS 2026-11-23): blind list 1 used up, no blind
  list 2 (stop rule), synthesis §4b; further R1 progress needs new measurements. R2 and R3 stay open.
- **Track B (SPH host for a bond law), forked bond response only — PAUSED 2026-11-23 (Peter):**
  - CS-22b supported at δ_c 30× (§31), with caveats: two meshes in one regime, a pass by near-cancellation of two
    drifts, post hoc ladder; addendum: §31's G_c,eff biased upward (§37).
  - Slip check mixed (§36): whether bonds tear or hold depends largely on slip accumulated while compressed.
  - §37: `bond.stick` (bonded pairs stick, shear capped at σ_B/√3) and `out.pairs` built on engine `0153cae04`;
    the old law books G_c·A at reopening without work input.
  - §38: energy-consistent cap shrink on engine `38639859c` (S2 ≤ 0.30 %, release 2.7·10⁻⁴; two S3 predictions
    missed, read post hoc; R/32 with stick on + `out.pairs` ≈ 14.8 GiB; no run yet with bonded ghost pairs).
  - **CS-23 refuted** (§39, DECISIONS 2026-11-23): sticking bonds on the CS-22b set-up; all 9 runs valid; dR moves
    toward 0 from R/16 to R/32 at every δ_c (3× also |dR32| < 0.01). Sticking changed tear/hold as predicted (3× tears,
    10× mostly holds, 30× holds); tears mixed mode. Caveat: CS-22b's 30× pass depends on the free-slip law.
- **Length-scale path: STOPPED 2026-11-24 (Peter; DECISIONS 2026-11-24).** length-scale-note-2026-11-20.md §11–§14:
  - no host carries ℓ in σ_y and T (§40);
  - the band check was intermediate, with no band narrowing with the mesh; the edge drift is a surface-layer ε_p
    spike, and numerical dissipation is the largest drift (§41);
  - the premise was never tested against a singular edge field, a surface-layer error or numerical dissipation (§13);
  - step 0 leans against on TLSPH, not refuted; the softening-off test is shelved.
- **Problem as equations:** problem-formalism.md, every equation checked against the fork source (§35); points
  (c) crack-tip bond boundary, (e) identifiability, (f) bonds weakest at the hot edge, (g) slip vs ASI.

---

## HANDOFF as it stood on 2026-12-21, before the review preparation (verbatim)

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
