# Bond place check: design note and preflight (WSL A task 2026-12-28-a)

Spec: `docs/research/bond-place-check-2026-12-28.md`, frozen as drafted in 3535640. Written before any code, deck or run of this task.
Engine base 970e6adce (`cs33-bondlimit`); new branch `cs34-bondplace`. The modeller's scratch build was not seen. The spec's `near_bond` (section 11) is not a name in this tree; the same place here is `point_test` in `hvi_facet.F90`.

## A. The three keys

| Key | Values | Default | Accepted with |
|---|---|---|---|
| `bond.full` | on, off | off | `contact.mode = facet`, `bond.rule = point`, `bond.gap_tol` > 0 |
| `bond.slip_on` | length w' > 0, m | absent | the same |
| `bond.t_off` | time > 0, s | absent | the same, and later than `bond.t_on` |

Without the three keys the routine of 970e6adce runs with its old statements and writes the same files (rung D1).

- **When a point is tested.** As in §86: every point of the block's surface facets that has not bonded, in every cycle, against each facet of the cylinder that covers it at a gap of at most 0.2 spacings.
- **bond.full.** The factor f_B is 1 instead of (Y - Y') / (1 - Y'). Strength at bonding and later = phi x f_B x current flow stress, so it is the full sigma_B from the first cycle.
- **bond.slip_on.** Added condition: path w of the point >= w'. The stretch condition stays in the code; the decks of W switch it off with the old Y' = -1e6.
- **bond.t_off.** Added condition: t <= t_off.
- **S** = `bond.Yp` = Y' with both surfaces, as the code already asks (smaller of the two facets' stretch). **W** = `bond.slip_on` = w'. Both with `bond.full = on`, `bond.t_off = 3.117e-08`, all keys of §86 and phi 1.

## B. The path w

- **One step** = displacement over the cycle of the cylinder's material spot opposite the point, minus that of the point itself, without the part along the block facet's normal. Both from the movement of the facet vertices over the cycle with today's facet weights.
- **Changing the partner facet:** the step uses only today's partner and movements over this one cycle. No position on a partner is stored, so nothing jumps when the partner changes.
- **Once per cycle, never twice:** each point carries the number of the cycle in which it was last counted. If two cylinder facets cover it in one cycle (it sits on their common edge) only the first counts; movements of the two agree there.
- **Counted only while touching** (gap <= 0.2 spacings) and until the point bonds. Steps add up as lengths, so noise adds up too; its size is read on the axis.
- The path is computed in every run with one of the three keys. It has an effect only with `bond.slip_on`.

## C. New record: where touch, path and stretch come from

Today's point record knows bonded points only. New file `<out.points>.place`, written when one of the three keys is set and `out.points_ext = 1`. Output only, nothing is fed back. For **every** point of the block, bonded or not, at every record and once more in the first cycle at or after `bond.t_off`:

| Field | Source |
|---|---|
| first touch, s | first cycle in which a cylinder facet covers the point at a gap <= 0.2 spacings, taken before any bonding condition is asked; -1 = never |
| path w | B |
| stretch of the block's surface | Y = 1 - A0 / A of the point's own facet, now |
| stretch of the cylinder's surface | the same of the partner facet: the one it bonded to, else the last one that touched it, now; -1 = never touched |
| trigger so far | largest value of the smaller of the two stretches while touching and before bonding |

- `touch` of a bin = weight of the points with first touch <= 31.17 ns over the weight of the bin. `form` = weight of the points that ever bonded, as §86.
- **Stretch at 31.17 ns:** from the extra record at `bond.t_off`, so to the cycle and not from the nearest frame.
- A spot of the cylinder that slid on after bonding is not the spot now opposite. For bonded points the bonded spot is the right one, because its stretch opened the bond.

## D. Rungs as they will be built

Blocks of §85/§86 (6 x 6 um, s = 0.5 um, velocities prescribed, 300 MPa, delta_c 250 nm), all keys of §86, phi 1.

| Rung | Build | Judged |
|---|---|---|
| D6 | `bond_place_rule.py` | planted classes without scatter all right; scatter reported |
| D1 | K1A05 (2 threads) and §86's P16-5-p0.7 to 75 ns, decks unchanged. New on 1 thread against §86's own run (1 thread); new and twice old on 8 threads | amendment 1 of the slice bond check: particle values, `tl_diag.csv`, time history identical; summed forces <= 1e-15 relative and only where old differs from old; 1 thread: every byte |
| D2 | blocks pressed 0.02 um, then stretched in x and y at 0.03 /ns, Y' 0.091. Three cases: both, only the lower, only the upper | both: all points that touch throughout bond, prescribed Y at the time of bonding within 2 % of Y' for every one; one alone: no point bonds in either case |
| D3 | pressed blocks, upper drawn sideways at 50 m/s, w' 0.6 um (more than one spacing, so every point changes its partner) | prescribed way at the time of bonding within 2 % of w', every point that touches throughout; no point bonds that touches for less |
| D4 | §86's C3 deck at phi 1 with `bond.Yp = -0.01` and `bond.full = on`. The old rule gives 1 % of the strength there (reported) | largest pull within 2 % of C3-1 |
| D5 | blocks 0.5 s apart, pushed together after `bond.t_off`, pulled apart. The same with a later `bond.t_off` reported | no point bonds |
| D7 | S on R/16, Y' 0.091, to 32 ns, against half the time step | patch within 0.05 |

- **D7 uses 0.091,** because the rungs come before stage A. It runs to 32 ns: after 31.17 ns nothing bonds, so the patch is final.
- D2 and D3: a point at the edge of the block can lose its partner while the blocks move. It is left out by its own record (gap of the touch), and the number left out is a column.

## E. Decks of the slice runs

§86's deck at phi 1 (`P<n>-<alpha>-p1`) with: `bond.full = on`, `bond.t_off = 3.117e-08`; S: the line `bond.Yp = -1e+06` becomes `bond.Yp = <Y'>`; W: one more line `bond.slip_on = <w'>`. End 100 ns, stage A and D7 32 ns. The difference to §86's deck is checked line by line.
Names: `S<n>-<alpha>-<Y'>` and `W<n>-<alpha>-<w' in um>`, with `-e32` for runs to 32 ns and `-d0.5` for half the time step.

## F. Choosing the limits (stage A)

Share P = sum of `form` / sum of `touch` on R/32 at 32 ns, read from a committed valid row.
1. Start: Y' 0.091, w' 0.60 um. If 0.45 <= P <= 0.55: done.
2. Without a pair around 0.50: limit x 1.2 if P is too large, x 0.8 if too small.
3. With a pair: straight line between the two closest limits on either side, to P = 0.50.
4. Two significant digits. If the rounded value has been run already, the share jumps: the run closest to 0.50 with P in 0.2 to 0.8 is taken; none: "no part patch" for that case.
5. At most 6 runs per case, then as 4. Every run and every choice is a row (`bond_place_choice.csv`) with `form` and `touch`, committed before the next run starts.

The two cases run at the same time and do not see each other.

## G. Readings fixed before any run

1. Bins, `left`, validity (normal end, mass, speed, zigzag <= 0.05 spacings, energy balance with the bond 0.98 to 1.02): code of §86. The change of the share left is reported only.
2. **Class** by `scripts/bond_place_rule.py`, unchanged, per case: three meshes at alpha 5, R/32 at alpha 1.25.
3. **Order:** validity rows of a stage committed, then its maps. Before stage C: S on R/16 and R/32 inside 0.2 to 0.8, and alpha 1.25 moves the patch of S by at most 0.10; else stop and ask. W with the same finding does not stop the work.
4. **Edges of the patch** (reported): where `form` crosses 0.5, linear between bin centres.
5. **Time of bonding** per bin: median over its bonded points. Order of tearing: per bin as §86, plus middle against rim by the bins of the patch itself, without the label that misled in §86.
6. **Rebound:** speed of the cylinder at 100 ns and largest upward speed; S against W only if the two patches differ by less than 15 % in length.
7. **Tearing zone** as in the formalism, 8(s): E' delta_c / sigma_B with E' 77 GPa and the mean sigma_B of the patch.

## H. Cost

| Set | Runs | Side by side | Time |
|---|---|---|---|
| Rungs | 9 block runs, K1A05, 1 + 3 of R/16, 2 of R/16 to 32 ns | in two groups | about 1 h |
| Stage A | up to 6 + 6 on R/32 to 32 ns | 2 x 12 threads | 20 to 30 min per pair |
| Stage B | S and W on R/16, R/32, and R/32 at alpha 1.25 to 100 ns | 6 | about 2 h |
| Stage C | S and W on R/64 to 100 ns | 2 x 12 threads, nothing beside them | about 9 h |

- **Memory:** 1.6 GB per R/64 run, two take 3.2 of 22 GB free. Every engine run keeps its memory cap.
- **Disk:** 0.07 / 0.25 GB per run to 32 ns, 0.2 / 0.75 / 2.8 GB to 100 ns, about 13 GB in all. 329 of the 390 GB ceiling used, 86 GB free on C:. Checked before each stage.

## I. Watched, not blocking

- The smaller of the two stretches is noisy from facet to facet. If neighbouring points of one bin bond and others do not, `form` shows it as a part-filled bin; it is not smoothed.
- W measures against the material spot opposite. If the cylinder rolls, that is sliding too.

## J. Rung D3 fails: finding (added 2026-12-28, after the rung rows, before stage A)

Engine 6b187312d. D2, D4, D5, D6 pass. **D3 fails:** 3449 points bond within 2 % of w', 111 bond late (up to 0.74 instead of 0.60 um), and 48 that had to bond do not. Rows: `bond_place_rungs.csv`.

- **What happens:** the path of these points stands still while they cross one partner facet, although they touch. 0.6 % of the records of points inside the contact are concerned.
- **First guess, refuted:** points exactly on an edge between two partner facets. They lie 0.04 um (median) from the nearest edge.
- **Cause:** the test "point inside the overlap" in `point_test` runs along the sides of the clipped polygon. Where edges of the two facets coincide, clipping leaves a side about 1e-22 m long. Its direction is rounding, and it can reject points in the middle of the overlap.
  A replica in Python misses 0.26 % of the covered points on the D3 blocks, always at such a side (`bp_clip.py`).
- **It can happen on the slice too:** cylinder and block share the edges at the two faces of the slice. Replica on the start geometry, block shifted at random: 0.20 % (R/16) and 0.25 % (R/32) of the covered points at any moment.
- **Older than this task:** the test is unchanged from 970e6adce. In sections 85 and 86 a point hit by it is only found later, once the pair of facets changes. The effect there has not been measured.
- **Proposed, not built:** with one of the three new keys, test the point directly against the partner facet (its three weights there >= 0); it lies in its own facet anyway. In the replica this finds every point of D3 exactly once. Without the keys the old statements stay. Then a new build and all rungs D1 to D7 again.

Stopped here as the task says; Peter decides.

## K. Fix and second pass of the rungs (2026-12-28, answer of the modeller passed on by Peter)

- **Engine e693ed270** (`cs34-bondplace`): with one of the three keys a point is inside if its three weights in the partner facet are all >= -1e-9. Without the keys the old statements run.
- **Counter:** `.place` (now version 2) holds the number of point-cycles that touch and of those the number the old polygon test misses. Only points not yet bonded are tested, so only they are counted. A point found in two partner facets in one cycle counts once, and as missed only if the old test finds it in neither. Both numbers stand in the run rows.
- **Rows:** the new rung rows carry `[e693ed270]` in the case name, the two D7 runs `-b2`. The rows of 6b187312d stay. The two runs of the old engine for D1 are the same as in the first pass.
- **D3:** all 3608 points that must bond do, 0.05 % off. The old test would have missed 0.53 % of the point-cycles there.
