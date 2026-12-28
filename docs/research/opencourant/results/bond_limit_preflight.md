# Bond limit check: design note and preflight (WSL A task 2026-12-26-a)

Spec: `docs/research/bond-limit-check-2026-12-26.md`, frozen as drafted in 6476284. Written before any code, deck or run of this task.
Engine base a67c2b8ce (`cs32-facetbond`); new branch `cs33-bondlimit`. The modeller's scratch build (spec, section 8) was not seen.

## A. The three keys

| Key | Values | Default | Accepted with |
|---|---|---|---|
| `bond.strength` | number, 0 < phi <= 1 | absent = 1 | `contact.mode = facet`, `bond.rule = point` |
| `bond.normal` | on, off | off | the same, and `bond.stick = on` (the shear law and the energy record W_s belong to it) |
| `bond.close` | on, off | off | `contact.mode = facet`, `bond.rule = point` |

Without the three keys the routine of a67c2b8ce runs with its old statements (rung C1). With `bond.normal = on` a separate branch computes the point.

**bond.strength.** sigma_B = phi x f_B x flow stress (smaller of the two sides), at bonding and in every later update. It therefore acts on the pull, on the damage onset d0 = sigma_B / k and on the shear limit.

**bond.close.** The reference gap g_b = max(0, gap at bonding) becomes, in every cycle until the point fails, g_b = min(g_b, max(0, g)). Opening g_n = g - g_b.
- The spec says "smallest gap since bonding"; rung C4 says the pull starts at gap zero after pressing flat. Both together give the floor at zero: an overlap is pressure, not a smaller reference.
- g_b moves only when g <= g_b, that is at g_n = 0, where the normal spring holds no energy. So moving it costs and gives no energy.
- The largest opening so far (kappa) is kept when g_b falls. Damage never heals.

**bond.normal, per area.** k = penalty stiffness, d0 = sigma_B / k, kappa = largest **normal** opening so far, share left S = 1 for kappa <= d0, else (delta_c - kappa) / (delta_c - d0).
- **Pull,** only for g_n > 0: K g_n along the facet normal, K = k up to d0, then S sigma_B / kappa. The line of a67c2b8ce, with g_n in place of the length of pull and slide. Fails at kappa >= delta_c, for good.
- **Shear, pressed or open alike:** elastic with the undamaged stiffness k, limited to S sigma_B / sqrt(3). Beyond it the reference position slides. It never touches kappa.
- Difference to a67c2b8ce while pressed: there the elastic shear stiffness was the damaged K, which allows an elastic slide of kappa / sqrt(3), tens of nm on a damaged point. Here it is k, so the elastic slide stays at S d0 / sqrt(3), below 1 nm. The spec fixes the limit, not the stiffness.

## B. Energy balance

Per point, times its reference area.
- **Stored E_b** = 1/2 K g_n^2 (open) + 1/2 k |d_t|^2.
- **Torn W_b** = dissipation of the pull line, plus 1/2 g_n^2 (K_old - K_new) when sigma_B changes at fixed opening. **No shear part.** For constant strength it ends at 1/2 sigma_B delta_c.
- **Slid W_s** = slip x shear limit, plus the elastic shear energy released when the limit falls (strength falls, or the pull damages the point). **Sliding while open goes here too,** the same expression as while pressed.
  At failure the rest of the elastic shear energy also goes to W_s.
- W_s goes into the existing global record; B_full = B + (E_b + W_b + W_s) / KE0 as in section 85. The new part, sliding work while open, is tested in C2 (W_s against limit x slip) and by B_full in every slice run.

## C. What the point history holds

Same files and layout as section 85 (`.last`, `.hist`), so the same readers work. With the new keys:
- kappa = largest normal opening; `|delta_t|` = elastic slide; slip path counts pressed and open; sigma_B includes phi;
- `g_b` = the **current** reference gap (smallest so far). The gap at bonding is no longer in the last record. It is the `g_b` of the first record after bonding only if the point has not closed since; not used.
- time of tearing: `t_fail` in `.last`, to the cycle.

**A weakness kept from section 85, measured here.** The gap of a bonded point is the distance to the partner spot **it bonded to,** along the block facet's normal. After sliding by d that spot lies beside the point, so a curved or tilted surface shows an apparent opening of about
d^2 / (2 x radius) + d x tilt. With d = 0.1 to 0.3 um (section 85, rim) that can reach nanometres to tens of nanometres, against delta_c = 63 nm. The old law had it too, but now opening alone decides.
The spec does not ask for another gap, so it is not changed. **Reported:** at 75 ns, for the runs at phi_h, the record's gap against the distance to the cylinder's surface straight above the point, per bin.

## D. Rungs as they will be built

Blocks of section 85 (6 x 6 um, s = 0.5 um, all velocities prescribed, 300 MPa constant, delta_c 250 nm, stiffness 3). The keys gap_tol, stick, track, normal, close are on in all; phi = 1 unless stated.

| Rung | Build | Judged |
|---|---|---|
| C6 | `bond_limit_rule.py` | six planted classes without scatter; 10 % scatter reported |
| C1 | K1A05 (2 threads) and T16-5 of section 85, decks unchanged. T16-5: new on 8 threads against section 85's run; old twice on 8 threads; new and old on 1 thread | amendment 1 of the slice bond check: particle values, `tl_diag.csv` and time history identical; summed forces <= 1e-15 relative and only where old differs from old; 1 thread: every byte of the interface file |
| C2 | pressed 0.02 um, pulled to 0.4 delta_c, held 1 ns, sheared by 5 delta_c, held 1 ns, pulled apart | mean shear force per bonded area over the last 1 um of the shear, against 0.6 sigma_B / sqrt(3); pulling work against 1/2 sigma_B delta_c; 2 % each. W_s against limit x slip reported |
| C3 | B2's blocks (gap 0.1 s, pulled apart) at phi 1 and 0.5 | largest pull and work at 0.5 over those at 1, against 0.5; 2 % each |
| C4 | bonded at 0.1 s, pressed flat to 0.02 um overlap, held, pulled apart | pull at an opening of 0.05 s (25 nm) from gap zero against the law's 0.9 sigma_B; work against 1/2 sigma_B delta_c; 2 % each. The same without `bond.close` reported |
| C5 | K1A05, K1U05 with all six keys, phi 1, their own p_E (as B5) | rho_A within 5 %; rho_W reported |
| C7 | phi 1 on R/16 against half the time step | `form` and `left` within 0.05 each |

- C2: the law's share left at 0.4 delta_c is 0.6 to 0.2 % (d0 / delta_c about 0.3 %), so the spec's round 0.6 is met inside 2 %.
- C5: as in section 85, the tolerance cannot act on the K1 decks (p_E = 175 MPa). C4 tests `bond.close` instead.

## E. Decks of the slice runs

Section 85's weak deck (`W<n>-<alpha>`, delta_c 63 nm) plus three lines: `bond.normal = on`, `bond.close = on`, `bond.strength = <phi>`. For the reported runs delta_c = 250 nm. Nothing else changes; the difference to section 85's deck is checked line by line and committed.
Names: `P<n>-<alpha>-p<phi>`, with `-t250` for 250 nm and `-d0.5` for half the time step.

## F. The ladder script and its choice rule

1. Start: 1.0, 0.7, 0.5, 0.35, 0.25, 0.1 on R/16 and R/32. All six run whatever they show.
2. Then, per mesh: closest torn/holding pair (a, b), a < b. If b / a <= 1.025: done. Else run phi = sqrt(a b), rounded to three significant digits, and repeat. If rounding gives a or b, stop and ask.
3. Holds = share left >= 0.5, share left = sum of `left` / sum of `form` at 75 ns.
4. **Order for every run:** engine, run and validity row, commit; only then the share is computed, from a committed valid row; the share and the next choice become a row (`bond_limit_ladder.csv`) and are committed before the next run starts.
5. A run that is not valid enters no ladder. If it is a midpoint, the ladder cannot be narrowed: stop and ask.
6. **Stop and ask** if a weaker bond holds while a stronger one tears (checked after every share), or if all six hold or all tear.
7. L = sqrt(a b) of the last pair, unrounded; B1 and C strengths are L32 x 0.80, 1.00, 1.25, rounded to three digits. B2: a x (b / a)^(1/4), ^(1/2), ^(3/4), rounded.
8. phi_h and phi_t on R/64 are the B1 runs. If a stage C strength equals one already run, that run is used.

**One case the spec leaves open:** if L32 > 0.8, phi_h = 1.25 L32 is above 1, which section 1 excludes. Then I stop after stage A and ask. Not a reason to wait now.

## G. Readings fixed before any run

1. `form`, `left`, bins, 68 and 75 ns, validity, zigzag, speed limit: the code of section 85 (`sb_run.py`), unchanged.
2. `t` of a bin = median over its ever-bonded points, a point that never tore counting as later than all others. So a bin has a time only if more than half of its bonded points tore.
3. Class: `scripts/bond_limit_rule.py`, unchanged. Ladders of all valid runs at 63 nm and alpha 5, those of stage C included; half-time-step run excluded.
4. Middle first or rim first: mean `t` of the bins inside 0.3 R against that of the outermost 0.3 R of the patch. Reported.
5. Validity rows of stage C and of all R/64 runs are committed before any two maps are compared.
6. No unbonded run is repeated: X16-5 and X32-5 of section 85 have no bond and C1 covers the build.

## H. Cost

| Set | Runs | Side by side | Time |
|---|---|---|---|
| Rungs | about 14 short, T16-5 on 1 thread twice | up to 4 | under 2 h |
| R/16 | 10 to 12 ladder, 2 stage C, 1 C7, 6 reported | up to 4 with R/32, 6 threads each | R/32 decides |
| R/32 | 10 to 12 ladder, 3 stage C, 6 reported | the two ladders run at the same time, reported runs fill free places | about 70 min each, 10 h in all |
| R/64 | 3 + 3 | 3 x 8 threads | 7 h per set |

- **Memory:** 1.6 GB per R/64 run, three take 5 GB of 22 GB free. Nothing else runs beside them. Every engine run keeps its memory cap.
- **Disk:** 0.15 / 0.56 / 2.1 GB per run, about 28 GB in all. 321 GB used of the 390 GB ceiling; 78 GB free on C:. Checked by the disk gate before each stage.

## I. Open points

None that stops the work. Two are watched: phi_h above 1 (F) and the apparent opening after sliding (C).

## J. Amendment 1 (added 2026-12-26 after Peter approved it; before any run to 100 ns)

- **Decks:** a run to 100 ns is the same deck with the end time 1.0e-07 in `/RUN` and `-e100` in its name. Nothing else changes. The runs to 75 ns and their rows stay.
- **Reading of a run** (share left from the last record of the point history):
  1. below 0.5 at any record after the cylinder's rebound: **torn.** Its share left enters the ladder.
  2. at least 0.5 at 100 ns and changed by less than 0.02 between 93 and 100 ns: **holds.**
  3. at least 0.5 at 100 ns and still changing: **creeping.** It enters the ladder as 0; the measured share stands beside it.
  4. a run to 75 ns with 0.5 or more left enters no ladder; its repeat to 100 ns does.
- **R/16 at 0.837 to 75 ns:** its share left stays unread; the run to 100 ns replaces it. Its row stays "not valid" as committed.
- **Validity:** the change of the share left is a reported number (68 to 75 ns in the old runs, 93 to 100 ns in the new ones). Any other failed limit in a ladder run of stage A still stops the work.
- **Second count (point 7):** every ladder is also read with creeping runs at their measured share. Runs are chosen by the first count only. So the bracket of the second count can stay wide where a creeping run lies next to the limit, and the class can then differ
  through the bracket width (1.07) alone. If that happens, it is said beside the class. No extra run is started for it.
- **Order of the runs:** R/32 at 0.592 (the committed choice) starts beside the repeats at 1.0 and 0.7. If 0.7 turns out not to hold, 0.592 is no longer the rule's choice; its share is then not read before the rule asks for it.
- **Check of the repeats:** particle positions of the repeat and of the 75 ns run at the same time are compared for R/16 at 1.0 (reported).
- **Disk:** a third more per run, 0.2 / 0.75 / 2.8 GB; what is left to run needs about 30 GB.
