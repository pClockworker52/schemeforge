# Gradual bond strength on the slice: trials, 2026-12-29

**Status: modeller's trials in a scratch build. No committed rows, no run ids, nothing judged.** Assumed strength law with heat, 600 m/s, toughness length 63 nm, end at 31 to 32 ns (formation only, the hold to 100 ns was not run).

**Question.** A sharp stretch limit is fragile, because a wide zone of almost constant stretch lies beside the patch (§88). Does the bond depend less on the mesh if its strength grows with the stretch instead of jumping to full?

**Answer so far: no, not from R/16 to R/32.** The sharp limit differs least.

| Share of full strength grows from … to … stretch | Meshes differ, R/16 to R/32 | Total strength changes |
|---|---|---|
| sharp, at 10 % | **0.071** | +8 % |
| 8 to 12 % | 0.097 | +10 % |
| 5 to 15 % | 0.288 | +27 % |
| 0 to 20 % | 0.211 | +23 % |

"Differ" = area between the two strength maps over the total strength on R/32. R/8 to R/16 gives 0.33 to 0.58 for all four; R/8 is too coarse.

![maps](opencourant/gradual_strength_trials.png)

- **Reason:** the stretch in the zone beside the patch (0.50 to 0.75 R) itself rises, from 0.048 on R/16 to 0.081 on R/32 (§88's rows, runs at 0.100). The sharp limit at 0.100 lies above it and does not see it. A gradual strength counts it.
- **Why this is not the last word:** on R/64 the zone is at 0.085, so it rises much less. From §88's stretch maps, the outer part (beyond 0.5 R) of the next step would be about 0.04 for the two wider ramps, after 0.15 to 0.16 in the runs. The part inside 0.5 R cannot be estimated this way (0.13 and 0.06 from R/16 to R/32). For the narrow ramp the same estimate gives 0.06 outside, more than before. **An estimate, no run.**
- **Check of the build:** a ramp from 0.100 to 0.1001 repeats the sharp run on R/16.

## Sphere, read from WSL A's rows of stage A (before the write-up §89)

By the frozen rule, a weaker spring may move the patch on R/16 by at most 0.10. It moves it by **0.505** (radius of the equal disc 0.766 R with α 5, 0.541 R with α 1.25). All four runs are valid. The class is therefore "spring open", whatever R/32 gives, and the spec asks to **stop before stage B and ask Peter**.

![sphere](opencourant/sphere_spring_place.png)

- **Likely reason:** the spec's section 7 noted that on R/16 the sphere's stretch is almost constant from 0.55 to 0.90 R, just above the limit (0.105 to 0.108). A small loss of stretch with the weaker spring is enough to lose most of that zone. WSL A confirms it from the records (preflight F): from 0.45 to 0.80 R the median is 0.104 to 0.113 with α 5 and 0.075 to 0.092 with α 1.25; the limit lies between.
- **Hold at 500 nm:** 33 % of the strength left on R/16 with α 5, nothing with α 1.25, nothing on R/8. The modeller's R/8 trial had kept 18 %; the difference is not explained yet (that trial had no `bond.t_off`, so more area had bonded).
- **The modeller's prediction for "spring open" was 0.03.** Too low: §84 had already found the sphere without a bond to be sensitive to the spring.

## Does the spring matter less on R/32? Estimate from §84's outlines, no new run

From the committed outlines of the sphere without a bond at rebound (`sphere_outline_600.csv`, two directions, smooth fit), stretch of the sphere's surface, mean from 0.45 to 0.80 R:

| | α 5 | α 1.25 | Difference |
|---|---|---|---|
| R/16 | 0.100 / 0.107 | 0.076 / 0.091 | 0.024 / 0.017 |
| R/32 | 0.104 / 0.104 | 0.097 / 0.101 | **0.007 / 0.004** |

- The R/16 values agree with WSL A's records of the bonded runs. The spring's effect falls to about a quarter on R/32, as for the flow (§84.12).
- **But the zone lies at 0.097 to 0.104 on R/32, on both sides of the limit 0.100.** A sharp limit there is a coin toss: the estimate gives a patch that the spring still moves by about 0.4 on R/32. With a gradual strength it gives 0.21 / 0.12 / 0.06 (narrow / medium / wide).
- From R/16 to R/32 the gradual strengths would differ by 0.24 / 0.22 / 0.14, the sharp one by 0.13. So on the sphere the gain would be against the spring, not between the meshes.
- **Rough:** no bond in these runs (a bond lowers the stretch beside it), rings of 0.05 R, two directions. Script in the scratch build, not committed.
- A lower or higher sharp limit is not proposed: the limit belongs to the material, and moving it to where the mesh behaves would be hindsight.

## Gradual strength on the R/16 sphere (trials, finished 2026-12-30)

Strength grows from 5 to 15 % stretch, toughness length 500 nm, state at 21.3 ns, scratch build.

| R/16 | Weak spring moves the strength map by | Total strength with the weak spring |
|---|---|---|
| Sharp at 10 % (WSL A's rows) | 0.505 | −50 % (bonded area) |
| **5 to 15 %** | **0.268** | **−22 %** |

- About half as sensitive to the spring as the sharp limit, but still above 0.10. The estimate above had given 0.34.
- The bond now covers nearly the same area with both springs (0.040); what differs is its strength from 0.45 to 0.80 R (0.51 to 0.62 against 0.34 to 0.41 of full).
- If the effect falls to a quarter on R/32, as the stretch does, about 0.07 would remain. **An extrapolation, no run.**
- Open: with α 5 the innermost ring (0.25 % of a disc of radius R) reaches only 0.08 of full strength, with α 1.25 0.77. Not explained; too small an area to matter for the totals.

## Weak spring on the slice (trials, 2026-12-30)

Strength grows from 5 to 15 % stretch, state at 32 ns, scratch build. Difference divided by the strength of the normal spring (α 5).

| Slice | Weak spring moves the map by: sharp at 10 % | 5 to 15 % |
|---|---|---|
| R/16 | not run | 0.19 |
| **R/32** | 0.060 (§88) | **0.14** |
| R/64 | not run | not run; rough guess 0.07 to 0.10 |

- **Above the limit of 0.10 on R/32.** On the slice the gradual strength is more sensitive to the spring than the sharp limit. On the R/16 sphere it was the other way round.
- **It could have been known before the runs.** §88's stretch maps with both springs give 0.15 to 0.16 for this rule (0 to 20 %: 0.09). The modeller had put "spring open" on the slice at 0.05 without looking there.
- **Why:** the total strength hardly changes (−2 %), but it is distributed differently. The stretch differs by about 0.009 per bin on R/32, up and down along the contact. A gradual strength passes on every one of these differences, a sharp limit only those at its border. Averaging over 0.15 R lowers 0.14 only to 0.12, so it is not just noise from bin to bin.
- **On R/64** the unbonded, unheated slice (§82's outlines, both springs) differs by about 0.004 per bin, half as much. Hence the guess of about 0.07; the trend of the bonded runs, R/16 to R/32, gives about 0.10.
- **For the sphere:** 0.268 on R/16, times the slice's 0.75 from R/16 to R/32, is 0.20 on R/32. The estimates above gave 0.07 and 0.12. So "spring open" on the R/32 sphere is now more likely than not.
- **Common cause of the sharp and the gradual rule's trouble:** on R/32 the stretch at the surface is itself uncertain by about 0.01, on R/64 by about half of that. No bond rule based on the stretch can remove this.

## Hold on the slice (trial, finished 2026-12-30)

5 to 15 %, R/32, α 5, toughness length 63 nm, to 100 ns: **69 % of the strength left** (62 ns: 73 %). The middle keeps about 90 %, the part outside 0.4 R less than half. For comparison, the sharp limit of §87 kept 90 % on R/32. One mesh, scratch build.

### Why WSL A gets 20 % (open, 2026-12-30)

§90 keeps 20 % on R/32 at 100 ns, this trial 69 %. §90 named the missing `bond.t_off` (last moment to bond, 31.17 ns) as the untested difference. **It is not the reason:** the same trial with `bond.t_off` keeps **67 %** (strength map 0.010 from the run without it); on R/16 both tear completely.

The modeller's scratch engine and WSL A's engine are two separate implementations of the gradual strength. The strength formed at 32 ns agrees (§90: 0.48 R wide at full strength; trial 0.47 R); the hold does not. Running now: WSL A's engine 5777fa897 on exactly the trial's input. If it keeps about 20 %, the difference is in the engine; if about 67 %, it is in the input, the threads or the machine. **Until this is explained, no number for the hold on R/32 counts.**

**Found (2026-12-30, evening): the engine, not the input.** WSL A's engine on the trial's exact input keeps 44 % at 57 ns, as in §90 (44 % at 62 ns; the trial had 73 %). Both runs are identical to about 42 ns and part when the particle swings back.

**Likely cause:** in the modeller's scratch engine a partly torn bond also loses its sideways stiffness, so the surfaces can slide up to about 20 nm elastically. The frozen rule (design note of §87, `bond.normal`) keeps the full sideways stiffness and lowers only its limit; WSL A's engine does that. So **§90's 20 % is the value of the rule as written, and the trial's 69 % is not.** The test (scratch engine with only this line changed) followed.

**Test result (22:42 UTC): only a third of it.** Strength left on the trial's input at 62.7 ns:

| Program | Left |
|---|---|
| Scratch engine as in the trial (62 ns) | 73 % |
| Scratch engine, full sideways stiffness of a damaged bond | **63 %** |
| WSL A's engine 5777fa897 | **44 %** |

The modeller had expected about 44 % from this one change. That is refuted; at least one more difference counts.

**Next candidate, from comparing the two sources line by line:** a point that has slid remembers its sideways zero position. WSL A's engine stores it on the edges of the surface triangle, so it turns and stretches with the metal; the scratch engine stores it as a fixed direction in space, which is wrong once the surface turns. The other differences found look too small (the shear limit right after damage starts, the closing test for growth). A run with this change on top is queued behind step A of the sphere plan.

**For now:** WSL A's engine follows the design note in both places, so §90's 20 % stands as the value of the rule as written, on one mesh. Hold trials with the scratch engine do not count. The hold on R/32 depends strongly on details of the side force that no check has examined.

**Second test (2026-12-31): the zero position is not it either.** Scratch engine with the zero position stored on the triangle's edges: **63 %** left at 62.7 ns, as without it (62.7 against 62.6 %). Refuted.

**Third candidate, from the sources and the time histories:**

- **When a bond may still gain strength.** The rule says only while closed, that is opening at most σ_B/k with the point's own strength. The scratch engine compares with the metal's full strength, so slightly opened points still gain. WSL A's engine follows the rule. Its bond is 1.7 % weaker in total (0.1311 against 0.1334).
- **The pull takes the bond to its limit.** With WSL A's engine the mean pull rises to about 33 MPa at 43 to 44 ns and cannot rise further; within the next 2 ns the opening in the middle grows from about 1.5 to 12 nm. The two programs part exactly there.
- **So a small difference in strength may decide the hold** (inference). Two runs test it, both on the trial's input: WSL A's engine with a bond 1.7 % weaker (`bond.strength` 0.983; the key allows no value above 1), and the scratch engine with the growth rule as written.
- **Expected before the runs:** weaker bond 25 to 35 % left (44 % without); corrected growth rule close to 44 %. If the first stays at 40 % or more, the sensitivity is not the reason.

**Result, weaker bond (2026-12-31): 5 % left instead of 44 %.** WSL A's engine, same input, only `bond.strength` 0.983, at 62.7 ns: 404 of 820 bonded points torn; with full strength none. Expected were 25 to 35 %, so the direction was right and the size underestimated.

| Time | Opening at the axis, full / 0.983 (nm) | Mean pull (MPa) |
|---|---|---|
| 42.7 ns | 1.4 / 1.4 | 33.3 / 32.9 |
| 46 ns | 13 / 16 | 27.4 / 25.7 |
| 50 ns | 16 / 28 | 20.7 / 14.9 |
| 54 ns | 30 / 63 (torn, toughness length 63) | 13.6 / 1.4 |

- **This case sits at the edge between holding and letting go.** A bond 1.7 % weaker loses nearly everything. The share left is therefore no usable number here, neither §90's 44 % (62 ns) and 20 % (100 ns) nor the trial's 69 %.
- **It cannot settle with the mesh in this case either:** the total strength changes by 4 to 6 % between R/32 and R/64 (§90; shells: particle layout note, section 5), more than the 1.7 % that decides here.
- **Not affected:** where the bond forms and how strong it is at 32 ns; that is measured before the pull back.
- **Better question for the hold:** how strong must the bond be to hold, and how far is a case from that edge. That is a proposal, not a planned run.
- One mesh, one strength step.

**Result, growth rule as written (2026-12-31): the two programs now agree.** Scratch engine with full sideways stiffness, zero position on the triangle's edges, and growth only while closed by the point's own strength, at 62.7 ns:

| | Total strength formed | Left | Largest opening at the axis |
|---|---|---|---|
| Scratch engine, corrected | 0.1311 | **44.0 %** | 30.3 nm |
| WSL A's engine 5777fa897 | 0.1311 | **44.2 %** | 30.2 nm |
| Scratch engine before this correction | 0.1335 | 62.7 % | 9.2 nm |

- **The difference between the programs is explained:** three deviations in the scratch engine, the growth rule being the last and largest one for the final step from 63 to 44 %. As expected before the run ("close to 44 %").
- **Which points gained too much:** those at the axis (0.95 instead of 0.79 of full strength in the first 0.05 R); everywhere else the maps are equal.
- **Earlier layout trials used the uncorrected growth rule.** For the slice on R/32 this moves the bond map by 0.018. Their steps (0.126, 0.054) are compared within the same program; they were not repeated.
- New bond trials use the corrected scratch engine.
