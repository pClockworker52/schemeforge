# Switch-radius check 2: preflight (task 2026-12-04-c), before any deck

Spec `docs/research/switch-check-2-2026-12-04.md` (frozen as drafted in f286a12, freeze aecb7a7); method
`switch-check-2026-11-18.md`. Nothing has been run or computed for this check at this commit.

## 1. Binary

The §25 fork binary `d0500106d` (`~/oc_runs/ocroot_d0500106d`, the `oc_root` of every row in
`results/tl_cal6_p3_runs.csv`). There is no reason to change it: the quads deck uses no hvi code (no sidecar), and
M0 checks the build against §6.

## 2. Material cards (existing, with a named source; none made up)

Source for every JC + Grüneisen set: `docs/research/data/properties.csv` (schemeforge). Each row is the HG2018a
preprint (arXiv 1612.08081), Extended Data Table 1, "simulation inputs; C0 here equals sqrt(B/rho)". This is the same
source as the §25 Al card. The Young's modulus comes from the Hassani2020 SI Table S1 row of the same metal, exactly
as the §25 deck takes E for Al (`option1_alal.py:8-11, 35`).

| Pair | JC + EOS row | E row | Card (SI) |
|---|---|---|---|
| Al–Al | `properties.csv:16` P-HG-Al | `:2` P-H20-Al (70 GPa) | unchanged §25 card `option1_alal.py:35`: E 70e9, ν 0.35, ρ 2700, A 148.4e6, B 345.5e6, n 0.183, C 0.001, ε̇₀ 1, m 0.895, T_m 933, ρc_p 2700·896.9, T_r 293, c₀ 5305.5, S₁ 1.339, γ₀ 2.17 |
| Cu–Cu | `properties.csv:14` P-HG-Cu | `:4` P-H20-Cu (128 GPa) | E 128e9, ν 0.34, ρ 8960, A 90e6, B 292e6, n 0.31, C 0.025, ε̇₀ 1, m 1.09, T_m 1357, ρc_p 8960·384.6, T_r 298, c₀ 3952.8, S₁ 1.49, γ₀ 2.01 |
| Ni–Ni | `properties.csv:15` P-HG-Ni | `:3` P-H20-Ni (200 GPa) | E 200e9, ν 0.31, ρ 8908, A 163e6, B 648e6, n 0.33, C 0.006, ε̇₀ 1, m 1.44, T_m 1728, ρc_p 8908·444.2, T_r 298, c₀ 4495.2, S₁ 1.44, γ₀ 1.83 |
| Zn–Zn | **none** | | **dropped** (Zn600, Zn800) |

Notes:
- **E and the source's B, G agree.** E from 9BG/(3B+G) of the P-HG rows is 129.2 GPa (Cu) and 199.9 GPa (Ni),
  against 128 and 200 GPa used. ν is the P-HG value, as for Al.
- **Zn is dropped.** `properties.csv:7` (P-H20-Zn) and `:22` (P-WP-Zn, tertiary) carry density, E or B, G, ν, a
  Marsh C₀ and a yield stress, but no Johnson–Cook set, no Hugoniot slope s and no γ₀. No other Zn card exists in
  the repo or the fork.
- **Not used: the unsourced Cu card in the scripts.** `opencourant/scripts/opt1_jc_gruneisen.py:31` and
  `heat3d.py:22` hold a Cu card that is described as "nominal copper-like numbers for a feature check only (not
  verified, not for results)" (`opt1_jc_gruneisen.py:3`). It has no named source.
- **No other JC cards for these metals.** The fork has only Ti-6Al-4V (`hvi/decks/ti_cs12.py:55`) and test materials.

## 3. C₀ per case (spec §2: C₀ = √(B/ρ₀) of the case's EOS card), fixed before any fit

The value used is the EOS card's c₀, which is the source's printed √(B/ρ). This is how the method used 5.3055 µm/ns
for Al.

| Case | V (m/s) | C₀ (m/s) | √(B/ρ) recomputed (m/s) | Rigid a_c = R V / √(V² + C₀²) (µm) |
|---|---|---|---|---|
| Al800 | 800 | 5305.5 | 5305.48 | 1.4910 |
| Al1000 | 1000 | 5305.5 | 5305.48 | 1.8522 |
| Cu500 | 500 | 3952.8 | 3952.85 | 1.2549 |
| Cu700 | 700 | 3952.8 | 3952.85 | 1.7438 |
| Cu900 | 900 | 3952.8 | 3952.85 | 2.2200 |
| Ni600 | 600 | 4495.2 | 4495.17 | 1.3230 |
| Ni800 | 800 | 4495.2 | 4495.17 | 1.7521 |

(Rigid a_c is the κ = 1 reference, computed from the stated C₀ with R = 10 µm; reported only.)

## 4. Deck per case: change against the §25 deck

The §25 deck is `tl_cal6_p3.run`: `option1_alal.write` (O-grid sphere R = 10 µm, gap 0.001 R, 5R × 5R block,
Isolid 17, TYPE5 both ways), /ANIM stress extras, output step (D/V)/400, t_end 1 D/V for n ≥ 32, and the /DT minimum
dt0_est/50 with stop. Meshes R/64, R/128, R/256 (n = 32, 64, 128). Per case only:
- **the material** (`/MAT/LAW4`, `/EOS/GRUNEISEN`, and any heat card `_material_cards` writes) of both parts: the
  card above. Particle and block are the same metal;
- **V** in `/INIVEL`;
- **D/V-dependent times:** output step (D/V)/400, `/TFILE` (D/V)/1600, t_end 1 D/V;
- **/DT minimum** dt0_est/50, with dt0_est = 0.9 · 0.5 h / c_P and c_P = √(E(1−ν)/((1+ν)(1−2ν))/ρ) **of the case's
  card**.
  - In §25 the formula is written with the Al values (`tl_cal6_p3.py:76`, c_P = 6450.5 m/s). For Al it gives
    exactly §25's value.
  - For Cu (c_P 4689.2 m/s) and Ni (5578.6 m/s) it keeps the stop at the same fraction, 1/50, of that material's
    initial time step.
  - **This is my reading.** The spec says "/DT minimum with stop" without the formula.
- Case names `S2{Al,Cu,Ni}{V:04d}n{032,064,128}`. The card-level diff against the §25 deck of the same mesh
  (P3V0600n0xx) is committed before any run.

Runs: Al800, Al1000, Cu500, Cu700, Cu900, Ni600 and Ni800, three meshes each, so 21 runs. Plus M0, one run: Al–Al 600
R/64 with this build. Each run is one thread, three in parallel as §25 (peak 0.70 GB each in §25).
