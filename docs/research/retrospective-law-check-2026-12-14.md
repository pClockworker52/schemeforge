# Retrospective law check, 2026-12-14: do normal opening, rebound slip and law-predicted failure converge on existing trajectories? (frozen)

Status: **frozen 2026-12-14 (Peter: "Give me pasteable prompt for wsl", read by the modeller as the go to freeze), as drafted in a5f399d.** Nothing below had been computed or read at the freeze. `kind = check`, post-processing
only: no build, no engine run, no hunch, no budget slot. CS-26 stays registered and not frozen until this check is
done (reviews: `scout/cs26-review-triage-2026-12-14.md`).

## Why

Both outside reviews of CS-26 asked for a zero-compute step before any coupled bond run. It should separate:
1. whether the solver supplies converged **normal opening** at all;
2. whether **slip after local unloading**, as opposed to slip while compressed (§61), converges;
3. whether candidate **laws applied without their forces** predict converged failure;
4. **where in depth** the substrate's extra outward motion under refinement (§61) sits.

This check decides which law, if any, is worth a coupled test, and what such a test must judge. It decides nothing
about the physics of bonding. It makes no comparison with measured data and **none with CS-20c**, and it reports no
unbonded-centre radius.

## 1. Inputs

Two trajectory sets, both already on disk:
- **No-bond (N):** the §57.4 I1 runs B16, J16, B32 and J32 (judged) and B8 (reported).
- **Bonded (C):** the §59 runs C16, CJ16, C32 and CJ32 (judged) and C8 (reported). These are trajectories with the
  isotropic point law at 30× (δ_c 937.5 nm). The particle stays at R/16 and R/32.

**Reported only, if kept:** the §48 runs with thermal softening off (pair contact, AL off decks, θ0 and
T_m = 10²⁰, R/16 and R/32). The preflight states whether their frames exist.

**Reused definitions:**
- the material points, skin rebuild, frame-0 check and partner ray cast of §60 and §61;
- the contact interval of §61 amendment 1, with γ = 0.2 s;
- bins of 0.05 R on the **substrate reference radius**, weighted by reference weight W;
- rebound onset t_rb as in §61.

**Local unloading time t_ul(X)** is the last frame of X's contact interval, the t_sep of §61 minus one frame.

## 2. Quantities per point

**Normal opening (item A).**
- g⁺(X, t) = max(g, 0) to the partner Y₁ fixed at t₁.
- On the C set, Y₁ is taken at activation (t_on = 11.78 ns) if X is in contact then, otherwise at t₁.
- Read: g⁺ at t_rb + 5 ns and at t_rb + 10 ns, and g⁺_max over (t_rb, t_rb + 10 ns], **uncensored**.

**Slip after unloading (item B).**
- Y_ul is the partner at t_ul, a fixed material point.
- s_post(X, t) = |P_t (x_{Y_ul}(t) − x_X(t))|, where P_t projects onto the plane normal to n_X(t).
- Read at t_ul + 5 ns, and its maximum over (t_ul, t_ul + 10 ns].
- This is the tangential demand a law with a fresh tangential reference at unloading would see.

**Retrospective laws (item C)**, evaluated without forces. Activation is as in §59: in contact at or after
t_on = 11.78 ns, with the reference taken at activation. The evaluation window is t_on to t_rb + 10 ns.

| Law | Opening driving damage | Notes |
|---|---|---|
| L-iso | √(g⁺² + \|δ_t\|²), δ_t since activation, counted when g > 0 | the §59 law |
| L-open | g⁺ | CS-26 |
| L-gate(β) | √(g⁺² + β²\|δ_t,ul\|²), δ_t,ul since t_ul (fresh reference), counted when g > 0 | Astra's fourth law / Camacho–Ortiz gated; β = 0.25 and 1 |

For each law and each δ_c of the ladder (93.75, 312.5 and 937.5 nm), a point is "predicted failed" if its running
maximum of the law's opening reaches δ_c within the window.

**Depth profile (item D)**, on the N set at t_rb.
- Take substrate particles, not skin, within ±0.025 R of reference radii 0.4, 0.7 and 0.9 R.
- u_r(z) is the radial displacement against reference depth z.
- Δu_r(z) is the R/32 profile minus the R/16 profile, interpolated on z, for B and for J.
- d½ is the depth at which Δu_r falls to half its surface value.

## 3. Judged items

For each comparison (Q1: J16 against B16, or CJ16 against C16; Q2: B16 → B32 and J16 → J32, or C16 → C32 and
CJ16 → CJ32), on the bins where all compared runs have the quantity defined for at least 95 % of their weight:
- **For a continuous quantity q:** ε(q) = Σ W |q_a − q_b| / Σ W |q_b|.
- **For a failed fraction f** per bin (item C): the absolute error D(f) = Σ W |f_a − f_b| / Σ W. Astra's
  counterexample rules out comparing censored means.

**Classes:** ≤ 0.05 converged; > 0.10 not converged; in between, intermediate.

**Judged:**

| Item | Set | Quantities |
|---|---|---|
| A, normal opening | N and C | g⁺ at t_rb + 5 ns, g⁺ at t_rb + 10 ns, g⁺_max |
| B, slip after unloading | N | s_post at t_ul + 5 ns, max s_post |
| C, predicted failure | C | D(f) per law and δ_c, for **determinable** cases only: those with failed weight fraction between 0.2 and 0.8 on C16 (regular R/16 alone, Astra's selection rule) |

**Item C on the N set is reported only.** Without a bond the particle leaves, so failure there measures early
rebound demand, not an outcome.

## 4. Reported only

- B8 and C8.
- Item C on the N set.
- Item C for non-determinable cases.
- Hypothetical cohesive work per law: G_c = ½ σ_B δ_c with σ_B from the §60 record where it exists, otherwise not
  computed.
- **Item D:** d½ in units of s and of R per mesh pair, with the reading fixed now:
  - if d½/s agrees within 25 % between B and J and the profiles collapse on z/s but not on z/R, it is a **layer set
    by the discretisation**;
  - if they collapse on z/R, it is a **resolved structure**;
  - otherwise **mixed**.
- **Item E (if the §48 frames exist):** surface u_r at t_rb against reference radius, R/16 and R/32, with softening on
  and off. Report the R/32 − R/16 difference in each case. If softening off removes most of the difference, thermal
  localisation drives the surface flow. The caveat is that §48 used pair contact.

## 5. Outcome rule (fixed now; what Peter decides next)

| A (normal opening) | B (slip after unloading) | C (predicted failure, C set) | Meaning | Candidate next step |
|---|---|---|---|---|
| converged | converged | some determinable L-gate case converged | rebound-phase shear is usable | redraft CS-26 as a gated mixed law (β sweep or Astra's fourth law), judged on failed fraction and surviving area |
| converged | not converged | some determinable L-open case converged | only opening is usable | redraft CS-26 as opening-only with the reviewers' rules (surviving area, failed fraction, feedback floor, constant-σ_B control) |
| converged | any | no determinable case converged | demand converges but its mapping to failure does not | report; a threshold-margin analysis before any coupled run |
| not converged | any | any | the solver does not supply converged opening | bond-law work pauses; host diagnosis (items D and E) first |

"Converged" in A and B means every judged quantity is converged in Q1 and in both Q2 comparisons, on the set named.
Anything intermediate is reported and moves the row to the more cautious reading.

## 6. Prediction (modeller, before any data)

- A converged on the C set: 0.45. On the N set: 0.35, since the opening follows the e drift.
- B converged: 0.3.
- At least one determinable L-open case converged: 0.35. At least one L-gate case: 0.2.
- Item D: discretisation layer 0.5, resolved structure 0.2, mixed 0.3.
- Item E, if run: softening off removes most of the surface-flow difference: 0.3 (§48 found softening a small part
  of the e drift).

## 7. Cost

A script reusing §60 and §61, plus ray casts for CJ16 and CJ32. Minutes per run. No engine time.

## 8. Not in this check

- Any coupled run or law build.
- Heat conduction (open for Peter).
- Calibration of δ_c or σ_B.
- The physics of activation (t_on stays a known gap).

## Amendment 1 (2026-12-14, modeller; answers WSL A's preflight before any quantity was computed)

- **Item E is dropped.** The §48 softening-off directory (`~/oc_runs/hvi_softoff`) was deleted on 2026-12-02, and no
  frames are left. Its §6 prediction is void. The isothermal question for the surface flow stays open and would need
  a run (Peter's call).
- **Item D collapse test: option (a).** Take the excess profiles Δ(B8 → B16) and Δ(B16 → B32), each divided by its
  surface value. Compare them against z/s (s of the finer mesh of each pair) and against z/R.
  - **Collapse:** ε ≤ 0.10 over the common depth range, where ε = mean |a − b| / mean |b| at common depths, unweighted.
  - The d½/s agreement between B and J is checked on the 16 → 32 pair.
  - The collapse part rests on B alone, since J has no R/8. State this as a limitation.
  - Item D stays reported only.
- **Readings R1–R9 of the preflight are adopted as written:** gap and slip to a fixed partner; nearest-frame times
  (t_on → the 12.00 ns frame); windows open at the start and closed at the end; "in contact at t_on" means inside the
  contact interval; activation at the first interval frame at or after t_on, with no activation if the interval ends
  before; L-gate built from items A and B; the failed-fraction base is the points with a t₁; judged bins per
  comparison; "defined" per quantity; G_c from σ_B at onset; the item D profile conventions.

## Results (§62, WSL A; merged and recomputed by the modeller 2026-12-14)

Source: `opencourant-verification.md` §62; rows `retro_law_{checks,bins,points,verdict,depth}.csv` (7feb976),
preflight 9c4170e, script `rl_check.py` 8dd54b7f7 and 1d5d06aea (empty annulus → undefined). The modeller recomputed
all 110 ε and D values in `retro_law_verdict.csv` from `retro_law_bins.csv` with the §3 formulas (weights of the
reference run b); every value and class matches. The 95 % definedness choice of bins was taken from the rows, not
recomputed.

**§5 outcome: row 4, "the solver does not supply converged opening".** Bond-law work pauses; host diagnosis first.

| Item | Q1 | Q2 (B or C / J or CJ) | Class |
|---|---|---|---|
| A, N set: g⁺ at t_rb + 5 ns, + 10 ns, max | 0.405, 0.047, 0.047 | 1.484 / 0.550, 0.227 / 0.225, 0.227 / 0.225 | not converged |
| A, C set: same | 0.314, 0.019, 0.019 | 0.501 / 0.265, 0.338 / 0.344, 0.405 / 0.416 | not converged |
| B, N set: s_post at t_ul + 5 ns, max | 0.062, 0.013 | 0.294 / 0.261, 0.271 / 0.255 | not converged |
| C, determinable cases (L-open, L-gate 0.25 and 1, all at δ_c 93.75 nm; identical) | D 0.020 | D 0.472 / 0.513 | not converged |

- **Direction is not monotone.** On the N set R/32 opens more than R/16 over most of the contact; on the C set
  (bonded until failure) it opens less in every bin 0–17. At R/32 the bonded points stay below 93.75 nm over most of
  the contact, while at R/16 they all exceed it.
- **Item B on the C set** cannot be judged: most bonded points are still in contact at the last frame.
- **Item C at the §59 rung** (L-iso, 937.5 nm) predicts no failure inside the window, which ends before §60's first
  failure (35.15 ns). The determinability rule therefore leaves only the 93.75 nm rung.
- **Item D (reported):** the extra outward motion under refinement is a surface layer, d½ = 4.4–6.2 spacings of the
  finer mesh (0.14–0.30 R). It shrinks with refinement (factor 0.62 / 0.65 per halving at 0.7 / 0.9 R) but collapses
  neither on z/s (ε 0.27 / 0.31) nor on z/R (0.40), so the reading is **mixed**; undefined at 0.4 R (no B8
  particle). B and J agree to 0.01 in d½/s.
- **Item E:** void (amendment 1).
- **Predictions (§6):** all missed (A 0.45 / 0.35; B 0.3; L-open 0.35; L-gate 0.2); item D "mixed" (0.3) hit.
