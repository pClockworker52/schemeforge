# Gradual strength check, 2026-12-30: does a bond whose strength grows with the stretch settle, and does it free the sphere from the spring? (frozen)

Status: **Frozen 2026-12-30 (Peter: "Freeze and write prompt"), as drafted in 3858814.** At the freeze nothing with a gradual strength had been run on R/64; all scratch runs were finished and are listed in section 7. Stage C (sphere) is frozen in its rule but starts only on Peter's word. `kind = check`. No hunch, no budget slot. Asked for by Peter, 2026-12-30: "Drop the 16-hour run and draft the gradual-strength check". Follows the bond place limits check (§88) and the stop of the sphere bond check after stage A.

**Second version, 2026-12-30:** the weak spring moves the map on the R/32 slice by 0.14 (trial, limit 0.10), so the first version would have ended as "spring open" before R/64. Peter, asked for a way on: "Test spring on R/64". The spring is now judged on R/64. **This loosens a rule after its failure was seen.** The limit 0.10 stays.

## In plain words

- **Where we stand:** until now a spot bonds fully or not at all, with the border at 10 % stretch. Beside the bond lies a wide zone that is stretched almost evenly, on the sphere by almost exactly 10 %. A tiny change then switches the whole zone on or off. On the sphere the numerical spring alone does that.
- **Idea:** no border. **The bond's strength grows with the stretch,** from nothing at 5 % to full at 15 %. A small change in the stretch then changes the strength a little, not all at once.
- **Question 1 (slice):** does the strength map settle on the two finest meshes, and does the spring lose its influence on the finest one?
- **Question 2 (sphere, only if 1 is a yes and Peter agrees):** does the spring lose its influence on R/32, and is the bond where the 2D mesh puts it?
- **What it cannot do:** say which numbers are right for aluminium. 5 % and 15 % are assumed.

## 1. The rule

Share of full strength of a point: **φ = (Y − 0.05) / (0.15 − 0.05), at least 0 and at most 1.** Y = 1 − A₀/A, the smaller of the two surfaces, as before.

| Item | Setting | Status |
|---|---|---|
| Start and end of the growth | `bond.Yp` 0.05, `bond.Yf` 0.15 | **`bond.Yf` is a new key** |
| Growth | φ is the largest value reached **while the bond is closed** (opening at most σ_B/k, the elastic part). It never falls | new |
| Last moment | after `bond.t_off` (slice 31.17 ns, sphere 21.08 ns) no new bond **and no further growth** | existing key, wider meaning |
| Pull a point can carry | φ × full strength | as the old rule with φ |
| Toughness length | slice 63 nm, sphere 500 nm. A half-strong point also takes half the energy | as §88 and the sphere check |
| Rest | 600 m/s, assumed strength law, heat H1, no friction, spring α 5 | unchanged |

**Why 5 to 15 %:** centred on the 10 % used so far, and wide compared with what the mesh and the spring do to the stretch (0.01 to 0.03). **0 to 20 % is run as a comparison and not judged:** it is steadier almost by construction, because there nearly everything that touches bonds a little. The numbers are fixed now and are not changed after a result.

## 2. Runs

| Stage | Runs | Time (WSL A) |
|---|---|---|
| Engine and rungs | section 3 | half a day |
| **A** slice | 5 to 15 % on R/16 and R/32 to 100 ns; on R/32 with α 1.25 to 32 ns (reported); 0 to 20 % on R/16 and R/32 to 32 ns (reported) | about 2 h |
| **B1** slice, **decides** | **5 to 15 % on R/64 with α 5 and with α 1.25, both to 32 ns,** side by side | about 2.5 h |
| **B2** slice, only after "strength settles" | 5 to 15 % on R/64, α 5, to 100 ns (does it hold?); beside it 0 to 20 % to 32 ns (reported) | about 6.5 h |
| **Stop. Peter decides on C.** | | |
| **C** sphere | 5 to 15 % on R/16 and R/32, each with α 5 and α 1.25, to 22 ns | about 13 h (two runs of 5.5 h on R/32, one after the other) |

Times scaled from §87 (R/64 to 100 ns: 6.4 h), §88 (R/64 to 32 ns: 2.25 h) and §84 (R/32 to 30 ns: 7.4 to 7.9 h).
**Stop and ask Peter** before B1 if a run is invalid or if there is "no pattern" on R/32 (section 5). After B1 the class is final; any class but "strength settles" ends the check there. B2 starts afresh, so its first 32 ns must repeat B1's map (at most 0.02).
**Stage C asks only for the place.** Whether the sphere's bond holds needs 60 ns (16 h on R/32) and gets its own decision.

## 3. Rungs (all must pass; a failure stops the work)

| Rung | Test | Limit |
|---|---|---|
| G1 neutral | without `bond.Yf`: §88's R/16 run at 0.100 | same map, energy balance to 10⁻⁶ |
| G2 sharp | growth from 0.100 to 0.1001 against `bond.full` at 0.100, R/16 | maps differ by at most 0.02 |
| G3 law | two pressed blocks stretched together at a known rate, then pulled apart | φ and the pull within 2 % of the formula; no growth once open; none after `bond.t_off`; φ never falls |
| G4 second build | R/16, 5 to 15 %, against the modeller's map (section 7) | at most 0.05 |
| G5 time step | R/16, 5 to 15 %, half the time step | at most 0.05 |
| G6 the rule | `scripts/gradual_strength_rule.py`, planted classes | all right without scatter |
| G7 (before C) | the sphere's strength map from the 2D mesh without a bond, R/128 against R/256 | at most 0.05; committed before any run of stage C |

WSL A writes its own code. The modeller's scratch build is not a template, but G4 compares the two.

## 4. Quantities

- **`form`:** φ reached by `bond.t_off`, mean per bin of 0.05 R of the block's original coordinate. **`touch`** as in §88. **`left`:** φ times the undamaged share, at 100 ns. On the sphere rings instead of bins, weighted with their area.
- **Difference of two maps:** Σ|a − b| / Σb, b the finer mesh (on the sphere: the reference). The change of the **total** strength is never larger than this.
- **2D map for the sphere (G7):** φ from the largest smaller-of-both stretch while touching, up to 21.08 ns, on A256-600.
- **Validity** as in §88; sphere as in the sphere check, with its count of lost points.

## 5. Rule (`scripts/gradual_strength_rule.py`)

**Slice** (first that applies):

| Class | Rule |
|---|---|
| invalid | a run fails validity |
| **spring open** | α 1.25 moves the map **on R/64** by more than 0.10 |
| **no pattern** | the mean φ over the contact is below 0.2 or above 0.8 on any mesh, or the inner half of the contact is less than 0.2 stronger than the outer half on R/32 or R/64 |
| **strength settles** | step R/32 to R/64 at most **0.10** and at most 0.8 × the step before |
| **strength open** | anything else |

"No pattern" keeps the rule honest: a map that is the same everywhere would settle easily and say nothing about where a bond forms.
**In lengths:** if R/16 and R/32 repeat the trials, the flat zone on R/64 must lie between 6.9 and 9.5 % stretch. In §88's runs it lies at 8.4 to 9.1 %.

**Hold, second reading (slice, after B2):** "holds alike" if R/32 and R/64 keep at least half of their strength at 100 ns and the maps of what is left settle too; "tears alike" if both keep less than a tenth; else "outcome open". Same code as §87.

**Sphere** (first that applies):

| Class | Rule |
|---|---|
| invalid | a run fails validity |
| **spring open** | α 1.25 moves the map **on R/32** by more than 0.10 |
| **place agrees** | difference to the 2D map on R/32 at most 0.10 and at most 0.8 × that on R/16 |
| **place close** | at most 0.20 |
| **place off** | anything else |

The spring is judged on R/32, not on R/16 as in the sphere check: **on R/16 the trial already fails (0.27),** and §84.12 showed that its effect falls strongly towards R/32. This is looser than the frozen sphere rule, and it is chosen knowing the trial.
**The slice's spring result does not carry over:** the slice is judged on R/64, the sphere has no R/64.

## 6. Outcome (Peter decides)

| Slice | Sphere | Reading | Next |
|---|---|---|---|
| **settles** | not run yet | a local bond that settles on the slice without a lucky limit, **but only from R/64 on** | B2; then Peter: stage C, or finer particles near the contact first |
| settles | **agrees** | place and strength of the bond on a real sphere, twice confirmed. **Not a converged bond:** two useful meshes | does it hold (60 ns)? then several particles |
| settles | **close** | roughly right, known error on R/32 | tables to Peter |
| settles | **spring open** or **off** | the stretch itself is not good enough on R/32 | finer particles only near the contact |
| **open** | not run | a softer border does not cure it: the stretch does not settle well enough | finer meshes near the contact, or another trigger than the stretch |
| **spring open** | not run | even R/64 does not free the bond from the spring | finer particles only near the contact, or another way to stabilise them |
| no pattern, invalid | not run | | tables to Peter |

Sections 87 and 88 and the class of the sphere check are not rewritten.

## 7. Tried before this draft

Modeller's scratch build, no committed rows; note `gradual-strength-trials-2026-12-29.md`.

| Slice, 32 ns | R/8 to R/16 | R/16 to R/32 | R/64 |
|---|---|---|---|
| sharp at 10 % | 0.42 | 0.071 | 0.075 (§88) |
| 8 to 12 % | 0.58 | 0.097 | not run |
| **5 to 15 %** | 0.49 | **0.288** | **not run** |
| 0 to 20 % | 0.33 | 0.211 | not run |

- **From R/16 to R/32 the gradual strength does worse than the sharp limit.** The hope rests on the step after that.
- **Estimate for R/64** from §88's stretch maps: the last step would be **0.08 to 0.09 for 5 to 15 %** and 0.07 for 0 to 20 %; total strength +0 to +3 %. The same method gives 0.28 to 0.32 and 0.22 to 0.24 for R/16 to R/32, where the runs gave 0.288 and 0.211. So it is usable, and **it lies close to the limit of 0.10.**
- **Sphere, R/16, 5 to 15 %:** the weak spring moves the map by 0.268 (sharp limit: 0.505).
- **Sphere, R/32, estimated from §84's outlines without a bond:** the spring moves the map by about 0.12, by scaling the R/16 run about 0.07. Again close to the limit.
- **Reference for G4,** R/16, 5 to 15 %, φ per bin from 0 to 0.55 R: 0.608, 0.950, 1.000, 0.947, 0.929, 0.834, 0.725, 0.627, 0.476, 0.237, 0.046; beyond that below 0.001.
- **Slice, weak spring, 5 to 15 % (read 2026-12-30):** R/16 0.19, **R/32 0.14**; sharp limit on R/32 0.060. §88's stretch maps would have given 0.15 to 0.16. For R/64 a rough guess of 0.07 to 0.10.
- **Sphere, R/32, with the slice's trend instead of the estimates above:** about 0.20.
- **Hold, 5 to 15 % on R/32 to 100 ns:** holds, **69 % of the strength left** (62 ns: 73 %). After 32 ns the strength formed grows by 1 % more (the trial had no `bond.t_off`). The outer part loses more than half, the middle about a tenth.
- **Read before this version:** all trials above. Nothing gradual has been run on R/64.

## 8. Self-attack

- **The spring rule was moved to R/64 after R/32 had failed.** Reason: a class about the two finest meshes should judge the spring on the finest. But it is hindsight, and "settles" is worth less for it: on R/32, the finest mesh a sphere can have today, the bond is not free of the spring.
- **The class can be won by width alone.** The wider the growth, the smaller every step. That is why 5 to 15 % decides, 0 to 20 % is only reported, and "no pattern" exists. It does not remove the point.
- **Two assumed numbers instead of one.** The sharp limit had one.
- **Even a clear "settles" is a small gain over the sharp limit on the slice** (0.075 there). The gain is that the step falls, and that no zone sits on a border.
- **The estimate and the limit are close together** (0.08 to 0.09 against 0.10). A yes or no by a hair is likely.
- **Physically** a strength that grows with the stretch is easier to defend than a jump: only the share of fresh metal between the oxide pieces can bond. The straight line and its two ends are still guesses. The literature check is due before any comparison with experiments.
- **The 2D map has no bond.** A bond lowers the stretch beside itself, so a perfect particle code could still differ from it, now more visibly than with a sharp limit.
- **On R/32 the sphere's stretch is about 25 % off at its worst** (§84.12). φ passes that error on directly.

## 9. Reported, not judged

The 0 to 20 % runs with the same class; stretch of both surfaces per bin; the class a sharp limit at 10 % gets from §88; when φ reaches its final value per bin; pull over time; total strength per mesh; the sphere's patch by direction; time and memory.

## 10. Prediction (modeller)

Second version, after the spring trial. The first gave "spring open" on the slice 0.05 and was wrong; §88's maps would have shown it.

| Slice | Probability |
|---|---|
| **strength settles** | **0.37** |
| strength open | 0.23 |
| **spring open** | **0.33** |
| no pattern / invalid | 0.02 / 0.05 |

Expected spring step on R/64: 0.07 to 0.11. Last mesh step below that of the sharp limit (0.075): 0.3. If it settles, "holds alike": 0.6.

| Sphere, if run | Probability |
|---|---|
| place agrees | 0.08 |
| place close | 0.18 |
| place off | 0.11 |
| **spring open** | **0.60** |
| invalid | 0.03 |

## 11. Facts and relatives

- **Closest relatives:** the rule used before §87, φ = (Y − Y′)/(1 − Y′), where strength also grew with the stretch but reached full only at infinite stretch; §87 and §88 (sharp limit). New: a finite end of the growth and a test on three meshes. A variant of a known bonding law, not a new one.
- Blind rules hold; CS-20c stays sealed.

## 12. Who computes

WSL A, after the freeze: design note, engine key, G1 to G6, stage A, validity rows before its maps are read, B1, validity rows before its maps are read, class, B2 if it settles, reported items, write-up as §90 (§89 is the sphere bond check, closed after stage A). Then stop. Stage C only on Peter's word.

## Result (2026-12-30, §90; class recomputed by the modeller from `gradual_strength_map.csv`: same)

- **Class: "strength open", by 0.006.** Step R/32 to R/64 **0.106** (limit 0.10). Everything else is met: 0.38 of the step before (at most 0.8), weak spring on R/64 **0.067** (0.10), mean strength 0.39 / 0.48 / 0.50, inner minus outer half 0.60 / 0.61. All 11 runs valid, G1 to G6 passed. A miss is a miss; the limit is not moved.
- **What is steady is the total, not the map.** Total strength 7.25 / 9.18 / 9.56 (+27 %, **+4 %**); the weak spring changes it by 1 to 2 %. The map of 0.05 R bins still moves by about a tenth, half of it up and down inside 0.5 R.
- **Read after the class, judges nothing:** averaged over 0.15 R (1.5 µm) the last step is 0.063 and the spring step 0.040. With 0.15 R as the resolution from the start it would have passed; choosing that now would be hindsight.
- **Read after the class, against the result:** comparing the two weak-spring runs with each other, the step R/32 to R/64 is **0.240**, not 0.106. So the small step belongs to the normal spring; with the weak one R/32 is still far off. R/64 itself depends little on the spring.
- **Hold: R/32 keeps 20 % at 100 ns, the modeller's trial had 69 %.** Not explained in §90. See the trials note.
- **Prediction:** "strength open" had 0.23, "settles" 0.37, "spring open" 0.33. Last step expected at 0.08 to 0.09, was 0.106: too optimistic, because the estimate came from stretch maps of a sharp limit and missed the up and down inside 0.5 R. Spring step expected at 0.07 to 0.11, was 0.067.
- **Outcome row "open":** finer meshes near the contact, or another trigger than the stretch. Peter decides. No B2, no sphere.
- **Not shown:** that a finer mesh brings the step below 0.10; the hold on R/64; the sphere; anything about real aluminium.
