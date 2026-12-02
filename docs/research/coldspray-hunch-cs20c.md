# Cold spray: hunch CS-20c (CS-20b scoped to whole-interface measurements, recalibrated), registration (frozen)

Status: **registered and frozen 2026-12-02 (Peter: "freeze and register CS-20c, retire CS-20b"), as drafted in
14105c3, before any test source was opened.** Drafted 2026-12-02 (cloud, modeller) at Peter's request ("Draft the
scoped CS-20b") after the ex-ex-post figure (docs/research/figures/ring-k-all-2026-12-02.png; DECISIONS 2026-12-02
"Ex-ex-post"). With registration **CS-20b is retired as superseded**; the hunch count stays 3 of 5.

**Labels (permanent):** "ex-ex-post, all data seen". The scope and the calibration set were chosen after every
available ring value had been seen, including the six held-out sources opened for CS-20b. Never "novel". Variant of
CS-20 / CS-20b and of the Hassani-Gangaraj jetting picture.

## What changes from CS-20b

| | CS-20b (frozen; not testable) | CS-20c (this draft) |
|---|---|---|
| Measurement scope | C1: 3D map or ≥ 2 sections through the axis | **W1: whole interface seen**: 3D map, ≥ 2 sections through the axis, **or a lift-off / fracture-surface map of the whole particle footprint** |
| Particle | C2: R 5–15 µm, own measured V | **W2: R 5–25 µm; per-particle V, or a stated process V for that particle's size class (marked nominal)** |
| Materials | C3: same material | **W3: same base metal** (alloy on its parent metal counts, e.g. Ti-6Al-4V on Ti) |
| Calibration | Panova ×2, Tang ×1: k = 2.60 | Panova ×2, Tang ×1, **Vidaller ×3**: **k = 2.72** (σ of ln k 0.22, 6 particles, 3 laboratories) |

Calibration values: Panova 1.98, 2.99; Tang 2.98; Vidaller 2.15, 3.45, 3.09 (R 18 µm and V 700 m/s nominal, so its
three values carry the nominal flag). c of the particle by rule P1 (Ti 4882 m/s for Ti-6Al-4V).

**Why these scope changes, and their cost:**
- W1 adds lift-off maps because they show the whole footprint, which is what C1 was meant to secure. Of all sources,
  the whole-interface ones (3D, two sections, lift-off) sit at k ≈ 2–3.4; the single-section ones scatter (Tiamiyu
  5–8, Ito 1.4–12).
- W2 and W3 are relaxed **only so that Vidaller fits**. That is the plainest ex-post move in this hunch and the
  record says so.

```yaml
- id: CS-20c
  status: open (registered 2026-12-02; test sources to be gathered)
  parent: CS-20b (frozen 2026-12-02, not testable; retired as superseded if CS-20c is registered)
  statement: >-
    In a single normal impact of a microparticle (R 5-25 um) on a substrate of the same base metal, near and above
    v_cr, the radius of the unbonded centre of the interface, measured over the whole interface (W1), is
    r_in = k * R * sin(beta_c), sin(beta_c) = V / sqrt(V^2 + c^2), c the particle's bulk sound speed by rule P1,
    with k = 2.72.
  mechanism: >-
    As CS-20: inside the radius where the contact edge turns subsonic no jet forms and the oxide stays; that material
    is then stretched outward as the particle flattens (simulated switch 1.13 x stretch about 1.9 = 2.15).
  parameters: "k = 2.72 from Panova 2024 (2), Tang 2025 (1), Vidaller 2015 (3, nominal R and V)."
  scope: "W1-W3."
  kill_criterion: >-
    Test set: (a) the 7 held-out ring candidates never opened (ring_split_2026-12-02.csv held_out rows not screened in
    b17: Zhang 2025, Kumar 2016, King 2008, Wang 2023, Zhang 2012, Zhou 2024, Sharma 2021), and (b) sources from a
    new title-only search, split by DOI hash before opening (held-out third only). Every source is screened for
    W1-W3 from methods and captions before any value is read. A particle counts if it passes W1-W3 and shows R, V
    and the unbonded centre (or a bonded centre, recorded as "at most" at the reading resolution).
    q = measured r_in / predicted r_in per side, combined by the censored fit of the ring-k rule; q_med = exp(mu_hat).
    Refuted if q_med lies outside [0.70, 1.43], or if r_in falls with V within a source with two or more counting
    particles spanning at least 20 % in V. Supported if q_med lies in [0.85, 1.18] and at least 3 particles from at
    least 2 laboratories count. Inconclusive otherwise. Not testable if fewer than 2 particles count.
  reported: "sigma_hat of ln q; nominal-V and nominal-R particles flagged and also scored without them; q against
    k = 2.15; particles failing W1-W3, with their q, separately."
  label: variant of CS-20 / CS-20b; ex-ex-post; never "novel"
  author: claude (draft), Peter (scope request)
```

## Author's prediction (judgment, before any test source is opened)

| Outcome | Probability |
|---|---|
| Not testable | 0.40 |
| Refuted | 0.20 |
| Inconclusive | 0.20 |
| Supported | 0.20 |

Reasons: W1 is still rare, but lift-off maps (cold-spray adhesion studies) are more common than 3D maps, and the new
title search adds sources. Against: the calibration rests on six particles from three laboratories, three with nominal
size and speed; the scope was fitted to the data.

## Before freezing (facts check)

- Covered: rule P1 sound speeds; the censored fit (scripts/ring_k_fit.py); the per-side columns; the method-first
  screen (b17).
- **Not covered:** a title search with the 3-way DOI-hash split for **new** sources (done before for b15 part B only,
  with the same script pattern); W2's "process V for that size class" has not been extracted before except as
  Vidaller's nominal rows.
