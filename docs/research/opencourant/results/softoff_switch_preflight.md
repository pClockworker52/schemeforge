# Softening-off switch check: preflight (task 2026-12-15-a item 2; spec softoff-switch-check-2026-12-15.md, frozen as drafted in 3e5caab)

Written before any run. Nothing here has been run. Deck rows: `softoff_switch_decks.csv` and
`softoff_switch_deck_diff.md` (written by `hvi/decks/so_cs17.py decks` on `cs14-bondpt`, e6630b92d). Guard baselines for J16, B8
and B32: `softoff_switch_guard.csv` (copied from `hg_switch_guard.csv`, f5830e0; see P4).

## P1. Engine and key echo

- **Engine:** `~/oc_runs/ocroot_c63b488c0`, the §65 build (fork branch `cs15-hgplastic`, c63b488c0), unchanged. No
  build in this check.
  - `exec/engine_linux64_gf` sha256 3b8b7a7cda1bd0667ebc02b71ada12eaf1a0fda5ab4730ff1a7d90d10c72dd75, equal to
    the c63b488c0 row of `hg_switch_build.csv` (d6f7c0d/f94b111).
  - `so_cs17.py run` refuses any other `OC_ROOT`.
- **Key echo on this engine** (§65 rows, `hg_switch_vruns_c63b488c0.csv`, 7184b73):
  - key `all` (B1b, B2b, B3): listing line `hvi: tl.hg_plastic = all (hourglass modulus = flow stress once plastic)`;
  - key absent (B0, B1a): no such line, and no `tl_hg.csv` is written.
  - Every run row of this check records its own listing echo (`key_echo`) and the starter's four melting
    temperatures (`tmelt_echo`, expected `1e+20` ×4).
- **What key absent means on this engine:** B0 on c63b488c0 equals §63 M0 per point (§65.4), so D0 (key absent,
  softening off) should reproduce §63 V5 (run on 2bcd9546b). That is the D0 check.

## P2. The nine decks and their byte diff (`softoff_switch_decks.csv`, `softoff_switch_deck_diff.md`)

Sources are the committed §57.4 I1 decks in `~/oc_runs/hvi_fi/decks/<mesh>`, the same as §65's (`src_sha256` equal to
`hg_switch_decks.csv`): B16 60a0e2972b0b6c92, J16 1454a719a6874bad, B8 8a13025e4db6f2d0, B32 90b2c424b8c86b07.

| Run | Mesh | Key | α | deck sha256 (16) | vs §57.4 source | vs §63 V5 deck |
|---|---|---|---|---|---|---|
| D0 | B16 | absent | 5 | c58f2e6031487cfe | `_0000.rad` 4 lines | **byte-identical** (same hash as §63 V5) |
| G16 | B16 | all | 5 | ef96df6958119143 | 4 lines; `_hvi.inp` +1 line | `_hvi.inp` +1 line (key) |
| N16a2 | B16 | absent | 2 | baa9fc1ba0e695c0 | 4 lines; `_hvi.inp` 1 line changed | `_hvi.inp` 1 line (α) |
| N16a10 | B16 | absent | 10 | efd2a96746ff65f1 | 4 lines; `_hvi.inp` 1 line changed | `_hvi.inp` 1 line (α) |
| G16a2 | B16 | all | 2 | 0a02ab4793f1ee46 | 4 lines; `_hvi.inp` 1 changed, +1 | `_hvi.inp` α and key |
| G16a10 | B16 | all | 10 | c3ca447304e4a5cf | 4 lines; `_hvi.inp` 1 changed, +1 | `_hvi.inp` α and key |
| GJ16 | J16 | all | 5 | 2fe3d4f35aa1ace4 | `AL16_0000.rad` 4 lines; `_hvi.inp` +1 | – |
| G8 | B8 | all | 5 | 33939a3478c783ab | `AL08_0000.rad` 4 lines; `_hvi.inp` +1 | – |
| G32 | B32 | all | 5 | 1f1fb7eea539abec | `AL32_0000.rad` 4 lines; `_hvi.inp` +1 | – |

- The 4 lines in `_0000.rad` are the 6th line after each `/MAT/LAW4/` card. Field 4 (columns 61–80) goes from
  `933` to `1e+20`, right-justified in the same 20-character field, so each file keeps its byte size. This is the §48
  and §63 V5 method (`ss_cs15.edit_tmelt`). Line numbers: B16 and J16 159090, 303801, 321387, 324861; B8 19908,
  37238, 39771, 40658; B32 1272726, 2455314, 2585796, 2599619.
- The α line is replaced in place (`tl.hg_alpha = 2` or `10`, sidecar line 14). The key line `tl.hg_plastic = all`
  is inserted right after it (§65 method, `hs_cs16.edit_sidecar`).
- `_0001.rad` and `facets.txt` are byte-identical to the source in every deck. Nothing else changes.

## P3. Scripts (on `cs14-bondpt`, e6630b92d, committed before any run)

- `hvi/decks/so_cs17.py`: the decks, the runs, and the validity rows (`softoff_switch_runs.csv`), using the I1 limits
  of facet-impact amendment 4, as `hs_cs16.run`. Each run row also gets the count from `tl_hg.csv` (key `all` only):
  per body, the largest number of plastic particles with ehg < 0.1 A and the smallest plastic ehg, plus
  `count_flag` = 1 if a body's minimum is below A = 148.4 MPa. The flag does not change validity.
- `hvi/scripts/so_check.py`: guard, prep, the D0 check and the judge. The spec §2–§3 definitions and readings S1–S9
  are in its docstring. It reuses `hs_check.a_hg` (the §65 A_hg) and `ss_check.ur_at` / `bin_means` (the §61/§63 u)
  unchanged.
- **Readings fixed now** (docstring S1–S9). These are the ones the modeller may want to see:
  - **S2 (D0 check):** every bin with contact points in §63 V5's row (`substrate_sens_bins.csv`; bins 0–21) must
    have |u_D0 − u_V5| ≤ 10⁻⁶ R and equal n_contact, and the contact-bin sets must be equal (as the §63 M0 gate).
  - **S3 (guard baselines):** D0 is computed here. J16, B8 and B32 are copied from `hg_switch_guard.csv` (f5830e0),
    with the same function on the same frames, and not recomputed.
  - **S4 (which runs count):** a run enters D_E, R_α, ε_G or a reported item only if it is valid and its guard
    passes. A missing input makes the quantity "undetermined", and then I stop and ask. The guard applies to every
    B16 run against D0, including N16a2 and N16a10 (spec §2: "D0 for the B16 runs").
  - **S5:** "substrate W_hg and W_visc up to t_rb" = body 2 at the last `tl_diag` record with time ≤ t_rb.
  - **S8 (saturation flag):** applied to every G run that passes, against D0.
- **Row files:** `softoff_switch_{decks,runs,guard,bins,verdict}.csv` as the task names them. The extras are this
  preflight and `softoff_switch_deck_diff.md`. The D0 check summary and the frame-0 check go into the run rows as
  columns. The depth profile goes into the verdict file as rows with `item = depth`.

## P4. Guard baselines (`softoff_switch_guard.csv`)

| Mesh | Baseline | A_hg | Source |
|---|---|---|---|
| B16 | D0 (softening off) | computed after D0 runs | this check |
| J16 | §57.4 J16 (softening on) | 0.05803 | `hg_switch_guard.csv`, f5830e0 |
| B8 | §57.4 B8 (softening on) | 0.05459 | `hg_switch_guard.csv`, f5830e0 |
| B32 | §57.4 B32_a2 (softening on) | 0.05418 | `hg_switch_guard.csv`, f5830e0 |

The J16, B8 and B32 baselines have softening on (spec §2 and §6, a stated limitation).

## P5. Cost and run plan

Costs from committed rows:
- §63 V5 (B16, softening off, 8 threads, alone): 4205 s.
- §57.4 B16: 4564 s, max RSS 1.37 GB.
- §57.4 J16: 5107 s on 12 threads.
- §57.4 B8: 270 s.
- §57.4 B32_a2: 74 284 s (20.6 h) on 24 threads, max RSS 13.3 GB (VMEM 64 GB).

This machine has 32 threads and 23 GB of memory.

| Step | Runs | Threads | Estimate |
|---|---|---|---|
| 1 | D0 alone; then guard D0, prep, D0 check, commit | 8 | ~1.2 h |
| 2 | G16 alone; validity, guard and count row committed before any u; stop and ask on failure | 8 | ~1.5–3 h (the yield spring may slow the step) |
| 3 | N16a2, N16a10, G16a2, G16a10 in parallel, then GJ16 and G8; each row committed before any u | 8 each | ~3–5 h |
| 4 | G32 alone (it needs 13 GB) | 24 | ~21 h |

Total: about 1.5 days of wall time. Every engine runs under `ulimit -v` (VMEM 20 GB; G32 64 GB) with a 96 h timeout
(`sd.run`). A run whose simulation time stops advancing (as H16's did) is stopped by hand and recorded as invalid.
