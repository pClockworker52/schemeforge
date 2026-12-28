# Bond limit check, 2026-12-26: at which strength does a bond let go on the thin slice, and does that settle? (frozen)

Status: **Frozen 2026-12-26 (Peter: "Freeze"), as drafted in 6476284.** At the freeze only the trials of section 8 had been run, all on R/16. `kind = check`. No hunch, no budget slot. Asked for by Peter, 2026-12-26: "Draft the follow-up test". Follows the slice bond check (§85).

## In plain words

- **Where we stand (§85):** on the slice a bond forms and holds alike on the two finest meshes. No bond tore on the finest one, so nothing is known about tearing.
- **Question:** we make the bond weaker step by step. **At which strength does it let go, and is that strength the same on every mesh?**
- **How:** one ladder of strengths per mesh (100, 70, 50, 35, 25, 10 % of the metal's strength), narrowed down until the limit is known to a few per cent. Coarse and middle mesh first; the finest mesh is started around the middle mesh's limit, by a fixed rule.
- **A cleaner bond rule:** only pulling apart damages the bond. Sliding shears the metal but not the bond.
- **What it cannot do:** say how strong a real bond is. "Whatever touches, bonds" stays a stand-in.

## 1. The bond rule

As in the slice bond check (whatever touches bonds from first contact, tolerance 0.2 spacings, a point bonds once, points on the block), with these changes:

| Item | Setting | Status |
|---|---|---|
| Strength σ_B | **φ ×** the metal's current flow stress (smaller of the two sides), 0 < φ ≤ 1, the same everywhere | **new key** `bond.strength` = φ (default 1) |
| Damage | **only the normal opening counts:** the pull falls in a straight line to zero at δ_c; damage never heals | **new key** `bond.normal` = on |
| Sliding | pressed **or open** alike: elastic up to σ_B/√3 × (share of strength left), then it slides at that stress. Never damages | part of `bond.normal` |
| Opening counts from | the **smallest gap since bonding,** not the gap at bonding | **new key** `bond.close` = on |
| Toughness | δ_c = 63 nm everywhere; 250 nm reported | assumed |

- **Why only the opening:** with the old rule sliding is free while pressed and tears the bond as soon as the surfaces are 2 to 5 nm apart. Nanometres then decide between "holds" and "torn" (section 8). The new rule has no jump there.
- **Why the smallest gap:** in §85 the bond did not pull until the surfaces were 118 / 59 / 29 nm apart (R/16 / 32 / 64). That run-up depends on the mesh.
- **This is the idea of CS-26** (Peter, 2026-12-14: slip is free during shear, the bond breaks in opening), parked because the opening did not settle under the old strength law (§62). This check does not judge CS-26 and does not unpark it; Peter decides that afterwards.

## 2. Runs

Decks of §85 (assumed strength law, heat H1, 600 m/s, end 75 ns, spring α 5), the three keys added.

| Stage | Mesh | Strengths φ |
|---|---|---|
| **A** | R/16, R/32 | 1.0, 0.7, 0.5, 0.35, 0.25, 0.1; then always the geometric middle of the closest torn/holding pair until their ratio is ≤ 1.025 (about 4 more) |
| **B1** | R/64 | L₃₂ × 0.80, 1.00, 1.25, with L₃₂ the limit on R/32; three side by side |
| **B2** | R/64 | three values that divide the closest torn/holding pair geometrically into four; three side by side |
| **C** | R/16, R/32 | φ_h = L₃₂ × 1.25 and φ_t = L₃₂ × 0.80; φ_h also on R/32 at α 1.25 |
| reported | R/16, R/32 | δ_c 250 nm: stage A's six strengths, no narrowing |

- φ values to three significant digits.
- **Share left** = Σ`left` / Σ`form` at 75 ns (section 4). **Holds** = at least 0.5. **Limit L** = geometric middle of the closest torn/holding pair.
- **Stop and ask Peter after stage A** if a weaker bond holds while a stronger one tears, or if R/16 or R/32 has no limit between 0.1 and 1.
- **No stage B2** if all three B1 runs hold or all tear: the class is then "limit open".

**Time:** R/16 and R/32 about 10 h in all (four side by side, §85); R/64 6.9 h per set of three (§85), so **two nights.** 6 runs on R/64, 1.6 GB each.

## 3. Rungs (all must pass; a failure stops the work)

| Rung | Test | Limit |
|---|---|---|
| C1 neutral | without the new keys, the new build repeats §58's K1A05 and §85's T16-5 | as amendment 1 of the slice bond check |
| C2 sliding while open | §85's B3 blocks: pulled to 0.4 δ_c, held, sheared by 5 δ_c, pulled apart: shear stress 0.6 σ_B/√3; pulling work still ½ σ_B δ_c per area | 2 % each |
| C3 strength | B2's blocks at φ = 0.5: largest pull and work half of those at φ = 1 | 2 % |
| C4 smallest gap | bonded at a gap of 0.1 spacings, pressed flat, pulled apart: the pull starts at gap zero; work ½ σ_B δ_c per area | pull at 0.05 spacings opening within 2 % of the law |
| C5 curved bond | K1A05, K1U05 with all keys (φ = 1): bonded area ρ_A | 5 %; ρ_W reported (its exact value counts sliding) |
| C6 the rule | `scripts/bond_limit_rule.py`, planted classes | all right without scatter |
| C7 time step | φ = 1 on R/16 at half the time step: formed patch and strength left | 0.05 each |

If a rung cannot be built as written, ask before replacing it.

## 4. Quantities

As in the slice bond check, section 4: bins of 0.05 R on the block, `form` = share of the bin that ever bonded, `left` = `form` × (1 − median of largest opening/δ_c), 0 where torn; all at 75 ns. The opening is now the normal opening from the smallest gap.
New: `t` = median time of tearing in the bin (runs at φ_t).

**Validity:** as there (energy balance with the bond 0.98 to 1.02, zigzag ≤ 0.05 spacings, normal end, mass, speed limit; share left changes by less than 0.02 between 68 and 75 ns). An invalid ladder run is not used; if the limit cannot be bracketed without it: "invalid".

## 5. Rule (first that applies; in code: `scripts/bond_limit_rule.py`)

| Class | Rule |
|---|---|
| **invalid** | a needed run fails validity |
| **spring open** | at φ_h on R/32, α 1.25 changes patch or strength left by more than 0.10 |
| **does not form alike** | at φ_h, the patch step R/32 to R/64 is above 0.10, or above 0.8 × the step before (waived if both ≤ 0.04) |
| **no single limit** | on some mesh a weaker bond holds while a stronger one tears |
| **limit open** | the step of the limit, \|ln(L₃₂/L₆₄)\|, is above **0.12,** or above 0.8 × the step before (waived if both ≤ 0.06); or the limit is not bracketed within a ratio of 1.07 |
| **limit settles, map open** | the limit settles, but the strength left at φ_h does not (0.10 and 0.8, as for the patch) |
| **settles** | all of it |

**Second reading of "settles":** "also in its course" if at φ_t the time of tearing per bin differs by at most 1 ns on average between R/32 and R/64 and by at most 0.8 × the difference before (waived if both ≤ 0.5 ns). It does not change the class.

**Windows tested:** planted limits with a true last step up to 0.09 are accepted in all of 1500 trials, 0.11 in 59 %, 0.13 or more in none. The step may be 0.12 instead of 0.10 because the brackets leave about 0.04 open.
Planted classes with 10 % scatter in the opening: right in 99 % or more. The planted cases were chosen away from the limits. Two earlier ones were not: a true map step of 0.093 was recognised as "settles" in 71 % only, and a bond that is nearly
used up trips the spring guard by scatter alone in up to 35 %. A result that close to a limit is a coin toss, and that is not cured.

## 6. Outcome (Peter decides)

| Class | Reading | Next |
|---|---|---|
| **settles** | under this rule a bond forms, holds **and lets go** alike on the two finest meshes | the physical question: which places bond, and how strong? CS-26 may be unparked |
| **limit settles, map open** | whether the particle sticks is settled, how damaged the bond is beneath it is not | look at where; enough for "sticks or bounces" |
| **limit open** | the limit still moves with the mesh | is it the pull (rebound) or the strength (first layer)? Section 7 separates them |
| **no single limit** | holding is not a matter of strength alone | tables to Peter |
| **does not form alike / spring open / invalid** | | tables to Peter |

"Settles" is a statement about our calculation, not about aluminium.

## 7. Reported, not judged

- **The ladder as a picture:** share left against φ, three meshes in one plot.
- Limit times metal strength in MPa, against the largest average pull and against the rebound energy of the unbonded run (energy check of §85). Which of the two predicts the limit?
- With δ_c 250 nm: how much lower is the limit?
- Order of tearing: middle first or rim first, per mesh (Peter's question about the ring, 2026-12-25).
- Slid distance per bin; flow under the bond (§83's steps); strength from the second layer; pictures at φ_h and φ_t, 28 / 45 / 75 ns.

## 8. Tried before this draft

Modeller's scratch build, all on **R/16**, 600 m/s, to 75 ns, δ_c 63 nm unless stated.

| Rule | φ | Found |
|---|---|---|
| as §85, opening from the smallest gap, sliding while open counts | 0.7 / 0.5 / 0.35 / 0.2 | **more than half the patch tears during the impact, median at 21 to 28 ns, at every strength,** by 63 nm of sliding at gaps of 2 to 5 nm; the rest at 41 to 44 ns |
| **only the opening damages** (the rule of section 1) | 1.0 | holds: 75 % left; the outermost 7 % of the patch tear at 20 to 22 ns |
| | 0.5 | tears completely, 43 to 47 ns, **middle first,** then outwards |
| | 0.25 | tears completely, 41 to 45 ns, middle first |
| | 0.5, δ_c 250 nm | holds, 75 % left |

Energy balance with the bond 1.0000 to 1.0008 in all eight. So on R/16 the limit lies between 0.5 and 1 at 63 nm.

**Read:** the above and all of §85. **No bond with φ below 1 and none with the new rule has been run on R/32 or R/64.** No strength is chosen from R/16: the ladder covers 0.1 to 1 and the finest mesh is steered by R/32's limit.

## 9. Self-attack

- **The rule is generous:** sliding never harms the bond. A real interface that slides 0.1 to 0.3 µm may well be damaged. If the limit settles, that is under this assumption.
- **The step between "holds" and "torn" may be a cliff.** Then the limit is sharp and well measured, but the map just above it is not. That is why map and limit are judged apart.
- **φ_h lies only 25 % above R/32's limit.** If R/64's limit is higher, the bond tears there and the class is "limit open", rightly.
- **R/16 is probably too coarse** (its rebound carries a third more energy). It only supplies the first step.
- **Only three meshes and one speed.** Two steps that shrink are not a proof of convergence.
- **The strength comes from the first particle layer,** which is too hot (§83.5).
- **One strength factor for the whole surface** is the simplest choice, not physics.
- **A slice is not a sphere.** On the sphere the middle carries less area, and the edge more.

## 10. Prediction (modeller)

settles 0.33, limit settles, map open 0.17, **limit open 0.30**, no single limit 0.05, invalid 0.06, spring open 0.05, does not form alike 0.04. The limit is lower on finer meshes: 0.75. Middle tears first on all meshes: 0.7. If "settles": also in its course 0.6.

## 11. Facts and relatives

- **Closest relatives:** §85 (same slice, stronger bond, sliding while open counts); **§62/CS-26** (opening-only law, evaluated without forces on the old host: opening did not settle, ε 0.22 to 1.48); §59/§60 (tore differently, by sliding); CS-23 (sticking, old law, refuted).
  **What is new against them:** the strength law and heat under which the flow settles, opening-only with forces acting back, a limit instead of a single toughness.
- **Why the limit and not one run:** near a limit a small error flips the outcome (bond note, section 2). The strength at which it flips is a smooth quantity.
- **Never done before; check first:** `bond.normal` in the energy record (its sliding work while open); φ in the stick limit; six ladder strengths side by side on R/16.
- The strength law is an assumption; the literature check is due before any comparison with experiments. Blind rules hold; CS-20c stays sealed.

## 12. Who computes

WSL A, after the freeze: design note and preflight, three keys on a new branch off `cs32-facetbond` a67c2b8ce, C6, C1 to C5, C7, stage A, B1, B2, C, validity rows before the shares and maps of each stage are used, class, second reading, reported items, write-up as §86. The ladder needs the share left of each run to choose the next
strength; that is allowed and every choice is a row.

## Amendment 1 (2026-12-26, by the modeller; in force once Peter passes it to WSL A; written during stage A, before any R/64 run)

**Found by WSL A:** C1 to C7 pass. On R/16 φ = 0.837 fails validity because its share left still changes by 0.103 between 68 and 75 ns (limit 0.02). Its share left was not read. Known at this point: R/16 torn at 0.7, holds at 1.0 (0.76 left); R/32 torn at 0.5, holds at 0.7 (0.87 left).

**The gap in the spec (modeller):** close to its limit a bond tears slowly, and a ladder that is narrowed to the limit must meet such runs. Calling them invalid was wrong: they are the thing we look for.

**Amended:**

1. **Torn is torn.** A run whose share left is below 0.5 at any time counts as torn, whether it still changes or not. Damage never heals, so the share can only fall. Runs to 75 ns that are torn stay as they are.
2. **"Holds" is judged at 100 ns, on every mesh:** share left at least 0.5 at 100 ns **and** changed by less than 0.02 between 93 and 100 ns.
3. **Still tearing at 100 ns with 0.5 or more left ("creeping") counts as not holding** and enters the ladder as 0. A bond that is still tearing has not held. No longer run, no stop.
4. **Repeat to 100 ns:** R/16 at 1.0 and 0.837, R/32 at 1.0 and 0.7. **All further runs go to 100 ns** straight away: the rest of the ladders, B1, B2, stage C with α 1.25, and the reported 250 nm runs.
5. **Maps at φ_h** are compared at 100 ns on all meshes. The time of tearing at φ_t is read from the runs to 100 ns.
6. The change of the share left is no longer a validity limit in any run; it is reported. All other validity limits stay.
7. **Check on point 3:** the limits and the class are also computed with every creeping run counted as holding. If the class differs, both are reported, the class is marked "depends on creeping runs", and Peter decides.

`scripts/bond_limit_rule.py` is unchanged. **Cost:** four runs repeated; R/64 about 9 h per set of three instead of 7.

**Why not only extend the undecided runs (WSL A's option A):** then some limits would be judged at 75 ns and some at 100 ns. **Why not repeat everything (option B):** a torn bond stays torn.
Seen before this amendment: the shares of stage A listed above, no share of φ = 0.837, nothing on R/64.

**Noted, not changed:** the preflight's point C (after sliding, a tilted or curved surface shows an apparent opening of nanometres to tens of nanometres, against δ_c = 63 nm). It is reported at φ_h as planned there. If it is above 10 % of δ_c in the median of any bin that decides the class, say so next to the class.

## Result (2026-12-28, §86; class recomputed by the modeller from `bond_limit_ladder.csv` and `bond_limit_map.csv`: same)

- **Class: "settles".** Limit φ on R/16 / R/32 / R/64: 0.791 / 0.585 / **0.538**, steps 0.301 / **0.085** (limit 0.12). Formed patch 0.023 / 0.002, strength left at φ_h 1.000 / 0.060, spring guard 0.004 / 0.030. No creeping run.
- **Second reading: "not in its course"** (5.4 / 11.4 ns against 1 ns). At φ_t = 0.468 the middle tears at 47 to 48 ns on both fine meshes; beyond 0.7 R it tears at 50 to 52 ns on R/32 and at 86 ns on R/64.
- **How firm (modeller, after the class):** the brackets allow a last step of 0.046 to 0.124. The 50 % line for "holds" is a choice. Limits interpolated at other lines: steps R/32 to R/64 0.08 / 0.07 / 0.07 / 0.07 / 0.08 / 0.11 / 0.12 at 20 / 30 / 40 / 50 / 60 / 70 / 75 %. So the class does not hang on 50 %, but it would be lost at 75 % (0.121).
- **What the rule missed (modeller):** φ_h comes from R/32 and lies below R/16's limit, so the bond is torn there and "the step must fall" is met for free (1.000 to 0.060). Only the bound of 0.10 tests the map. The class is not rewritten.
- **Shown:** on the slice at 600 m/s, with whatever touches bonding and only the opening damaging, a bond forms alike, holds alike, and lets go at nearly the same strength on R/32 and R/64.
- **Not shown:** the same course of tearing; the limit on finer meshes (it fell at every step); other speeds; the sphere; anything about real aluminium.
- **Prediction:** "settles" had 0.33; "lower on finer meshes" (0.75) right; "also in its course" (0.6) wrong.
- **CS-26 stays parked** until Peter decides.
