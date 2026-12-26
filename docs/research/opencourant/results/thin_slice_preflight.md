# Thin-slice check: preflight (WSL A, task 2026-12-22-a)

Spec: `docs/research/thin-slice-check-2026-12-22.md` (frozen as drafted in d6540c1). Fork scripts: `cs14-bondpt` e8f8ce25c
(`hvi/decks/ts_cs26.py`, `hvi/scripts/ts_eval.py`). Engine: `cs22-facetplane` e78eb43c1. Rows: `thin_slice_decks.csv`,
`thin_slice_skin.csv`, `thin_slice_checks.csv`.

**Part 1 was written and committed before any engine call.** It holds decks, starter runs and offline code only.

## Result of part 1: two set-up points fail, both from one engine limit

The facet reader takes at most **mw = 16 weights per skin vertex** (`hvi_facet.F90:55`, stop at `:617`). A mean over the layers
multiplies the weights by the number of layers.

1. **Rung S2 cannot be built as written.** With five layers the substrate's plane columns (x = 0 and the outer column) need
   2 columns × 2 depths × 5 layers = **20 weights**. With three layers they need 12, which fits.
2. **The cylinder skin cannot have host B's weights.** Host B uses the 16 nearest particles. With a mean over three layers,
   16 weights allow only **5 particle columns** per vertex.

| Skin | Columns per vertex | Largest Σ\|w\| | w range | Largest condition number |
|---|---|---|---|---|
| host B8 / B16 / B32 (sphere) | 16 particles | 2.7 / 2.8 / 2.9 | −0.83 to 0.99 | 159 / 278 / 348 |
| cylinder R/8 | 5 | 4.1 | −0.83 to 2.41 | 1 151 |
| **cylinder R/16** | 5 | **29.8** | **−8.4 to 14.7** | 23 254 |
| cylinder R/32 | 5 | 4.6 | −0.90 to 1.84 | 2 745 |
| cylinder R/64 | 5 | 4.0 | −0.94 to 1.81 | 3 247 |
| cylinder R/16, five layers | 3 | 67 | −17.9 to 34.1 | 299 959 |
| cylinder, all meshes | 8 | 2.3–2.4 | −0.53 to 1.06 | 53–88 |

- At R/16 one of the 25 arc vertices has Σ|w| above 5: its five nearest columns lie almost on a line. It would amplify particle
  motion and spread contact force with large opposite signs.
- Eight columns match the host's quality. They need 24 weights with three layers and 40 with five.

## Section 9 points

| Point (never used before) | Part 1 |
|---|---|
| Two parallel planes 3 s apart: starter's own SPH symmetry | **accepted** on every deck (0 errors; 3 symmetry conditions echoed) |
| Two parallel planes with TLSPH and facet contact in one deck | source: planes 3 s apart pass the 2.245 s test (`tl_mod.F90:216`); engine test in part 2 |
| Skin weights averaged over the layers, with a y offset | **fails for five layers, and for the cylinder at R/16** (above); the substrate with three layers fits |
| Blocked y motion on a whole TLSPH model | starter: 0 errors, one warning 312: the bottom row carries two boundary conditions (010 and 111). Listed as "possible incompatible" for those 168 nodes; engine test in part 2 |
| `N2D3D = 2` with Isolid 17, LAW4 and TYPE5 | starter: 0 errors, 0 warnings on all four decks, echo "2 = PLANE STRAIN"; engine test in part 2 |
| F2 layers on a slice | built by host B's code; normal weights 1.4744 / −0.4744, as host B |

## Readings to confirm

- **T1, surface points.** A 0.05 R bin is narrower than the column spacing at R/8 and R/16, so skin columns alone leave empty
  bins. u(b) is the mean of the skin's u_x over the bin (200 equally spaced points, linear between columns, as the facets).
- **T3, guard.** Zigzag per layer (1–3) and component; the guard uses the **largest** of the six values. All six are reported.
- **Quad block.** 3.5R × 3R, uniform h to 1.5R, then graded by 1.15, so the same block size but not a uniform mesh.
- **Cylinder skin** (if the limit is lifted): number of columns.

## Rungs S3 and S4 (`thin_slice_checks.csv`)

| Rung | Case | Result |
|---|---|---|
| S3 | R/16, R/32, R/64 | **pass**: u error 5.9·10⁻⁴ / 1.4·10⁻⁴ / 3.2·10⁻⁵ R (limit 10⁻³); smooth field ≤ 0.0002 s, planted zigzag 0.100 s |
| S3 | R/8 | **u misses the limit** (2.8·10⁻³ R); guard part right. Second order in s: the planted field (peak 0.4 R at 0.8 R) is too sharp for columns 0.125 R apart |
| S4 | two levelling series, one logarithm | **pass** ("levels off" twice, "keeps growing") |
| S4 | extra: failed guard; R/64 8 % further | "floor"; "not only the spring" |

- **Deviation:** the first version of the u code failed S3 on every mesh (errors 0.0010 to 0.0066 R). It sampled the facets at
  sub-triangle centroids, as §61's bond points, which biases the bin mean differently on each mesh. It was replaced before
  any run (reading T1).
- **R/8:** it enters only as the control at x = 2; gate G uses R/16 and R/32. Whether S3 must hold on R/8 is a question below.

## Disk plan

- Gate: `hvi/scripts/disk_gate.sh` before every runner (ceiling 390 GB). WSL uses 196 GB now.
- C: has 20 GB free. The WSL image (396 GiB) has not been compacted, so new files reuse its free space.
- Estimate for the whole task: below 60 GB. The numbers follow from the cost check in part 2.

# Part 2: short engine checks (after part 1 was pushed in 9abcd4c)

Four shortened diagnostic runs on separate decks (fork scripts `ts_smoke.py`, `ts_smoke_read.py`, 987963c80; rows `thin_slice_checks.csv`,
item "setup"). **None is a rung, control or grid run.** Read: listings, set-up quantities and timings. No u(b), no t_rb.

| Deck | Length | Result |
|---|---|---|
| S16-5 (three layers, 5-column cylinder skin) | 0.10 D/V | normal end, 808 cycles, 11 s on 8 threads |
| S16-5-y5 (five layers) | – | **engine stop at set-up: "contact.facets: bad vertex line"**, as part 1 predicted |
| S64-5 | 0.01 D/V | normal end, 297 cycles, 64 s on 8 threads |
| Q32-100 (quads, plane strain, softening off) | 0.05 D/V | normal end, 765 cycles, 2 s |

| Section 9 point | Engine check |
|---|---|
| Two parallel planes, TLSPH, facet contact | works: 3 slide planes, planes 2 and 3 with equal image counts; largest correction-matrix condition 2.85 (R/16), 3.23 (R/64) against the limit 30 |
| Blocked y motion | works: largest y displacement 0, bottom row fixed (within the precision of the converted frame, about 2·10⁻⁵ s) |
| Layer-mean skin, y offset | works with three layers: x and z of a column equal across the layers at 3.33 ns (difference 0 at that precision) |
| Mass, energy, contact (S16-5) | cylinder mass / exact 0.99999995; B 1.0000–1.0023; cylinder z-momentum down to 0.867 of its start |
| Plane-strain quads, LAW4, TYPE5 | run; mass / exact 0.9996 (polygon); z-momentum down to 0.581; no out-of-plane motion. The Hertz test S5 is still open |

**Not covered by the engine's own checks:** its stretch check tests interior forces only on particles whose neighbourhood has no
image. A three-layer slice has none ("0 particles"), so that line is empty here.

## Cost and disk (from these runs; INFERENCE, the time step falls later in the run)

| Run | Estimate | Spec |
|---|---|---|
| R/16 | about 2–5 min on 8 threads | minutes |
| R/32 | about 20–40 min | about 1 h |
| R/64 | about 2–4 h alone, longer three at a time | about 9 h |

Disk: about 1 GB of frames per R/64 run, below 20 GB for the whole task.
