# α-ladder check: preflight (task 2026-12-21-a; spec alpha-ladder-check-2026-12-21.md, frozen as drafted in 380efd9)

Written and committed before any run. No u of a new run exists yet. The M0 rows come after this commit.

Fork scripts, branch `cs14-bondpt` (pushed):
- `hvi/decks/al_cs25.py`: decks, runs with validity, and the A_hg guard (875de72c8; listing echo of α added in
  e6763c745);
- `hvi/scripts/al_eval.py`: u per run and M0 (875de72c8);
- `hvi/scripts/run_al.sh`: the runner, with the disk gate before each run (875de72c8).

The judgement script (`al_judge.py`: I_k, T_k, r_k, C₃, class, reported items) is committed after the run, validity
and guard rows and before any u is read.

## P1 Engine

- **Build:** `~/oc_runs/ocroot_2bcd9546b`, the build §63 ran all eight runs on (`ss_cs15.py` asserts this root).
  - `engine_linux64_gf` sha256 `58894627e4dcd40e21b26d0f31550407a8bb0f108d5942789b2bcd8a8077ea8e` (file dated
    2026-12-13 08:19, before §63's first run on 2026-12-14 10:44);
  - `starter_linux64_gf` sha256 `0c9ac642496828d0929dfd18e1f7db831c079e7f8648736f4e633793a15d9744`.
- **Source:** no engine, starter or common source file has changed on `cs14-bondpt` since 2bcd9546b
  (`git log 2bcd9546b..HEAD` over `*.F90 *.F *.f *.c *.cpp *.h *.inc` is empty). The VCIMR build e78eb43c1 (§75, §76)
  is not an ancestor of this branch and is not used.
- **Identity with §63:** it is the same installed binary. §63.4 showed that this build's bond-off output equals
  a9d2b18b4's (§57.4 B16) in every per-point field. The M0 rows (P4) recompute L16-5 from §63's M0 run on this build.
- **The change reaches the engine:** `tl.hg_alpha` is read as a real ≥ 0 (`hvi_mod.F90:279`) and echoed in the
  listing (`:485`). The run row records the echo and a flag that it equals the deck value. In §63, M0 echoes 5 and
  V4a echoes 2.

## P2 Decks (`alpha_ladder_decks.csv`)

- **Bases:** the committed I1 B decks `~/oc_runs/hvi_fi/decks/B8`, `B16`, `B32`.
  - Each is copied byte for byte (the starter deck decompressed from its `.xz`).
  - Each base hash is re-checked against `facet_impact_decks.csv`: 8a13025e4db6f2d0, 60a0e2972b0b6c92 and
    90b2c424b8c86b07, all equal.
  - The B32 base is the deck the valid §57.4 run `B32_a2` ran: all four files are equal.
- **One change per deck,** in the sidecar `<NAME>_hvi.inp`: `tl.hg_alpha = 5` → the run's α. All other files are
  identical. The decks row holds the full line diff per file.

| Run | Base | α | deck_sha256 (16) | `_0000.rad` | `_0001.rad` | `facets.txt` | `_hvi.inp` |
|---|---|---|---|---|---|---|---|
| L16-2.5 | B16 | 2.5 | 6c7e6e6bd263ce1f | identical | identical | identical | 1 line |
| L16-1.25 | B16 | 1.25 | b7af359e27458558 | identical | identical | identical | 1 line |
| L16-0.625 | B16 | 0.625 | 223169ee2a984252 | identical | identical | identical | 1 line |
| L8-2.5 | B8 | 2.5 | 6e9c82c0ccfa4a70 | identical | identical | identical | 1 line |
| L32-2.5 | B32 | 2.5 | ac44c20d1392f5e7 | identical | identical | identical | 1 line |

- `diff` of L16-2.5's sidecar against §63 V4a's differs only in this line (2.5 against 2).
- **Existing rows, used as they are** (spec 1):
  - B8, B16 and B32: §61, `interface_kinematics_ur_rb.csv`, γ 0.2, `u_r_X_over_R`;
  - V4a (α 2) and V4b (α 10): §63, `substrate_sens_bins.csv`, `u_X_over_R`;
  - L16-5 is §61 B16 (spec table).

## P3 Validity and guard (`alpha_ladder_runs.csv`, items `run` and `guard`)

- **Validity:** `al_cs25.run` is §63's `ss_cs15.run` with three changes: the mesh's own name, the mesh's threads and
  memory, and no TMELT echo. It applies the I1 limits:
  - normal termination;
  - last TH record ≥ 0.995 · 2.0 D/V;
  - m_body / m_deck within 10⁻⁶;
  - B in [0.98, 1.02] at every `tl_diag` record;
  - |v| ≤ 3 V at every frame.

  An engine stop fails the first limit.
- **Guard:** `hs_check.a_hg`, the code of `hg_switch_guard.csv`:
  - top 3 reference layers, r ≤ 1.0 R;
  - the linear least-squares fit of u over neighbours within 2 s, with the residual / s volume-weighted;
  - at the frame nearest the run's own t_rb.

  It passes if A_hg ≤ 2 × the baseline row of the same mesh in `hg_switch_guard.csv` (f5830e0):

| Mesh | Baseline | A_hg | 2× |
|---|---|---|---|
| R/8 | B8 | 0.054588 | 0.109177 |
| R/16 | M0 | 0.058322 | 0.116644 |
| R/32 | B32 (`B32_a2`) | 0.054185 | 0.108369 |

  The guard row carries A_hg per layer (layers 1–3) and the ratio. The runner computes it right after the run. It
  reads frames and T01 only, not u.

## P4 u code and M0 (`al_eval.py`; rows `alpha_ladder_bins.csv`, item `m0`)

- **u(b)** is §63's code unchanged: `ss_check.ur_at` and `bin_means`, i.e. §61 amendment 2:
  - the F2 skin point X of every §59 bond point, using the `.last` of C8, C16 and C32 for R/8, R/16 and R/32, as §61
    did for B8, B16 and B32;
  - the run's own frames, cast and points, with γ 0.2 contact selection (t1 ≤ k_rb);
  - u_r = |X_xy(k_rb)| − |X_xy(0)|, w-weighted per 0.05 R bin of reference r;
  - t_rb is the first T01 record with particle z-momentum ≥ 0, taken at the nearest frame.

  `al_eval.py` only redirects §63's hooks (`run_dir`, `POINTS_FROM`, the work directory `~/oc_runs/hvi_al`).
- **M0:** L16-5 is §63's M0 run on this engine (`~/oc_runs/hvi_ss/runs/M0`).
  - Its frames and interface file have been xz-compressed since the disk clean. They are decompressed to
    `~/oc_runs/hvi_al/src/L16-5`; the other files are linked.
  - The code then runs from the raw frames: frame-0 check, frames, cast, points, u.
  - It is compared with §61's B16 row on every §61 bin (0–21), within 10⁻⁶ R and with equal n, and the contact-bin set
    must be equal. §63 passed the same comparison at 0.0 R.
  - A failure stops the check (stop and ask).

## P5 Readings, fixed now (in `al_judge.py`'s docstring when it is committed)

- **R1 W and the unit:**
  - W is B16's `W_um2` from `interface_kinematics_bins.csv` (γ 0.2), bins 0–18.
  - The script recomputes Σ W |u_B32 − u_B16| from §61's rows and stops unless it rounds to 6.1999.
- **R2 Sums:**
  - I_k and C₃ use bins 0–18.
  - A judged bin with no selected point in a judged run stops the script (stop and ask). The judged runs are
    L16-5, L16-2.5, L16-1.25, L16-0.625 and L32-2.5.
- **R3 T_k:** T_k = Σ W (u_{α/2} − u_α) sgn Δ_ref / 6.1999, with Δ_ref = u_B32 − u_B16. This is §63's sign
  convention, with the lower α in place of the variant.
- **R4 r₂, r₃:**
  - computed as ratios of the I_k;
  - if I₁ or I₂ is 0, the ratio is undefined and the script stops.
- **R5 Class:** first that applies, exactly as spec §4.
  - "fails validity or the guard" means the run row's `valid` = 0, or the guard row's `passed` = 0, or no guard row.
  - The spec's "keeps going" needs r ≥ 0.8 and "levels off" needs r₂ ≤ 0.8. At r₂ = 0.8 exactly with r₃ ≤ 0.5,
    "levels off" applies first. I note this and do not ask, because it has measure zero.
- **R6 Reported C at α·s = 1:** Σ W |u_L8-2.5 − u_L16-5| / Σ W |u_B16 − u_B8|, both from §61's B rows, as §64 P1,
  over bins 0–18. Its signed form uses sgn Δ₁.
- **R7 V4a against L16-2.5:** Σ W |u_V4a − u_L16-2.5| / 6.1999, with its signed form (sgn Δ_ref). u_V4a comes from
  §63's bins row.
- **R8 Reported per run:**
  - e(off): `ss_check.e_and_a`, ZMOM / MASS at the last T01 record / V;
  - contact radius a(t_rb): the same function, at the interface record nearest t_rb;
  - A_hg per layer and W_hg / KE0 at the end: from the guard and run rows;
  - ε_p,max: the largest `SPHELEM_Plastic_Strain` over substrate particles at the run's own t_rb frame, and §63's
    S050 / S075 outermost-layer stations;
  - per-bin u tables.

  L16-5's items come from the decompressed M0 run with the same code.
- **R9 u_∞:** only if the class is "levels off". It is computed per bin by the spec's formula, with the run-level r₃,
  and its distance from B32 is Σ W |u_∞ − u_B32| / 6.1999.

## P6 Costs and order

| Run | Threads | VMEM | Reference cost (committed rows) |
|---|---|---|---|
| L16-2.5, L16-1.25, L16-0.625 | 8 each | 20 GB | §63 M0 4505 s alone; V4a (α 2) 10 862 s and V4b 9001 s, three in parallel |
| L8-2.5 | 8 | 20 GB | §57.4 B8 270 s |
| L32-2.5 | 24 | 64 GB | §57.4 B32 (`B32_a2`) **74 284 s** (20.6 h), max RSS 13.3 GB |

- **Order (spec §1):**
  - the four R/8 and R/16 runs start together: 4 × 8 threads = 32, the machine's 32 logical CPUs;
  - L32-2.5 starts alone once their rows are committed.
- **Expected time:** about 3–4 h for the batch (V4a ran 3 h in a batch of three), then about 21 h for L32-2.5. The
  timeout is 30 h.
- **Spec estimate:** the spec gives about 14 h for L32-2.5 "as K32". The F2 B32 run on this host took 20.6 h. This
  is a cost note, not a question.

## P7 Disk plan

- **Now:** `/` 222 GB used. The ceiling is 390 GB (`disk_gate.sh`, a start check before each run).
- **Sizes:**
  - uncompressed outputs per run on comparable hosts (§76 VI runs): R/8 0.17 GB, R/16 1.2 GB, R/32 8.1 GB;
  - the decompressed L16-5 copy is about 1.2 GB;
  - cast, frames and points caches: about 1 GB per R/16 run, more at R/32.
- **Gate estimates:** 2 GB for each R/16 run, 1 GB for R/8 and 15 GB for R/32.
- **Total:** below 30 GB, so used stays below 255 GB.
- **After the write-up:**
  - the new runs and caches are xz-compressed with `compress_finished.sh`, as the earlier runs;
  - the decompressed L16-5 copy is deleted (§63's compressed run stays).

## P8 Questions

None. The readings above are within the spec's text.
