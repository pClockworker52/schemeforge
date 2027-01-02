# Plan: a sphere with shells (draft, 2026-12-30, not frozen)

Asked for by Peter: "Draft the plan for the sphere with shells meanwhile". `kind = check`, no hunch. Assumed strength law with heat, 600 m/s, head-on, R = 10 µm. Nothing here has run yet; numbers marked "from §84" are computed by the modeller from committed rows.

![layouts](opencourant/sphere_shells_layout.png)

## In plain words

- **On the slice** layers that follow the cylinder's surface halved the error (`particle-layout-trials-2026-12-30.md`). The sphere is what we need for several particles.
- **Question:** do shells bring the stretch of the sphere's surface close enough to the 2D reference that the bond map settles?
- **How:** first the cheap test on R/16 without a bond, then R/32 without a bond, only then with a bond.

## 1. Why the sphere's surface is the right place

The bond uses the smaller stretch of the two surfaces. From §84 (no bond, area stretch at the rebound, up to 0.9 R):

| | R/16 | R/32 |
|---|---|---|
| Stretch of the sphere's surface against the 2D reference | 0.183 | 0.108 |
| Stretch of the block's surface against the 2D reference | 0.311 | 0.172 |
| **Strength map that follows from it (5 to 15 %) against the 2D reference** | **0.281** | **0.192** |
| the same if only the sphere's surface were right | 0.000 | 0.000 |

- **The sphere's surface stretches less than the block's everywhere up to 0.9 R,** in the 2D reference and in the particle runs. So the block's error does not enter the place of the bond at all.
- **Today's sphere has an uneven surface layer:** the packing scatters by 8 % on R/16, 9 % on R/32 and R/64. It does not improve with the mesh. With shells: 0.7, 0.4 and 0.3 %.

## 2. The new layout (built, geometry checked, not run)

| Part | Layout |
|---|---|
| Sphere, outer 0.125 R | shells one spacing thick (2 on R/16, 4 on R/32). Each shell: rings about the vertical axis, every particle the same share of the area. All shells use the same directions |
| Sphere, inside | today's net, for the smaller radius |
| Block | fine to 1.2 R sideways (both directions) and 0.6 R deep, then in steps of 2^(1/3) to twice the size; surface correction F2 stays on |

- The grading sits only in the block: the sphere has about 3 % of the particles.
- **Weak point:** the four particles at the lowest point are packed 7 % looser.

| | Particles, today | new | Memory | Time to 30 ns, WSL A alone (estimate) |
|---|---|---|---|---|
| R/16 | 155,000 | 52,000 | under 1 GB | 0.2 h |
| R/32 | 1,240,000 | 386,000 | 4 to 6 GB | 2.5 h (today 7.9 h) |
| R/64, four times coarser far away | does not fit | 1,450,000 | 16 to 23 GB | 18 h; tight on 23 GB, four times coarser is untested |

## 3. Steps

| Step | Where | Runs (600 m/s, to 30 ns) | Time |
|---|---|---|---|
| **A** no bond, R/16 | here, scratch build | A1 today's sphere on the graded block; A2 shells; A3 shells with the weak spring (1.25) | about 1 h each |
| **B** no bond, R/32 | WSL A, frozen spec | shells with spring 5 and 1.25 | about 2.5 h each |
| **C** with a bond, 5 to 15 % | WSL A, own spec | R/16 and R/32, both springs; R/64 only if it fits | to be planned after B |

**Quantity in A and B:** the strength map that follows from the smaller stretch at the own rebound, against the 2D reference (axisymmetric quads R/256, §84), up to 0.9 R, weighted with area. Beside it the sphere's stretch itself.

## 4. When to go on

| After | Go on if | Else |
|---|---|---|
| A1 | the sphere's stretch is within 0.03 of §84's R/16 run | the grading changes the sphere; uniform block for A2 and A3 (about 3 h each) |
| **A2** | map at most **0.19** on R/16 (today 0.281, a third less) | shells do not carry over to the sphere; look at the steady shortfall (section 5) first |
| R/64 slice with shells (running) | last mesh step below 0.10 | B waits; Peter decides |
| **B** | map at most **0.10** on R/32 (today 0.192) and spring step at most 0.10 | no bond on the sphere yet |

## 5. What speaks against it

- **On R/32 the sphere's surface is not uneven but steadily too low** (mean -10 %). Shells cure the unevenness. On the slice with shells a shortfall of about 5 % stayed on both meshes, cause open. A map error of 0.10 needs the stretch right to about 5 to 6 %, so this alone can decide B.
- **The spring:** on today's R/16 sphere the weak spring lowers the surface stretch further (0.235 against 0.183 off). A3 shows whether that stays.
- The shells were chosen after seeing the slice's results; the sphere is a new test of them.
- Without a bond the reference is independent. With a bond there is none; C can only show that meshes agree.
- The hold on R/32 is unexplained (20 % against 67 % left), so C can ask for the place and not for the hold until that is solved.
- Body-fitted particle layers are a known technique.

## 6. Modeller's guesses

| | |
|---|---|
| A1 within 0.03 | 85 % |
| A2 map | 0.17 (0.12 to 0.24); at most 0.19: 60 % |
| B map | 0.10 (0.06 to 0.16); at most 0.10: 45 % |

## 7. Step A: go-ahead and preparation (2026-12-30)

- **Peter: "Yes, run step A when the hold test is done".** Steps B and C stay open.
- **Builder checked:** with today's sphere and a uniform block it gives §84's R/16 deck again (154,797 particles at the same places, the same surface to 3·10⁻¹² R, the same masses and kernel sizes).
- **Decks:** A1 49,899 particles, A2 and A3 50,122.
- **Change to section 3:** the runs end at 24 ns instead of 30. Everything judged is read at the rebound (about 21 ns).
- **Reading fixed before the runs** (`sphY.py` in the scratch build): own rebound from the sphere's momentum, nearest frame (frames every 1/3 ns), the sphere's stretch from the outlines along the axis and at 45 degrees as in section 1, the block's from u and its height. For §84's runs it returns section 1's numbers.
- For comparison with A3: §84's weak spring on R/16 has a strength map 0.427 off.
- **Hold (22:42 UTC):** the test before step A explains only a third of the difference (scratch engine corrected 63 %, WSL A's engine 44 %, before 73 %). C still asks for the place only. Step A has no bond and is not affected.

## 8. Step A: result (2026-12-31)

`kind = trial`, scratch build, no committed rows: nothing here is judged. State at the rebound (animation frame 21.33 ns).

| R/16, no bond, 600 m/s | Rebound, ns | Map off the 2D mesh | of it inside 0.6 R | of it 0.6 to 0.9 R | Surface stretch, mean |
|---|---|---|---|---|---|
| §84, rows, uniform block | | 0.281 | 0.082 | 0.199 | -11 % |
| A1 rows, graded block | 20.82 | 0.269 | 0.080 | 0.188 | -10 % |
| **A2 shells** | 20.81 | **0.211** | 0.036 | 0.176 | -12 % |
| A3 shells, weak spring | 21.09 | 0.407 | 0.173 | 0.234 | -23 % |
| §84, rows, weak spring | | 0.427 | 0.174 | 0.253 | -22 % |
| §84 on R/32, rows | | 0.192 | 0.067 | 0.125 | -10 % |

**Against section 4:**

- **A1 met:** the sphere's stretch is 0.010 from §84's R/16 run (limit 0.03). The graded block is fine.
- **A2 missed:** 0.211 against 0.19 (guess 0.17). By the plan the steady shortfall comes first; step B is not proposed as it stands.
- **A3: shells do not help against the spring.** Spring step of the map 0.364, with rows 0.341. (Rows on R/32: 0.119, so finer particles do help.)

**What the shells do:** they more than halve the error inside 0.6 R and leave the rim as it was. The rim now holds 83 % of the error.

**The spring acts on the outermost layer** (area stretch per particle layer, A3 against A2, up to 0.9 R):

| Depth below the surface | Spring step | Mean against the 2D mesh, inside 0.6 R / rim, spring 5 |
|---|---|---|
| surface | 0.234 | +4 % / -27 % |
| 0.03 R (layer 1) | 0.173 | -5 % / -21 % |
| 0.09 R (layer 2) | 0.076 | -9 % / -22 % |
| 0.16 R (layer 3) | 0.064 | -9 % / -18 % |

- From the second layer on, the spring matters little inside 0.6 R (0.03 and 0.02). The surface value, which decides the bond, hangs on it.
- With spring 5 the surface is right inside 0.6 R while the layers below stretch 5 to 9 % too little. **So the good middle may be partly luck.** Not settled.
- At the rim all layers stretch about 20 % too little. That is not a matter of the surface alone.
- The 2D mesh itself is settled there: R/32 to R/64 at most 0.03 in every layer.

**Correction to section 7:** animation frames come every 1.333 ns, not every 1/3 ns. All runs above use the frame at 21.33 ns, up to 0.5 ns after the rebound.

![Step A](opencourant/sphere_shells_stepA.png)

### 8.1 Why the rim falls short (2026-12-31, from the same runs)

Second particle layer (0.09 R deep) against the same material line in the 2D mesh, rim = 0.6 to 0.9 R, 21.3 ns:

| | 2D mesh | Shells | Shells, weak spring |
|---|---|---|---|
| stretch around the axis | +17.8 % | +16.1 % | +16.2 % |
| stretch along the surface line | -3.1 % | -4.8 % | -3.8 % |

- **The bond reads the small remainder of two opposite effects.** At the rim the metal is pulled wide around the axis and squeezed along the surface line. An error of 1.7 points in each makes the area stretch about a fifth to a quarter too small.
- **In lengths the error is small:** rim points end 0.010 to 0.016 R too close to the axis, a sixth to a quarter of a particle spacing on R/16.
- **It builds up between about 6 and 16 ns,** while the sphere flattens, and then stays. Up to 5 ns the runs agree within 0.004 in either direction. The weak spring changes little of it at this depth.
- **Reading (inference):** the sphere as a whole flattens slightly too little on R/16. With rows the rim's part of the map error falls from 0.199 to 0.125 on R/32, so this is at least partly a matter of particle size. Shells were not run on R/32.

## 9. Proposal after the R/64 slice (2026-12-31, Peter decides)

- **New since step A:** on the slice the shells pass the last mesh step (0.054, limit 0.10), and the rim improves with every mesh (particle layout note, section 5).
- **Estimate for the R/32 sphere with shells, no bond:** map 0.12 to 0.14 off the 2D mesh (0.211 times 0.56, the slice's shells without a bond, or times 0.68, the sphere's rows). So step B's limit of 0.10 is more likely missed than met (modeller's guess: 25 % to meet it).
- **Therefore not a frozen check now, but one trial:** R/32, shells, graded block, spring 5, no bond, on the modeller's machine, about 8 h. Weak spring only if the map comes near 0.10.
- **What it decides:** map 0.14 or less with the rim improved: finer particles are the way, and the question is how fine the sphere must be. Map above 0.17: the rim needs another cure than finer particles.
- **The hold waits.** At 600 m/s the slice's hold sits at the edge (gradual strength trials note), so step C can ask for the place of the bond and not for the share left.

**Go-ahead (Peter, 2026-12-31: "Go ahead"), running since 08:03 German time.** 376,610 particles (35,826 in the sphere), 4 threads, spring 5, no bond, to 22.7 ns (the rebound is at about 21; step A ran to 24). Reading as in step A (`sphY.py`: own rebound, nearest frame), split at 0.6 R as in section 8, weighted with area. The limits are those above, written down before the run: 0.14 or less with a better rim, or above 0.17.

## 10. Result: the R/32 sphere with shells, no bond (2026-12-31)

`kind = trial`, scratch build, no committed rows: nothing here is judged. Normal end after 4.7 h on 4 threads, 2.8 GB. Rebound at 21.11 ns, frame at 21.33 ns (as in step A).

| No bond, 600 m/s, spring 5 | Map off the 2D mesh | of it inside 0.6 R | of it 0.6 to 0.9 R | Surface stretch: middle / rim |
|---|---|---|---|---|
| rows, R/16 (§84) | 0.281 | 0.082 | 0.199 | |
| shells, R/16 (A2) | 0.211 | 0.036 | 0.176 | +4 % / -27 % |
| rows, R/32 (§84) | 0.192 | 0.067 | 0.125 | -6 % / -14 % |
| **shells, R/32** | **0.167** | 0.046 | 0.121 | -5 % / -15 % |

**Against section 9: between the two limits (0.14 and 0.17), close to the upper one: unclear.** The modeller's guess of 0.12 to 0.14 was wrong. Step B's 0.10 is missed.

**The rim in detail** (area stretch of each particle layer against the 2D mesh at the same depth, mean):

| Depth | R/16: middle / rim | R/32: middle / rim |
|---|---|---|
| surface | +4 % / -27 % | -5 % / -15 % |
| 0.03 R (R/32: mean of 0.016 and 0.047) | -5 % / -21 % | -6 % / -6 % |
| 0.09 R (R/32: mean of 0.078 and 0.109) | -9 % / -22 % | -4 % / -4 % |
| 0.16 R (R/32: 0.141) | -9 % / -18 % | -3 % / -4 % |

- **Below the surface the finer mesh works:** the rim's shortfall falls from about 20 % to 4 to 6 %. A map read 0.09 R deep would be 0.048 off (R/16: 0.143). That is a diagnosis; the bond reads the surface.
- **On the surface the rim's shortfall about halves,** and what is left sits at the very edge: 0.8 to 0.9 R holds 0.089 of the 0.167.
- **The middle was right on R/16 partly by luck,** as section 8 suspected. Now it lies 5 % low at the surface and 3 to 6 % low below it. The slice with shells shows the same: about 5 % low inside 0.75 R on R/16 and on R/32 (particle layout note, section 4). Cause open.
- **The map enlarges stretch errors:** at 12 % stretch the strength runs from 5 to 15 %, so 5 % less stretch is about 9 % less strength.
- **Shells against rows on R/32: a small gain** (0.167 against 0.192). On R/16 it was larger.
- **Steps between the meshes:** R/16 to R/32 0.193 with shells, 0.219 with rows. So the sphere's map is not settled either.

**What follows (modeller's judgement):** finer particles help the rim, but nothing yet shows that they help the 5 % in the middle. If the rim halves again and the middle stays, an R/64 sphere would be about 0.11 to 0.13 off, still above 0.10. The R/64 slice with shells and without a bond (not run so far) shows for about 9 h whether the 5 % goes away; an R/64 sphere needs four-times coarser far particles (not tested) and about a day. Peter decides. The weak spring is not run now, because the map did not come near 0.10.

![shells on R/32](opencourant/sphere_shells_r32.png)

## 11. Coarser particles far from the contact: test on R/16, reading fixed before the run (2026-12-31)

- **Peter: "Go ahead, run the R/16 test."** (WSL A is off for 15 to 17 h, so everything runs on the modeller's machine.)
- **Layout changed against the slice's grading.** There each direction coarsens on its own. At four times this gives flat cells that lose their neighbours: the kernel is round and its size follows the cell's volume. So now **nested boxes of cube-shaped cells**: size s to 1.25 R sideways and 0.625 R deep, 2 s to 2 R and 1.5 R, 4 s to 3.5 R and 3 R. The block's contact surface covers the fine box only.
- **Size:** R/16 13,032 particles (A2 50,122), R/64 about 0.83 million. The sphere, its surface and the block's particles in the fine box are exactly those of A2 (checked).
- **Reading:** as in step A, against A2. **Pass:** the sphere's stretch and the bond map each at most 0.03 from A2 (the limit A1 had).
- **If it passes,** the same comparison on R/32 against section 10's run (about 0.1 million particles) before any R/64 sphere.

![layout](opencourant/sphere_layout_nested.png)

### 11.1 Result on R/16 (2026-12-31): passed

| Against A2 (limit 0.03 each) | |
|---|---|
| sphere's stretch | **0.013** |
| bond map | **0.017** |
| rebound | 20.56 instead of 20.81 ns |

- Map off the 2D mesh 0.223 (A2 0.211), so the coarser block costs about 0.01. 425 s on 4 threads; A2 took 2586 s on 2.
- **Then** the same on R/32 (104,146 particles) against section 10's run, same limits (0.03 each): section 11.2.

### 11.2 Result on R/32 (2026-12-31): passed

| Against section 10's run (limit 0.03 each) | |
|---|---|
| sphere's stretch | **0.008** |
| bond map | **0.015** |
| rebound | 20.99 instead of 21.11 ns |

- 104,146 particles instead of 376,610; 7071 s instead of 17,048 s, both on 4 threads. My 1.3 h was too low: it took 2.0 h.
- Map off the 2D mesh 0.155 (section 10: 0.167; inside 0.6 R 0.040, outside 0.115). On R/16 the nested boxes read 0.012 higher, here 0.012 lower, so this is the size of the layout's effect and no gain.
- Step R/16 to R/32 with nested boxes 0.198 (graded block 0.193): the sphere's map is not settled, as section 10 said.
- `kind = trial`, scratch build, no committed rows.

## 12. The R/64 sphere: reading fixed before the run (2026-12-31), start is Peter's decision

- **Setup:** shells, nested boxes, spring 5, no bond, 600 m/s, to 23 ns. 833,300 particles (286,740 in the sphere); the deck builds, nothing has run.
- **Cost:** about 30 h on the modeller's machine, not the 20 h said before. R/16 to R/32 took 16.6 times as long with this layout. Memory estimated at 6 to 7 GB.
- **Read as in section 10** (`sphY.py`: own rebound, nearest frame, area weights):

| Map off the 2D mesh | Meaning |
|---|---|
| at most 0.10 | **reaches the goal:** without a bond the sphere's surface stretch is good enough on R/64 for the map |
| 0.10 to 0.13 | **better, goal missed:** finer particles help, but the rim needs something else as well |
| above 0.13 | **hardly better** than R/32 (0.155): finer particles are not the way for the rim |

- **Also reported:** step R/32 to R/64 (R/16 to R/32: 0.198; limit 0.10 as on the slice), middle and rim apart, and the depth profile of section 10. The map can pass while the step fails; then the sphere is right but not shown to be settled.
- **Expectation:** 0.08 to 0.11, about even odds for 0.10 or less.
- **What it does not show:** nothing about the bond or the hold, and nothing about the spring's effect with shells.

**Go-ahead (Peter, 2026-12-31: "Go ahead, start the R/64 sphere on your machine"), running since 21:37 German time** on 4 threads. The engine refuses to continue a run with this contact after a break, so an interruption means starting from zero; second choice is WSL A (estimate 11 to 15 h on 24 threads, from §84's R/32).

**First try lost, second running (2027-01-01).** The modeller's machine was reset at about 02:45 German time; the run was at 4.1 ns (18 %), nothing could be resumed. Started again from zero at 02:51, same deck and engine. New: the whole running program is saved to disk every 30 minutes (CRIU 4.1.1, built from source; 3 s per save) and can go on from there after a reset, although the engine itself cannot restart with this contact. Tested on R/16: killed and resumed twice, once after it had run on for a while after the save. Compared up to 12 ns (stopped there to free the cores): every number in the output equals the uninterrupted run exactly, all frames agree except 8 bytes in the file head.

**Second reset, run resumed (2027-01-02).** The machine was reset again at about 01:08 German time, at 17.1 ns (74 %). Resumed at 01:16 from the 01:00 save. The output values rewritten after the save (`tl_diag.csv`, up to the last line before the reset) are identical to those from before the reset.

## 13. Result: the R/64 sphere (2027-01-02): missed as fixed, but the reading was at fault; read like the reference the goal is reached

`kind = trial`, scratch build, no committed rows: nothing here is judged. Normal end, 28,945 cycles, about 30 h on 4 threads including the resumed part. Rebound at 21.11 ns, frame at 21.33 ns.

### 13.1 Read as fixed in section 12

| No bond, 600 m/s, spring 5, nested boxes | R/16 | R/32 | **R/64** |
|---|---|---|---|
| Map off the 2D mesh | 0.223 | 0.155 | **0.119** |
| Step from the coarser mesh, map (limit 0.10) | | 0.198 | **0.088** |

By section 12's table: 0.10 to 0.13, **better, goal missed**. The expectation there was 0.08 to 0.11.

### 13.2 The reading itself is at fault (found after the result)

- **What it does:** `sphY.py` lays one smooth curve (polynomial, 10 terms) through the whole lower half of the ball and takes the stretch from it. The 2D reference is read directly: lengths along the surface, bin by bin.
- **Test:** the 2D reference read with the ball's curve moves by **0.169** against itself. With 12, 16 and 20 terms it moves by 0.167, 0.113 and 0.087. So the curve alone can make an error larger than the one it was meant to measure. It produces a dip near 0.45 R, a bump near 0.7 R and a drop at the edge, which is what the R/64 ball showed.
- **New reading (`direct2.py`):** the reference's own recipe, with positions smoothed only over 1 to 2 particle spacings.

| Read like the reference | R/16 | R/32 | **R/64** |
|---|---|---|---|
| Map off the 2D mesh | 0.163 | 0.147 | **0.083** |
| of it 0.6 to 0.9 R | 0.133 | 0.117 | **0.061** |
| Surface stretch, middle / rim (mean) | +2.9 % / -29.7 % | -3.4 % / -17.6 % | **-2.5 % / -6.4 %** |
| Total strength against the 2D mesh | -10.0 % | -14.7 % | **-8.3 %** |
| Step from the coarser mesh, map (limit 0.10) | | 0.193 | **0.077** |
| 2D finite elements on the same mesh, same recipe | 0.154 | 0.050 | 0.037 |

- **The goal of 0.10 is reached without a bond, 0.083.** How sure: three smoothing widths give 0.083 to 0.085, the facet areas (what the bond itself reads) 0.075.
- **Caution:** this reading was chosen after the result was seen, and it is the kinder one. The reason for it is the test on the reference, not the number. The verdict as fixed in section 12 is not changed.
- **What is left** sits in the last bin (0.85 to 0.90 R): 6.4 % stretch instead of 8.0 %. The total strength still rises by 7 to 8 % in the last step, so it is not at rest.
- **The middle** is 2.5 % low, as on the R/64 slice (-2.5 %). The "4 to 5 % that does not move" of section 10 was partly the curve.
- **Earlier numbers read with the curve:** the sphere maps of sections 7 to 11. R/32 hardly changes (0.155 to 0.147), R/16 more (0.223 to 0.163). Comparisons of two particle layouts read the same way stay usable; statements about details of the profile, and the depth profile of section 10, should not be relied on until read again. Bond runs are not touched, since the engine reads facet areas.

![shells on R/64](opencourant/sphere_shells_r64.png)

The assessment of particles against finite elements that Peter asked for: [sph-vs-fe-assessment-2027-01-02.md](sph-vs-fe-assessment-2027-01-02.md).
