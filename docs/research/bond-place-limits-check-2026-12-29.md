# Bond place limits check, 2026-12-29: does the bonded place still settle when the stretch limit is a little lower or higher? (frozen)

Status: **Frozen 2026-12-29 (Peter: "Freeze it and write the prompt for WSL A"), as drafted in 975d67e.** At the freeze nothing had been run on R/64 at another limit. Two further scratch runs on R/32 (Y′ 0.074 and 0.110) were under way and unread. `kind = check`. No hunch, no budget slot. Asked for by Peter, 2026-12-29: "Draft it". Follows the bond place check (§87).

## In plain words

- **Where we stand (§87):** a spot bonds once both surfaces are stretched by more than 9.1 %. With that limit the same places bond on the two finest meshes.
- **The doubt:** on the finest mesh a wide zone beside the bonded patch is stretched by 8.7 to 9.0 %, just below the limit. Perhaps the result only came out because the limit happened to fall there.
- **Question:** take a limit of **8.5 %** and one of **10 %**. Do the same places still bond on the two finest meshes?
- **What it cannot do:** say which limit is right for aluminium, or whether the bond holds in the end. The runs stop at 32 ns, before the rebound.

## 1. What is run

Rule S of the bond place check, unchanged: decks of §87 with **one line changed,** `bond.Yp`. 600 m/s, heat H1, assumed strength law, full strength (φ 1), no friction, no new bonds after 31.17 ns. **Engine e693ed270, no new code.** End **32 ns:** the bonded place is final then (§87: S on R/32 to 32 and to 100 ns gives the same patch).

| Step | Runs | Time |
|---|---|---|
| **A** | Y′ 0.085 and 0.100 on R/16, on R/32, and on R/32 at spring α 1.25 (6 runs) | about 1 h |
| **B** | Y′ 0.085 and 0.100 on **R/64,** side by side | about 2 h (§87: 6.5 h for 100 ns) |

**Why these two limits:** 0.085 lies below the whole flat zone of R/64 at 0.45 to 0.65 R (largest stretch before bonding, median per bin: 0.087 to 0.090), so the patch should jump outwards there unless the zone moves by more than it does on R/32 (section 7). 0.100 lies clearly above the zone. **The two limits test opposite sides of it.**
**The limits are fixed now** and not chosen from the runs. No further limit is added after a result.
**Stop and ask Peter** before step B if a run is invalid, if α 1.25 moves a patch by more than 0.10, or if less than 0.2 or more than 0.8 of the contact bonds on R/32.

## 2. Rungs

No new engine, so §87's rungs D1 to D7 hold. Two are new:

| Rung | Test | Limit |
|---|---|---|
| E1 the rule | `scripts/bond_place_limits_rule.py`, planted classes | all right without scatter |
| E2 decks | each deck against §87's deck of the same mesh and α | only `bond.Yp`, the end time and the run name differ |

## 3. Quantities

As in the bond place check: bins of 0.05 R, `touch` and `form` up to 31.17 ns, step of the patch R/32 to R/64 = Σ|`form`₃₂ − `form`₆₄| / Σ`form`₆₄.
**Validity:** as there, with the 32 ns end: normal end, mass, speed limit, zigzag ≤ 0.05 spacings, energy balance with the bond 0.98 to 1.02.

## 4. Rule

**Each limit alone** (first that applies): invalid; **spring open** (α 1.25 moves the patch on R/32 by more than 0.10); **no part patch** (less than 0.2 or more than 0.8 of the contact bonds on R/32 or R/64); **place stays** (step R/32 to R/64 at most **0.10**); else **place moves.**

**In lengths,** if R/32 repeats the trials of section 7: the patch on R/64 must end between 0.44 and 0.54 R at 0.085, and between 0.41 and 0.50 R at 0.100.

| Class of the check | Rule |
|---|---|
| **firm** | place stays at both limits |
| **firm above only** / **firm below only** | place stays at 0.100 only / at 0.085 only |
| **fragile** | at neither |
| spring open, invalid | if either limit is |

**Changed against §87's rule, and why:** there the step also had to be at most 0.8 × the step before. That condition is **reported, not judged** here. The patch on R/16 has the same length at 0.085, 0.091 and 0.100 (its bins hold few points), so the step before is partly chance. At 0.100 it is only 0.071 in the trials; the old condition would then ask for 0.057 instead of 0.10. This makes "firm" easier to reach, and the modeller knew the R/16 and R/32 trials when choosing it. The class by the old rule is given next to it.

**Windows tested:** see the script; all planted classes right without scatter, 99 % or more with every edge shifted by 0.005 R at random.

## 5. Outcome (Peter decides)

| Class | Reading | Next |
|---|---|---|
| **firm** | the place settles for limits from 0.085 to 0.100, not only at 0.091 | S goes to the sphere (own spec); before any comparison with experiments: the strength literature |
| **firm above only** | §87 holds, but only from about 0.091 upwards | Peter decides: sphere with a limit of 0.100, or first a strength that grows gradually with the stretch |
| **firm below only** | the limit of 0.100 cuts where the meshes differ | tables to Peter |
| **fragile** | §87's result hung on where the limit fell | a gradual limit; else the alternatives named in the bond place check (energy at the contact edge; stretch and pressure together). No sphere before that |

§87's class is not rewritten in any case.

## 6. Reported, not judged

- Patch length against the limit on each mesh, with §87's 0.091 in the middle.
- **Stretch of both surfaces** at 31.17 ns per bin: does the flat zone stay at 8.7 to 9.0 %, or does it move with the limit? On R/32 it hardly moves (section 7).
- WSL A's estimate for 0.085 (step 0.272, patch about 0.66 R) against the run.
- Time of bonding per bin; class by the old rule (with the condition 0.8 ×).

## 7. Tried before this draft

Modeller's scratch build, 2026-12-29, to 32 ns, no committed rows. Bonded half-width in R:

| Y′ | R/16 | R/32 | Step R/16 to R/32 | R/64 |
|---|---|---|---|---|
| 0.078 | 0.475 | 0.488 | 0.028 | not run |
| 0.085 | 0.421 | 0.485 | 0.130 | **not run** |
| 0.091 | 0.421 | 0.485 | 0.130 | 0.455 (§87) |
| 0.100 | 0.421 | 0.454 | 0.071 | **not run** |

- On these meshes the patch hardly depends on the limit. The estimate from finished runs gave 0.58 to 0.73 R near 0.078 on R/32; the run gave 0.49 R.
- **No run on R/64 at another limit exists,** and none is made before the freeze.
- **Why the limit lies so close to the stretch beside the patch** (added at Peter's question, before the freeze; same trials, R/32 at 32 ns; stretch of the particle's surface in %, median per 0.05 R of the current distance from the middle):

  | | 0.02 | 0.22 | 0.42 | 0.47 | 0.52 | 0.57 | 0.62 | 0.67 | 0.72 | 0.87 |
  |---|---|---|---|---|---|---|---|---|---|---|
  | nothing bonds | 13.7 | 11.1 | 10.4 | 11.1 | 11.1 | 10.5 | 7.9 | 8.0 | 8.5 | 7.9 |
  | Y′ 0.078 | 16.0 | 13.4 | 11.6 | 11.6 | 9.8 | 8.4 | 5.8 | 6.0 | 7.6 | 7.5 |
  | Y′ 0.100 | 15.6 | 12.7 | 10.7 | 10.8 | 9.6 | 8.6 | 6.4 | 7.0 | 8.0 | 7.7 |

  Without a bond the particle is stretched evenly, 8 to 14 % over nearly the whole contact, so every limit that bonds only a part must lie close to a wide zone. With a bond the stretch rises inside the patch and falls beside it. That separates the two on R/32. On R/64 (§87) the zone beside the patch stayed at 8.7 to 9.0 %; whether the bond stopped it there or by chance is not known.
- **What follows from it** (same day; the table above recomputed, a frame 1.7 ns earlier gives the same picture):
  - **A bond lowers the stretch beside its patch** by about 0.01 to 0.03 (R/32, 0.50 to 0.65 R). That is why 0.078 bonds only 0.49 R and not nearly the whole contact.
  - **But the flat zone does not follow the limit.** Between Y′ 0.078 and 0.100 it moves by 0.002 to 0.005 only (0.70 to 0.90 R: 0.074 to 0.081 in all bonded runs). So nothing keeps it just below whatever limit is chosen.
  - On R/32 all four limits lie on the steep part, between about 0.12 inside and 0.08 outside. That the patch hardly moves there says nothing about a limit **inside** the flat zone, which is where 0.085 to 0.090 lies on R/64.
  - **The flat zone rises with the mesh:** largest stretch before bonding (smaller of the two surfaces, §87's S runs, mean of 0.45 to 0.65 R) 0.056 / 0.082 / 0.088. Continued with the same ratio it ends at **0.090 to 0.091, the judged limit itself.** Three meshes, a rough extrapolation. If it holds, the patch at 0.091 could still jump outwards on a finer mesh. 0.100 lies clear of it.
- Read before the draft: §87 with all its rows, and these trials with their stretch.

## 8. Self-attack

- **The range is narrow:** 7 % below and 10 % above. "Firm" does not say that the place settles at a limit of 0.05 or 0.15.
- **0.10 is a choice.** Two steps close to it are a coin toss, as in §87.
- **Only the place is judged.** On R/64 at 0.085 a longer patch could still hold, or not, at 100 ns. The sphere must ask that again.
- **Three meshes.** The edge at 0.091 went 0.42, 0.49, 0.46 R. A fourth mesh (R/128) is out of reach for now.
- **All of this rests on the assumed strength law,** and the stretch is read from the first particle layers, which are too hot (§83.5).
- **The bond's effect on its surroundings may itself depend on the mesh.** Then a firm result at three limits would still not prove settling on finer meshes.

## 9. Prediction (modeller)

| Class | Probability |
|---|---|
| firm | 0.22 |
| **firm above only** | **0.44** |
| firm below only | 0.06 |
| fragile | 0.22 |
| spring open or invalid | 0.06 |

Place stays at 0.085: 0.28; at 0.100: 0.66. The patch on R/64 at 0.085 ends beyond 0.56 R (WSL A's estimate: about 0.66 R): 0.65.
**Changed before any run on R/64:** the first draft (d08e33e) had 0.42 / 0.24 / 0.16 / 0.12. It assumed that the flat zone gives way when the limit is lowered; section 7 shows that it hardly does on R/32.

## 10. Facts and relatives

- **Closest relatives:** the bond place check (§87) and WSL A's estimate in §87.1. New against them: runs instead of estimates.
- A gradual limit was estimated from §87's rows (last step 0.06 for wide ranges). It is left out: the estimate has the same weakness as the one refuted on R/32, and it would add a second assumed number.
- Blind rules hold; CS-20c stays sealed. Strength literature: before any comparison with experiments, as decided.

## 11. Who computes

WSL A, after the freeze: E1, E2, step A, validity rows before its maps are read, step B, validity rows before its maps are read, class with `scripts/bond_place_limits_rule.py`, reported items, a short write-up as §88. Three meshes, no 800 m/s, no sphere. Stop after the push.

## Result (2026-12-29, §88; class recomputed by the modeller from `bond_place_limits_map.csv`: same)

- **Class: "firm above only".** Place moves at 0.085 (step R/32 to R/64 **0.129**), stays at 0.100 (**0.075**, limit 0.10). Spring guard 0.008 / 0.068. All 8 runs valid, E1 and E2 passed.
- **Bonded half-width on R/16 / R/32 / R/64:** 0.421 / 0.485 / **0.556** R at 0.085; 0.421 / 0.485 / 0.455 at 0.091 (§87); 0.421 / 0.454 / 0.422 at 0.100.
- **By §87's rule both limits would be open** (at 0.100 the step does not fall: 0.071, then 0.075). The condition was dropped before the freeze, with the R/16 and R/32 trials known. So "stays" at 0.100 means small, not shrinking.
- **The flat zone behaves as section 7 said:** on R/64 it lies at 0.084 to 0.091 and moves by about 0.004 between the limits. Mean at 0.100 on the three meshes 0.050 / 0.082 / 0.089; continued with the same ratio about 0.091, below 0.100.
- **At 0.085 the patch on R/64 is in pieces** beyond 0.50 R (50, 20, 42 %). WSL A's estimate had the right direction and was too large (step 0.272, length 0.67 R).
- **The margin at 0.100 is not wide (modeller, after the class).** On R/64 the largest stretch falls slowly outside the patch: 0.098 / 0.093 / 0.091 at 0.42 / 0.47 / 0.52 R. A change of the stretch by 0.003 moves the edge by about 0.03 R, 7 % of the patch. The steep part of R/32 is less steep on R/64.
- **Prediction:** "firm above only" had 0.44, right; stays at 0.100 (0.66) right; stays at 0.085 (0.28) right in that it does not; patch beyond 0.56 R at 0.085 (0.65): 0.556 by length, just wrong; 0.650 by the outermost bonded point.
- **Not shown:** how the bond holds at 0.100; finer meshes; limits above 0.100 on R/64; the sphere; anything about real aluminium.
- **Outcome row:** Peter decides: the sphere with 0.100, or first a strength that grows gradually with the stretch. **The modeller advises the gradual strength first:** a sharp limit has only a narrow usable range, and full strength at 9 to 10 % stretch is hard to justify physically (if the oxide does not stretch, only that share of the surface is fresh metal).
