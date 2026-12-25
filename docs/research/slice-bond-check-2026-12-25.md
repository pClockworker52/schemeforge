# Slice bond check, 2026-12-25: does a bond, and the way it tears, settle on the thin slice? (draft)

Status: **DRAFT, NOT READY TO FREEZE (2026-12-25):** the start time, set by hand, decides whether the bond holds (section 8, last rows). Sections 1 to 6 have to change first. `kind = check`. No hunch, no budget slot. Asked for by Peter, 2026-12-25: "Draft the slice bond test".

## In plain words

- **Where we stand:** on the slice the flow under a bond now settles (§82, §83). A bond has not been tried with the assumed strength law.
- **What failed last time (§59 to §62, old strength law):** the bond formed alike on every mesh, but it **tore** differently, because the sliding and opening of the surfaces did not settle.
- **Question:** with a flow that settles, does the tearing settle too?
- **How:** just before the rebound, everything in contact bonds with the metal's own strength. During the rebound the bond is pulled open. We run a **tough** bond that should hold and a **weak** one that should tear off, on three meshes.
- **What it cannot do:** say when real aluminium bonds. That everything in contact bonds is a stand-in so that only the tearing is tested. Which places bond is the next question.

## 1. The bond rule

| Item | Setting | Why |
|---|---|---|
| Who bonds | every bond point on the block whose gap to the cylinder is at most **0.2 particle spacings** at or after the start time | see "tolerance" below |
| Start time | **28 ns** on all meshes, 3 ns before the rebound (31.0 to 31.3 ns) | bonding from first contact gives random strengths and lets sliding eat the bond (section 8) |
| Strength σ_B | the metal's flow stress at that spot, with heat, frozen when the bond first opens (as eq. 12a, with Y′ = −10⁶, p_E = 0) | about 190 to 300 MPa on R/16 |
| Tearing | eq. 12a's law per area: the pull falls in a straight line to zero at the opening δ_c, counted from the gap at bonding; a torn point stays torn | exists, §58 |
| Toughness | **tough δ_c = 156 nm, weak δ_c = 63 nm** | below and above the limit seen on R/16; assumed numbers, not aluminium's |
| No friction, no stick rule | bonded points may slide while pressed, and that counts as opening | after 28 ns this is small |

**Tolerance (the only change to the solver).** Today a point bonds only where the surfaces overlap. At 28 ns the overlap is below a nanometre, less than the flat facets' own error, and a third of the touching points miss it.
§61's amendment 1 met the same and used 0.2 spacings. New key `bond.gap_tol` (default 0 = today's behaviour); the opening is counted from the gap at bonding. It shrinks with the mesh, so it is not a physical length.

## 2. Runs

Slice decks of §83 (assumed strength law, heat H1), 600 m/s, bond lines added, `bond.point_m = 2`, `bond.point_body = 2`, `out.points`, `out.points_ext = 1`, **end 75 ns**.

| Run | Meshes | Spring α | Role |
|---|---|---|---|
| tough, 156 nm | R/16, R/32, R/64 | 5 | judged |
| weak, 63 nm | R/16, R/32, R/64 | 5 | judged (outcome only) |
| tough, 156 nm | R/32 | 1.25 | spring guard |
| middle, 94 nm | R/16, R/32, R/64 | 5 | reported: near the limit, where the patch tears partly |
| no bond | R/16, R/32 | 5 | reported: rebound speed |

**Time:** R/64 took 4.2 h to 48 ns with 8 threads (§83), so about 7 h to 75 ns, three side by side: **one night.** The rest about 5 h before it.

800 m/s is not in this check: the rebound is not sharp there, so it needs its own start time.

## 3. Rungs (all must pass; a failure stops the work)

| Rung | Test | Limit |
|---|---|---|
| B1 neutral | without `bond.gap_tol`, the new build repeats §58's K1A05 and §83's H16-5-600 | byte for byte (known date and label spots excepted) |
| B2 exact bond | K1A05 and K1U05 with `bond.gap_tol = 0.2`: bonded area and tearing work against the exact values (ρ_A, ρ_W of §58) | 5 % |
| B3 planted gap | two flat blocks with a uniform gap of 0.1 and of 0.3 spacings, then pulled apart: at 0.1 every point bonds and the work is ½ σ_B δ_c per area; at 0.3 none bonds | 2 %; none |
| B4 formed patch | half width of the bonded patch on R/64 against the contact half width of the R/256 quads at 28 ns (§83's reference, frames kept) | 0.05 R |
| B5 time step | tough bond on R/16, half the time step: patch and opening | 0.04 each |
| B6 the rule | `scripts/slice_bond_rule.py`, planted classes | all right |

B4 is read after the validity rows of the main runs, before the opening is.

## 4. Quantities

Bins of 0.05 R in reference coordinates on the block, 0 to 1.2 R, all from the point record at 75 ns.

- **Formed patch** `form`: share of each bin that ever bonded.
- **Opening** `kappa`: the largest opening a point has seen, median over the bin's bonded points, in µm. This is what decides tearing, and unlike the patch it changes smoothly.
- **Holds:** no bin with `form` ≥ 0.5 has lost more than half its bond at 75 ns.
- Differences between two meshes: for the patch the area that differs as a share of the patch; for the opening Σ|κ_a − κ_b| / Σκ_b over bins half bonded in both.
- **Validity:** normal end; mass unchanged; speed limit of §83; energy balance **with the bond's energy and work** (B_full of §59) 0.98 to 1.02; zigzag guard ≤ 0.05 spacings; the patch changes by less than 0.02 between 68 and 75 ns in the tough and weak runs.

## 5. Rule (first that applies; in code: `scripts/slice_bond_rule.py`)

"Shrinks": the step from R/32 to R/64 is ≤ 0.10 and ≤ 0.8 times the step before (waived if both ≤ 0.04).

| Class | Rule |
|---|---|
| **invalid** | a judged run fails validity |
| **spring open** | on R/32 the spring changes the patch or the opening by more than 0.10, or the outcome |
| **does not form alike** | the formed patch does not shrink its step |
| **forms, tearing open** | the opening does not shrink its step, or R/32 and R/64 disagree on whether the tough or the weak bond holds |
| **settles** | formed patch and opening shrink, outcomes agree, the tough bond holds and the weak one does not |
| **settles, one-sided** | as "settles", but both bonds hold or both tear on R/64 |

Planted cases with 3 % scatter: the right class in 99.7 % of trials or more.

## 6. Outcome (Peter decides)

| Class | Reading | Next |
|---|---|---|
| **settles** | for the first time a bond in this project forms **and** tears the same way on two meshes | the physical question: which places bond? Then 800 m/s |
| **settles, one-sided** | the tearing settles, the limit lies elsewhere than on R/16 | two more toughness values around the new limit |
| **forms, tearing open** | the opening is not resolved although the flow is | look at where (rim or core); the bonded rim is the suspect |
| **does not form alike** | the contact patch at 28 ns depends on the mesh | the gap tolerance or the start time is the fault, not the bond |
| **spring open** | | the same runs at α 1.25 |
| **invalid** | | tables to Peter |

"Settles" is a statement about our calculation, not about aluminium.

## 7. Reported, not judged

- The 94 nm runs: patch over time, what survives. **The hardest number, because it sits at the limit.** Largest δ_c that tears and smallest that holds, per mesh.
- **Energy check:** the bond should hold when tearing it costs more than the rebound carries: ½ σ_B δ_c × patch against the kinetic energy of the unbonded run after lift-off.
- Strength σ_B per bin, and what it would be from the second particle layer (the first is too hot, §83.5).
- Opening split into pulling and sliding; time of tearing per bin; force over time; speed at the end; gap at bonding in nm.
- Pictures: outlines at 28, 45 and 75 ns for the tough and the weak bond.

## 8. Tried before this draft

In the modeller's scratch build, all on **R/16** only, 600 m/s, to 75 ns. The tolerance was added there as in section 1 (gfortran; WSL A writes its own).

| Tried | Found |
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
anything pulls on it, and how much of it there is depends on the start time. "After 28 ns this is small" (section 1) is wrong at the rim. Candidate cure, not built or tried in the facet contact: a bonded point sticks while pressed, up to the
metal's shear strength (eq. 12, option `bond.stick`, so far only in the pair contact).

**This was known (asked by Peter, 2026-12-25; missed when this draft was written).** §37 found that slip gathered while pressed damages the bond without any work being done, and DECISIONS 2026-11-22 calls sticking the better law. CS-23 then tried
sticking in the pair contact with the old strength law: **refuted at every δ_c**, the rebound still changed with the mesh (R/8 to R/32). So sticking cures this fault of the law, not the dependence on the mesh. What differs now: facet contact,
and a strength law and heat under which the unbonded slice settles (§83). Whether that is enough can only be read on R/32 and R/64.

**Read:** everything on R/16, including patch and opening. **Nothing bonded has been run on R/32 or R/64.** The toughness values, the start time and the tolerance were chosen from these trials.

## 9. Self-attack

- **The start time is put in by hand.** Real bonds form during the impact, not 3 ns before the rebound. It is there because the old choice spoils the strength and the sliding, and it is the first thing a physical rule has to replace.
- **The toughness values straddle the limit on R/16.** If finer meshes move the limit, the class is "one-sided", not a failure.
- **The opening is small, 0.1 µm at the rim,** less than one spacing on R/64 (0.16 µm). It is a difference between two surfaces that move together, so it can be finer than the spacing, but that is not guaranteed.
- **The bond's edge is a crack tip,** where stress and strain keep growing with refinement (problem-formalism 2(c)). The opening behind the tip should settle, the tip's strain not.
- **No independent reference for the tearing.** The 2D mesh has no bond. Only the formed patch is checked against it (B4).
- **The strength comes from the first particle layer,** which is too hot. This makes the bond weaker near the rim by an amount that depends on the mesh.
- **A slice is not a sphere,** and on the sphere the opening is probably smaller still.

## 10. Prediction (modeller)

settles 0.40, forms, tearing open 0.27, settles, one-sided 0.15, spring open 0.08, does not form alike 0.05, invalid 0.05. The rim opens more on finer meshes: 0.6.

## 11. Facts and relatives

- **Closest relatives:** §59/§60 (contact-only bond with a start time on the sphere, old law: formed alike, tore differently), §61/§62 (slip and opening did not settle there), CS-22b and CS-23 (pair contact), CS-26 (parked: bond that breaks in opening only).
  **What is new against them:** the strength law, heat, the gap tolerance, R/64, and the late start.
- **Why not start with a stretch limit:** on the quads the cylinder's surface stretches by 14 % in the middle and 9 % near the edge at 28 ns. With so flat a curve, a limit in between puts the patch's edge almost anywhere (bond note, section 2: a threshold needs few places near it).
- **Why no friction:** §79, and the sliding error on the sphere is the mesh's (sphere check, Result of amendment 1).
- **Never done before; check first:** bond points on the slice; bond with LAW44; the solver's energy record with a bond on the slice; the end time of 75 ns.
- The strength law is an assumption; the literature check is due before any comparison with experiments. Blind rules hold; CS-20c stays sealed.

## 12. Who computes

WSL A, after the freeze: preflight, build of `bond.gap_tol`, B6, B1, B2, B3, then the main runs with B5, validity rows, B4, then patch and opening, class, reported items, write-up as §85. No stop before the class if all rungs pass.
