# Pair-law surface check: preflight (task 2026-12-16-b item 2; spec pair-law-surface-check-2026-12-16.md, frozen as drafted in 6fc378a)

Written before any frame is read. Sources: directory listings, deck files (`_0000.rad`, `_0001.rad`, `_hvi.inp`),
T01 header lines, listings' termination lines, the fork's git log, and committed rows. No animation frame was opened.

## 1. Runs, frames and interval

| Run | Directory | Engine | Frames | `/ANIM/DT` | `/RUN` end | Normal termination |
|---|---|---|---|---|---|---|
| P8 | `~/oc_runs/hvi_cs22/runs/off/AL08` | 27e53d5f0 (§30) | **50** (A001–A050) | 1.3333e-9 s | 6.6667e-8 s | yes |
| P16 | `~/oc_runs/hvi_cs22/runs/off/AL16` | 27e53d5f0 | 51 | 1.3333e-9 s | 6.6667e-8 s | yes |
| P32 | `~/oc_runs/hvi_cs22/runs/off/AL32` | 27e53d5f0 | 51 | 1.3333e-9 s | 6.6667e-8 s | yes |
| PJ8 | `~/oc_runs/hvi_align/runs/J8` | 38639859c (§55) | **50** | 1.3333e-9 s | 6.6667e-8 s | yes |
| PJ16 | `~/oc_runs/hvi_align/runs/J16` | 38639859c | 51 | 1.3333e-9 s | 6.6667e-8 s | yes |
| PJ32 | `~/oc_runs/hvi_align/runs/J32` | 38639859c | 51 | 1.3333e-9 s | 6.6667e-8 s | yes |
| F8 | `~/oc_runs/hvi_fi/runs/I1/B8` | a9d2b18b4 (§57.4) | 51 | 1.3333e-9 s | 6.6667e-8 s | yes |
| F16 | `~/oc_runs/hvi_fi/runs/I1/B16` | a9d2b18b4 | 51 | 1.3333e-9 s | 6.6667e-8 s | yes |
| F32 | `~/oc_runs/hvi_fi/runs/I1/B32_a2` (attempt 2) | a9d2b18b4 | 51 | 1.3333e-9 s | 6.6667e-8 s | yes |
| FJ16 | `~/oc_runs/hvi_fi/runs/I1/J16` | a9d2b18b4 | 51 | 1.3333e-9 s | 6.6667e-8 s | yes |
| FJ32 | `~/oc_runs/hvi_fi/runs/I1/J32_a3` (attempt 3) | a9d2b18b4 | 51 | 1.3333e-9 s | 6.6667e-8 s | yes |

- **The PJ runs have animations** (the §55 J8, J16, J32: full frame sets). They are reported only (spec §1).
- **P8 and PJ8 have 50 frames,** ending at 65.33 ns. Their t_rb lies near 23 ns (§61's B8: 23.0 ns), so the missing
  51st frame is not needed.
- **Frame contents:** every run writes the same animation cards (`/ANIM/DT`, `/ANIM/ELEM/EPSP`, `/ANIM/ELEM/P`,
  `/ANIM/VECT/VEL`). Node coordinates and node ids are in every animation frame, which is how §41 (pair runs) and
  §61–§67 (facet runs) read them (`bf_parta.read_frame`).
- **Stable ids:** the script checks every frame it reads. Every substrate deck id must be present in the frame, and
  the frame time must be the one expected for its number. Otherwise it stops.

## 2. t_rb sources

- **Definition** (spec §2, as §61): the first T01 record with particle z-momentum ≥ 0 (`bf_readings.rebound_onset`).
  The frame is the one nearest t_rb.
- **Facet runs:** committed in §61's `interface_kinematics_ur_rb.csv`: B8 23.00082, B16 23.33395, B32 24.00031,
  J16 23.66835, J32 24.00027 ns. The script recomputes them from T01 and reports any difference.
- **Pair-law runs (P, PJ):** **no committed row holds t_rb.** The script computes it from T01 by the same definition
  (new quantity, reported in `pair_surface_checks.csv`).
- **T01 headers:** every pair-law and PJ T01 has the `particle ZMOM` and `particle MASS` columns that the definition
  and e(off) use (checked on the header lines of AL16 and J16).

## 3. Deck diff P against F (every differing card)

`_0000.rad` and `_0001.rad` are **byte-identical** between P and F on all three meshes. `_hvi.inp` differs by two
added lines and nothing else, on every mesh:

```
6a7,8
> contact.mode = facet
> contact.facets = facets.txt
```

The facet runs also carry `facets.txt` (the skin, read only under `contact.mode = facet`) and `fi_meta.json` (not read
by the engine). **No substrate key differs** (material, α, F2, softening, lattice). M0 repeats this diff in its row.

**PJ against P** (§55 rows, `align_decks.csv` `card_diff`, committed):
- `/NODE` changes in the particle lines only: 534, 4269 and 34 239 lines at R/8, R/16 and R/32, which is the particle
  count at each mesh.
- The sidecar comment line changes.

Checked here: the non-comment sidecar lines and `_0001.rad` are identical to P on all three meshes. The substrate
nodes are those of P.

## 4. Code difference between the builds outside contact

The fork log, `git diff --stat <build> a9d2b18b4` excluding `hvi/` (file names only):
- **27e53d5f0 → a9d2b18b4 (P → F):**
  - `engine/source/elements/sph/hvi_bond.F90` (bond model, off in every run here);
  - `hvi_contact.F90` (contact);
  - `hvi_facet.F90` (new, facet contact);
  - `hvi_mod.F90` (sidecar keys and globals);
  - `hvi_out.F90` (interface output);
  - root `CLAUDE.md`.
- **38639859c → a9d2b18b4 (PJ → F):** the same without `hvi_bond.F90`.
- **No TLSPH, material, time-step or kernel file** (`tl_mod.F90`, `m4law.F`, …) differs. The difference outside
  contact is the bond model (off here), the sidecar parser and output. Commits in between: 0153cae04, 38639859c
  (bond stick, off), 549a973e2 (docs), f3d4feb90 and a9d2b18b4 (facet contact).

## 5. Committed values M0 compares against

e(off) = particle ZMOM / MASS at the last T01 record / V:
- P8, P16, P32: `tl_cs22_runs.csv` AL08off 0.0936299, AL16off 0.0649272, AL32off 0.0571209 (§30).
- PJ8, PJ16, PJ32: `align_quantities.csv` J8 0.0966316, J16 0.0619323, J32 0.0573740 (§55).
- Reported for F (`facet_impact_i1_judged.csv`): B8 0.0765721, B16 0.0638972, B32 0.0692452, J16 0.0633973,
  J32 0.0682745.

## 6. Disk

`/` (WSL) has 615 GB free; `/mnt/c` has 28 GB free (98 % used). The script writes only small rows into the repository
and a cache of per-run arrays in `~/oc_runs/hvi_ps` (WSL disk). Frames are converted in temporary directories and
deleted.
