# VCI R1 separation check: preflight (task 2026-12-19-b)

Spec `docs/research/vci-r1-separation-check-2026-12-18.md`, frozen as drafted in 5dd16df. Committed before any run.
Engine `cs22-facetplane` e78eb43c1 (`~/oc_runs/ocroot_e78eb43c1`), as §73; no code change. Fork scripts on
`cs14-bondpt`: `hvi/decks/vs_cs23.py` (8a3bacfd3: decks, runs, M0, M1). Disk gate before any run: WSL used 147 GB +
estimate 25 GB ≤ 390 GB, ok (`~/oc_runs/hvi_vr/run_x.log`).

## P1. Decks and the byte diff (`vci_r1sep_decks.csv`)

- **Base:** the §73 R1 decks, `~/oc_runs/hvi_vr/decks/R1/FC<case>tlb` (deck rows fa1df83).
- **X1** (`~/oc_runs/hvi_vs/decks/X1`): `tl.vci = vci.txt` removed from `<name>_hvi.inp`, and `vci.txt` removed (P2).
- **X2** (`~/oc_runs/hvi_vs/decks/X2`): `tl.vci_mr = on` inserted on the line after `tl.vci = vci.txt` (the engine
  requires `tl.vci` with `tl.vci_mr`: `hvi_mod.F90` line 450).
- **M0** (`~/oc_runs/hvi_vs/decks/M0`): FA1 and FO1, copies of the §73 decks.
- **Byte diff** (`diff -r` of every new deck against its R1 deck, all 28): for each of the 13 X1 decks
  `17d16 < tl.vci = vci.txt` and `Only in R1: vci.txt`; for each of the 13 X2 decks `17a18 > tl.vci_mr = on`; the
  two M0 decks identical. Every other file (`_0000.rad`, `_0001.rad`, `facets.txt`, `skin.txt`, `cw_meta.json`, and
  `vci.txt` in X2) is byte-identical. The rows carry per-file sha256 (16 hex) of both decks and the per-file diff.
- **M1:** passes 26/26 (the diff equals the expected change exactly). Recorded in the deck rows (item M1).

## P2. Is `vci.txt` read without the key?

No. `tl_mod.F90` (e78eb43c1) calls `vci_setup()` only if `len_trim(tl_vci_file) > 0` (line 413); `tl_vci_file` is set
only by the `tl.vci` key (`hvi_mod.F90` line 347). `vci_on`, which gates every VCI term (lines 927, 1083, 1113, 1129),
is set only inside `vci_setup` (line 469). So X1 removes the file too, as the spec's M1 allows. Each run row records
whether the listing carries the line ` tl: vci: skin area vectors from …` (`vci_listed`) and ` hvi: tl.vci_mr = on`
(`vci_mr_listed`): expected 0 / 0 on X1, 1 / 1 on X2, 1 / 0 on M0.

## P3. Validity, ρ and the references

- **Validity** as §73 R1: `facet_coupon.run_row` `valid` (normal termination, t_end reached, separated for C1,
  R_pre ≤ 0.05 G_c A_cap, press per engine step ≤ 0.1 δ_p). The dt ratio (facet / pair, `dt_ratio_facet_over_pair`)
  is reported in the rows, as in §73; it carries no limit in §73, so it does not enter validity here either.
- **ρ_A, ρ_W, ρ_B, patch count, C2 mean traction:** `facet_coupon.judge`, as §73 (`vr_eval.r1`).
- **ρ_56:** `facet_coupon_judged.csv` (§56), as §73. **ρ_X0:** the §73 rows (`vci_rung_coupons.csv`, item R1,
  05dd019), not rerun.
- **The 16 failing measures** are taken from the §73 rows by the spec's rule |ρ_X0 − ρ_56| > 10⁻³ and checked against
  the spec's list (FA1, FA05 ρ_W; FO, FR ρ_A and ρ_W; FU05, FU025 ρ_A); the class script stops if they differ.

## P4. Does the bond output give positions? (edge share, reported)

Yes, at facet resolution. The interface file (version 8) lists per record the bonded patches with their lower and
upper facet index, state and reference area A_ref; `facets.txt` gives each facet's vertices; the reference vertex
position is Σ w X (deck `/NODE`; §56 skin, weights 1.5 / −0.5) or X_p + d_v (§73 / X1 skin, one weight, offset).
The §56 runs (`~/oc_runs/hvi_fc/runs`, interface files xz-compressed after the 2026-12-18 cleanup) are decompressed to
a scratch copy for reading; nothing in them is changed.

**Reading (reported only, not judged):**
- **Patch edge:** the boundary of the overlap P of the two facing faces in the reference configuration, in xy: the
  convex hull of the lower block's top-face vertices intersected with that of the upper block's bottom-face vertices.
- **A patch's position:** the xy centroid of its lower facet's reference vertices.
- **Edge band:** positions within 1 s of the boundary of P.
- **Edge share** of run X (X0, X1) on a coupon: (A_edge,56 − A_edge,X) / (A_56 − A_X), A = Σ A_ref over the patches
  with state 1 at the ρ_A record (i_h), A_edge the same over the band. Computed only where ρ_A fails in §73 (FO, FR,
  FU: 8 coupons); on FA and FC the missing area is ≤ 2·10⁻¹⁴ of A_cap and the share is undefined.
- **Check:** Σ A_ref over the state-1 patches against A_b(i_h), reported.

## P5. Run cost

§73 R1: 13 runs, 4 at a time on 2 threads, 21:08:39–21:20:24 (12 min; FA1 3.2 s and FO1 3.5 s engine time,
the 0.25 µm coupons 186–696 s). Expected: M0 under 1 min; X1 about 12 min; X2 about 12 min. Disk: the §73 R1 run
directories hold 9.3 GB, so about 19 GB for X1 and X2 and under 0.1 GB for M0.

## P6. Order

M0 (2 runs) → M0 rows committed and read; M1 rows (above). → X1 (13 runs) → run rows committed → X2 (13 runs) → run
rows committed → the class script (`hvi/scripts/vs_eval.py`) committed before any ρ of X1 or X2 is computed → rows
committed → read. If any X1 run is invalid or M0 / M1 fails: class invalid, stop and ask.
