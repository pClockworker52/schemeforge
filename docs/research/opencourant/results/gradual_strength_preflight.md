# Gradual strength check on the slice: design note and preflight (task 2026-12-30-a)

Spec: `docs/research/gradual-strength-check-2026-12-30.md` (frozen as drafted in 3858814). Written and committed before any code or run. No question open.
Engine base e693ed270 (`cs34-bondplace`); new branch `cs35-bondgrow`. The modeller's scratch build was not seen.

## A. The key `bond.Yf`

`bond.Yp` is the start, `bond.Yf` the end of the growth: **phi(Y) = (Y - Yp) / (Yf - Yp), at least 0, at most 1.** Y is the smaller of the two facets' 1 - A0/A, the value the engine has used so far.

| Point | What the engine does with the key |
|---|---|
| New bond | as in section 88: a point bonds when it touches (gap at most 0.2 spacings), Y > Yp and t <= `bond.t_off`. It starts with phi(Y) instead of 1 |
| Strength | sigma_B = phi x flow stress of now (`bond.track`, as before). phi = 1 gives the old full strength |
| Growth | every cycle, for a bonded point that is closed and while t <= `bond.t_off`: phi = max(phi, phi(Y)) |
| **Closed** | the opening **now** is at most sigma_B / k: k is the contact stiffness per area, sigma_B the strength of the last cycle. The opening is the law's own: normal gap minus the smallest gap since bonding, sideways movement does not count (`bond.normal`, `bond.close`). A pressed point is always closed |
| `bond.t_off` | ends both: no new bond and no growth after it. sigma_B still follows the flow stress, as before |
| Never falls | phi is only ever raised |

**Damage already taken.** It lives in the largest opening so far, and that is not touched when phi grows. A point that was pulled open, closed again and is stretched further gets a higher phi; it keeps the share of the law's line it had: (delta_c - opening) / (delta_c - sigma_B/k).
sigma_B/k is below 1 nm against 63 nm, so this share changes by less than about 1 %. The new strength acts on the damaged share only, nothing heals. The change of stored energy at fixed opening is booked as in section 85 (`bond.track`).

**Refused by the engine:** `bond.Yf` <= `bond.Yp`; together with `bond.full`; without `bond.normal`, `bond.track`, `bond.gap_tol` or the point rule; with `bond.pE` > 0. Without the key the statements of e693ed270 run.

**New output, nothing fed back:** `<out.points>.phi`, appended at every record and once at `bond.t_off`: t, mark, phi per point, time of the last growth per point.

## B. Where the quantities come from

| Quantity | Source |
|---|---|
| `form` | phi per point at the end from `.phi` (it cannot change after `bond.t_off`; checked against the record at `bond.t_off`), 0 for points that never bonded; mean per bin of 0.05 R, weighted with area |
| `touch` | first touch up to 31.17 ns, as in section 88 |
| `left` | mean per bin of phi x (1 - largest opening / delta_c), 0 if torn. **A mean, not the median of sections 85 to 88:** with a different phi per point a median of the share alone would not give the strength |
| Stretch of both surfaces | record at `bond.t_off`, median per bin over the points that touched, as in section 88 |
| When phi gets its last value | time of the last growth, median per bin over the bonded points |
| Pull over time | force on the particle from the time history |
| Total strength | sum of `form` |
| Class at a sharp 10 % | section 88's rows |
| Validity | section 88's code: normal end, mass, speeds, energy balance with the bond 0.98 to 1.02, zigzag |

## C. Decks

Section 88's deck of the same mesh and alpha, with two lines changed and one replaced:

| Case | `bond.Yp` | in place of `bond.full = on` | End |
|---|---|---|---|
| Y16, Y32 (stage A), Y64 (B2) | 0.05 | `bond.Yf = 0.15` | 100 ns |
| Y32-1.25, Y64, Y64-1.25 | 0.05 | `bond.Yf = 0.15` | 32 ns |
| Z16, Z32 (Z64 in B2) | 0 | `bond.Yf = 0.2` | 32 ns |

All else as before: `cohesive.delta_c` 63 nm, `bond.gap_tol` 0.2, `bond.t_off` 31.17 ns, `bond.strength` 1.

## D. Rungs

| Rung | How |
|---|---|
| G1 | section 88's deck S16-5-0.1-e32, unchanged, on the new engine: map (`form`, sharp) and lowest and highest energy balance against its rows |
| G2 | the same deck with `bond.Yf` 0.1001 instead of `bond.full`, against G1's run |
| G3 | the pressed blocks of section 87's D2: every plane of both blocks is moved at a prescribed speed, so stretch and gap are known at every time. Formula: Y = 1 - 1/lambda^2. **grow:** stretched to lambda 1.060, back to 1.045 (phi must not fall), pulled open by 0.3 delta_c, stretched to 1.080 while open (no growth), pulled off. **full:** stretched to 1.100 (phi must stop at 1), pulled off. **late:** `bond.t_off` halfway through the stretch to 1.080 (no growth after it), pulled off. The pull is the force on the block, not the bond's own record |
| G4 | Y16 at 32 ns against the modeller's 11 values, 0 beyond |
| G5 | Y16 at half the time step, 32 ns |
| G6 | the rule's planted classes without scatter |

Rows are committed before stage A. **Before B1** the driver checks: all runs valid; the mean of phi over the contact 0.2 to 0.8 on R/16 and R/32; the inner half at least 0.2 stronger than the outer on R/32.

## E. Memory, disk, time

Measured in section 88: R/64 to 32 ns 1.7 GB of memory, 0.9 GB of disk, 2.25 h with 12 threads side by side; to 100 ns 2.8 GB (section 87). Two R/64 runs side by side: 3.5 GB of memory, about 2 GB of disk.
Whole check about 8 GB of disk; 350 GB are used in WSL (own ceiling 390).
