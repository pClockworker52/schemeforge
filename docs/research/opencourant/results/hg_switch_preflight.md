# Hourglass yield-stress switch check: preflight (task 2026-12-14-d item 2; spec hourglass-yield-switch-check-2026-12-14.md, frozen as drafted in f7826f1)

Written before the build. Nothing here has been built or run. Deck rows: `hg_switch_decks.csv` and
`hg_switch_deck_diff.md` (written by `hvi/decks/hs_cs16.py decks`; see P6).

## P1. Branch and the exact diff

- **Engine branch `cs15-hgplastic`** in `~/sph-hvi-contact`, one commit on `2bcd9546b` (cs14-bondpt's engine
  commit). Pushed before any run, and installed as `~/oc_runs/ocroot_<sha>`, as for 2bcd9546b.
- **Scripts** (`hvi/decks/hs_cs16.py`, `hvi/scripts/hs_check.py`) are committed on `cs14-bondpt`, as for §61–§64. The
  commits on cs14-bondpt after 2bcd9546b touch only `hvi/` scripts, so its engine source equals 2bcd9546b.
- **The diff** (`engine/source/elements/sph/hvi_mod.F90`, `tl_mod.F90`; 65 insertions, 5 deletions, nothing else):
  1. **The key.** `tl.hg_plastic = law2 | all`, default `law2`. It adds key 49 to the sidecar table, a logical
     `tl_hg_all` (default `.false.`), its parse (any other value is fatal), and "needs tl.bodies". A listing line
     `hvi: tl.hg_plastic = all (...)` is written only when the key is `all`.
  2. **The condition** (`tl_mod.F90`, `tl_sethg`, today line 626):
     - before: `if (mtn == 2 .and. eps_p(i) > 0.0d0) ehg(n) = sigy(i)`
     - after: `if ((mtn == 2 .or. tl_hg_all) .and. eps_p(i) > 0.0d0) ehg(n) = sigy(i)`

     The condition sits inside `if (npla > 0)`, as before. With `law2`, the condition and every value are the same as
     today.
  3. **Output for the spec §1 count and B3, only when the key is `all`.** This goes beyond "one key, one condition",
     but both are asked for in the spec (§1 "the count … is reported"; §2 B3 "a one-off debug dump … without a second
     code change"), so they are in the same commit.
     - At set-up, a copy of each particle's Young's modulus (`e_young`, allocated only under the key).
     - At every `tl.out_interval`, a file `tl_hg.csv`, one line per TL body, with columns: time, cycle, body,
       particles, n_plastic (ε_p > 0), n_plastic_ehg_eq_sigy (ehg equal to the flow stress of the last material
       call), n_elastic, n_elastic_ehg_eq_E, n_ehg_lt_0p01E, and ehg_min_over_E.
     - With `law2`, or with the key absent, no array is allocated and no file is opened.
- **What sigy is for LAW4** (`m4law.F`):
  - `SIGY = AK = min(σ_max, A + B ε_pᴺ) · (1 + C ln(ε̇/ε̇₀)) · (1 − T*ᵐ)`, with rate and temperature factors
    (lines 135–151 and 220). It is 0 at or above T_melt (lines 127–131).
  - It is the same value that `sflow_sp` holds (`tl_sethg`).
  - With `all`, a particle at T_melt gets ehg = 0 (no floor, spec §1); the count above covers it.
- **check_untouched.sh** is green on the edited tree. It guards the reader, config, starter and H3D trees, none of
  which change.

## P2. B1 elastic deck

- The source is the §57.3 I0′ elastic free press **I0P-A05** (`~/oc_runs/hvi_fi/decks/I0P/CWFA05tlb`, deck
  cf21ff13d7e6fa3d = `facet_impact_i0p_decks.csv`).
  - LAW2 on both blocks, ε_p,max = 0 (§57.3 table), 55 s on 2 threads.
- B1a: key absent; B1b: `tl.hg_plastic = all` (one line added).
- No particle is plastic, so ehg = E in both. The output must be identical.

## P3. B2 LAW2 deck

- The source is the §26 **D-3** deck (`~/oc_runs/hvi_cs12/d3/D3n06tlb`: `_0000.rad`, `_0001.rad`, `_hvi.inp`,
  `skin.txt`, deck c49681798252981d).
  - Two TL LAW2 blocks (σ_y = 300 MPa, no hardening), cs12 bond, prescribed motion (/IMPVEL on every particle).
  - Plastic in the stretch to λ = 1.3.
  - It ran in 1.2 s.
- The deck writes no `tl_diag.csv` (it has no `tl.out_interval`), so both copies get `tl.out_interval = t_end/200`
  (5.4·10⁻¹⁰ s). B2a: `tl.hg_plastic = law2`; B2b: `tl.hg_plastic = all`.
- The motion is prescribed, so positions agree whatever ehg is. **The test is `tl_diag.csv`**: w_hourglass depends
  on ehg, and the other output files are compared as well.

## P4. B3 method

- B3 is the I1 B16 deck with `tl.hg_plastic = all` and `/RUN` end 1.5·10⁻⁹ s. Frames are at 0 and 1.333 ns, so the
  second frame is the first after contact (the particle starts in contact).
- The check reads `tl_hg.csv` (P1 item 3), at every record and for both bodies:
  - n_plastic_ehg_eq_sigy = n_plastic;
  - n_elastic_ehg_eq_E = n_elastic;
  - and n_plastic > 0 on both bodies at the last record (the switch acts).
- No second code change is needed.

## P5. A_hg (spec §4), the script committed before any run is read

`hvi/scripts/hs_check.py guard <case>`. The readings below are fixed now.

- **Set.**
  - Substrate particles: the deck parts other than the particle's part.
  - The top 3 distinct reference z values: the three outermost layers, z rounded to 10⁻¹² m.
  - Reference radius √(x² + y²) ≤ 1.0 R.
- **Fit.**
  - For each particle i, its neighbours are the substrate particles with reference distance ≤ 2 s (relative
    tolerance 10⁻⁹), i included.
  - The displacement u = x(t) − X is fitted by least squares, u ≈ a + B X: 3 × 4 coefficients over all neighbours.
  - d_i = |u_i − (a + B X_i)| / s, the Euclidean norm.
  - No mirror images are added at the quarter-model symmetry planes. Baselines and H runs are treated alike.
- **Weights.** Particle volume = part mass (`/PROP/TYPE34`) / ρ (`/MAT/LAW4`) of the particle's part.
- **Time.**
  - The animation frame nearest the run's t_rb.
  - t_rb is the first T01 record with particle z-momentum ≥ 0, from `ik_check.rebound_onset` (§61 R1).
- **A_hg** = Σ V d / Σ V over the set. It is also reported per layer.
- **Baselines** (same mesh and lattice):

  | Mesh | Baseline run | Used for |
  |---|---|---|
  | B16 | §63 M0 (`~/oc_runs/hvi_ss/runs/M0`) | H16, H16a2, H16a10 |
  | J16 | §57.4 J16 (`~/oc_runs/hvi_fi/runs/I1/J16`) | HJ16 |
  | B8 | §57.4 B8 (`~/oc_runs/hvi_fi/runs/I1/B8`) | H8 |
  | B32 | §57.4 B32 attempt 2 (`~/oc_runs/hvi_fi/runs/I1/B32_a2`) | H32 |

  The baseline A_hg values are computed and committed before any H run is read. The guard passes if
  A_hg(H) ≤ 2 · A_hg(baseline).

## P6. Decks (`hg_switch_decks.csv`, `hg_switch_deck_diff.md`)

The source decks are byte copies of the committed §57.4 decks; the source hashes equal `facet_impact_decks.csv`: B16
60a0e2972b0b6c92, J16 1454a719a6874bad, B8 8a13025e4db6f2d0, B32 90b2c424b8c86b07. In every judged deck the only change
is the line `tl.hg_plastic = all`, inserted after `tl.hg_alpha`.

| Case | Deck | Source | Changed against the source | Against the §63 deck |
|---|---|---|---|---|
| H16 | 209fbc699c3e87f4 | B16 | sidecar: +1 line (key) | M0: +1 line (key) |
| H16a2 | 8ed6583c1bd6175c | B16 | sidecar: α 5 → 2, +1 line (key) | V4a: +1 line (key) |
| H16a10 | e19c7e85e68d9ce6 | B16 | sidecar: α 5 → 10, +1 line (key) | V4b: +1 line (key) |
| HJ16 | 0857501e24feb6e8 | J16 | sidecar: +1 line (key) | – |
| H8 | 36064ef38042794f | B8 | sidecar: +1 line (key) | – |
| H32 | 6891fa0c039f14ba | B32 | sidecar: +1 line (key) | – |
| B0 | 60a0e2972b0b6c92 | B16 | none | M0: none |
| B1a / B1b | cf21ff13d7e6fa3d / 1e77ae71a00b288b | I0P-A05 | none / +1 line (key) | – |
| B2a / B2b | dc07f8917738b217 / 65452ad8bf2e3457 | D-3 | +2 lines each (`tl.out_interval`, key law2 / all) | – |
| B3 | 447909c900778c6e | B16 | sidecar +1 line (key); `/RUN` end 6.667·10⁻⁸ → 1.5·10⁻⁹ s | – |

## P7. Expected cost and run plan

- **R/16-class runs** (H16, H16a2, H16a10, HJ16), from §63:
  - 4505 s alone on 8 threads (M0);
  - 6848–11 892 s three at a time.
  - §57.4 J16: 5107 s on 12 threads.
- **H8:** §57.4 B8, 270 s on 8 threads.
- **H32:** §57.4 B32, 74 284 s (20.6 h) on 24 threads.
  - Maximum RSS 13.3 GB; the virtual-memory cap was 64 GB (the 20 GB attempt stopped at start).
  - The machine has 32 cores and 23 GB.
- **Plan.**
  - The verification runs B0–B3 come first. B0 is a full B16 run (about 75 min); B1–B3 take seconds to minutes.
  - Then H16 alone, on 8 threads.
  - After its rows: H32 (24 threads, 64 GB cap), with at most one 8-thread run beside it. The other four run one
    after another in that slot.
- The ehg change may change the time step. SPEC-TL §3.5 item 6 says α does not enter it; the run rows report dt.

## P8. Readings for the modeller

- **R1.** The build's extra output (P1 item 3) is gated on `all` and does not touch the default path. B0 tests that.
- **R2.** B1 uses a LAW2 deck that stays elastic, not a LAW4 deck. With ε_p = 0 the key has nothing to act on under
  either law.
- **R3.** The guard baseline for H16a2 and H16a10 is M0 (α 5), the same mesh and lattice, as spec §4 names.
- **R4.** u, ε_H, R_α and the reported items follow §61 and §63 (`ss_check.ur_at`). The bond points come from the C
  run of the same mesh, as §61 `POINTS_FROM`: H16* from C16, HJ16 from CJ16, H8 from C8, H32 from C32. W comes from
  B16. This is fixed in `hs_check.py` before any H run is read.
