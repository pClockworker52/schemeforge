# Switch-radius check 2, 2026-12-04: κ across speeds and materials for the reduced-order model (frozen)

Status: **frozen 2026-12-04 (Peter: "Freeze"), as drafted in f286a12.** Nothing below had been run or computed at the
freeze. `kind = calibration`;
no hunch, no budget slot. Method: [switch-check-2026-11-18.md](switch-check-2026-11-18.md) (frozen, passed), applied
to new cases.

**Why.** The reduced-order model ([rom-draft-2026-12-04.md](rom-draft-2026-12-04.md), M1) uses the switch radius
a_c = κ R sin β_c, sin β_c = V / √(V² + C₀²). κ = 1.14 is converged for one material at two speeds (Al–Al, 500 and
600 m/s, quads, R/256; 1.125 and 1.143). The model's test is v_cr of matched LIPIT pairs, which lie at other speeds
and materials. This check asks whether a_c converges there too, and what κ is.

## 1. Cases

Quads, the §8.3 / §25 deck (`option1_alal.write`: O-grid sphere R = 10 µm on a 5R × 5R block, `Isolid = 17`, LAW4
Johnson–Cook + Grüneisen, TYPE5 both ways, `/DT` minimum with stop, output step (D/V)/400), meshes R/64, R/128, R/256,
fork binary as §25 unless the preflight names a reason.

| Case | Pair | V (m/s) |
|---|---|---|
| Al800, Al1000 | Al–Al (P-HG-Al, as §25) | 800, 1000 |
| Cu500, Cu700, Cu900 | Cu–Cu | 500, 700, 900 |
| Ni…, Zn… | Ni–Ni, Zn–Zn, at 600 and 800 | only if a card exists (below) |

- **Speeds** are a round grid over the LIPIT range, chosen before and independently of any v_cr value. With 500 and
  600 m/s from the first check, Al then spans 500–1000 m/s.
- **Material cards:** only cards that already exist in the repo or the fork with a named source (the preflight lists
  them with file:line and source). **No card is made up for this check.** If Cu has no sourced card, the Cu cases
  are dropped and reported as such; Ni and Zn the same.

## 2. Quantity (as switch-check §1, per case and mesh)

t′ = t − t₀ with t₀ = 0.001 R / V; fit a(t′) = A t′^p (least squares in ln–ln) over the judged outputs, the third
onwards up to t*, the last output before the earliest stop of the three meshes; t_c = (p A / C₀)^(1/(1−p)); a_c =
A t_c^p; **κ = a_c / (R V / √(V² + C₀²))**, with C₀ = √(B/ρ₀) of the case's EOS card (stated per case before any fit).

## 3. Rule (switch-check §3, per case)

|a_c,256 − a_c,128| ≤ 3.5 % |a_c,256| and ( |a_c,256 − a_c,128| ≤ 0.8 |a_c,128 − a_c,64| or |a_c,128 − a_c,64| ≤
3.5 % |a_c,128| ).

- **Converged** if the rule holds; **not converged** if not, or if p ≥ 1 on any mesh.
- **Not determinable** for a case with fewer than 5 judged outputs in the window (the finest mesh stops early).
- Each case has its own verdict; there is no overall pass.

**Reported only:** p, A, t_c, t_c / t(output 3), κ per mesh; the outputs 3–6 sensitivity; the stop times and the
stopping cell; κ(V) per material against the first check's 1.125 / 1.143.

## 4. Outcome rule (fixed before any run)

- Converged cases give κ (R/256) as a **simulated input** for the model, labelled: quads, frictionless, no bonding,
  that material and speed.
- If every converged κ lies within ±5 % of their mean, the model uses one κ; otherwise a table κ(material, V) with
  linear interpolation in V, no extrapolation beyond the simulated speeds.
- Cases that do not converge or are not determinable: the model uses the rigid a_c (κ = 1) there, with κ = 1.14 as
  the stated uncertainty, and says so.
- Nothing here is a test of CS-20, CS-20c or the model.

## 5. Model checks (before any new case is read)

- **M0:** rerun Al–Al 600 m/s at R/64 with the build used here; a_c matches switch-check §6 (1.440 µm) to 0.1 %.
- **M1:** the script, fed the §25 series file, reproduces switch-check §6 (all six rows) to round-off.

## 6. Prediction (modeller, before any run)

- Al800 converges: 0.55; Al1000: 0.45 (higher speed, earlier stop, fewer outputs).
- At least one Cu case converges, if Cu has a card: 0.5.
- κ within 1.05–1.25 on every converged case: 0.6.
- At least one case not determinable (< 5 outputs): 0.4.

**Exposure disclosure:** the modeller knows the matched LIPIT v_cr values listed in the zoo register (for example Al
about 800 m/s). The speed grid is round and spans the range rather than sitting on those values; κ is an input to the
model, not its test.

## 7. Who does what

WSL A, task written after the freeze: preflight (material cards with sources, C₀ per case, the deck change per case,
binary); M0 and M1 rows; decks and a card-level diff against the §25 deck, committed before any run; runs; series and
rows `switch2_{runs,series,fit,verdict}.csv`; write-up **§54**. Cost: §25 ran six runs in 8 minutes; this is about
15–27 runs, under an hour.

## Amendment 1 (2026-12-04, before any new case was run or read; WSL A preflight and M0)

*Found by WSL A* (fork `cs12` c7568a8d7 to 5323e739f): the M0 rerun reproduces §25's R/64 run exactly (stop time,
output times, radii), but the first check's series file (§25, the basis of switch-check §6) carries the **R/256 output
times for all three meshes**, up to 0.0049 ns off each mesh's own output times. On its own times M0 gives
a_c = 1.4266 µm (−0.93 %); on the R/256 time base 1.43946 µm (−0.04 %).

*Amended reading (modeller, adopted):*
- **Judged:** the first check's convention (a): every mesh of a case is fitted on that case's R/256 output times.
  This is what the frozen method and the M0 target were computed with, and the new cases are compared with it. M0
  passes on it (−0.04 %).
- **Reported for every case (sensitivity, not judged):** the same fits on each mesh's own output times (b), and the
  verdict the rule would give under (b). Also reported: the first check's six rows recomputed under (b) from the §25
  runs, so the reader sees whether its PASS depends on the convention. κ used by the model is the R/256 value, where
  (a) and (b) coincide.
- **Preflight readings accepted:** Cu and Ni from `properties.csv:14–15` (P-HG-Cu, P-HG-Ni; HG2018a, as the Al card);
  **Zn dropped** (no sourced Johnson–Cook / Hugoniot set); the unsourced "nominal" Cu card unused; the `/DT` stop at
  1/50 of each material's own initial step (equals §25 for Al); M1's "to round-off" made explicit (≤ 10⁻¹⁵ against
  `switch_check.py`).

## Results (2026-12-04, cloud, from WSL A's rows; verification §54)

Checked by the modeller: the rule recomputed from `switch2_verdict.csv` gives the same seven verdicts. M0 (time base
(a), −0.04 %) and M1 pass. Zn dropped (no sourced card). Every run stopped by time-step collapse, as in §25.

| Case | Judged outputs | Δ256,128 / 256 | Δ128,64 / 128 | Verdict | κ (R/256) |
|---|---|---|---|---|---|
| Al800 | 7 | 2.34 % | 3.02 % | converged | 1.157 |
| Al1000 | 5 | 2.52 % | 1.61 % | converged | 1.018 |
| Cu500 | 6 | 0.58 % | 4.97 % | converged | 1.166 |
| Cu700 | 7 | 2.12 % | 2.18 % | converged | 1.103 |
| Cu900 | 10 | 4.18 % | 0.25 % | not converged | (1.087) |
| Ni600 | 6 | 0.26 % | 3.63 % | converged | 1.162 |
| Ni800 | 8 | 5.07 % | 1.41 % | not converged | (1.141) |

With the first check (Al500 1.125, Al600 1.143): 7 converged cases, mean κ 1.125; Al1000 is −9.5 % of the mean, the
others within +4 %. **Spec §4 branch: a table κ(material, V)**, linear in V, no extrapolation; Cu900 and Ni800 use the
rigid a_c with κ = 1.14 as the stated uncertainty. Own-time fits (b) give the same verdicts on every case, and the first
check also passes under (b).

**Reading (not a verdict):** Al1000 sits at the edge of the window (5 judged outputs, the minimum; its R/256 run stops
at 0.36 ns; the outputs 3–6 fit moves its R/64 a_c by 7 %), so its low κ is the least secure number in the table.

**Against the prediction (§6):** Al800 converges (0.55): yes. Al1000 converges (0.45): yes. At least one Cu case
converges (0.5): yes (two). κ within 1.05–1.25 on every converged case (0.6): no (Al1000 1.018). At least one case not
determinable (0.4): no.
