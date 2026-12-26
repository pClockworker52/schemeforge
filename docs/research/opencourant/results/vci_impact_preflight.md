# VCI impact check: preflight (task 2026-12-20-a)

Spec `docs/research/vci-impact-check-2026-12-20.md` (frozen as drafted in 1aeb741 and fdc8e3e). **Committed before any
run.** Engine `cs22-facetplane` e78eb43c1 (`~/oc_runs/ocroot_e78eb43c1`), no code change. Fork scripts on `cs14-bondpt`
at 8da999622:
- `hvi/decks/vi_cs24.py`: decks and runs;
- `hvi/scripts/vi_eval.py`: M0, M1, M2, validity, u, judgement, reported items.

Runner: `~/oc_runs/hvi_vr/run_vi.sh`.

**Two questions for the modeller (Q1, Q2 below) must be answered before the judgement.** Neither changes a deck or a
run, so the runs start after this note and the M1 / M2 rows are committed.

## P1. Decks (`vci_impact_decks.csv`)

All six decks are built from the §73 P decks in `~/oc_runs/hvi_vr/decks/P<n>`. Each P deck re-hashes equal to its §73
row (`vci_rung_s0.csv`): P8 8390fe260e62cc9e, P16 b0f27aa1c60de2b6, P32 5fdc7bccd50f5635. The P decks already carry
the frozen `/RUN` end 6.66666666667e-08 s (2.0 D/V).

| Deck | Change against the P deck (byte diff in the rows) | sha256 (16) |
|---|---|---|
| V8 | sidecar `+tl.vci_mr = on` (after `tl.vci`) | f36590abbcc0697f |
| V16 | the same | 2b949efbc043e7b9 |
| V32 | the same | 9e57ad41cac3c49e |
| O8 | sidecar `-tl.vci = vci.txt`; `vci.txt` removed | 00383eb9a45a36f0 |
| O16 | the same | 36673bba04c7996f |
| O32 | the same | fa091f44cdffc8df |

- **V16 against §75's S16M:** the only difference is the `/RUN` end (`-1.66666666667e-08`, `+6.66666666667e-08`). The
  sidecar, the starter deck, `facets.txt` and `vci.txt` are byte-identical.
- **The O decks drop the file as well as the key,** as §74's X1 did. The engine opens `vci.txt` only with the key
  (§74 preflight P2).
- **`skin.npz` is not copied.** It is the deck builder's check data, not an engine input; the §75 R3 / R4 decks drop
  it too.

## P2. The judged u (spec 2) and its code

- **Surface point, plain lattice (V, O).**
  - The substrate is a plain lattice. Its layers lie at depths 0.5 s, 1.5 s, …, and its columns at ((i + ½) s,
    (j + ½) s) on all three meshes (deck check).
  - Each column's layer-1 particle is paired with its layer-2 particle by reference (X, Y). Every layer-1 particle has
    a partner: 784 / 3 136 / 12 544 columns at R/8 / R/16 / R/32.
  - The point is P = 1.5 x₁ − 0.5 x₂, which at t = 0 lies on z = 0 (M1).
- **In-plane stencil.** The S0 skin has exactly one vertex per layer-1 particle (§72, §73). The point of a column
  therefore sits at the skin's own vertex stencil and needs no in-plane interpolation. This is the reading of "the
  in-plane interpolation is as §71 (the current skin's stencil)" on the plain lattice.
- **u_r**, as §71: u_r = |P_xy(frame k_rb)| − |P_xy(frame 0)|, from the animation frames (float32 positions).
- **t_rb and k_rb**, as §61 and §71:
  - t_rb is the first T01 record with particle ZMOM ≥ 0 (`bf_readings.rebound_onset`);
  - k_rb is the animation frame nearest t_rb, by the frames' own times.
- **Bins.**
  - Each column has its bin, floor(r₀ / 0.05 R), where r₀ is its reference radius (deck, float64).
  - The bin value is the plain mean over the bin's columns. Every column has the same area s², so this equals the
    area-weighted mean.
  - W are the B16 bin weights of §61 (`interface_kinematics_bins.csv`, B16, γ 0.2; `ss_check.ref61`).
- **B reference (F2):** §61's rows u_B8, u_B16 and u_B32 (γ 0.2). M1 checks that §71's code path (`kw_check.u_points`,
  1.474 x₁ − 0.474 x₂ through the B deck's `facets.txt`, §59 points) reproduces them.
- **Sums (spec 2, 3):**

| Quantity | Definition |
|---|---|
| S_V | Σ W \|u_V16 − u_B16\| / Σ W \|Δ_ref\| |
| T_V | Σ W (u_V16 − u_B16) sign(Δ_ref) / Σ W \|Δ_ref\| |
| D_V | Σ W \|u_V32 − u_V16\| / Σ W \|Δ_ref\| (T_D, the signed form, reported) |
| Class | converges D_V ≤ 0.5 (tested first); moves only D_V > 0.8 and S_V ≥ 0.3; no effect D_V > 0.8 and S_V ≤ 0.1; else partial |

  Here Δ_ref = u_B32 − u_B16.
- **Reported:**
  - D_V′ = Σ W |u_V16 − u_V8| / Σ W |u_B16 − u_B8|;
  - S, T and D for the O runs;
  - V against O at each mesh, Σ W |u_V − u_O| / Σ W |Δ_ref|.
- **Layer-1-only u** (reported):
  - **V and O:** the layer-1 particle's own |x₁,xy| change. This equals the S0 vertex's, because the offset is
    constant.
  - **B:** §71's K-deck layer-1 vertex weights (`hvi_kw/decks/K<n>/facets.txt`) on the B frames and the §61 points,
    with the §71 point weights and contact selection. The radial part of the K offset is zero.

## P3. Model checks

- **M0** (`vi_eval.py m0`): V16's T01 against S16M's for every record with t ≤ 0.5 D/V.
  - Compared: all energy and momentum columns, global and per part (26 columns).
  - The relative difference is taken against the column's largest |value| over the compared records; the limit is
    10⁻¹². Record times and record counts must be equal.
  - V16 runs on 8 threads, S16M's count.
- **M1** (`vi_eval.py m1`):
  - **The plain point:** |z| ≤ 10⁻¹² s for every column at R/8, R/16 and R/32. This is evaluated on the deck's
    float64 coordinates; the animation frames are float32, about 10⁻⁶ s at R/32, so a frame-0 test could not reach
    the limit.
  - **The F2 formula:** §71's code path on the §61 B16 and B32 points against `interface_kinematics_ur_rb.csv`, within
    10⁻⁶ R in every bin, with equal counts and t_rb. B8 is reported.
  - The B frames are xz-compressed on disk (2026-12-18 cleanup). Only frames 1 and k_rb are decompressed, into
    `~/oc_runs/hvi_vr/vi_work/bframes`; the originals are untouched.
- **M2** (`vi_eval.py m2`): columns per bin from the decks. Expected from the lattice: R/8 has no column in bins 0, 2
  and 4; R/16 and R/32 have at least one column in every bin 0–18 (R/16: 1 in bins 0 and 2). The rows decide; see Q1.

## P4. Reported items (spec 5): definitions

| Item | Definition |
|---|---|
| e(off) | particle ZMOM / MASS / V at the last T01 record (§71), against B 0.0766 / 0.0639 / 0.0692 and K 0.0717 / 0.0441 / 0.0453 |
| W_vci / KE0 | from `tl_diag` (w_vci), at the record nearest t_rb and at the end |
| Contact radius | the largest r of a particle with nonzero contact force at the interface record nearest t_rb (`edge_energy.contact_radius`, §71) |
| Penetration | at k_rb, over the substrate's top-face skin vertices with r₀ ≤ 2 R: the largest −g, where g is the signed distance along the outward normal of the sphere skin facet the vertex projects into (\|g\| < s). Vertices by the engine formula x_v = W_v x_p + d_v from `facets.txt` |
| Near-axis skin p_n | substrate particles with r ≤ 0.05 R, −Σ fcz / (π (0.05 R)² / 4), at the record nearest t_rb and its peak (§71, compression positive) |
| A_hg | `hs_check.a_hg`'s definition at frame k_rb (`vi_eval.a_hg_frame`). The routine reproduces §75's committed S16M value exactly at the same frame (code check) |
| Offset error | θ, the largest tilt from z at k_rb of the substrate top-face skin facets whose reference centroid lies in a judged bin. Reported two ways (Q3 note): 0.5 s sin θ_max / R × Σ W / Σ W \|Δ_ref\|, and per bin, Σ_b W_b 0.5 s sin θ_b / R / Σ W \|Δ_ref\| (both in S / D units) |
| Guards | as §75: listing guard lines; a guard acting is fatal in this engine, so count 0 on a normal termination without a guard stop |

## P5. Validity (spec 1; `vi_eval.py valid`)

A run is valid if all of these hold:
- normal termination;
- t_last ≥ 0.995 × 2.0 D/V (§71's test);
- every body MASS column changes by ≤ 10⁻⁶ relative, first record against last;
- |B_VCI − 1| ≤ 0.02 at every `tl_diag` record, with the VCI work counted (B_VCI = B on the O runs);
- max |v| ≤ 3 V (animation frames);
- dt_min ≥ 0.2 dt_first, where dt_min is over the listing and `tl_diag` (§75 fix).

Each run row (`vci_impact_runs.csv`, item `run`) is committed before `valid` reads it. The `valid` rows are committed
before any u is read.

## P6. Runs, costs, disk

| Queue | Order | Threads, VMEM | Disk gate estimate |
|---|---|---|---|
| a | V32, then O32 (one R/32 at a time) | 24, 64 GB | 25 GB each |
| b | V8, V16, then O8, O16 | 8, 20 GB | 1 / 4 GB |

Queue b runs beside queue a, as in §75; O8 and O16 start only after V8 and V16 are done.

**Costs.** These are estimates, not committed rows:
- §75's S16M took 26 min to 0.5 D/V at R/16 on 8 threads;
- §71's F2 runs took 2.5 h (K16) and 14 h (K32). The F2 lattice has the smaller time step: at R/16 the first
  dt is 3.68·10⁻¹² s against 1.22·10⁻¹¹ s on the plain lattice (§72).

Expected: V8 about 0.2 h, V16 1.5–3 h, V32 8–16 h. The O runs cost about the same (no VCI). The R/32 queue therefore
takes about 16–30 h.

**Disk.** S16M wrote 0.65 GB to 0.5 D/V. The six runs are expected to write about 40 GB in all (about 18 GB per R/32
run), against 203 GB used before the runs and the 390 GB ceiling. Memory: R/32 peak RSS about 13 GB (E32O).

## P7. Code dry run

`vi_eval.py` `prep`, `valid`, `m0` and the reported items were run once on §75's S16M output. Settings:
- t_rb forced to 1.6·10⁻⁸ s (frame 13 of 14);
- results and work files redirected to the scratchpad;
- M0 compared S16M with itself.

This was to find code faults. None was found:
- prep found 3 136 columns, the sphere and substrate facets, and contact, tilt and penetration;
- M0 gave 0.0 on 26 columns.

No number from it enters §76.

## Questions for the modeller (answers before the judgement)

**Q1 (M2: which sums drop an empty bin).** Spec 4, M2: "A bin with no column at any mesh is dropped from every sum."
- On the plain lattice R/8 has no column in bins 0, 2 and 4, while R/16 and R/32 fill all of bins 0–18.
- Read literally, bins 0, 2 and 4 leave every sum, the judged S_V and D_V included. Their denominator Σ W |Δ_ref|
  would then not be the 6.1999 the spec quotes, although R/8 enters only the reported D_V′.
- **Proposed ("per sum"):** a bin is dropped from each sum that uses a mesh where it has no column. The judged S_V,
  T_V and D_V (R/16, R/32) keep bins 0–18 and the denominator 6.1999. D_V′ and the R/8 V-against-O row drop bins 0, 2
  and 4.
- The code implements both readings (`VI_BINS = per_sum | literal`) and refuses to judge until one is set.

**Q2 (contact selection).** §61 and §71 averaged only points in contact by t_rb (γ 0.2); every judged bin was fully in
contact there. Spec 2 does not mention a selection.
- **Proposed:** no selection on the V and O columns.
- Each bin's share of columns whose layer-1 particle carried contact force at an interface record with t ≤ t_rb is
  reported.
- If any judged bin of V16 or V32 has a share below 1, the code writes "stop and ask" instead of a class.

**Q3 (reported only, no stop).** "0.5 s sin θ / Σ W |Δ_ref|" (spec 5) mixes a length with a W-weighted sum. It is read
as a share in S / D units and reported in both forms of P4. Say if another form is meant.
