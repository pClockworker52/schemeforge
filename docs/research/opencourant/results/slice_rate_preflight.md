# Particle-code rate check: preflight (task 2026-12-24-a, no engine run)

Spec: `slice-rate-check-2026-12-24.md`, frozen as drafted in 4a324f0, amendment 1 (87921af). Scripts: fork `cs14-bondpt` d1f629c6c (`sl_cs30.py`, `sl_run.py`).
Engine and starter: fork `cs24-fric2d` 53ce98fd6.

**One set-up point fails, so the work is stopped with a question (section 1).** Only starters have been run. Everything else checked so far holds.

## 1. What fails: the starter refuses LAW44 on particles

Every deck with LAW44 on particles (L16, L32, L64, N16-5-200, P1) stops with

> ERROR ID 3046: ELEMENTS OF TYPE SPH ARE NOT COMPATIBLE WITH MATERIAL ID 1 OF TYPE 44

- **Cause (read, not tested):** `check_mat_elem_prop_compatibility.F:158` stops if the law's flag `PROP_SPH` is 0. `hm_read_mat44.F:334-345` sets the flags for shells, solids, beams and trusses, but not for
  `"SPH"`. The upstream file (d791761) lacks it too, so this does not come from our changes.
- **It looks like a missing entry, not a missing function (INFERENCE).** LAW36, which has the same class flags and is called at the same place for solids (`mulaw.F90:1143` and `:1242`), has the SPH entry.
  The engine calls LAW44 for particles through the same routine as for the quads (`spstres.F` -> `mmain` -> `mulaw` -> `sigeps44`), the particle output writes ε_p for any law that stores it (`dfunc6.F:1909-1917`), and our
  contact already has a branch for LAW44 (`hvi_mod.F90:515`). I found no other LAW44 stop. Whether it computes correctly is what P1 and P2 would test.
- **The spec says "no code change expected",** and the task forbids a workaround. So nothing was changed or built.

**Possible repair:** one line in `starter/source/materials/mat/mat044/hm_read_mat44.F`, `CALL INIT_MAT_KEYWORD(MATPARAM,"SPH")`, as in LAW36. Starter only; the engine source stays as it is. Decks without
LAW44 on particles never reach the changed flag.

## 2. What holds

| Point | Result |
|---|---|
| P3 deck | starter 0 errors; byte-identical to S16-5off-v200 of §78 |
| L and N decks (R/16, R/32, R/64) | differ from §78's decks in the four material blocks only; -d0.5 also in the time-step factor (0.3 -> 0.15) |
| Material card | byte for byte §80's L card, heat fields blank, no cap. Echo: A 127.18, B 296.09 MPa, n 0.183, D 10⁷, exponent 1, no smoothing, option 3, no heat and no cap line |
| Implicit update | its conditions (`sigeps44.F`: rate term, exponent 1, no smoothing, option 3, no yield function) are met by the echoed values; confirmed only by P1 |
| Contact stiffness | follows the bulk modulus: LAW4 card 76.00 GPa (listing of §78), LAW44 E / (3(1 − 2ν)) = 77.78 GPa, **+2.3 %** |
| Engine contains 6661b34ac | yes. Changed since: `i3for2.F` (quad contact), `sigeps44.F`, `dfuncc.F` (quad output); no particle routine |
| u code on bins 0–20 | planted field: error 5.9·10⁻⁴ / 1.4·10⁻⁴ / 0.3·10⁻⁴ R on R/16 / R/32 / R/64 (limit 10⁻³); guard finds the planted zigzag (`slice_rate_checks.csv`) |
| **P5** | **passes:** all five planted classes; §78's gaps 0.437 and 0.738 reproduced; the spec's scatter shares reproduced (1 %: 98 % or more; 3 %: 38 / 69 / 43 %) |
| Warnings | 1881 once per LAW44 card (no rate filter, intended); 312 as in §78 |

## 3. P1's loading

Cube of 8³ particles, s = R/16, one Total Lagrangian body, k = 1. v_x = γ̇ z, v_y = v_z = 0 imposed on every particle through one /IMPVEL per plane and the same initial velocity. It can be built as the spec asks.

## 4. Readings (also at the top of `sl_run.py`)

- u on bins 0–20 for every run; judged 0–18 at 200 and 600, 0–20 at 800 m/s.
- The zigzag guard belongs to validity. Its columns end with the judged bins: 0.95 R, at 800 m/s 1.05 R.
- P1: largest deviation over all particles and all frames from shear 0.2 to 0.3, against the exact stress at the same time.
- ε divides by §78's row in P2 and P3, by the halved-step run in P4, by the quads in the gap.
- No rebound by 48 ns: the case runs again to 60 ns and that run counts.

## 5. Cost and disk

- Rungs about 1.5 h (P4's halved run on R/32 about 1.5 h, the rest minutes). Stage A about 6–8 h: two runs on R/64 side by side at 8 threads. Stage B the same.
- About 1.3 GB per R/64 run, 0.3 GB per R/32 run: 4 GB per stage. C: has 147 GB free.

## 6. Part 2, after amendment 2 (313d98d): starter repaired, still no engine run

- **Build:** fork branch `cs30-law44sph` b87b14848 = 53ce98fd6 plus one line in `hm_read_mat44.F`, `CALL INIT_MAT_KEYWORD(MATPARAM,"SPH")`. Starter rebuilt; the engine binary is the same file as before
  (compared byte for byte). `sl_run.py` now asks for this build (fork `cs14-bondpt` ef955b165).
- **Check 1 passes:** P3's deck with the old and the new starter gives the same listing except path, clock and memory lines, and the same restart file except its last bytes (5 of 14.6 million), which also differ between
  two runs of one build (§78.6).
- **Check 2 passes:** all eight decks with LAW44 on particles (P1-1e8, N16-5-200, L16, L32, L64) start with 0 errors; warnings 1881 and 312 as before. Every card echoes the values of section 2 (N: A 150.77, B 351.03 MPa, no rate term;
  P1: A 148.4, B 345.5 MPa).
