

## Task 2026-12-04-b21 (closed: merged 2026-12-04, 12 of 20 screened, 8 not obtained): method screening of the b20 calibration papers

**Basis:** DECISIONS 2026-12-04 ("In-solver bonding parked; reduced-order model next"); draft
[../rom-draft-2026-12-04.md](../rom-draft-2026-12-04.md) §4. Branch `coldspray/param-screen` from
`claude/exciting-fermi-qy077p`. Only the 20 rows with role `calibration_param` in `docs/research/data/sources.csv`
(list: `docs/research/data/param_split_2026-12-03.csv`, role calibration / calibration_exposed). **Held-out rows
(`held_out_param`) stay closed.**

1. For each calibration paper Peter has supplied: read abstract, methods, figure and table captions only. Papers not
   supplied are listed with `local_file = none` and `usable = not obtained`.
2. Write `docs/research/data/param_screen.csv`: source_key, target, material pair, particle size, speed range, oxide
   state, what is measured (G_c with crack growth / e(V) below v_cr / single-splat map / other), method, whether
   numbers are in tables or only in figures, `usable` (yes / half / no) with a one-line reason.
3. **Extract no measured value** (not even in the reason column). Note in `sources.csv` `read_in_tasks` = b21 for each
   paper screened; `local_file` and sha256 as usual.
4. Push and stop. **Do not merge.**
