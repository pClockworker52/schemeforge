# VCI rung check continued (R2, R3, selection, R4): preflight (task 2026-12-19-c)

Spec `docs/research/vci-rung-check-2026-12-18.md` (frozen as drafted in a9ee3d8, amendment 1 in 30ef47a), section
"Continuation (2026-12-19)". The §73 preflight (`vci_rung_preflight.md`, a4f0e8f) P3–P7 holds; this note adds only
what the continuation needs. **Committed before any R2, R3 or R4 run.** Engine `cs22-facetplane` e78eb43c1
(`~/oc_runs/ocroot_e78eb43c1`). Fork scripts on `cs14-bondpt` at 76dcef171.

## C1. The R2 and R3 decks are the §73 decks, unchanged

All 16 deck rows of fa1df83 (`vci_rung_press.csv`: V/M/O × A05/U05; `vci_rung_impact.csv`: E8/E16/E32 × V/M/O and
H16) were re-hashed on disk with `vr_cs22.sha` over the same file lists: **16 / 16 equal** to the committed
`deck_sha256`. No R2 or R3 deck changes.

## C2. Decks added (both declared in the §73 preflight, built now)

- **R2 dump decks** (P3, reported layer forces): the R2 deck plus one sidecar line `tl.force_dump = c1 c2 c3`
  (output only: `tl_mod.F90` `tl_force_dump` writes `tl_force_parts_<cycle>.csv` and changes no force; present in
  e78eb43c1). c1–c3 are the `tl_diag` cycles of the first
  run's records at the start, middle and end of the window t ≥ t_end − 0.2 hold, read from the `time` and `cycle`
  columns only. Rows `R2 dump deck` (sha and diff) in `vci_rung_press.csv`. The rerun's `tl_diag.csv` must equal the
  first run's byte for byte (2 threads both), otherwise the layer forces are not reported.
- **R4 decks** (P6), rows `R4 deck` in `vci_rung_smoke.csv` (written now):
  - S16V: the §73 P16 deck (600 m/s, I1 cards, plain substrate, S0 skins, `tl.vci`; base sha b0f27aa1c60de2b6 = the
    §73 `deck P16` row) with `/RUN` end 6.66666666667e-08 → **1.66666666667e-08 s (0.5 D/V)**; nothing else changes;
  - S16M: the same plus `tl.vci_mr = on`.
  - Only the form(s) passing R2 and R3 run.

## C3. Evaluation (`hvi/scripts/vr_eval.py`, 76dcef171), committed before any run

The §73 R2 / R3 code had never run. Before committing, it was exercised on two outputs of earlier, closed runs with
the same formats (the §57.3 I0′ A05 run and the §72 V0′ P16 run), to find code faults. No number from those dry runs
enters §75. Changes found and made:
1. **R3 mass:** the T01 columns `ADDED MASS`, `PERCENTAGE ADDED MASS`, `INLET MASS`, `OUTLET MASS` are global and
   zero; they gave a NaN in "every MASS column first against last". They are excluded; the body columns stay.
2. **R3 dt:** the listing prints a cycle line only every few hundred cycles. The initial dt stays the first listing
   dt; dt_min is now the minimum over the listing lines and the `tl_diag` dt column (200 records) together.
3. **R3 separation (preflight P4):** t_sep, the contact time and the end check (t_sep + 10 ns ≤ t_end) from the
   interface file's contact force fz_1 (nonzero), as P4 says; the `tl_diag` e_contact version is kept as reported.
4. **R3 contact impulse from the interface file** (∫ fz_1 dt over the records), reported beside the sphere's
   |Δp_z − p_drift,z,end|.
5. **Substrate momentum:** both readings in the row (question Q5).
6. **Added:** `r2layers` (C4), `r4` and `r4ref` (C4), `verdict` (C5).

## C4. Reported quantities (definitions)

- **R2 layer forces** (spec R2; the dynamic analogue of §72): per block, layer k from the facing face (k = 1 the face
  layer); centre columns = the four face-layer particles nearest the face centroid and every particle within 0.25 s of
  their (X, Y) (frame-free, so the same on the 9.6° block). L_k = Σ_{columns, layer k} f_TL,z / (p Σ_{columns,
  layer 1} S_I,z), with p = F₁′ / A_cap (30 MPa) and f_TL the dump's total TL force (`fo`). L_vci,1: the same with
  the VCI part (`fc`). Exact load path: L₁ = 1, L₂…₄ = 0. Per dump cycle and the mean of the three.
- **R3, VCI on against off** (continuation): F_max (interface fz_1 × 4, quarter) and the contact time (interface),
  V / O and M / O at each mesh; the `tl_diag` contact time ratio beside it.
- **R3 against Hertz:** as P4 (F_max, a_max from A_c, contact time / t_H, e from the sphere's p_z).
- **R4:** normal termination, mass, B and B_VCI, max |v| / V (animation frames), dt ratio, ε_p,max, and **A_hg**
  (hourglass-yield-switch-check §4 definition, `hs_check.a_hg`) **at the last animation frame** (0.5 D/V; t_rb
  lies after the run's end, so the frozen t_rb frame does not exist). As context only, the same quantities of the §72
  V0′ runs (same P16 deck and end, §72 skin; `r4ref`). No u(b) and no interface kinematics are read.

## C5. Verdict (`vr_eval.py verdict` → `vci_rung_verdict_cont.csv`)

- **R2, per form:** both runs (A05, U05) pass §57.3's three limits (dt ≥ 0.2 dt_first; max |R| ≤ 0.02 W_in with the
  VCI work, amendment 1 item 4; mean facet normal force over the last 20 % of the hold within 1 ± 0.05 of F₁′). The
  off runs are judged per run but are not a form.
- **R3, per form:** every run (R/8, R/16, R/32) valid (normal termination, reached t_end, mass, ≤ 3 V, dt) with
  |B_VCI − 1| ≤ 0.02 at every record and the end check; plain VCI also the momentum rule (amendment 1 item 3) on
  each body. VCIMR's momentum is reported.
- **Selection** by the spec's rule; **R4** for each passing form; the outcome row as the continuation states.
- §73's verdict stands; the file is new (`vci_rung_verdict_cont.csv`), §73's rows are not rewritten.

## C6. Runs

| Item | Runs | Threads | Disk gate estimate | Order |
|---|---|---|---|---|
| R2 | 6 | 2 each, all at once | 1 GB each | first |
| R2 dump reruns | 6 | 2 each, all at once | 1 GB each | after the R2 run rows are committed |
| R3 R/32 | E32V, E32M, E32O | 24 | 25 GB each | one at a time (queue a) |
| R3 R/8, R/16 | E8V/M/O, E16V/M/O, H16 | 8 | 2 / 6 GB each | one at a time (queue b), beside queue a |
| R4 | 1–2 | 8 | 3 GB each | after the selection |

Runner `~/oc_runs/hvi_vr/run_cont.sh`: refuses a dirty fork tree, calls `disk_gate.sh` before every run, captures the
rc before anything else (fixes §73.1 item 8). Run rows are committed before any quantity of those runs is read. WSL
used 171 GB of the 390 GB ceiling at the start. Memory: one R/32 (about 13 GB) plus one R/16 (about 2 GB).

## Q5. Open question to the modeller: the substrate in the R3 momentum rule (asked before any R3 judgement)

Amendment 1 item 3 divides each body's max_t |p_drift,z(t)| by |Δp_z − p_drift,z,end| of that body, as §23's
`tl_cal5_skin.vci_drift`. That denominator is the contact impulse only for a body that is free in z. In the R3 decks
the substrate is held at its bottom (`/BCS/60` "substrate bottom fixed", 111, in every R3 deck). Its Δp_z therefore also
holds the support's impulse, and the denominator is not the contact impulse.

**Proposed:**
- the substrate's p_drift,z is divided by the **sphere's** contact impulse |Δp_z − p_drift,z,end|. The sphere is free
  in z, and the contact forces are equal and opposite (interface fz_2 = −fz_1);
- the frozen formula is reported for the substrate;
- otherwise unchanged: ≤ 0.02 at R/16 and R/32, R/32 ≤ 0.6 × R/16, each body.

The runs do not depend on the answer and go ahead. No R3 momentum value is judged before it.
