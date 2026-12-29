# STATUS
Phase: 6 — Gate 6 PASSED 2026-11-27; cold-spray track UNPAUSED 2026-11-27 (resumes with the kernel-completion probe, Stage A FAILS, §43; next for the track: Peter); Phase 7 not started  Judges: euler1d-v1.6 (2590e3e), contact-v1.0 (6eef4c9, tag)  Plan: v1.2 + docs/plans/2026-10-30-phase6.md
Last session: 2026-12-29 (cloud) — §87 and §88 merged and recomputed; sphere bond check drafted and frozen (Peter), WSL A runs it (task 2026-12-29-b, §89).
Earlier: 2026-12-22 (cloud) — outside review read, two main claims recomputed (triage not recorded); Peter: bonding continues, target a
converged local bond; formal question and two-pass brief drafted (DECISIONS 2026-12-22). Earlier the same day: §77 merged and verified: α-ladder check class floor (L16-0.625 guard 2.58; floor
α 1.25; reported r₂ 0.90, no limit); amendment 1 (a797543) answered the interim question; REVIEW-BRIEF updated with
§77. Earlier: 2026-12-21 (cloud) — review preparation: docs/REVIEW-BRIEF.md drafted (orientation for an outside
review); STATUS and HANDOFF trimmed to the current state; earlier entries moved verbatim to docs/status-archive.md and
docs/handoff-archive.md. WSL A runs the α-ladder check (task 2026-12-21-a, §77).

## Current state (2026-12-21)

- **Cold-spray track.** The I1 impact runs robustly on the TLSPH facet host, but the substrate surface flow does not
  converge from R/16 to R/32. Three boundary treatments keep the refinement step (F2 1, K skin 0.94 §71, plain lattice
  with VCIMR 0.97 §76): the drift is not at the boundary. Leading lead: the hourglass spring (u scales with α·s, §64).
- **α-ladder (§77): floor.** No limit appears before the hourglass guard stops the ladder (r₂ 0.90 reported); this
  stabiliser gives no converged surface flow. No WSL task open.
- **Next (Peter):** bond brief: Gemini and Astra triaged (`docs/research/scout/bond-triage-2026-12-22.md`); thin-slice spec frozen (`docs/research/thin-slice-check-2026-12-22.md`), done (§78: not only the spring; surface flow overshoots an independent mesh at 200 m/s), then the 2D check on friction and rate resistance (spec `docs/research/friction-rate-check-2026-12-23.md`, done 2026-12-23, §79: friction does not make the flow settle, a strong rate term settles but suppresses it; next: rate resistance at 600 and 800 m/s, spec `docs/research/rate-speed-check-2026-12-23.md` done 2026-12-23, §80: only the law that keeps growing beyond the data passes; next: the same with heat softening, spec `docs/research/heat-check-2026-12-23.md` done 2026-12-24, §81: settles with heat at 600 and 800 m/s, nothing melts; next: the particle code with the growing law, spec `docs/research/slice-rate-check-2026-12-24.md` done 2026-12-24, §82: right answer at 600 and 800 m/s; next: heat on the slice (`docs/research/slice-heat-check-2026-12-24.md`, done 2026-12-24, §83: right answer at 600 and 800 m/s), then a sphere (`docs/research/sphere-check-2026-12-24.md`, frozen 2026-12-24; **§84, 600 m/s: "spring open"**, guard 0.0504 against 0.05, gap 0.53 / 0.35 / 0.15 on R/8 / R/16 / R/32; amendment 1, §84.12: "spring decides" by a badly designed condition; spring effect on R/32 only 0.011, u 14–15 % and slip 56–62 % off on R/32; no stage B), then **the first bond test on the slice** (`docs/research/slice-bond-check-2026-12-25.md`, done 2026-12-26, **§85: "settles, one-sided"**: forms and holds alike on R/32 and R/64, but no bond tears on R/64; next: at which strength does a bond let go, `docs/research/bond-limit-check-2026-12-26.md`, done 2026-12-28, §86: "settles", limit 0.538 of the metal's strength on R/64, last step 0.085; not in its course; next: which places bond, `docs/research/bond-place-check-2026-12-28.md`, done 2026-12-28, §87: the stretch rule's place settles at a limit of 0.091, the sliding rule stays open; then two more limits, `docs/research/bond-place-limits-check-2026-12-29.md`, done 2026-12-29, §88: the place stays at 0.100, moves at 0.085; **next: the bond on the 3D sphere at a limit of 0.100, `docs/research/sphere-bond-check-2026-12-29.md`, frozen 2026-12-29, WSL A task 2026-12-29-b, §89**)); literature on the strength is due before any comparison with experiments; `docs/research/scout/bond-brief-2026-12-22.md`); accept the
  stopping rule (draft `docs/research/stopping-rule-2026-12-25.md`, parked by Peter); the reduced-order model
  (`docs/research/rom-draft-2026-12-04.md`) as the physics route.
- **Open for Peter:** the 11 CS-20c held-out PDFs; the calibration PDFs not yet obtained; the upstream `quadtemp` fix;
  Phase 7 (Arena 2) against further cold-spray work.
- **Hunch budget:** 3 of 5 (CS-10, CS-17, CS-20c).
- **Numbers:** see docs/REVIEW-BRIEF.md section 3, each with its §.
