# Slice bond check: design note and preflight (WSL A task 2026-12-25-b)

Spec: `docs/research/slice-bond-check-2026-12-25.md`, frozen as drafted in 7d824b8. Written before any code, deck or run of this task.
Engine base a40ff90bf (`cs31-usr1sph`); new branch `cs32-facetbond`. The scratch build of the spec's section 8 was not seen.

## A. The three keys

| Key | Values | Default | Accepted with |
|---|---|---|---|
| `bond.gap_tol` | number >= 0, in particle spacings | absent = off | `contact.mode = facet`, `bond.rule = point` |
| `bond.stick` | on, off (exists for the pair contact) | off | also `contact.mode = facet` with `bond.rule = point` (refused until now) |
| `bond.track` | on, off | off | `contact.mode = facet`, `bond.rule = point` |

If none of the three is set, the old routine runs unchanged (rung B1). If any is set, a new routine takes over the bonded points.

**bond.gap_tol.** Today a point is tested only on the part of the facet overlap where the gap g is negative. With the key it is tested on the whole overlap and bonds if
g <= tol x s, s = mean reference spacing of the two facets. Y' and the flow stress conditions stay. The pressure condition is p > p_E where g < 0; where g >= 0 there is no pressure, so
a point bonds there only if p_E = 0. On the slice p_E = 0; on the K1 decks (p_E = 175 MPa) the tolerance therefore cannot act (see B5).

**Opening.** g_b = max(0, gap at bonding), constant for the life of the point. Opening across the surface: g_n = g - g_b. The point is **open** if g_n > 0, else **pressed**.
- This is the spec's wording ("opening counts from the gap at bonding"). Its consequence: a point that bonded at 0.2 s and was pressed flat afterwards feels no pull while the gap is between 0 and g_b. From first contact
  most points will bond near 0.2 s: 125 / 62 / 31 nm on R/16 / 32 / 64, not small against delta_c. This dead band shrinks with the mesh. The gap at bonding per bin is reported. Not changed here.

**Law, per area.** k = penalty stiffness as today, d0 = sigma_B / k, kappa = largest opening so far, share left S = 1 for kappa <= d0, else (delta_c - kappa) / (delta_c - d0). Only kappa is history; it never falls,
so damage never heals. Stiffness K = k for kappa <= d0, else S sigma_B / kappa. This is today's law (same envelope, same unloading line), written with kappa and sigma_B instead of the stored D.
- **Open:** opening d = sqrt(g_n^2 + |d_t|^2), kappa = max(kappa, d), pull K (g_n n + d_t). Fails at kappa >= delta_c, for good.
- **Pressed, stick on:** d_t is elastic. Traction K d_t, limited to S sigma_B / sqrt(3), that is |d_t| <= max(kappa, d0) / sqrt(3). Beyond it the point slides and its reference position moves by the slip. kappa does not change.
  "Share of strength left" is read as S (the spec's own measure, 1 - largest opening / delta_c), not as today's stiffness factor 1 - D, which is about 0.01 as soon as the opening is a few nm.
- **Pressed, stick off:** no tangential force, d_t runs on and counts as opening later (today's behaviour).
- **Slid position:** kept as two coefficients on the lower facet's edges, so it turns and stretches with the surface.

**bond.track on:** sigma_B = f_B x current flow stress (smaller of the two sides) in every cycle until the point fails. Off: frozen once kappa > d0, as today. With Y' = -10^6, f_B = 1.
- The flow stress is the one the engine already hands to the bond (`sflow_sp`). Read in `sigeps44.F`: for LAW44 it is the larger of the static strength (with heat) and the stress at the end of the step. So it **includes the
  rate part while the metal flows** and falls back to the static value when it does not. That is the metal's current flow stress as the spec says; it can jump from cycle to cycle. Reported.

**Energies.** All per point times its reference area.
- E_b (stored): 1/2 K d^2 open, 1/2 K |d_t|^2 pressed with stick.
- W_b (torn): the dissipation of today's law, plus 1/2 d^2 (K_old - K_new) when sigma_B changes at fixed opening. That second part can be negative (strength rises under load).
- W_s (slid): slip x stress limit, plus the elastic energy released when the limit falls. Goes to the existing global `W_s` of the interface file.
- B_full = B at the nearest `tl_diag` record + (E_b + W_b + W_s) / KE0, as section 59.

**Record slots** (`pat_r` 16 -> 24): 1-16 keep their meaning (11 sigma_B, 13 now D = 1 - K/k, 14 kappa, 15 g, 16 |d_t|); 8-10 hold the slid position; 17 g_b, 18 last opening squared, 19 last K, 20 slip path, 21 W_b per area, 22 W_s per area, 23-24 its coefficients.
**Output:** `.last` keeps its layout; with a new key its gap columns at the largest opening hold g_n. New file `<out.points>.hist` (only with `out.points_ext = 1` and a new key): at every interface record and for every point
state, kappa, sigma_B, g_n, |d_t|, slip path, W_b, W_s, g_b. It gives the state at 68 ns, which `.last` overwrites. Sum of `left` is taken from it at 68 and 75 ns.

## B. Rungs as they will be built

- **B1** K1A05 (2 threads) and H16-5-600 (8 threads) as run before, all files compared.
- **B2-B4: blocks** of section 56 (6 x 6 um, s = 0.5 um, all particle velocities prescribed), no stretch, points on the upper block as on the slice, LAW2 with constant 300 MPa, contact stiffness 3, delta_c 250 nm, Y' = -10^6, p_E = 0.
  At these values d0 / delta_c is about 0.3 %, so the spec's 1 - opening/delta_c and the law's line agree well inside 2 %.
  - B2: blocks brought to a gap of 0.1 and 0.3 s, held, pulled apart. All three keys. Work from contact force x prescribed velocity over the pull, per bonded area.
  - B3: pressed to 0.02 um overlap, sheared by 2 delta_c, held, pulled. All three keys. The same with stick off is reported.
  - B4: **planted loss of strength:** both blocks get LAW44 with a table, 300 MPa at zero plastic strain falling to 210 MPa at 0.05 and constant beyond. Pressed, pulled to 0.4 delta_c, held while both blocks are stretched alike in the plane past that strain
    (exactly -30 %, no slip between them), pulled on. Pull per reference area against 300 and 210 MPa x (1 - opening/delta_c). All three keys. The same with track off is reported.
- **B5** K1A05 and K1U05 with the three key lines added, nothing else. rho_A and rho_W within 5 % of 1. Because the tolerance cannot act there (A), both are also run with p_E = 0; reported, not judged.
- **B6** `slice_bond_rule.py`: all planted classes right without scatter; the 10 % shares are reported.
- **B7** tough bond, R/16, time step factor 0.5: `diff` of `form` and of `left` <= 0.05 each.

## C. Main runs

Decks: section 83's H1 slices (`sh_cs31.py`), end 75 ns, plus: `bond.model = cs12, bond.Yp = -1e6, bond.pE = 0, bond.skin, bond.rule = point, bond.point_m = 2, bond.point_body = 2, cohesive.delta_c, out.points, out.points_ext = 1,
bond.gap_tol = 0.2, bond.stick = on, bond.track = on`. `bond.skin` is required by the solver but in the facet contact enters no force; it gets the first particle layers.

| Set | Runs | Side by side |
|---|---|---|
| R/16, R/32 | tough, weak, near, no tolerance, no track, no bond; tough alpha 1.25 on R/32; B7 | 4 x 8 threads |
| R/64 | tough, weak, near | 3 x 10 threads |

- **Memory:** an R/64 run took 1.37 GB (section 83), so three take about 4.1 GB plus some MB for the bond points. 22 GB are free. **They fit.**
- **Disk:** about 2.2 GB per R/64 run, 0.55 GB per R/32 run, about 12 GB in all. 303 of 390 GB used; 106 GB free on C:.
- **Time:** R/64 6.5 h to 75 ns with 8 threads at section 83's speed; three side by side 7 to 9 h.
- **Points:** 1760 / 3552 / 7136 on the block; 16-28 / 36-52 / 88-104 per bin. No bin is empty.

## D. Readings fixed before any run

1. Bins over the reference x of the point, 24 bins of 0.05 R. `form` = bonded-ever weight / weight of the bin. Median over the bin's ever-bonded points of min(1, kappa / delta_c), failed points = 1. `left` = 0 where none bonded.
2. Validity by section 83's code. Speed limit as there. Zigzag guard at 75 ns, where the map is read, columns to 1.2 R; the value at the rebound is reported. The unbonded and reported runs get the same row.
3. 68 ns = interface record nearest 68 ns (records every 2/3 ns; 68.0 is one). 75 ns = the last record.
4. Rebound = first time the cylinder's vertical momentum turns positive, as before. A run that never rebounds is not invalid for that.
5. An outline between two frames: nearest frame (28, 50 and 75 ns are frames). No class depends on a frame.
6. Order: run and validity rows committed before `form` or `left` is read on R/32 or R/64. B7 reads R/16 first, after its rows are committed.
7. Class: an invalid tough or weak run, or the alpha 1.25 run, gives "invalid". An invalid near run gives no second reading. An invalid reported run is reported.

## E. Open points

None that stops the work. The dead band in A is the spec's own wording and is reported.

## F. After the rungs: B1 fails as written on the slice; stopped (engine a67c2b8ce, rows `slice_bond_rungs.csv`)

- **B2 to B6 pass.** B2 work 0.9997 of the exact value at 0.1 s, no point bonds at 0.3 s. B3 shear stress 1.0000, pulling work 0.9986. B4 largest deviation 0.34 %. B5 rho_A / rho_W 1.0000 / 0.9998 (K1A05) and 1.0014 / 1.0014 (K1U05). B6 5 of 5.
- **B1, K1A05: passes.** No byte differs outside the known spots.
- **B1, H16-5-600 on 8 threads as in section 83: 105 bytes of `hvi_interface.bin` differ.** All are in the four summed body forces fx, fz, at most 2.3e-16 relative. Every particle value, `tl_diag.csv` and the time history are identical.
- **Cause: the order in which 8 threads add up, not the new code.** The old build against section 83's own run differs by 98 bytes, and against itself by 113, in the same four sums. On 1 thread new against old: 0 bytes in that file.
- The spec excepts only date and label spots, so the limit is not met as written. The same was found in section 59.3 and settled there by Peter (bonded-impact amendment 3) for that check only. Not carried over here without asking.
- **Reported, K1 with p_E = 0:** rho_A 0.125 / 0.107. The deck starts with the faces touching and tilts them open at 10-11 ns; with p_E = 0 everything bonds before the tilt and is torn by it. The deck does not suit that setting; it says nothing about the tolerance.
- B7 and all bonded slice runs: not started.
