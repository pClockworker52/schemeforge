# Cold spray: hunch CS-20b (CS-20 strong form with a calibrated k), registration (frozen)

Status: **registered and frozen 2026-12-02 (Peter: "Freeze and register CS-20b"), as drafted in 755b645, before any
held-out ring source was opened.** Drafted 2026-12-02 (cloud, modeller) after Peter's decisions of
2026-12-02: the ring constant k scatters across sources (ring-k-rule-2026-12-02.md, result), so the sources are
reviewed after the fact and k is calibrated on the group whose measurement best matches the model, by criteria
C1–C3 (C4 reported). **Registration makes the hunch count 3 of 5.**

**Labels (permanent):** calibrated on exposed and calibration data; the calibration group was chosen **after** all
k values were seen ("group chosen after seeing the data"). Never "novel". Variant of CS-20 / the Hassani-Gangaraj
jetting picture.

## Selection criteria (Peter, 2026-12-02; derived from what the model computes)

| # | Criterion | Reason |
|---|---|---|
| C1 | The whole interface mapped in 3D, or at least two sections through the impact axis | CS-20's unbonded patch is axisymmetric; one section can miss the axis |
| C2 | Microparticle, R about 5–15 µm, with its own measured impact speed | the regime of our simulations (R 10 µm, 500–600 m/s) |
| C3 | Particle and substrate of the same material | one sound speed in CS-20; our runs are Al on Al |
| C4 | Per-particle R printed (reported, not required) | k scales with 1/R |

Applied to `ring_radii_calibration.csv` (all rows): selected R-Panova2024-1, R-Panova2024-2 (Cu/Cu, 3D FIB-SEM;
C4 yes), R-Tang2025-1 (Al/Al, two perpendicular FIB-SEM sections; C4 nominal). Not selected: Tiamiyu 2021 (one
section), Wu 2026 (one TEM montage, centre not stated), Ito 2016 (1 mm balls, mostly unlike pairs; one section),
Li 2026 (bound only), Imbriglio 2018 and Ichikawa 2015 (no R, V; unlike pairs).

**Calibrated k:** k = (r_in/R)/sin β_c = 1.98, 2.99, 2.98 → geometric mean **k̂ = 2.60**, σ of ln k 0.24
(3 particles, 2 laboratories). c by rule P1 of the particle.

```yaml
- id: CS-20b
  status: open (registered 2026-12-02)
  parent: CS-20 (frozen 2026-11-18, parked 2026-11-24)
  statement: >-
    In a single normal impact of a microparticle on a substrate of the same material, near and above v_cr, the
    radius of the unbonded centre of the interface is r_in = k * R * sin(beta_c), sin(beta_c) = V / sqrt(V^2 + c^2),
    c the particle's bulk sound speed by rule P1, R the initial particle radius, with k = 2.60 for all such
    materials and velocities.
  mechanism: >-
    As CS-20: inside the radius where the contact edge turns subsonic no jet forms and the oxide stays; the material
    at that radius is then stretched outward as the particle flattens. k combines the switch (simulated 1.13,
    switch-check-2026-11-18) and the stretch (about 1.9 at the pole in TLSPH, §26; product 2.15) and is calibrated
    on measurements that map the whole interface.
  parameters: "k = 2.60, calibrated on R-Panova2024-1, -2 and R-Tang2025-1 (C1-C3; chosen after seeing all k)."
  scope: "C1-C3 measurements only."
  kill_criterion: >-
    Test set: the 13 held-out ring candidates (ring_split_2026-12-02.csv, role held_out), opened only after this
    hunch is frozen. A particle counts if its source passes C1-C3 (screened by method before any value is read) and
    prints or shows R, V and the unbonded centre. Per particle q = measured r_in / predicted r_in (sides as in the
    ring-k rule; a one-sided or "at least" side enters as in that rule's censored fit, fitted for ln q with sigma
    free). Let q_med = exp(mu_hat) over all counting particles.
    Refuted if q_med lies outside [0.70, 1.43], or if r_in falls with V within any source with two or more counting
    particles spanning at least 20 % in V (beyond the stated scatter). Supported if q_med lies in [0.85, 1.18] and
    at least 3 particles count. Inconclusive otherwise. Not testable if fewer than 2 particles count.
  reported: "sigma_hat of ln q; C4 per particle; the same q against k = 2.15 (simulation x stretch); all
    held-out particles failing C1-C3, with their q, reported separately."
  label: variant of CS-20; never "novel"
  author: claude (draft), Peter (criteria)
```

## Author's prediction (judgment, before any held-out source is opened)

| Outcome | Probability |
|---|---|
| Not testable (fewer than 2 counting particles) | 0.45 |
| Refuted | 0.25 |
| Inconclusive | 0.15 |
| Supported | 0.15 |

Reasons: C1 (3D map or two axial sections) is rare in the literature; of 7 calibration-set ring sources only two
pass it. The calibration rests on three particles from two laboratories (k uncertain by roughly ±20–30 %). Across
all sources k ranges ×9, so a held-out laboratory may sit at its own level, as Tiamiyu (5–6) does.

## Before freezing (coldspray-procedure.md facts check)

- Covered: rule P1 sound speeds (properties.csv P-H20); the censored fit (scripts/ring_k_fit.py); the split
  (ring_split_2026-12-02.csv); the per-side column definitions (wsl-b.md b16 amendment).
- **Not covered: never used before:** screening a held-out source by method (C1–C3) without reading its values. The
  WSL B task must screen from the methods section and figure captions only, then extract values only for sources
  that pass; a value seen while screening a failing source is logged (B4).
