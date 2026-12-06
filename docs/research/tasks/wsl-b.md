

## Task 2026-12-05-b22 (closed: merged 2026-12-06, 200 shots): extract measured rebound e(V) for the rebound-law check

**Basis:** DECISIONS 2026-12-05 ("Thornton judged; predictions committed"). Spec
[../e0-law-check-2026-12-05.md](../e0-law-check-2026-12-05.md), frozen, amendment 1. The predictions are already
committed (`data/e0_law_predictions_2026-12-05.csv`); **do not open that file or `scripts/e0_law_predict.py`**
until your rows are pushed. Branch
`coldspray/e0-extract` from `claude/exciting-fermi-qy077p`.

1. Sources: HG2018b (Scripta Mater. 145 (2018) 9; may_open) and HG2018a (Acta Mater. 158 (2018) 430, read as arXiv
   1612.08081; may_open). Matched pairs Al–Al (all sizes), Cu–Cu, Ni–Ni; Zn–Zn as reported.
2. Every rebound point (impact speed V, rebound speed or e = V_r / V) for those pairs, from tables if printed, else
   digitised from figures. For digitised points: tool, axis calibration points, and an estimated read-off uncertainty
   per axis. One row per point: source_key, figure/table, pair, particle size, V_mps, e, how obtained, uncertainty.
   Bonded impacts (e = 0 or marked as adhered) are rows with `bonded = 1`.
3. If both papers show the same shots, take each shot once (state which source) and say how duplicates were matched.
4. Write `docs/research/data/e0_law_observed_2026-12-05.csv`; set `read_in_tasks` = b22 and `rows_derived` in
   `sources.csv`. Push and stop. **Do not merge. Do not compare with any prediction.**
