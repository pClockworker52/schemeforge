# Bond place check, 2026-12-28: which places bond on the thin slice, and does that settle? (draft)

Status: **DRAFT, not frozen; case WF is being revised (section 8, last point).** `kind = check`. No hunch, no budget slot. Asked for by Peter, 2026-12-28: "Draft the test on which places bond", "Add the friction check to the draft". Follows the bond limit check (§86).

## In plain words

- **Where we stand (§86):** if whatever touches bonds, a bond forms, holds and lets go alike on the two finest meshes. Which places really bond was not asked.
- **Question:** let only **some** places bond, by a rule. **Is it the same places on every mesh?**
- **Two rules:** a spot bonds once its surface has **stretched** enough, or once the two surfaces have **slid** far enough over each other.
- **Friction:** sliding depends on friction, and today there is none before bonding. So the sliding rule is run at both ends of what is possible: **no friction, and the most the metal can carry.** The truth lies between.
- **What it cannot do:** say which rule is right for aluminium, or how much stretch or sliding it takes. Those numbers are chosen, not measured.

## 1. The rules

| Case | A point of the block bonds once … | Friction before bonding |
|---|---|---|
| **S** stretch | the stretch Y = 1 − A₀/A exceeds Y′ on **both** surfaces | none |
| **W** sliding | it has slid w′ against the particle while touching | none |
| **WF** sliding with friction | as W | **largest possible** |

| Item | Setting | Status |
|---|---|---|
| Touching | gap ≤ 0.2 spacings, as in §86 | existing |
| Stretch limit Y′ | `bond.Yp` | existing |
| Strength once bonded | **full,** φ = 1, from the first moment (the old rule lets it grow with Y − Y′) | **new key** `bond.full` = on |
| Path w | sum of the sliding steps while touching; with friction only true sliding counts, not the elastic part | **new key** `bond.slip_on` = w′ |
| Friction | an unbonded, pressed point sticks elastically (contact stiffness) up to the metal's shear strength σ_flow/√3 (smaller of the two sides, current value) × **m,** then slides at that stress. No friction without pressure. m = 1 is the most possible; m = 0 is none | **new key** `contact.fric_m` = m |
| With a coefficient | the limit is the smaller of μ × pressure and m σ_flow/√3 | **new key** `contact.fric_mu` (default: no such limit); reported runs only |
| Last moment to bond | **31.17 ns** (unbonded rebound on the quads). Later no new bonds, so the patch is that of the impact | **new key** `bond.t_off` |
| After bonding | the law of §86: only opening damages, δ_c 63 nm | existing |
| A torn point | stays torn and slides freely | as in §86 |

**Why friction this way:** no coefficient has to be guessed. Any real friction gives a sliding between W and WF in strength; that the **ring** also lies between them is likely, not certain.

## 2. How the limits Y′ and w′ are chosen

**Not from experiments, and not from R/16.** On R/32, runs to 32 ns: the limit at which **half of the contact length bonds** (Σ`form` / Σ`touch` = 0.50 ± 0.05).

- Start: S 0.09, W 0.6 µm, WF 0.2 µm (from section 8; only the start, the choice is made by the rule). Then interpolate or bisect. At most 6 runs per case; two significant digits.
- If no limit gives 0.45 to 0.55 because the share jumps: take the limit closest to 0.50 within 0.2 to 0.8. If there is none: that case is "no part patch", the others go on.
- **Why half:** a patch that is almost everything or almost nothing would say nothing about "where".
- The same limit is then used on every mesh.

## 3. Runs

Decks of §86 (assumed strength law, heat H1, 600 m/s, spring α 5), to **100 ns.**

| Stage | Runs |
|---|---|
| **A** | choice of the limits on R/32 (section 2) |
| **B** | S, W, WF on R/16 and R/32; the same on R/32 at α 1.25 |
| **C** | S, W, WF on R/64, **three side by side, one night** |
| **D, reported** | R/32 to 32 ns at **W's limit:** m = 1, and m = 1 with μ 0.3. How far does friction move the ring at the same limit? |

**Stop and ask Peter** before stage C if fewer than two cases have a part patch on R/16 and R/32, or if α 1.25 moves a patch by more than 0.10 in every case.
**Time:** stages A, B, D about 1 to 1.5 days, C about 10 h (§86: 9.6 h for three).

## 4. Rungs (all must pass; a failure stops the work)

| Rung | Test | Limit |
|---|---|---|
| D1 neutral | without the new keys the new build repeats §58's K1A05 and one R/16 run of §86 | as amendment 1 of the slice bond check |
| D2 path | two pressed blocks, one drawn sideways at constant speed: they bond after w′ | 2 % |
| D3 full strength | a point that bonds carries σ_B at once: the pull of §86's C3 at φ = 1 | 2 % |
| D4 last moment | blocks that touch only after `bond.t_off` do not bond | none |
| D5 friction, sliding | pressed blocks drawn over at least 5 facets, both ways: shear stress = m σ_flow/√3; with μ 0.2 at low pressure: μ × pressure | 2 % |
| D6 friction, sticking | drawn at half the limit for 20 ns: no lasting sliding; after lift-off no force | sliding ≤ 0.01 w′ |
| D7 hand-over | with friction **and** bonding: when a point bonds, friction ends and the bond takes over; no jump above σ_B/√3 | 2 % |
| D8 the rule | `scripts/bond_place_rule.py`, planted classes | all right without scatter |
| D9 time step | WF on R/16 at half the time step | patch within 0.05 |

If a rung cannot be built as written, ask before replacing it.

## 5. Quantities and rule

Bins of 0.05 R on the block, as in §86. `touch` = share of the bin that ever touched (up to 31.17 ns), `form` = share that ever bonded, `left` = strength left at 100 ns.

**Validity:** normal end, mass, speed limit, zigzag ≤ 0.05 spacings, energy balance with bond **and friction work** 0.98 to 1.02.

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

| S | W and WF | Reading | Next |
|---|---|---|---|
| any | **both settle** | the place settles with the least and the most friction, so probably also between | sliding rule with friction can go to the sphere |
| any | only one settles | the answer hangs on friction | friction has to be known; literature first |
| settles | neither | the stretch rule is the usable one | S to the sphere |
| **none settles** | | where it bonds still moves with the mesh, although the flow and the bond law settle | the alternatives, named now: (1) the **energy** that reaches the contact edge as the trigger (§45 with the new strength law); (2) stretch and pressure together (Bay); no repair of the solver first |

**Sensitivity to friction (reported, no class):** at the same w′, stage D's patch against W's. Above 0.10: "friction moves the ring".

"Settles" is a statement about our calculation, not about aluminium.

## 7. Reported, not judged

- Pictures: ring or middle, all cases, three meshes, at 31 and 100 ns.
- `shape` (middle, ring, mixed) and both edges of the patch in R; time of bonding per bin.
- With μ 0.3: is the limit mostly the metal or mostly the coefficient?
- Friction work and heat (friction heat is **not** put into the metal; its size as a temperature of the first layer).
- Order of tearing; tearing work ½ σ_B δ_c and the length of the tearing zone (formalism, section 8(s)).
- Rebound speed: does a ring hold the particle better or worse than a middle patch of the same size?

## 8. Tried before this draft

Modeller's scratch build, 600 m/s, δ_c 63 nm, full strength. Patch counted up to 31 ns; without `bond.t_off`.

| Rule | Limit | Friction | Mesh | Bonded by 31 ns (half-width; edges) | Afterwards |
|---|---|---|---|---|---|
| stretch | 0.167 | none | R/16 | nothing | |
| stretch | 0.167 and 0.200 | none | R/32 | nothing by 25 ns; started by mistake with these limits, stopped | |
| stretch | **0.091** | none | R/16 | **middle,** 0.42 R; bonds at 7 to 12 ns | torn completely at about 44 ns |
| sliding | 0.4 µm | none | R/16 | **ring,** 0.61 R; 0.29 to 0.90 R | torn completely |
| | | | R/32 | **0.62 R; 0.29 to 0.93 R** | |
| sliding | 0.2 µm | none | R/16 | **ring,** 0.72 R; 0.21 to 0.92 R | outer part holds, 32 % left at 75 ns |
| | | | R/32 | **0.74 R; 0.20 to 0.95 R** | |
| sliding | 0.2 µm | μ 0.3, at most the metal's shear strength | R/16 | **ring,** 0.54 R; 0.40 to 0.93 R; bonds at 17 to 23 ns instead of 6 to 22 | |
| sliding | 0.2 µm | largest possible | R/16 | **ring,** 0.50 R; 0.40 to 0.93 R | |

- **Without friction the ring moves little from R/16 to R/32:** 0.092 at 0.4 µm, 0.049 at 0.2 µm (share of the patch, close to the judged step).
- **Friction moves the ring outwards:** 0.35 of the patch at the same limit (0.29 with μ 0.3). **The coefficient matters little:** μ 0.3 against the largest possible 0.08, because the pressure is so high that the metal's own strength is the limit over much of the contact.
- **In the 0.2 µm run on R/16 a few spots bonded at 43 and 63 ns,** long after the impact. Hence the last moment to bond.
- **Not checked in the trials:** the energy balance with friction, and the friction law on blocks (D5, D6 do that).
- **Added later the same day, R/32:** stretch 0.091: middle, 0.49 R (R/16: 0.42). Sliding 0.2 µm with the largest friction: ring, **0.32 R; 0.63 to 0.96 R, against 0.50 R; 0.40 to 0.93 R on R/16. Not the same ring.**
- **Cause looked for (runs without any bond; path slid by 31 ns, mean over 0.1 to 0.85 R, in µm):**

  | Friction limit | R/8 | R/16 | R/32 | Step R/16 to R/32, share of the path |
  |---|---|---|---|---|
  | none | 0.70 | 0.89 | 0.80 | 0.12 |
  | half the metal's shear strength | 0.52 | 0.45 | 0.30 | **0.48** |
  | the metal's shear strength | 0.41 | 0.31 | 0.17 | **0.84** |

  With friction the path keeps falling and does not slow down. Without friction it settles.
- **First guess, only partly right:** that this is special to friction as strong as the metal itself (sliding or shearing of the top layer is then undecided). Half strength fails too.
- **Another measure tried, modeller's evaluation from the frames:** sliding plus the shear of the metal within 0.65 µm on each side. Step R/16 to R/32 0.07 / 0.26 / 0.34 for none / half / full. Better, not settled. Not proposed.
- **Under investigation, so not ready to freeze:** μ 0.1 and 0.3 without a bond on R/8 to R/32. Case WF will change.

**Read before the draft:** these, and all of §83 and §86. From §83's unbonded runs the patch was estimated by applying a limit afterwards. Bonded half-width R/16 / R/32 / R/64: stretch above 0.20: 0.760 / 0.794 / 0.723 R; slid **displacement** above 0.04 R: 0.535 / 0.641 / 0.639 R. That is without the bond acting back and without friction, and displacement is not the path w. **Nothing on R/64 has been run with either rule.**

## 9. Self-attack

- **The limits are made to fit half of the contact.** "Settles" then holds for that size of patch. A real limit may lie elsewhere.
- **Sliding is zero on the axis by symmetry,** so the sliding rule gives a ring almost by construction. That there is a ring is no success; where its edges are is the question.
- **A bond stops the sliding next to it.** A first bonded spot can protect its neighbours. This feedback can depend on the mesh, and is the main reason for "place open".
- **The largest friction is a simple law too.** It takes the first layer's strength, and that layer is too hot (§83.5), so its friction is too low. Oxide and real roughness are missing.
- **Friction heat is left out.** It would soften the first layer further.
- **A slice is not a sphere.** On the sphere the edge carries more area, and stretch goes in two directions instead of one.
- **Only one speed and three meshes.**

## 10. Prediction (modeller)

| Case | place settles | place open | no part patch | spring open | invalid |
|---|---|---|---|---|---|
| S | 0.45 | 0.30 | 0.10 | 0.10 | 0.05 |
| W | 0.65 | 0.18 | 0.05 | 0.07 | 0.05 |
| WF | 0.45 | 0.29 | 0.10 | 0.08 | 0.08 |

W and WF both settle: 0.35. Friction moves the ring by more than 0.10 at the same limit on R/32: 0.95 (seen on R/16). None of the three settles: 0.13.

## 11. Facts and relatives

- **Closest relatives:** CS-12 (stretch and pressure, Bay; retired); §26 (the middle bonds first); **§27, §49, §61** (stretch and sliding did not settle under the old strength law); §83.6 (both settle better with today's); §79 (friction does not make the unbonded flow settle, on quads); §45 (energy at the edge).
  **What is new against them:** the strength law, a bond law that settles, and the place as the judged quantity.
- **Friction in the particle code is new.** The fork stops with an error if friction is asked for. §79's friction was on the quads.
- **Found while trying:** a friction law that only depends on the sliding **speed** lets stuck surfaces creep. At 10 m/s that is 0.2 µm in 20 ns, as much as w′. So friction must stick elastically (D6 tests it).
- **Code:** all new keys in one place, `near_bond` in `hvi_facet.F90`. The modeller's trial code is not passed on; WSL A writes its own, off `cs33-bondlimit` 970e6adce.
- The strength law is an assumption; the literature check is due before any comparison with experiments. Blind rules hold; CS-20c stays sealed.

## 12. Who computes

WSL A, after the freeze: design note and preflight, the keys on a new branch, D8, D1 to D7, D9, stages A, B, D, C, validity rows before the maps of each stage are read, class per case, second reading, reported items, write-up as §87. Stage A needs `form` and `touch` of each run to choose the next limit; that is allowed, and every choice is a row.
