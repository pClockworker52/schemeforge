# Handoff — 2026-12-22: bonding continues, target a converged local bond; brief drafted (current state only)

Earlier versions: docs/handoff-archive.md (verbatim copies, the latest from 2026-12-21) and git history.

**Start the next session with:** "Read docs/HANDOFF.md." Then read **docs/REVIEW-BRIEF.md** (orientation: goals,
rules, what converges, what was tried, open questions), docs/STATUS.md (top) and the newest DECISIONS entries.

Branch: `claude/exciting-fermi-qy077p` (`main` holds the state of 2026-12-29, PR 3; after each finished step the cloud session offers Peter a pull request, merged with a merge commit; WSL A opens none). Two sessions may write:
`git fetch` and fast-forward before every commit; never force-push. WSL results arrive on `coldspray/opencourant-sph`
and are merged into this branch, then verified from the committed rows.

**Background goals (Peter, 2026-12-13):**
1. **Upstream contributions to OpenCourant, in tiers:** small bug fixes first (for example element-temperature output,
   `quadtemp`); the facet contact interface once it is stable for free bodies, passes an outside benchmark and is clean
   of schemeforge keys; the bond rule only once bond failure converges.
2. **Paper 1 (methods):** a registration-free facet contact and point bond rule for TLSPH.
3. **Paper 2 (physics, the main goal):** a bonding prediction scored against held-out data under the sealed rules.

## Current state (2026-12-21)

- **Strength literature (2027-01-02): our law is too strong above about 10⁷ /s** and softens too much with heat (`docs/research/strength-at-high-rates-2027-01-02.md`). Proposal before Peter: two laws that
  enclose the evidence on the 2D quads at 600 m/s, no bond; particles against finite elements and the 3D finite element ball wait for it. **Part A (mesh) done:** `docs/research/law-check-2027-01-02.md`, result at the end: only the upper law passes (settles at 600 m/s, confirmed on R/256; the lower law breaks at 600). **Waits for Peter: amendment 1** (`law-check-amendment-1-draft.md`), which opens WSL A task 2027-01-02-a. **Roles (Peter, 2027-01-02): modeller specifies and judges, WSL A builds and runs, for short runs too;** the last mesh run on the cloud machine is finished.
- **Route 1(b) (boundary fix) is done** (§72–§76): VCI makes a uniform stress exact; VCIMR conserves momentum in
  motion; on the I1 impact the new host moves u by about one refinement step but keeps the step (D 0.97). A methods
  result, not the cure. Open: the S0 skin loses bonded area at the patch edge (§74).
- **α-ladder check (§77): floor.** L16-0.625 fails the A_hg guard (2.58); floor α 1.25. Reported: r₂ 0.90 on bins
  0–16, no limit; contact radius 1.279 → 1.217 R and e(off) 0.064 → 0.091 over the ladder. Caveat: L16-0.625's guard
  frame was a near-tie (spec Results).
- **Outside review is in** (5d7e6c2, `docs/research/scout/review-2026-12-22.md`); its limit fits and
  contact-growth figure recomputed; triage (tried / variant / untried) not recorded yet.
- **Bonding (Peter, 2026-12-22):** continue; target a converged local bond, any 3D method. Formal question:
  docs/research/bond-proof-question-2026-12-22.md. Brief for Gemini and Astra: docs/research/scout/bond-brief-2026-12-22.md
  (released 2026-12-22; both answers in and triaged, `scout/bond-triage-2026-12-22.md`; sections 8–9: joint result and proposal). Both audited the same day against the full record (note section 7): the physical-length route is
  closed; softening off with the surface flow read at R/32 is the open half of the stopping test (no spec yet).
- **Thin-slice check (§78, done 2026-12-23): "not only the spring".** At 200 m/s the slice's surface flows 44–74 % further than an
  independent quad mesh (R/32), and a weaker spring makes it worse. The excess sits in the top 3–4 particle layers; cause open.
  Stress points are no longer supported; the 3D softening-off run at R/32 is not worth its cost now.
- **2D check on the quads (§79, done 2026-12-23): friction is not the cure; rate resistance is unanswered.** Today's model settles at 200 m/s (confirmed on
  R/256), not at 300, breaks at 400. Full sticking does not settle at 300 or 400. The rate term (D = 10⁷ s⁻¹) hardly depends on the mesh (ε₂ 0.004–0.005) but leaves
  only 25–37 % of today's flow: "suppressed" by the frozen rule. Post hoc: at 400 m/s it still has 2.5 times the flow of today's model at 200 m/s and changes
  a third as much. Spec and result: `docs/research/friction-rate-check-2026-12-23.md`.
- **Rate resistance at 600 and 800 m/s (§80, done 2026-12-23): only the growing law passes.** Flow, stretch and slip settle on the quads, confirmed on R/256, with a
  flow larger than where today's model fails. The same law capped at 3·10⁷ s⁻¹, where the data stop, does not settle at 600 and breaks at 800 m/s. With the growing
  law the largest rate stays at about 10⁸ s⁻¹, so the open question is the strength between 3·10⁷ and 1.4·10⁸ s⁻¹. `docs/research/rate-speed-check-2026-12-23.md`, Result.
- **Heat check (§81, done 2026-12-24): the edge flow still settles with heat,** at 600 and 800 m/s, confirmed on R/256, even when heat weakens the rate part too. Largest temperature
  733 K, nothing melts. H1 at 800 m/s has no sharp rebound; judge at a fixed time as well. `docs/research/heat-check-2026-12-23.md`, Result.
- **Particle-code rate check (§82, done 2026-12-24): "right answer".** With the assumed strength law the thin slice settles on the 2D mesh's edge flow at 600 and 800 m/s (gap 0.017 and 0.015 on R/64), and the
  hourglass spring hardly matters. Stretch and slip within 2–5 %, less settled than u. `docs/research/slice-rate-check-2026-12-24.md`, Result. Next by the outcome row: heat on the slice
  (done, next item), then a sphere in 3D. The strength literature is due before any comparison with experiments (Peter, 2026-12-24); until then say "assumed strength law".
- **Particle-code heat check (§83, done 2026-12-24): "right answer" at 600 and 800 m/s** with heat (H1); gap 0.023 and 0.020 on R/64. ε₂ is 0.043 / 0.041, close to the limit. The outermost particle layer overheats: never read
  temperature or ε_p from it alone. `docs/research/slice-heat-check-2026-12-24.md`, Result. Next by the outcome row: a sphere in 3D with heat:
  done, next item: `docs/research/sphere-check-2026-12-24.md`, rule `scripts/sphere_rule.py`, reference = axisymmetric quads. R/64 in 3D does not fit WSL A's 23 GB.
- **Sphere check (§84, §84.12, done 2026-12-25, 600 m/s): "spring open", then "spring decides".** No stage B, no bond work on the sphere until Peter decides. The second class rests on a badly designed condition (modeller's error, spec
  Result): measured is a spring effect of only 1.1 % on R/32. u is 14–15 % off on R/32, slip 56–62 %; the slip error equals the slice's in µm, so it looks like resolution.
- **Newest (2026-12-30): sphere bond check closed after stage A, "spring open"** (weak spring moves the patch on R/16 by 0.505, limit 0.10); the 16 h run is dropped (Peter); written up as §89. **Gradual strength check (task 2026-12-30-a, §90, done): "strength open" by 0.006** (last mesh step 0.106, limit 0.10; weak spring on R/64 0.067; total strength +4 %). Next by the outcome row: finer particles only near the contact, or another trigger; Peter decides. Spec with result: `docs/research/gradual-strength-check-2026-12-30.md`, rule `scripts/gradual_strength_rule.py`. The spring trial on the R/32 slice gave 0.14 (limit 0.10), so the spring is judged on R/64 (Peter: "Test spring on R/64"); B1 decides in about 2.5 h, the 100 ns run only after "strength settles". Material data (side questions): W and Ta `docs/research/material-data-w-ta-2026-12-30.md`, Inconel 718 `docs/research/material-data-in718-2026-12-30.md`. Trials before it (slice no better from R/16 to R/32; on the R/16 sphere the spring's effect halved, 0.268): `docs/research/gradual-strength-trials-2026-12-29.md`.
- **Particle layout trials (2026-12-30/31, scratch build):** `docs/research/particle-layout-trials-2026-12-30.md`. Finer particles only near the contact change the bond map by 0.007 (R/16) and 0.021 (R/32). Shells that follow the cylinder's surface (Peter's idea) halve the error; finer depth does not help. **Shells on R/64 (section 5): last step 0.054, below the limit of 0.10** (steps 0.126, 0.054; square net 0.280, 0.106), but the total strength still rises (+4 %, +6 %) and the weak spring is not tried with shells. Why the modeller's engine kept more of the bond than WSL A's: the engine, not the input; a sideways stiffness error explains a third (73 → 63 %, WSL A's engine 44 % at 62 ns), the zero position of sliding is not it. **The case sits at the edge between holding and letting go: with a bond 1.7 % weaker WSL A's engine keeps 5 % instead of 44 %** (2026-12-31), so the share left (§90's 20 % too) is no usable number here. The two programs now agree (44.0 against 44.2 %) after a third correction, the growth rule (gradual strength trials note).
- **Plan for a sphere with shells (draft, 2026-12-30, Peter decides):** `docs/research/sphere-shells-plan-2026-12-30.md`. On the sphere its own surface limits the bond everywhere up to 0.9 R (computed from §84), so the shells sit at the right place. **Step A done (2026-12-31, section 8): limit missed, 0.211 against 0.19** (rows 0.269). Shells mend the middle, not the rim, and not the sensitivity to the spring, which acts on the outermost layer. Proposal (section 9): the R/32 sphere with shells first as a trial on the modeller's machine, before any frozen step B; done 2026-12-31 (section 10): map 0.167 off the 2D mesh, in the unclear band (0.14 to 0.17), step B's 0.10 missed. Below the surface the rim is nearly right (4 to 6 % low), at the surface still 15 % low, the middle about 5 % low as on the slice (cause open). The R/64 slice with shells and no bond is done (layout note, section 6): the 5 % in the middle halves (-5.2 to -2.5 %), the edge is right; formally "in between". Four-times coarser far particles (nested boxes of cubes) passed on R/16 and R/32 (section 11: map 0.017 and 0.015 from the older layout, limit 0.03). The R/64 sphere is done (2027-01-02, section 13): map 0.119 as fixed, goal 0.10 missed; the curve fit in the reading turned out to be at fault (it moves the 2D reference itself by 0.17), read like the reference 0.083 and step 0.077. Use `direct2.py`'s recipe (section 13.2), not `sphY.py`, from now on. Assessment of particles against finite elements asked for by Peter: `docs/research/sph-vs-fe-assessment-2027-01-02.md` (first the strength law, then a small 3D finite element ball; Peter decides).
- **Sphere with a bond (2026-12-29, closed 2026-12-30 after stage A, see above):** `docs/research/sphere-bond-check-2026-12-29.md`, rule `scripts/sphere_bond_rule.py`. Stretch limit 0.100 (Peter); toughness 500 nm (assumed number), because the sphere's
  rebound carries about four times the slice's energy per bonded area. Scratch trials on R/8: 63 to 375 nm tear, 500 nm holds. No bonded run on R/32 before the freeze. Amendment 1 (F4 value, name of the 2D run, count of lost points) is in force once Peter passes it on.
- **Papers (Peter, 2026-12-24):** whether one or two papers, and on what, is decided only once there is a bonding model. No paper work before that.
- **Also open (Peter):** the stopping rule is **parked, not accepted (2026-12-25); do not press**; draft `docs/research/stopping-rule-2026-12-25.md`
  (three attempts at a converged bond on the slice; replaces section 6 of the bond note once accepted); the reduced-order model
  as the physics route (needs a_f(V), G_c data and the
  CS-20c PDFs).

## Sessions and open tasks

| Session | Where | Open task |
|---|---|---|
| Cloud (modeller) | schemeforge, `claude/exciting-fermi-qy077p` | §84 merged and recomputed; §84.12 merged and recomputed; slice bond check drafted (`docs/research/slice-bond-check-2026-12-25.md`, second version with sticking bonds from first contact), **done: §85 merged and recomputed, "settles, one-sided"** (forms and holds alike; no bond tears on R/64, so tearing not shown to settle); **bond limit check done: §86 merged and recomputed, "settles", but "not in its course"** (`docs/research/bond-limit-check-2026-12-26.md`: limit 0.791 / 0.585 / 0.538 of the metal's strength; opening-only damage; when the outer part tears still differs by 35 ns); rule `scripts/bond_limit_rule.py`; **bond place check done: §87 merged and recomputed, stretch rule "place settles", sliding rule "place open"** (`docs/research/bond-place-check-2026-12-28.md`); the stretch result hangs on where the limit lies (flat stretch beside the edge); **next proposed, Peter decides: one short check of the same rule at other limits on R/64 (trials on R/16 and R/32: the patch hardly depends on the limit), then the sphere**; **drafted 2026-12-29: `docs/research/bond-place-limits-check-2026-12-29.md` (Y′ 0.085 and 0.100, to 32 ns), frozen by Peter the same day**, **done: §88 merged and recomputed, "firm above only"** (stays at 0.100, moves at 0.085); **next, Peter decides: a strength that grows gradually with the stretch (modeller's advice), or the sphere at 0.100** |
| WSL A | fork `sph-hvi-contact`; results to `coldspray/opencourant-sph` | 2026-12-24-c stage A done (§84: spring open, by 0.0004); 2026-12-25-a done (§84.12); 2026-12-25-b done (slice bond check, §85); 2026-12-26-a done (bond limit check, §86); 2026-12-28-a done (bond place check, §87); 2026-12-29-a done (bond place limits check, §88); **2026-12-29-b: stage A done, stage B dropped, §89 to be written** |
| WSL B | — | none open |

## Open for Peter

- The 11 held-out PDFs for the CS-20c test; the calibration PDFs not yet obtained (pdf-wishlist-2026-12-04.md).
- The upstream `quadtemp` fix (goal 1, tier 1).
- Later: Phase 7 (Arena 2 search) against further cold-spray work.

## Hunch budget

**3 of 5:** CS-10, CS-17, CS-20c.
- **Deferred review (Peter, 2026-12-28): what would have been the most direct path to today's model?** Do it once the place of the bond is settled or refuted. Dates checked so far: rate dependence as the cure for mesh dependence is in the literature note of
  2026-11-07 (Needleman 1988); two of the methods read by 2026-11-13 use a strength law with high-rate hardening (PTW); the quads, a second method, failed earlier with every refinement (§8, §25, by 2026-11-17); "C = 0.001 cannot set a width" was written on 2026-11-22;
  rate resistance was first run on 2026-12-23 (§79, §80).
  **Earlier still:** CS-13 (2026-11-04) named the missing length scale as the problem and, as its counter-mechanism, "the regularising scale is mechanical (rate sensitivity, inertia)". Conduction was refuted on 2026-11-05 (§13); the named alternative was not run next.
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
| Solver log §1–§77 | docs/research/opencourant-verification.md; rows in docs/research/opencourant/results/ |
| Hunches | coldspray-hunches.md (index); recent: cs20c (open), cs20b (retired, not testable) |
| Checks | driver-check-2026-11-17.md, switch-check-2026-11-18.md, softening-check-2026-11-20.md, tlsph-temperature-check-2026-11-21.md, slip-check-2026-11-22.md, band-check-2026-11-24.md (frozen) |
| Ladders (frozen) | sph-contact-ladder.md, sph-tlsph-ladder.md, sph-tlsph-b-ladder.md |
| Multi-particle brainstorm | multi-particle-spec.md, multi-particle-tried.md, multi-particle-brainstorm-2026-11-18.md |
| Readings | data/ge2026_reading.md, data/tang2024_reading.md, data/bonding_methods_reading.md, data/boundary_integration_reading.md, data/profizi2016_reading.md |
| Tasks | docs/research/tasks/wsl-a.md, wsl-b.md |
| Problem as equations | docs/research/problem-formalism.md (what runs today; compare every new build with its section 2) · history and reasoning: docs/research/problem-formalism-archive.md (checks: scripts/formalism_check.py) |
| Archives | docs/handoff-archive.md, docs/status-archive.md |
