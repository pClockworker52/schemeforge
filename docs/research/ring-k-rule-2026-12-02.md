# Does CS-20's ring constant k cluster? Rule fixed before the ring data are complete (2026-12-02), frozen

Status: **frozen 2026-12-02, approved by Peter ("yes, fix the rule and add the columns")**, before WSL B's task b16
is complete and before any fit of the new columns. `kind = calibration check`; not a hunch, not counted; every value
used is labelled `calibration` (DECISIONS 2026-12-01).

**What was seen before fixing:** the modeller computed k on the rows then on WSL B's branch (one side per row: 1.45
to 5.63 for six centred rows; chat 2026-12-02, not recorded as a result). The rule was written after that look, so a
"clusters" result is labelled "rule fixed after a partial look". Peter asked to keep data rather than drop it up
front; the rule is built for that.

## 1. Data

`docs/research/data/ring_radii_calibration.csv` after task b16 is merged, all rows. Per side of a section (a, b):

| Column | Meaning |
|---|---|
| `side_{a,b}_um` | distance from the impact axis to where bonding starts on that side (µm); for a 3D map, side a = equivalent-area radius, side b = n/a |
| `side_{a,b}_status` | `observed`; `ge` (at least: unbonded out to the rim, value = rim distance); `le` (at most); `interval` (`side_um` to `side_hi_um`); `not_visible`; `n/a` |
| `side_{a,b}_hi_um` | upper end of an interval |
| `rim_{a,b}_um` | contact half-width on that side, where visible |
| `ratio_{a,b}` | r / contact half-width where only that ratio is printed |

One-sided rows keep the word `one-sided` in `notes`.

## 2. Quantities

- **k per side** (judged): k = (r / R) / sin β_c, sin β_c = V / √(V² + c²), c = √(E / (3(1 − 2ν)) / ρ) of the
  **particle** by rule P1 (`properties.csv`, rows P-H20-*). Rows without a numeric R or V, or without a P1 material,
  give no k.
- **Contact fraction per side** (reported): f = r / rim, or the printed ratio.

## 3. Fit and verdict (`scripts/ring_k_fit.py`, committed with this rule; self-test on synthetic data only)

- ln k ~ Normal(μ, σ), maximum likelihood with censoring: observed sides by density, `ge` by the upper tail, `le` by
  the lower tail, `interval` by the probability between its ends.
- Each usable side of a particle weighs 1 / (number of usable sides of that particle), so every particle weighs 1.
- **Clusters:** σ̂ ≤ 0.25 (about ±28 % around the median k).
- **Scatters:** σ̂ > 0.25.
- **Not determinable:** fewer than 5 particles with at least one observed or interval side, or no finite fit.

## 4. Reported, not judged

1. k without the one-sided rows.
2. k with the substrate's c (rows whose substrate has a P1 entry).
3. k split by measuring method.
4. The contact fraction f, same fit, over every row with a rim or a printed ratio.
5. The median k against the simulated switch value 1.13 (switch-check-2026-11-18) and against 1.13 × 1.9 (§26 stretch).

## 5. What follows (stated now)

- **Clusters:** a CS-20 variant with one calibrated k (and the stretch reading) may be drafted as a hunch, frozen, and
  tested on the 13 held-out ring candidates (ring_split_2026-12-02.csv). Peter decides.
- **Scatters:** a single k does not describe the measured rings across sources; recorded as a negative result. If the
  contact fraction f clusters where k does not, that is reported as the better normalisation, for Peter to decide on.
- **Not determinable:** recorded; Peter decides.

## Result (2026-12-02): SCATTERS

Run once after merging b16 (WSL B, 82107bf; leak scan against both held-out lists clean), `scripts/ring_k_fit.py`
unchanged since 5149c28. Rows: [data/ring_k_fit.csv](data/ring_k_fit.csv).

| Analysis | Particles (anchored) | Sides | Median k | σ̂ of ln k | Class |
|---|---|---|---|---|---|
| **Judged: k, particle c, all rows** | 10 (10) | 16 | 3.77 | **0.602** | **scatters** (> 0.25) |
| k without one-sided rows | 8 (8) | 12 | 3.21 | 0.533 | reported |
| k with substrate c | 10 (10) | 16 | 3.54 | 0.581 | reported |
| contact fraction f = r / rim | 16 (13) | 24 | 0.416 | 0.661 | reported |
| k, FIB-SEM serial sectioning | 2 | 2 | 2.43 | 0.204 | reported (2 particles) |
| k, SEM of FIB lift-out lamella | 3 | 6 | 6.22 | 0.284 | reported |
| k, SEM of mechanical cross-section | 3 | 6 | 3.55 | 0.74 | reported |

**Deviation, stated with the result:** the two Li 2026 rows carry status `le` with no value in `side_a_um` (WSL B gave
no conversion of the 0.47 arc fraction), so the script drops them; Imbriglio 2018, Ichikawa 2015 and Ito 2016 rows 4–6
have no R or V and give no k. One upper bound would not move σ̂ by the margin to 0.25.

**Modeller's reading (not a verdict):**
- σ̂ is more than twice the bar in every variant: without one-sided rows, with substrate c, and in the contact
  fraction. No normalisation tried makes the rings cluster.
- The median k (3.2–3.8) is about three times the simulated switch value 1.13 and about 1.7 times 1.13 × 1.9.
- Within one method the spread is smaller (0.20–0.28 for FIB-SEM methods, 2–3 particles each), so part of the scatter
  is how each group defines and measures "unbonded". The data cannot separate that from real spread.

**Consequence by §5:** a single k does not describe the measured rings across sources; recorded as a negative result.
The contact fraction does not cluster either. Peter decides what follows.

![Ring radii against CS-20](figures/ring-k-scatter-2026-12-02.png) (scripts/ring_k_plot.py)
