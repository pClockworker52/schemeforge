# Bond place check, 2026-12-28: which places bond on the thin slice, and does that settle? (frozen)

Status: **Frozen 2026-12-28 (Peter: "Freeze it and write the prompt for WSL A"), as drafted in 3535640.** At the freeze only the trials of section 8 had been run, none on R/64. `kind = check`. No hunch, no budget slot. Asked for by Peter, 2026-12-28: "Draft the test on which places bond". Friction was added at Peter's request, tried, and taken out again: "Take friction out and make stretch the main case". Follows the bond limit check (§86).

## In plain words

- **Where we stand (§86):** if whatever touches bonds, a bond forms, holds and lets go alike on the two finest meshes. Which places really bond was not asked.
- **Question:** let only **some** places bond, by a rule. **Is it the same places on every mesh?**
- **Main case, stretch:** a spot bonds once both surfaces have stretched enough there. Idea: the oxide skin cracks open and clean metal meets.
- **Comparison, sliding:** a spot bonds once the surfaces have slid far enough over each other. This rule has a known weakness: sliding needs a resistance nobody has measured, and here it is zero.
- **What it cannot do:** say which rule is right for aluminium, or how much stretch it takes. That number is chosen, not measured.

## 1. The rules

| Case | A point of the block bonds once … | Role |
|---|---|---|
| **S** stretch | the stretch Y = 1 − A₀/A exceeds Y′ on **both** surfaces | **main case, decides the outcome** |
| **W** sliding | it has slid w′ against the particle while touching, without friction | comparison |

| Item | Setting | Status |
|---|---|---|
| Touching | gap ≤ 0.2 spacings, as in §86 | existing |
| Stretch limit Y′ | `bond.Yp` | existing |
| Strength once bonded | **full,** φ = 1, from the first moment (the old rule lets it grow with Y − Y′) | **new key** `bond.full` = on |
| Path w | sum of the sliding steps while touching | **new key** `bond.slip_on` = w′ |
| Friction before bonding | **none,** as in all tests so far; no parameter (section 8) | assumed |
| Last moment to bond | **31.17 ns** (unbonded rebound on the quads). Later no new bonds, so the patch is that of the impact | **new key** `bond.t_off` |
| After bonding | the law of §86: only opening damages, δ_c 63 nm | existing |
| A torn point | stays torn and slides freely | as in §86 |

## 2. How the limits Y′ and w′ are chosen

**Not from experiments, and not from R/16.** On R/32, runs to 32 ns: the limit at which **half of the contact length bonds** (Σ`form` / Σ`touch` = 0.50 ± 0.05).

- Start: Y′ 0.091, w′ 0.6 µm (from section 8; only the start). Then interpolate or bisect. At most 6 runs per case; two significant digits.
- If no limit gives 0.45 to 0.55 because the share jumps: take the limit closest to 0.50 within 0.2 to 0.8. If there is none: that case is "no part patch", the other goes on.
- **Why half:** a patch that is almost everything or almost nothing would say nothing about "where".
- The same limit is then used on every mesh.

## 3. Runs

Decks of §86 (assumed strength law, heat H1, 600 m/s, spring α 5), to **100 ns.**

| Stage | Runs |
|---|---|
| **A** | choice of the limits on R/32 (section 2) |
| **B** | S and W on R/16 and R/32; the same on R/32 at α 1.25 |
| **C** | S and W on R/64, side by side, **one night** |

**Stop and ask Peter** before stage C if **S** has no part patch on R/16 or R/32, or if α 1.25 moves its patch by more than 0.10.
**Time:** stages A and B about one day, C about 10 h (§86: 9.6 h for three side by side).

## 4. Rungs (all must pass; a failure stops the work)

| Rung | Test | Limit |
|---|---|---|
| D1 neutral | without the new keys the new build repeats §58's K1A05 and one R/16 run of §86 | as amendment 1 of the slice bond check |
| D2 stretch | a block pair stretched together at a known rate bonds when both surfaces reach Y′; with only one of them stretched it does not bond | 2 % of Y′ |
| D3 path | two pressed blocks, one drawn sideways at constant speed: they bond after w′ | 2 % |
| D4 full strength | a point that bonds carries σ_B at once: the pull of §86's C3 at φ = 1 | 2 % |
| D5 last moment | blocks that touch only after `bond.t_off` do not bond | none |
| D6 the rule | `scripts/bond_place_rule.py`, planted classes | all right without scatter |
| D7 time step | S on R/16 at half the time step | patch within 0.05 |

If a rung cannot be built as written, ask before replacing it.

## 5. Quantities and rule

Bins of 0.05 R on the block, as in §86. `touch` = share of the bin that ever touched (up to 31.17 ns), `form` = share that ever bonded, `left` = strength left at 100 ns.

**Validity:** normal end, mass, speed limit, zigzag ≤ 0.05 spacings, energy balance with the bond 0.98 to 1.02.

**Each case is judged alone** (first that applies; in code: `scripts/bond_place_rule.py`):

| Class | Rule |
|---|---|
| **invalid** | a needed run fails validity |
| **spring open** | on R/32, α 1.25 changes the patch by more than 0.10 |
| **no part patch** | on some mesh less than 20 % or more than 80 % of the contact bonds |
| **place open** | the patch step R/32 to R/64 is above **0.10,** or above 0.8 × the step before (waived if both ≤ 0.04) |
| **place settles** | none of these |

**Second reading of "place settles":** does the patch also end alike at 100 ns? "Tears alike" (less than 0.1 left on both fine meshes), "holds alike" (at least 0.5 left, and the map of what is left settles), or "outcome open". It does not change the class.

**Windows tested:** the planted cases are all recognised without scatter; with both edges of the patch shifted by 0.005 R at random in 99.7 % or more. Two steps close to 0.10 are a coin toss, as in §86.

## 6. Outcome (Peter decides)

**S decides.** W is reported with its class next to it.

| S | Reading | Next |
|---|---|---|
| **place settles** | which places bond, how they hold and how they let go now all settle on the slice, for one rule and one limit | S goes to the sphere; before any comparison with experiments: the strength literature |
| **place open** | the bonded place still moves with the mesh, although the flow and the bond law settle | the alternatives, named now: (1) the **energy** that reaches the contact edge as the trigger (§45 with today's strength law); (2) stretch **and** pressure together (Bay). No repair of the solver first |
| **no part patch** | this rule bonds almost everything or almost nothing | tables to Peter |
| **spring open / invalid** | | tables to Peter |

**If only W settles:** it does **not** become the candidate for the sphere by that. It settles without friction, and with a resistance the trials of section 8 did not. Peter decides.

"Settles" is a statement about our calculation, not about aluminium.

## 7. Reported, not judged

- Pictures: both cases, three meshes, at 31 and 100 ns.
- `shape` (middle, ring, mixed) and the edges of the patch in R; time of bonding per bin.
- **Stretch of each surface** at 31.17 ns per bin, without the bond's limit: which of the two surfaces decides, and does each settle?
- Order of tearing; tearing work ½ σ_B δ_c and the length of the tearing zone (formalism, section 8(s)).
- Rebound speed: does a ring hold the particle better or worse than a middle patch of about the same size?
- W: path on the axis, where it should be zero (a measure of the noise in the path).

## 8. Tried before this draft

Modeller's scratch build, 600 m/s, δ_c 63 nm, full strength. Patch counted up to 31 ns; without `bond.t_off`.

| Rule | Limit | Friction | Mesh | Bonded by 31 ns (half-width; edges) | Afterwards |
|---|---|---|---|---|---|
| stretch | 0.167 | none | R/16 | nothing | |
| stretch | 0.167 and 0.200 | none | R/32 | nothing by 25 ns; started by mistake with these limits, stopped | |
| stretch | **0.091** | none | R/16 | **middle,** 0.42 R; bonds at 7 to 12 ns | torn completely at about 44 ns |
| | | | R/32 | **middle, 0.49 R; half of the contact** | |
| sliding | 0.4 µm | none | R/16 | **ring,** 0.61 R; 0.29 to 0.90 R | torn completely |
| | | | R/32 | **0.62 R; 0.29 to 0.93 R** | |
| sliding | 0.2 µm | none | R/16 | **ring,** 0.72 R; 0.21 to 0.92 R | outer part holds, 32 % left at 75 ns |
| | | | R/32 | **0.74 R; 0.20 to 0.95 R** | |
| sliding | 0.2 µm | μ 0.3, at most the metal's shear strength | R/16 | **ring,** 0.54 R; 0.40 to 0.93 R; bonds at 17 to 23 ns instead of 6 to 22 | |
| sliding | 0.2 µm | largest possible | R/16 | **ring,** 0.50 R; 0.40 to 0.93 R | |

- **Without friction the ring moves little from R/16 to R/32:** 0.092 at 0.4 µm, 0.049 at 0.2 µm (share of the patch, close to the judged step).
- **The stretch patch moves more:** 0.13 of the patch from R/16 to R/32 (0.42 to 0.49 R).
- **In the 0.2 µm run on R/16 a few spots bonded at 43 and 63 ns,** long after the impact. Hence the last moment to bond.

**Friction, tried and taken out (Peter, 2026-12-28).** A resistance before bonding was tried: a coefficient of 0.3, and a fixed share m of the metal's shear strength. Path slid by 31 ns without any bond, mean over 0.1 to 0.85 R, in µm:

| m | R/8 | R/16 | R/32 | Step R/16 to R/32, share of the path |
|---|---|---|---|---|
| 0 | 0.70 | 0.89 | 0.80 | 0.12 |
| 0.5 | 0.52 | 0.45 | 0.30 | **0.48** |
| 1 | 0.41 | 0.31 | 0.17 | **0.84** |

- **With a resistance the path keeps falling and does not slow down.** The ring at 0.2 µm and m = 1: 0.40 to 0.93 R on R/16, 0.63 to 0.96 R on R/32.
- Counting the shear of the metal within 0.65 µm on each side as well: step 0.07 / 0.26 / 0.34 for m = 0 / 0.5 / 1. Better, not settled.
- **Why it is out:** Coulomb friction does not hold when the pressure is far above the metal's strength (with μ 0.3 the metal, not the coefficient, set the limit on 35 to 85 % of the pressed area), and no measurement of the resistance under these conditions is known to us. A guessed number would not make the test better.
- **Limits of these trials:** the friction law was never tested on blocks, the energy balance was not checked, nothing was run on R/64. Runs with μ 0.1 and 0.3 without a bond were stopped unread.

**Read before the draft:** these, and all of §83 and §86. From §83's unbonded runs the patch was estimated by applying a limit afterwards. Bonded half-width R/16 / R/32 / R/64: stretch above 0.20: 0.760 / 0.794 / 0.723 R; slid **displacement** above 0.04 R: 0.535 / 0.641 / 0.639 R. That is without the bond acting back and without friction, and displacement is not the path w. **Nothing on R/64 has been run with either rule.**

## 9. Self-attack

- **The limits are made to fit half of the contact.** "Settles" then holds for that size of patch. A real limit may lie elsewhere.
- **The stretch is read from the first particle layers,** which are too hot (§83.5) and stretch differently on every mesh. This is the most likely cause of "place open".
- **Both surfaces must stretch, so the particle's surface probably decides;** it seems to stretch less than the block's. If that is a fault of the discrete surface, S inherits it.
- **On R/16 the middle patch tears completely in the rebound.** S can settle in its place and still say that the particle bounces off.
- **A bond stops the stretching and sliding next to it.** This feedback can depend on the mesh.
- **Sliding is zero on the axis by symmetry,** so W gives a ring almost by construction. That there is a ring is no success; where its edges are is the question.
- **No friction is an assumption too.** W's idea is that rubbing opens the oxide, and nothing rubs without a resistance. Whether friction would move S's patch has not been tried.
- **A slice is not a sphere.** On the sphere the edge carries more area, and stretch goes in two directions instead of one.
- **Only one speed and three meshes.**

## 10. Prediction (modeller)

| Case | place settles | place open | no part patch | spring open | invalid |
|---|---|---|---|---|---|
| **S** | **0.47** | 0.35 | 0.04 | 0.09 | 0.05 |
| W | 0.65 | 0.20 | 0.03 | 0.07 | 0.05 |

S bonds the middle, W a ring, on all meshes: 0.95. S's patch tears completely by 100 ns on R/64: 0.55. Neither settles: 0.2.

## 11. Facts and relatives

- **Closest relatives:** CS-12 (stretch and pressure, Bay; retired); §26 (the middle bonds first); **§27, §49, §61** (stretch and sliding did not settle under the old strength law); §83.6 (both settle better with today's: last step 0.082 and 0.069); §45 (energy at the edge).
  **What is new against them:** the strength law, a bond law that settles, and the place as the judged quantity.
- **Limits below what the block alone suggests:** Y′ 0.167 bonds nothing, although the block's surface reaches it widely, because the smaller of the two surfaces counts.
- **Code:** all new keys in one place, `near_bond` in `hvi_facet.F90`. The modeller's trial code is not passed on; WSL A writes its own, off `cs33-bondlimit` 970e6adce.
- The strength law is an assumption; the literature check is due before any comparison with experiments. Blind rules hold; CS-20c stays sealed.

## 12. Who computes

WSL A, after the freeze: design note and preflight, the keys on a new branch, D6, D1 to D5, D7, stages A, B, C, validity rows before the maps of each stage are read, class per case, second reading, reported items, write-up as §87. Stage A needs `form` and `touch` of each run to choose the next limit; that is allowed, and every choice is a row.

## Result (2026-12-28, §87; both classes recomputed by the modeller from `bond_place_map.csv`: same)

- **S (decides): "place settles", second reading "holds alike".** Step of the patch 0.130, then **0.064** (limit 0.10); bonded share of the contact 0.450 / 0.506 / 0.474; spring guard 0.008; strength left at 100 ns 0.00 / 0.90 / 0.92, step 0.063. Middle on all meshes.
- **W (comparison): "place open".** Step 0.187, then **0.1035**: over the limit by less than one column of points on R/64. Spring guard 0.060. Ring on all meshes; torn completely on all meshes.
- **Rung D3** failed on the first engine (inside test, a programming flaw); fixed for the new keys, all rungs repeated and passed. The spec did not change.
- **How firm is S? Not firm (WSL A §87.1, agreed).** Beside the edge of the patch the particle's stretch is almost flat and just below the limit: 0.087 to 0.090 from 0.45 to 0.65 R on R/64, but 0.079 to 0.080 on R/32. WSL A's estimate from the same runs: at a limit of 0.088 the step is 0.110, at 0.085 it is 0.272. Chosen after the class was read; the class is not rewritten.
- **Added by the modeller, after the class:**
  - **The stretch settles better than the edge of the patch.** Largest smaller-of-two stretch, difference per bin over the sum: 0.266, then **0.079** in the S runs. An edge that is cut out of a flat curve by a sharp limit moves by (change of the stretch) / (slope), and the slope is almost zero there.
  - **A gradual limit would not have this weakness.** Strength rising linearly between two stretches, applied afterwards to the S runs: last step 0.057 (0 to 0.15), 0.059 (0.03 to 0.13), 0.063 (0.05 to 0.10), 0.080 (0.06 to 0.12); but 0.18 for the narrow 0.08 to 0.10 and 0.115 for 0.09 to 0.14. An estimate, not a run: bonded points stop counting at 0.091, and a bond acts back on the flow.
  - **The estimate for lower limits is uncertain in both directions.** In the W runs, where the middle never bonds, the particle's stretch at 0.45 to 0.60 R reaches 0.09 to 0.12 on R/32 and R/64. So the bond itself lowers the stretch beside it, and with another limit the flat part may lie elsewhere. Only a run can tell.
- **Shown:** on the slice at 600 m/s, for this one rule and this one limit, the same places bond on R/32 and R/64 and the bond holds alike.
- **Not shown:** the same for another limit, finer meshes (the edge goes 0.42, 0.49, 0.46 R: not from one side), other speeds, the sphere, anything about real aluminium.
- **Unexpected:** a middle patch holds and a ring of nearly the same length, formed later and at a higher strength, tears completely (R/32, R/64). Not explained.
- **Prediction:** S settles had 0.47, right; W settles 0.65, wrong; middle and ring (0.95) right; "S tears completely on R/64" (0.55) wrong.
- **Outcome row:** S to the sphere, then the strength literature before any comparison with experiments. **The modeller advises one short step before the sphere:** the same rule at another limit, next to a gradual limit. Peter decides.

### Trials at other limits (modeller's scratch build, 2026-12-29, after the result; no committed rows, to 32 ns)

Bonded half-width by 31.17 ns, in R. "Estimate": WSL A's reading of points that would have met a lower limit, from the runs at 0.091, share of the contact turned into length.

| Y′ | R/16 run | R/32 run | R/32 estimate | Step R/16 to R/32 (runs) |
|---|---|---|---|---|
| 0.078 | 0.475 | **0.488** | 0.58 (at 0.079) to 0.73 (at 0.075) | 0.028 |
| 0.085 | 0.421 | 0.485 | 0.485 | 0.130 |
| 0.091 | 0.421 | 0.485 | (run) | 0.130 |
| 0.100 | 0.421 | 0.454 | cannot be read | 0.071 |

- **On these two meshes the patch hardly depends on the limit:** a limit 22 % lower (0.100 to 0.078) makes it 13 % (R/16) and 7 % (R/32) longer.
- **The estimate from finished runs overstates the effect of a lower limit** at 0.078 on R/32. Checked the same day: a bond does lower the stretch beside it (0.01 to 0.03 against a run without any bond), but the flat zone hardly depends on **which** limit is used (0.002 to 0.005). On R/64 that zone lies at 0.087 to 0.090, so WSL A's estimate for 0.085 there is more likely right than wrong. Details: bond place limits check (2026-12-29), section 7.
- **Not known:** R/64 at another limit. There the flat part lies closest to the limit.
- **Added 2026-12-29, after the freeze of the bond place limits check (R/32 only, same build):**

  | Y′ | R/32, half-width | Remark |
  |---|---|---|
  | 0.074 | **0.603** | reaches into the flat zone (to 0.65 R), with a gap: 38 % at 0.50 to 0.55 R, 67 % at 0.60 to 0.65 R |
  | 0.110 | 0.415 | outer end at 0.45 R, but with holes inside: 85 / 77 / 69 % at 0.20 to 0.35 R |

  The jump at 0.074 was expected before the run was read (flat zone at 0.074 to 0.081). **The holes at 0.110 were not:** the stretch inside the patch is nearly flat too, at 0.11 to 0.12 from 0.25 to 0.50 R. So on R/32 a limit has a **window:** it bonds one closed patch of about the same length from 0.078 to 0.100, and is touchy at 0.074 and at 0.110. No committed rows; R/64 not run.
