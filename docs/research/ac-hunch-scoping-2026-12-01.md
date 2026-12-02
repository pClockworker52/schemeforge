# Scoping: a hunch built on the converging switch radius a_c (option 3), 2026-12-01

Status: **scoping note, not a hunch, not counted.** Written 2026-12-01 (cloud, modeller) at Peter's request ("draft
both"). It asks whether a hunch driven by a converging quantity can be tested on data we may use, before any hunch is
drafted. **No v_cr, ring or stack value was read for this note**; only file names, row counts, decisions and
metadata.

## 1. What converges and what it measures

- **a(t)** converges on every host checked (§25, §27, driver check). Its derivative v_edge does not.
- **a_c**, the switch radius where the edge of a fitted a(t) = A t′ᵖ slows below C₀, converges on 2D quads at
  R/64–R/256 (switch-check-2026-11-18, PASS): 2.35 % at 600 m/s, 2.88 % at 500 m/s.
  - Thin margins; p alone drifts 6.5 %; a_c is extrapolated (t_c before the first judged output).
  - **a_c / a_c,rigid = 1.14 and 1.13** at R/256, where a_c,rigid = R V / √(V² + C₀²), the rigid-sphere switch.
- **On TLSPH a_c is not resolved:** a_c ≈ 1.1–1.3 µm is under one spacing at R/8 and about 4 at R/32.

Physical meaning: the commonly cited jetting condition. While the edge is supersonic no jet can form; after the
switch the jet can clear the surface film (Hassani-Gangaraj et al. 2018, as used in CS-20).

## 2. The main finding: an a_c hunch is CS-20 with its constant fixed

CS-20 (frozen 2026-11-18, parked 2026-11-24) states r_in / R = k sin β_c, sin β_c = V / √(V² + c²), and that is
a_c,rigid / R. Its weak form leaves k free; its strong form sets k = 1. The converged simulation gives
**k ≈ 1.13–1.14** (Al–Al, 500 and 600 m/s, 2D quads). So the simulation's contribution would be to remove CS-20's
free constant, a strong form with a simulated k. It adds no new mechanism.

## 3. Routes to a judged quantity

| Route | Judged against | Constant to fit | Unseen data in hand? | Status |
|---|---|---|---|---|
| R-a: inner bonded-ring radius r_in = k_sim a_c,rigid | ring maps | none (k from simulation) | **no**: no unseen ring-map source (scope review 2026-11-24; DECISIONS 2026-11-24, CS-20 parked) | blocked by data |
| R-b: v_cr from a jetting condition on a_c (e.g. the jet annulus between a_c and the final contact radius must reach a fixed fraction) | v_cr windows | at least one (the fraction) | **no unseen v_cr set**: no blind list 2 (DECISIONS 2026-11-23, stop rule: N_v = 7 met, N_q = 1.5 < 2); blind list 1 is spent (B06 scored 2026-11-17; B07, B16 report no v_cr) | blocked by data and by identifiability (problem-formalism §2(e)) |
| R-c: v_cr from a constant-free condition on a_c | v_cr windows | none | as R-b | **no form in hand**: every constant-free condition the modeller can state restates CS-20 or CS-25 (acoustic) |
| R-d: any of the above on exposed data | exposed rows | — | — | post hoc only, never a finding |

## 4. What would unblock it

- **For R-b or R-c:** an unseen v_cr set. The only known candidates are the blind list 2 titles (N_v = 7: 1 "yes",
  12 "half", metadata only, data/blind_list2_count.md). The 2026-11-23 stop rule ended list 2 because the quantity
  count N_q failed, not the v_cr count. A **v_cr-only list 2** would be a new decision for Peter under rules B1–B6
  (frozen before opening, role-separated extraction).
- **For R-a:** an unseen ring-map source. None is known.

## 5. Reading (modeller, not a verdict)

- Option 3 is physically sound. a_c is the one converging quantity tied to bonding.
- In hand, it can only become CS-20 with k fixed, and that is judged on data we do not have.
- A v_cr route needs at least one fitted constant (R-b), plus an unseen v_cr set to test it, which means reopening a
  v_cr-only list 2.
- a_c is resolved on 2D quads, not on TLSPH. A hunch would use the quad host (or the rigid formula with k_sim).

## 6. Options for Peter

1. **Reopen blind list 2 for v_cr only** (WSL B, metadata first, B1–B6). If it yields enough unseen v_cr windows,
   draft an R-b hunch: fix its one constant on exposed data, freeze it, then open the list.
2. **Hold option 3** until the softening-off check reports. If an ℓ build follows, richer converging quantities may
   become available and the hunch can use them.
3. **Drop option 3**, recorded as "no testable form on available data".

Modeller's recommendation: **2 now, 1 later if wanted.** The softening-off result decides whether a larger host
(ℓ) is coming. Opening list 2 is a one-way step (the titles are spent once read), so it is worth doing only with a
concrete hunch ready to freeze.

## Calibration reading, 2026-12-02 (ring radii from b15 part A; in-sample, not a test)

Rows: `data/ring_radii_calibration.csv` (WSL B, 28481b1), all exposed sources, labelled calibration. k = (r_in / R) /
sin β_c with c by rule P1 (Al 5367, Cu 3858 m/s), R the initial radius as printed or nominal.

| Row | Pair, V | r_in / R | sin β_c | k | Note |
|---|---|---|---|---|---|
| R-Panova2024-1 | Cu/Cu, 700 | 0.354 | 0.179 | 1.98 | 3D map, equivalent-area radius, patch off-centre |
| R-Panova2024-2 | Cu/Cu, 779 | 0.591 | 0.198 | 2.99 | as above; may merge with a peeling patch |
| R-Tang2025-1 | Al/Al, 1336 | 0.72 | 0.242 | 2.98 | ±1.5 µm (perspective) |
| R-Wu2026-1 | Al/Al, 789 | 0.24–0.58 | 0.145 | 1.6–4.0 | bound; centre position not stated |
| R-Tiamiyu2021-3 | Cu/Cu, 768 | 1.10 | 0.195 | 5.63 | nominal R (D 12 µm); r_in > R |
| R-Tiamiyu2021-1, -2 | Cu/Cu, 590, 605 | 0.70, 0.83 | 0.15 | 4.6, 5.4 | **one-sided** bonding, not a centred ring; not CS-20's geometry |

**Modeller's reading (not a verdict):**
- The measured k (about 2–3 for the centred cases, up to 5.6) is **well above the simulated switch radius
  k_sim ≈ 1.13**. So the switch radius at the moment of the switch does not by itself give the final unbonded radius.
- CS-20 already names the likely reason: k includes the outward stretch of the interface after the switch. §26 gives a
  linear stretch of about 1.9 at the pole in TLSPH; 1.13 × 1.9 ≈ 2.1, in the range of the lower centred values. That
  is an in-sample coincidence check, not a fit.
- Direction: r_in rises with V within each source (Tiamiyu 590 → 768, Panova 700 → 779), as CS-20 predicts and
  against CS-12 T1. Two sources, in-sample.
- Scatter between sources is large (definitions differ: 3D equivalent area, centreline sections, a TEM bound).
