# Slice bond check, 2026-12-25: does a bond, and the way it tears, settle on the thin slice? (frozen)

Status: **Frozen 2026-12-25 (Peter: "Freeze the slice bond test"), as drafted in 7d824b8** (second version: bonded spots stick, bond from first contact). At the freeze only the trials of section 8 had been run, all on R/16. `kind = check`. No hunch, no budget slot. Asked for by Peter, 2026-12-25: "Draft the slice bond test", "Build the stick rule and test it".

## In plain words

- **Where we stand:** on the slice the metal's flow settles without a bond (§82, §83). A bond has not been tried with the assumed strength law.
- **What failed before:** with the old strength law the bond formed alike on every mesh but **tore** differently (§59 to §62), and sticking did not cure that (CS-23).
- **Question:** now that the flow settles, does the tearing settle too?
- **How:** whatever touches, bonds, from first contact, with the metal's own strength. While pressed, a bonded spot sticks until the metal shears. In the rebound the bond is pulled. A **tough** bond should hold, a **weak** one should tear off, on three meshes. We compare a map of **how much of the bond is left**.
- **What it cannot do:** say when real aluminium bonds. "Whatever touches, bonds" is a stand-in, so that only the tearing is tested.

## 1. The bond rule

| Item | Setting | Status |
|---|---|---|
| Who bonds | every bond point on the block whose gap to the cylinder is at most **0.2 particle spacings**, from first contact on; no start time, no stretch limit (Y′ = −10⁶, p_E = 0); a point bonds once | tolerance: **new key** `bond.gap_tol` |
| Strength σ_B | the metal's **current** flow stress there, with heat, the smaller of the two sides | **new key** `bond.track` (today it freezes at the first opening) |
| Pressed together | the point sticks: elastic up to σ_B/√3 × (share of strength left), then it slides at that stress. This sliding is **not** opening | `bond.stick`, today refused in the facet contact: **to be built there** |
| Pulled open | eq. 12a: the pull falls in a straight line to zero at δ_c. Opening counts from the gap at bonding and the slid position; damage never heals | exists, §58 |
| Toughness | **tough δ_c = 250 nm, near the limit 156 nm, weak 63 nm** | assumed numbers, not aluminium's |

- **Tolerance:** flat facets miss each other by nanometres where the surfaces touch; without it a third of the touching points missed the bond at 28 ns. §61's amendment 1 used the same 0.2. It shrinks with the mesh, so it is not a physical length.
- **Opening** in this document: the length of pull and slide together while the point is open.
- No friction where nothing is bonded.

## 2. Runs

Slice decks of §83 (assumed strength law, heat H1), 600 m/s, bond lines added, `bond.point_m = 2`, `bond.point_body = 2`, `out.points`, `out.points_ext = 1`, **end 75 ns**.

| Run | Meshes | Spring α | Role |
|---|---|---|---|
| tough, 250 nm | R/16, R/32, R/64 | 5 | judged |
| weak, 63 nm | R/16, R/32, R/64 | 5 | judged (outcome) |
| near, 156 nm | R/16, R/32, R/64 | 5 | second reading of "settles" |
| tough, 250 nm | R/32 | 1.25 | spring guard |
| tough, no tolerance; tough, `bond.track` off | R/16, R/32 | 5 | reported: what the two new keys do |
| no bond | R/16, R/32 | 5 | reported: rebound |

**Time:** R/64 took 4.2 h to 48 ns with 8 threads, two side by side (§83), so about 7 h to 75 ns; the three together 7 to 9 h: **one night.** The rest about 5 h. Check memory for three R/64 runs first; if they do not fit, near runs alone the next night.

800 m/s is not in this check.

## 3. Rungs (all must pass; a failure stops the work)

| Rung | Test | Limit |
|---|---|---|
| B1 neutral | without the new keys, the new build repeats §58's K1A05 and §83's H16-5-600 | byte for byte (known date and label spots excepted) |
| B2 planted gap | two flat blocks with a uniform gap of 0.1 and of 0.3 spacings, then pulled apart: at 0.1 every point bonds and the work is ½ σ_B δ_c per area; at 0.3 none bonds | 2 %; none |
| B3 stick | two bonded blocks pressed and sheared by 2 δ_c, then pulled apart (constant strength): shear stress ends at σ_B/√3; **the pulling work is still ½ σ_B δ_c per area** (without the stick rule the bond would be gone) | 2 % each |
| B4 track | one bonded block pair pulled to 0.4 δ_c, strength then lowered by 30 % (planted), pulled on: stress = current σ_B × (1 − opening/δ_c) | 2 % |
| B5 curved bond | K1A05 and K1U05 with all three keys: bonded area and tearing work against the exact values (ρ_A, ρ_W of §58) | 5 % |
| B6 the rule | `scripts/slice_bond_rule.py`, planted classes | all right |
| B7 time step | tough bond on R/16 at half the time step: formed patch and strength left | 0.05 each |

If a rung cannot be built as written, tell Peter before replacing it.

## 4. Quantities

Bins of 0.05 R in reference coordinates on the block, 0 to 1.2 R, from the point record at 75 ns.

- **Formed patch** `form`: share of each bin that ever bonded.
- **Strength left** `left`: `form` × (1 − median over the bin's bonded points of largest opening/δ_c), 0 where torn. 1 = untouched, 0 = gone. **This is the map that decides.**
- **Difference between two meshes:** Σ|a − b| / Σb over the bins, b the finer mesh.
- **Outcome:** Σ`left`/Σ`form` ≥ 0.5 holds, ≤ 0.1 torn, else partly.
- **Validity:** normal end; mass unchanged; speed limit of §83; energy balance **with the bond's energy and work** (B_full of §59, including the sliding work) 0.98 to 1.02; zigzag guard ≤ 0.05 spacings; Σ`left` changes by less than 0.02 of Σ`form` between 68 and 75 ns.

## 5. Rule (first that applies; in code: `scripts/slice_bond_rule.py`)

"Shrinks": the step from R/32 to R/64 is ≤ 0.10 and ≤ 0.8 times the step before (waived if both ≤ 0.04).

| Class | Rule |
|---|---|
| **invalid** | a judged run fails validity |
| **spring open** | on R/32 the spring changes the formed patch or the strength left by more than 0.10 |
| **does not form alike** | the formed patch does not shrink its step |
| **forms, tearing open** | the strength left (tough) does not shrink its step, or R/32 and R/64 disagree on the outcome of the tough or the weak bond |
| **settles** | both shrink, outcomes agree, on R/64 the tough bond holds and the weak one is torn |
| **settles, one-sided** | as "settles", but on R/64 the two do not end as "holds" and "torn" |

**Second reading of "settles":** "also near the limit" if the strength left of the 156 nm runs shrinks its step too; else "not near the limit". It does not change the class.

Planted cases with 10 % scatter in the opening: the right class in 99.4 % of trials or more. The planted "settles" has steps of 0.13 and 0.05, so the limits are not out of reach.

## 6. Outcome (Peter decides)

| Class | Reading | Next |
|---|---|---|
| **settles, also near the limit** | for the first time in this project a bond forms **and** tears the same way on two meshes, even when it is partly torn | the physical question: which places bond? Then 800 m/s |
| **settles, not near the limit** | a bond that clearly holds or clearly tears settles; whether a borderline one holds still depends on the mesh | the same, and "borderline" gets an error bar |
| **settles, one-sided** | the limit lies elsewhere than on R/16 | two more toughness values around the new limit |
| **forms, tearing open** | the tearing is not resolved although the unbonded flow is | look at where: centre, middle or rim; first suspect is the flow under the bond (section 7) |
| **does not form alike** | the contact patch depends on the mesh | the tolerance is the first suspect |
| **spring open** | | the same runs at α 1.25 |
| **invalid** | | tables to Peter |

"Settles" is a statement about our calculation, not about aluminium.

## 7. Reported, not judged

- **Flow under the bond:** §83's steps for flow, stretch and sliding with the tough bond. §83 showed settling **without** a bond; a sticking bond changes the flow from first contact.
- Strength left weighted with σ_B (the force map); σ_B per bin, and what it would be from the second particle layer (the first is too hot, §83.5).
- Largest opening per bin split into pull and slide, and when; time of tearing per bin; force over time; speed at the end.
- **Energy check:** tearing work of the whole patch against the kinetic energy of the unbonded run after lift-off.
- Formed patch against the contact half width of §83's R/256 quads at 28 ns (they have no bond, so no limit).
- Pictures: the map "strength left" on the three meshes; outlines at 28, 50 and 75 ns for the tough and the weak bond.

## 8. Tried before this draft

In the modeller's scratch build, all on **R/16** only, 600 m/s, to 75 ns, one thread. The keys of section 1 were added there (WSL A writes its own).

| Tried (sliding while pressed counts as opening, as in the old law) | Found |
|---|---|
| no bond | the cylinder lifts off and leaves at 0.040 V |
| everything bonds from first contact, δ_c 938 nm | holds. But the strength freezes at the first opening of a few nm, at any time from 0.1 to 38 ns: 190 to 1830 MPa, without order. Sliding while pressed uses up to 89 % of δ_c at the rim |
| bond where both surfaces stretch by more than 11 % (Y′ 0.1), strength growing with the stretch | bonds only inside 0.4 R, with 3 to 17 MPa; does not hold the cylinder |
| start at 28 ns, **no tolerance**, δ_c 94 / 188 / 281 nm | only two thirds of the touching points bond; the bond tears all at once (94, 188) or holds (281) |
| start at 28 ns, **tolerance 0.2** | all touching points bond, patch half width 0.86 R; strength 185 to 297 MPa |
| the same, δ_c 94 nm | tears from the rim inwards from 45 to 54 ns; a core of 0.27 R half width stays, stretched to 99 % of δ_c |
| the same, δ_c 125 / 156 / 250 nm | holds; patch 0.84 / 0.86 / 0.86 R; opening at the rim 0.12 / 0.11 / 0.10 µm, in the middle about 0.01 µm |
| energy check | rebound energy without a bond 0.24 J/m; tearing work of the patch 0.18 J/m at 94 nm, 0.24 at 125, 0.29 at 156: the limit lies where the two are equal |
| weak bond, 63 nm | tears completely: the rim at 31 to 34 ns, the rest at 44 ns |
| tough bond, tolerance 0.1 | holds; patch 0.035 smaller, opening within 0.10 |
| tough bond, α 1.25 | holds; patch within 0.04, **opening differs by 0.18** (R/16) |
| **tough bond, start 25 ns instead of 28** | **tears completely:** the rim at 31 to 32 ns, the rest at 48 to 49 ns |

**What the last rows show:** at the rim the opening is almost all sliding while the surfaces are still pressed together (0.10 of 0.11 µm in the holding run; at the earlier start all of it, 0.16 µm). So sliding after bonding tears the rim before
anything pulls on it, and how much of it there is depends on the start time. The first version of this draft called it small; that was wrong at the rim. Cure: a bonded point sticks while pressed, up to the
metal's shear strength (eq. 12).

**This was known (asked by Peter, 2026-12-25; missed when this draft was written).** §37 found that slip gathered while pressed damages the bond without any work being done, and DECISIONS 2026-11-22 calls sticking the better law. CS-23 then tried
sticking in the pair contact with the old strength law: **refuted at every δ_c**, the rebound still changed with the mesh (R/8 to R/32). So sticking cures this fault of the law, not the dependence on the mesh. What differs now: facet contact,
and a strength law and heat under which the unbonded slice settles (§83). Whether that is enough can only be read on R/32 and R/64.

| Tried with sticking | Found |
|---|---|
| δ_c 156 nm, sticking and current strength, start 28 / 15 / 0 ns | **holds each time;** patch at the end 0.86 / 0.79 / 0.83 R |
| the same, start 25 ns, sticking only (frozen strength) | holds, 0.86 R (without sticking it tore completely) |
| how much is left, 156 nm, start 28 / 15 / 0 ns | 88 / 60 / 52 % of the formed bond. So the start still matters for how far it opens; first contact is used because it needs no number |
| from first contact, δ_c 63 nm | tears completely, nearly at once, at 47 to 48 ns; the centre from 41 ns |
| from first contact, δ_c 250 nm | holds, 82 % left; most used at the centre (54 %) and at the rim (31 to 73 %), 5 to 10 % between |
| the same, α 1.25 | formed patch within 0.01, strength left within **0.07** |
| the same, tolerance 0.1 | formed patch within 0.03, strength left within **0.105** |
| energy balance with the bond | 1.0000 to 1.0009 in all eight runs with sticking |

**Read:** everything on R/16. **Nothing bonded has been run on R/32 or R/64.** The toughness values, the tolerance, the measure "strength left" and its limits were chosen after these trials.
The first choice of measure, the relative change of the opening itself, was dropped because it compares openings of 0.01 µm in the middle of the patch (α changes it by 0.34 although the bond loses hardly any strength).

## 9. Self-attack

- **"Whatever touches, bonds" is not physics.** It is the most generous rule there is. Real bonding is partial, and that rule is still missing.
- **A tough bond is an easier test:** between centre and rim it is hardly used, so much of the map is close to 1 on any mesh. The hard places are the centre and the rim, about a quarter of the patch, and the 156 nm runs. That is why they have their own reading.
- **The toughness values straddle the limit on R/16.** If finer meshes move it, the class is "one-sided", not a failure.
- **The opening is small,** about 0.01 to 0.2 µm, against a spacing of 0.16 µm on R/64. It is a difference between two surfaces that move together, so it can be finer than the spacing, but that is not guaranteed.
- **The tolerance changes the strength left by 0.105 when halved on R/16,** as much as the limit for a mesh step. It shrinks with the mesh, so its effect should too; that is an expectation, not a result.
- **The bond's edge is a crack tip,** where stress and strain keep growing with refinement (problem-formalism 2(c)). The strength left just behind it may be the last thing to settle.
- **No independent reference for the tearing.** The 2D mesh has no bond.
- **The strength comes from the first particle layer,** which is too hot: the bond is too weak by an amount that depends on the mesh.
- **A slice is not a sphere.**

## 10. Prediction (modeller)

settles 0.42, forms, tearing open 0.28, invalid 0.09, settles, one-sided 0.08, spring open 0.07, does not form alike 0.06. If "settles": also near the limit 0.4. The largest differences sit at the centre and the rim: 0.8.

## 11. Facts and relatives

- **Closest relative: CS-23** (sticking bonds, pair contact, old strength law, R/8 to R/32): refuted at every δ_c, the rebound changed with the mesh. Then §59/§60 (facet bond with a start time, old law: formed alike, tore differently), §61/§62 (slip and opening did not settle), CS-22b, CS-26 (parked: breaks in opening only).
  **What is new against them:** the strength law and heat under which the unbonded slice settles, sticking in the facet contact, the current strength, R/64, and a local map instead of the rebound.
- **Why not start with a stretch limit:** on the quads the cylinder's surface stretches by 14 % in the middle and 9 % near the edge at 28 ns. With so flat a curve, a limit in between puts the patch's edge almost anywhere.
- **Friction is not added:** sticking applies to bonded spots only, and its limit is the metal's shear strength, no new number.
- **Never done before; check first:** bond points on the slice; bond with LAW44; sticking in the facet contact; the solver's energy record with a bond on the slice; the end time of 75 ns; three R/64 runs side by side.
- The strength law is an assumption; the literature check is due before any comparison with experiments. Blind rules hold; CS-20c stays sealed.

## 12. Who computes

WSL A, after the freeze: design note and preflight, build of the three keys on a new branch, B6, B1 to B5, then the main runs with B7, validity rows, class, second reading, reported items, write-up as §85. No stop before the class if all rungs pass.

## Amendment 1 (proposed 2026-12-25, in force since 2026-12-26: Peter, "Wsl a is running with a1"; written after the rung rows, before any bonded slice run)

**Found by WSL A** (`opencourant/results/slice_bond_preflight.md` F, `slice_bond_rungs.csv`): B2 to B6 pass. B1 passes on K1A05. On H16-5-600 with 8 threads 105 bytes of `hvi_interface.bin` differ, all in four summed body forces, at most 2.3e-16 relative.
The old build differs from itself in the same four sums (113 bytes); on 1 thread new and old agree in every byte of that file. So the order in which the threads add up is the cause, not the new code.

**Amended: B1 is judged at run-to-run level,** as in bonded-impact amendment 3 (2026-12-10). New against old may differ only

- in the known date and label spots;
- on several threads, in summed body forces of `hvi_interface.bin` in which two runs of the old build differ too, by at most 1e-15 relative;

and on 1 thread every byte of that file must agree. Particle values, `tl_diag.csv` and the time history must be identical on any number of threads. **On this reading B1 passes.**

"Byte for byte" was the modeller's wording, although the same finding was already on record (§37, §59.3). The limit is relaxed after the rows were read. No bonded slice run exists yet, so it cannot steer the class. Nothing else changes.

**Noted, not changed:** a point that bonds at a gap and is then pressed flat feels no pull until it is back at that gap (preflight A: up to 125 / 62 / 31 nm on R/16 / 32 / 64). The spec says so and the trials of section 8 had it too. It shrinks with the mesh; the runs without
tolerance show its size.

## Result (2026-12-26, §85; class recomputed by the modeller from `slice_bond_map.csv`: same)

- **Class: "settles, one-sided".** Formed patch 0.014 / 0.000, strength left (tough) 0.168 / 0.025, spring guard 0.008 / 0.017. Second reading: "also near the limit" (156 nm: 0.453 / 0.051). All 17 runs valid.
- **Share left on R/16 / R/32 / R/64:** tough 0.81 / 0.96 / 0.99, 156 nm 0.52 / 0.93 / 0.98, weak **0.00 / 0.68 / 0.94**. On R/64 no bond tears, so the judged runs settle on a bond that is hardly used.
- **Shown:** a bond forms alike and holds alike on R/32 and R/64. **Not shown:** that it tears alike. The weak bond's strength left still changes by 0.279 from R/32 to R/64.
- **What the rule missed (modeller):** for the weak bond it asks only for the same outcome on R/32 and R/64, so "settles, one-sided" can be reached with a weak bond whose map has not settled. The class is not rewritten.
- **What the design got wrong (modeller):** the toughness values were chosen on R/16, and R/16 overstates the tearing. Two known reasons: the unbonded rebound carries more energy there (0.240 mJ/m against 0.177 on R/32), and the dead band
  (118 / 59 / 29 nm median) lets the cylinder start moving before the bond pulls. Without tolerance R/16 to R/32 still goes from 0.73 to 0.94, so the dead band is not the only cause.
- **Why nothing tears on R/64 (reading, not shown):** the largest average pull is 192 MPa, the bond's strength about 280 MPa. A bond that is stronger than the pull barely opens, whatever its toughness. The limit then depends on strength first.
- **Correction to section 8:** the energies there are in mJ/m, not J/m.
