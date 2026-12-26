# Particle-code heat check: preflight (task 2026-12-24-b, no engine run of this task yet)

Spec: `slice-heat-check-2026-12-24.md`, frozen as drafted in 85316c8. Scripts: fork `cs14-bondpt` 5ed1fb7d8 (`sh_cs31.py`, `sh_run.py`). **Every set-up point holds; no question.**

| Point | Result |
|---|---|
| Engine | fork `cs31-usr1sph` a40ff90bf = b87b14848 with one change, `dfunc0.F:285`, `<` to `<=`. Starter: the same file as in §82 |
| Decks | the eight runs differ from §82's decks only in two lines of each of the four LAW44 cards (heat fields) and in the line `/ANIM/ELEM/USR1`; contact input and skins identical. T2's deck is §82's L16-5-600 unchanged. T3's halves the time-step factor (0.3 to 0.15) |
| Material card | line for line the H1 card of §81 |
| Starter | 0 errors in all nine decks tried; warnings 1881 once per card and 312, as in §82 |
| Heat fields echoed | in **all four** cards: 896.9 J/(kg K), option 1, 293 K, 933 K, exponent 0.895; A 127.18, B 296.09 MPa, D 10⁷, exponent 1, no smoothing, option 3. T1's card the same |
| `USR1` on particles | read: LAW44 has one user variable and stores the temperature in it (`sigeps44.F:402`), and the changed line now lets the last variable through. That real values come out is measured in T1 |
| u code on bins 0–21 | planted field: error 5.9·10⁻⁴ / 1.4·10⁻⁴ / 0.3·10⁻⁴ R on R/16 / R/32 / R/64 (limit 10⁻³); guard up to 1.10 R finds the planted zigzag (`slice_heat_checks.csv`) |
| Fixed time | frames every 1/3 ns: one at 38.0 ns on slice and quads |
| **Quads at 38 ns** | frames kept, no new run. Steps on bins 0–21: 64 to 128 **0.0020**, 128 to 256 **0.0008**, as in §81.5; largest u 0.354 R (`slice_heat_ref.csv`) |
| **T4** | **passes:** five of five planted classes; "right answer" from §82's rows at both speeds; with 1 % scatter 99.95 % or more |
| Disk, time | about 5 GB; 138 GB free on C:. Rungs 10 min, the runs about 4–5 h with three side by side at 8 threads |

## Readings, fixed before any run (also at the top of `sh_run.py`)

1. **Moment:** 600 m/s the frame nearest the run's own rebound; 800 m/s the frame nearest 38 ns. The zigzag guard uses the same moment and ends with the judged bins (1.00 R and 1.10 R).
2. **An invalid R/16 run also gives "invalid",** as in §82 (amendment 1, item 2 there). The rule table of this spec names only R/32 and R/64, but without R/16 there is no first step.
3. **T1:** largest deviation over all 512 particles and all frames with shear 0.2–0.3, against `heat_layer_check.py`'s stepping at the frame's own time.
4. **T2** on §82's bins 0–18. **T3** on bins 0–21 at 38 ns; its normal run H16-5-800 is one of the eight, so its u is read early, after its rows are committed. No rule depends on it.
