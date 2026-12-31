# Sphere bond check, 2026-12-29: does the stretch rule put the bond in the right place on a real sphere, and does the bond hold? (frozen)

Status: **Frozen 2026-12-29 (Peter: "Freeze"), as drafted in d6a96ae.** At the freeze nothing bonded had been run on R/32. The scratch run R/16 at 250 nm (section 7) was still under way and unread. `kind = check`. No hunch, no budget slot. Asked for by Peter, 2026-12-29: "Sphere at 10 %".
Follows the bond place limits check (§88) and the sphere check without a bond (§84). §84.12's outcome row said "no bond work on the sphere; Peter decides". **This is that decision.**

## In plain words

- **Rule:** a spot bonds once both surfaces are stretched by more than **10 %** while they touch. Set by Peter.
- **Question 1, the place:** a 2D mesh can compute a true sphere finely, but without a bond. It tells us where both surfaces pass 10 %. Does the 3D particle code bond the same places, and does the match improve with the mesh?
- **Question 2, the hold:** does the bond survive the rebound?
- **New:** the sphere bounces back 2.5 times faster than the slice. The slice's toughness (breaks when pulled open by 63 nm) is far too weak for it (section 7). **We propose 500 nm.**
- **What it cannot do:** show settling as the slice did. The finest mesh (R/64) needs about 100 GB in 3D; the machine has 23. It also says nothing about real aluminium: strength law, limit and toughness are assumptions.

## 1. Set-up

| Item | Setting |
|---|---|
| Sphere and block | §84's decks S8, S16, S32: quarter model, R = 10 µm, 600 m/s, heat H1, assumed strength law, no friction |
| Engine | `cs34-bondplace` e693ed270. **No new code** |
| Bond | §88's lines, with these values: `bond.Yp` **0.100**, full strength (φ 1), `cohesive.delta_c` **500 nm**, `bond.gap_tol` 0.2 |
| No new bonds after | **21.08 ns,** the 2D reference's own rebound (`bond.t_off`), the same on all meshes |
| 2D prediction | §84's quads H1-256-600, no new run |

**Why 500 nm.** Two estimates, both from before any bonded run on R/32:

| | Slice | Sphere |
|---|---|---|
| Rebound speed without a bond (R/32) | 20 m/s | 51 m/s |
| Energy per bonded area | 20 J/m² | **79 J/m²** |
| Opening needed if only the bond took it up (at 280 to 204 MPa) | 140 to 190 nm | **560 to 770 nm** |

- On the slice 63 nm held although 140 to 190 were "needed", because the metal gives way too. The same share on the sphere gives about 190 to 350 nm.
- On R/8 (section 7) 375 nm tears and 500 nm holds, with a rebound that carries 1.4 times the energy of R/32.
- So 250 nm lies close to the edge for R/32, and 500 nm should lie above it. **The number is fixed now and is not changed after a result.**

## 2. Runs

| Stage | Runs | Time |
|---|---|---|
| Rungs | section 3 | about 1 h |
| **A** | R/8 and R/16 at 500 nm; R/16 at spring α 1.25; reported: R/16 at 250 nm. End 60 ns | about 3 h |
| **B** | **R/32 at 500 nm,** end 60 ns, alone | **about 16 h, 24 threads, 13 to 16 GB** |

Times scaled from §84 (R/32: 7.4 to 7.9 h for 30 ns). On R/8 the particle needs until 59 ns to come to rest, hence 60 ns.
**Stop and ask Peter before stage B** if a run of A is invalid or α 1.25 moves the patch on R/16 by more than 0.10. **How the bond on R/16 ends does not stop stage B:** R/16 tears too easily (§85 to §87).

## 3. Rungs

§87's rungs for the bond itself hold (same engine). New ones:

| Rung | Test | Limit |
|---|---|---|
| F1 rule | `scripts/sphere_bond_rule.py`, planted classes | all right |
| F2 decks | against §84's decks | only the bond lines, the record, the end time and the run name differ |
| F3 points | sum of point weights on the block's skin against 1225 µm² | 10⁻⁹ |
| F4 harmless | R/8 with `bond.Yp` 9 (nothing can bond) against S8-5-600: ε(u) | 10⁻⁴ |
| F5 time step | R/8 at half the time step: bonded area that lies elsewhere | 0.05 |
| F6 prediction | the 2D map (section 4) from R/128 and R/256: area that lies elsewhere | 0.05 |

**F6's map is committed before any bonded run of stage A.** Engine misses (points whose partner is not found) are reported per run; above 0.1 % of the touching points, stop and ask.

## 4. Quantities

Rings of 0.05 R of the block's **original** radius, averaged over all directions, weighted with their area.

- **`form`:** share of the ring that bonded by 21.08 ns. **`left`:** share of the bond's strength left at 60 ns (1 = untouched, 0 = torn).
- **2D map:** per surface element of the block: did both surfaces pass 10 % while they touched (gap at most 0.3 spacings of R/64, up to 21.08 ns)? The sphere's stretch is read at the same current radius.
- **Error e:** area that bonds in only one of the two maps, over the 2D map's area.
- **Validity** as in §87, energy balance with the bond 0.98 to 1.02.

## 5. Rule (`scripts/sphere_bond_rule.py`)

**Place** (decides; first that applies):

| Class | Rule |
|---|---|
| **invalid** | a run fails validity |
| **spring open** | α 1.25 moves the patch on R/16 by more than 0.10 |
| **place agrees** | e on R/32 at most **0.10**, and at most 0.8 × e on R/16 |
| **place close** | e on R/32 at most 0.20 |
| **place off** | anything else |

In lengths: a full disc on R/32 must end between **0.76 and 0.83 R** to agree. Planted cases: all right, also with every edge shifted by 0.005 R at random.

**Hold** (second reading, R/32): **holds** if at least half of the strength is left, **tears** below a tenth, **partly** between. If the particle still moves up by more than 5 m/s at 60 ns and the bond is not torn: "undecided".

## 6. Outcome (Peter decides)

| Place | Hold | Reading | Next |
|---|---|---|---|
| **agrees** | **holds** or partly | a bond on a real sphere, in the place an independent method predicts. **Not a converged bond:** only two useful meshes | how the hold depends on the toughness; then several particles, or finer particles only near the contact |
| **agrees** | tears | the place is right, the toughness too small even at 500 nm | Peter decides on the toughness; the place stands |
| **close** | any | roughly right, with a known error on R/32 | tables to Peter |
| **off** | any | the sharp limit cuts through the flat zone (section 7), or R/32 is too coarse | strength that grows gradually with the stretch, on the slice first |
| spring open, invalid | | | tables to Peter |

## 7. Tried before this draft

Modeller's scratch build, no committed rows, without `bond.t_off`. **Nothing bonded was run on R/32.**

| Run, Y′ 0.100 | Bonded by 21.08 ns, radius of the equal disc | e against 2D | Hold | Speed at the end |
|---|---|---|---|---|
| R/8, no bond | – | – | – | 61 m/s |
| R/8, 63 / 156 / 250 / 375 nm | 0.74 R | 0.13 | **torn** at 30 / 34 / 37 / 42 ns | 51 / 40 / 32 / 22 m/s |
| R/8, 500 nm | 0.74 R | 0.13 | **holds, 18 % left** | 1 m/s at 59 ns, still falling |
| R/16, 63 nm | 0.77 R, with holes between 0.5 and 0.8 R | 0.13 | torn at 30 ns | 40 m/s |
| 2D quads R/64, no bond | **0.80 R** predicted | | | |
| R/16, 250 nm | running, unread | | | |

- **The 2D prediction depends on the limit:** 0.92 / 0.80 / 0.69 / 0.61 R at 0.085 / 0.100 / 0.110 / 0.115 (R/64). At 0.12 almost nothing bonds.
- **The flat zone.** On R/16 with the bond the sphere's surface is stretched by 0.105 to 0.108 from 0.55 to 0.90 R, **just above the limit.** The 2D mesh has 0.12 falling to 0.10 there. If the zone falls below 0.100 on R/32, the patch shrinks to about 0.55 R. That is the slice's trap from the other side.
- **Late bonds:** without `bond.t_off` another 10 to 15 % of area bonds after the rebound has begun. The key removes them, so the bond in this check is slightly smaller than the one that held on R/8.
- Read: §84, §85 to §88, and these trials.

## 8. Self-attack

- **500 nm was chosen partly from trials on R/8,** a mesh too coarse to trust. The energy estimate is independent of it. The place does not depend on the toughness (identical patch at all five values on R/8).
- **500 nm is 5 % of the radius** and 1.6 spacings on R/32. It is an assumed number without a source; the literature check is due before any comparison with experiments.
- **The 2D prediction has no bond.** On the slice a bond lowers the stretch beside its patch by 0.01 to 0.03. A perfect particle code could therefore end somewhat inside 0.80 R.
- **On R/32 the block's stretch is about 25 % off** (§84), and the first layer is too hot. The place is decided by the sphere's surface, which stretches less; its error was not measured in §84.
- **"Agrees" could be luck:** R/8 and R/16 already lie at e = 0.13 with different patterns. That is why e must also fall.
- **The hold has no second method behind it** and only one mesh we trust. It is an observation, not a settled result.

## 9. Reported, not judged

Step of the patch R/8 to R/16 to R/32; patch by direction (0 to 90° in six sectors); time of bonding per ring; **stretch of both surfaces** per ring at 21 ns, with and without a bond, against the quads; pull over time and particle speed; opening per ring; energy taken up by the bond and by the metal; share left on R/8, R/16, R/32; R/16 at 250 nm; time and memory.

## 10. Prediction (modeller, before any bonded R/32 run)

Place: agrees 0.40, close 0.33, off 0.19, invalid 0.05, spring open 0.03. Hold on R/32: holds 0.42, partly 0.40, tears 0.13, undecided 0.05. The patch on R/32 ends between 0.72 and 0.82 R: 0.65.

## 11. Who computes

WSL A, after the freeze: preflight, F1 to F6, stage A, stage B, class, write-up as §89. Run and validity rows are committed before any patch of stage A or B is read. Only one R/32 run at a time.
Blind rules hold: simulation output only; nothing from `~/.schemeforge/`; CS-20c stays sealed.

## Amendment 1, 2026-12-29 (in force once Peter passes it on to WSL A)

Asked by WSL A in the preflight note (ba4a4d5), before any run of this check. Points 1 and 2 correct the modeller's errors. Rule, limits of the class, bond parameters, runs and prediction do not change.

1. **Rung F4:** `bond.Yp` **0.999** instead of 9. The engine refuses values from 1 up. Comparison and limit stay.
2. **2D prediction:** the run meant is **A256-600** (§84's axisymmetric quads, rebound 21.084 ns), not H1-256-600 (§81's cylinder). F6 compares A128-600 with A256-600.
3. **Engine misses (section 3):** counted are points that are really lost. The engine's own counter says what the old, replaced test would have missed; it is reported only.
   - **Lost** is a point of the block that, in two frames in a row up to 21.08 ns, lies inside a facet of the sphere with a gap of at most **0.1** spacings, while the engine has no first touch for it by the second of the two frames.
   - The geometry repeats the engine's: projection and gap along the normal of the contact's master facet, weights at least -1e-9, facets facing each other, vertices on the symmetry planes set onto them.
   - **Stop and ask** if more than 0.1 % of the points that touch are lost **and** these are more than 2 points. (0.1 % is about one point on R/16 and less than one on R/8.)
   - **Reported beside it:** the points that touch in a frame up to 21.08 ns with both surfaces above 0.101 and are not bonded. Only these could change the patch.
   - **Why 0.1 and not 0.2 spacings, and two frames:** on the modeller's scratch run R/16 (250 nm) 6 to 14 of 1000 to 1350 touching points change sides when the gap is measured along the other body's normal. That is up to 1 %, ten times the limit, without any point being lost. In 16 frames of the same run no touching point with both surfaces above 0.101 was left unbonded.
   - Not seen: a point found late between two frames.

Accepted from the note: `left` is the mean weighted with area, the median stands beside it; no restart files.

### Correction to the reasons in amendment 1, 2026-12-29 (modeller; definition and limits unchanged)

- My count used 4 points per facet; the engine has 16. Repeated with 16 on the same run (R/16, 250 nm, 16 frames to 21.3 ns): 14 to 54 of 1300 to 5392 touching points change sides with the other normal, 0.7 to 1.1 %. So the reason for the tighter definition stands.
- **Wrong was:** "0.1 % is about one point on R/16 and less than one on R/8". It is about **5 points on R/16** and about 1 on R/8. "More than 2 points" therefore matters on R/8 only.
- No touching point with both surfaces above 0.100 was left unbonded in any of the 16 frames.

## Read after the freeze: the scratch run R/16 at 250 nm (2026-12-29)

No committed rows; judges nothing and changes nothing. Finished to 44.7 ns.

| R/16, Y′ 0.100 | Patch by 21.08 ns | Hold | Speed at the end |
|---|---|---|---|
| 63 nm (section 7) | 0.77 R | torn at 28 to 31 ns | 40 m/s |
| **250 nm** | the same, 0.77 R | **torn at 37 to 38 ns** | **21 m/s** (R/8: 32) |

- Of the 14.9 nJ of upward motion at 25 ns, 2.6 are left at 250 nm and 9.2 at 63 nm. Drawn on as a straight line, the particle on R/16 would stop at about 320 nm. So 500 nm should hold there, with roughly a third of its strength left.
- **For the record, before any bonded R/32 run is read:** by this estimate "partly" is now somewhat more likely than "holds". The registered prediction (section 10) stays.

## Result (2026-12-30, stage A only; recomputed by the modeller from `sphere_bond_map.csv`: same)

- **Class: "spring open".** α 1.25 moves the patch on R/16 by **0.505** (limit 0.10). This class comes first in the rule, so R/32 could not change it. All four runs valid, no lost points.
- **Stage B was not run (Peter, 2026-12-30: "Drop the 16-hour run and draft the gradual-strength check").** So nothing is known about the bond on R/32, neither its place nor its hold.
- **Cause (WSL A's records):** from 0.45 to 0.80 R the sphere's surface is stretched by 0.104 to 0.113 with α 5 and by 0.075 to 0.092 with α 1.25. The limit 0.100 lies between.
- **Bond radius / difference to the 2D map / strength left:** R/8 0.744 R / 0.186 / 0; R/16 0.766 R / 0.135 / 0.33; R/16 with α 1.25 0.541 R / 0.572 / 0; R/16 at 250 nm 0.766 R / 0.135 / 0.
- **Prediction:** "spring open" had 0.03. Too low: §84 had shown the sphere to be sensitive to the spring, and section 7 had named the flat zone just above the limit.
- **Next:** `gradual-strength-check-2026-12-30.md` (draft).
