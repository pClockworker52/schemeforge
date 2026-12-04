# Pre-check F preflight (task 2026-12-04-b, count-area-once amendment 2), before any deck

Engine 38639859c, `pair` law, no code change. Read: starter/engine source and the existing §50 A05 and §52 U05 run
output (`~/oc_runs/hvi_cw/runs/CWA05tlb`, `~/oc_runs/hvi_cu/runs/CWU05tlb`). No new run.

## 1. Deck key for a prescribed force on a node group: /CLOAD (exists, no code change)

- **Starter:** `starter/source/loads/general/cload/hm_read_cload.F:154-170`.
  - Fields: `curveid` (function), `rad_dir` (X/Y/Z), `inputsystem` (skew), `rad_sensor_id`, `entityid` (node group),
    `Itypfun`, `xscale` (abscissa), `magnitude` (ordinate scale).
  - The force is set per node of the group (`NODGRNR5`, line 233).
- **Engine:** `engine/source/loads/general/force.F90:184-309`.
  - Each node n1 of the group gets `a(dir, n1) += fcy * f(t * fcx)` (lines 298-309), so the scale is the force per
    node.
  - The work goes to `wfext`, the T01 global "EXTERNAL WORK".
- **For pre-check F:** one /CLOAD on the upper block's top-layer group (n² particles), direction Z, scale −F/n² per
  node. A new /FUNCT ramps and holds it: 0 at the press start t_ps (A: 11 ns), linear to 1 at t_ps + 2 ns, held at 1
  to t_ps + 6 ns = t_end. No pull.
- **Release of z:** /IMPVEL has Tstart/Tstop (`starter/source/constraints/general/impvel/read_impvel.F:164-165`;
  engine `fixvel.F:140-144` skips a condition outside [Tstart, Tstop]). The deck helper writes both as 0 today. So the
  upper block's Z condition (group 3002) can be stopped at t_ps without a code change.

## 2. Reading settling and yield from existing output

- **Upper-block rigid-body kinetic energy:**
  - `tl_diag.csv` (per body, written every interface interval) has `px, py, pz`, `particles` and `e_kin`.
  - KE_rb = |p|² / (2 M), with M = particles · ρ s³.
  - The same is available from T01: "upper ZMOM/XMOM/YMOM", "upper MASS".
- **Work of the load:**
  - T01 "EXTERNAL WORK" (`wfext`), increment from t_ps.
  - After the stretch every /IMPVEL velocity is 0, so the increment is the /CLOAD work. This is checked against
    ∫ F(t) v_z,cm dt, with v_z,cm = pz/M.
- **Largest equivalent plastic strain per block:** `tl_diag.csv` column `eps_p_max`, the body maximum.
  - It is a body maximum only, not per particle. The interface file has no plastic-strain field (fields: x … fwz).

## 3. Findings that block the deck (stop and ask)

**F1. The yield criterion fails on every run by construction.**
- The D-3 stretch (λ = 1.3 laterally) already gives `eps_p_max` = 0.1690 at 9.86 ns and **0.1712** from 10.46 ns, in
  both blocks of §50 A05 and §52 U05. It is constant from there to t_end.
- Amendment 2's "not yielded: largest equivalent plastic strain ≤ 0.02" is therefore exceeded before the load starts.

**F2. In all §50-§52 decks both blocks are fully kinematic.**
- Every particle has a prescribed velocity in x and y (the stretch plane groups) and in z (groups 3001 and 3002) for
  the whole run.
- The contact force moves nothing, and the press force in §52 is a reaction. So `eps_p_max` cannot change after the
  stretch (above).
- A load-driven press needs the upper block's z released. But after the stretch the upper block stands at
  det F = 1.6900 with z held (`detF_min` 1.69000751, `e_int` 1.398·10⁻⁶ J at 10.46 ns, §50 A05 body 2).
- The load's scale is F_A · δ_p = 0.04114 N · 10⁻⁸ m = 4.1·10⁻¹⁰ J.
- Releasing z at t_ps lets that stored state relax in z, with energy of order 10⁻⁶ J against a settling limit of
  0.01 of the load's work.
- The lower block stays kinematic in every reading, so its plastic strain cannot change either.

**The modeller has to choose what moves under the load, and how "yield" is read:**
- **(a) Release z of the upper block at t_ps** (/IMPVEL Tstop on group 3002; x and y stay prescribed).
  - Deformable upper face.
  - The relaxation of the stretched state is part of the run.
- **(b) Upper block free in z from t = 0.**
  - The stretch happens with z free, so the upper block thins, and its face lies off the A/U position at t_ps.
  - The faces close under the load from a gap.
- **(c) Upper block rigid** (an /RBODY of the upper particles formed at t_ps, load on the main node).
  - Close to the modeller's rigid-face estimate.
  - The /IMPVEL x/y on its secondaries must stop at t_ps.
  - No yield is possible in either block.
- **Yield:** read as the increase of `eps_p_max` per block from t_ps to the end of the hold (body maximum, as written
  in `tl_diag.csv`), or as written (always failed)?
