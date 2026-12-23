# Thin-slice check, 2026-12-22: does the substrate surface flow have a limit, and does the hourglass spring hide it? (frozen)

Status: **done 2026-12-23: "not only the spring", see Results. Frozen 2026-12-22 (Peter: "Freeze slice spec"), as drafted in d6540c1; amendments 1 (pre-data) and 2 (before any u of S32-5) at the end.** Nothing had been run at the freeze. `kind = check`. No hunch, no budget slot. No bond anywhere in it.
Origin: Astra's thin cylinder and Gemini's independent 2D reference (scout/bond-triage-2026-12-22.md, sections 8–9).

## In plain words

- **Problem:** in 3D the substrate surface under the particle flows outward by an amount that keeps growing with refinement.
  We cannot refine beyond R/32, and the ladder in §77 was too short to tell "levels off" from "keeps growing".
- **Idea:** replace the sphere by a cylinder and simulate a slice three particles thick. It costs about 3 % of the 3D run at the
  same mesh, so R/64 becomes affordable and the ladder gets two steps longer.
- **Answer it gives:** one of "levels off", "keeps growing", "the spring is not the whole story", "floor" or "unclear", plus a
  comparison with an independent 2D mesh.

## 1. Host

Same solver, contact, material and spring as the 3D host B (§61, §63, §77). Only the shape changes.

| Item | Setting |
|---|---|
| Particle | cylinder, R = 10 µm, axis along y; half model (plane x = 0); same construction as the sphere, drawn in x–z |
| Substrate | 3.5R wide (half) × 3R deep, bottom fixed, F2 surface layers |
| Slice | **three particle layers in y**, planes at y = 0 and y = 3 s; y motion blocked on every particle (`/BCS`): exact plane strain |
| Speed, material | 600 m/s, P-HG-Al |
| Numerics | `tl.visc_q1` 0.1, stfac 3, bond off, contact frictionless; all as host B |
| End | 1.2 D/V = 40 ns; frames every 0.01 D/V |
| Engine | `cs22-facetplane` e78eb43c1 (keys-off neutral, §73); no code change expected |

**Three points checked in the source while drafting:**
1. **Three layers is the minimum.** The engine refuses parallel symmetry planes closer than the kernel reach, 2.245 s
   (`tl_mod.F90`, fork).
2. **The host's edge weights would load the three layers unevenly** (1.125 / 0.75 / 1.125 instead of 1 / 1 / 1; own
   arithmetic). So every skin vertex takes the mean over the three layers, plus a constant y offset that puts it on its
   plane (`contact.facet_offset = on`). In x and z the weights stay those of host B.
3. **`tl.force_dump` writes the hourglass force per particle at three chosen cycles only.** That is enough for the reported
   work measure in section 5.

## 2. Runs

x = α·s in units of R/16 at α 5, as §77. "Off" means thermal softening off (`MAT_TMELT` = 10²⁰, as §48).

| Mesh | α 5 | α 2.5 | α 1.25 |
|---|---|---|---|
| R/8 | control (x = 2) | – | – |
| R/16 | x = 1 | 1/2 | 1/4 |
| R/32 | 1/2 | 1/4 | 1/8 |
| R/64 | 1/4 | 1/8 | **1/16** |

The R/16–R/64 grid runs twice, softening on and off: 18 runs, plus R/8 with softening on.

**Quad reference (plane strain, `N2D3D = 2`, `Isolid = 17`), softening off:** the same half cylinder and block at h = R/32, R/64
and R/128, at 100, 200, 300 and 400 m/s. At 600 m/s these meshes tangle (§8, §25), so the reference is made at a lower speed:
- **V_q** is the highest speed at which all three meshes reach rebound and u changes by at most 0.05 from R/64 to R/128 (ε,
  section 4).
- The slice then runs at V_q, softening off: R/16 and R/32 at α 5, 2.5, 1.25.

**Order:** rungs → quads → control → main grid (R/16, R/32, then R/64) → slice at V_q. Each run row is committed before
any u is read.

**Cost** (scaled from B32: 1.24 million particles, 20.6 h on 24 threads; not measured):

| Runs | Particles each | Time |
|---|---|---|
| R/8, R/16 | 2 300, 9 300 | minutes |
| R/32 (6) | 37 000 | about 1 h each on 8 threads |
| R/64 (6) | 148 000 | about 9 h each on 8 threads, three at a time: **about 18 h in all** |
| slice at V_q | up to 37 000 | a few hours |
| quads (12) | – | minutes to about an hour each |

Together about one to one and a half days of machine time. R/128 is not planned (about 24 h per run on all threads).

## 3. Rungs (all must pass; a failure stops the work)

| Rung | Test | Limit |
|---|---|---|
| S1 three layers act as one | R/16: largest x or z difference between the layers of a column at t_rb | 10⁻³ s |
| S2 thickness does not matter | R/16 with five layers against three: ε(u) | 0.005 |
| S3 the measuring code | planted surface fields: u recovered; a planted zigzag of 0.1 s is flagged, the smooth field is not | 10⁻³ R; both right |
| S4 the class rule | planted series: a levelling one (1/u linear in x) and a logarithmic one, through the class code | "levels off" and "keeps growing" |
| S5 quads in plane strain | elastic cylinder at 20 m/s: contact half-width against Hertz line contact at the measured peak force | 10 % at R/64, and closer than at R/32 |

Plane-strain quads have never been used in this project; S5 is their first test. Validity of every slice run is as §77:
normal end, energy balance 0.98–1.02, no particle above 3 V, mass unchanged.

## 4. Quantities and classes

**u(b):** x displacement of the substrate surface points at the run's own t_rb (first record with cylinder z-momentum ≥ 0; nearest
frame), in bins of 0.05 R, bins 0–18, equal weights. **No contact selection:** the γ selection thinned out as α fell in §77. If the
control's contact is narrower than 0.95 R at t_rb, the last judged bin is the last one inside it, fixed from the control
before the main grid.

- **Change between two runs:** ε(a, b) = Σ|u_a − u_b| / Σ|u_b|.
- **Step per halving of the spring, on one mesh:** J(x → x/2) = Σ|u(x/2) − u(x)|.
- **Ratios:** q16, q32, q64 = second step / first step on R/16, R/32, R/64. A levelling flow gives falling ratios; a logarithm
  gives 1.
- **Collapse:** C = Σ|u_R/32 − u_R/64| / J at equal x (1/4 and 1/8), with J the R/64 step from that x to x/2. Holds if ≤ 0.25,
  as §64. The R/16 pairs are reported. Signed sums are reported beside every absolute one.
- **Disorder guard:** the particle-to-particle zigzag of u_x and u_z along x in layers 1–3 (fourth difference / 16, RMS over
  the judged bins) ≤ 0.05 s. It replaces the A_hg guard, which measured against the stiff-spring result and counted real curvature
  as disorder (host triage 2026-12-17). A_hg is reported.

**Gate G (is the slice a fair stand-in?):** at α 5, softening on, ε(R/32, R/16) must be ≥ 0.12. That is half the 3D value of 0.24
(own computation from §61's rows). If not, the slice does not show our problem: stop and ask.

**Classes (first that applies), judged for softening off; the same rule for softening on is reported beside it:**

| Class | Rule |
|---|---|
| **floor** | any run of the grid on R/32 or R/64 fails validity or the guard |
| **not only the spring** | C > 0.25 at x = 1/4 or 1/8 |
| **levels off** | q64 ≤ 0.75 and q32 ≤ 0.85 |
| **keeps growing** | q64 ≥ 0.9 |
| **unclear** | anything else |

**Can this rule tell them apart?** Checked on synthetic series: the two levelling curves that fit our 3D data (ratios 0.66 / 0.59 and
0.73 / 0.62 for q32 / q64) against a logarithm (1 / 1). With 10 % random scatter on each step the wrong one of the two comes out in
under 1 % of trials, with 15 % in at most 5 %; the rest is "unclear". A slowly levelling curve (0.91 / 0.74) mostly gives
"unclear".

**Reference class (at V_q):** ε against the quads for each slice run.

| Class | Rule |
|---|---|
| agrees | ε falls as x falls, and is ≤ 0.10 at x = 1/8 |
| overshoots | at x = 1/8 the slice flows further than the quads by more than 0.10 |
| off | anything else |
| no reference | no speed qualifies as V_q |

## 5. Reported, not judged

- u at fixed α from mesh to mesh (the plain refinement test), and u at S16-5's t_rb for every run.
- **Work of the spring against the outward flow:** hourglass force times the smoothed particle velocity (five-point mean
  along x) in the top 0.25 R, against the plastic power there; at 0.25, 0.5 and 0.75 t_rb, on R/16 and R/32.
- Depth profile of the displacement (whole layers sliding), contact half-width, rebound time, ε_p,max, energies, A_hg.
- For "levels off": the extrapolated limit and how far R/64 at α 5 is from it.

## 6. Outcome (Peter decides)

| Result, softening off | Reading | Next |
|---|---|---|
| levels off, reference agrees | the flow has a limit and the spring hides it | a spring-free formulation (stress points) is worth its effort; first its zero-energy test on paper, then 3D |
| levels off, overshoots or off | the ladder settles on the wrong value | no build; find the difference to the quads first |
| levels off, no reference | a limit, not confirmed | as row 1, but the reference comes before any build |
| keeps growing | no limit within reach, even without softening | **reason 2 of the proposed stopping rule is met for the slice**: my advice would be to stop bonding on this host. Converged quads at V_q would hint that another method could still work |
| not only the spring | mesh and spring act separately | tables to Peter; removing the spring alone would not be enough |
| floor | the spring cannot be lowered far enough | tables to Peter; R/128 at α 5 and 2.5 is the priced alternative |
| unclear | | tables to Peter |

**Softening on against off:** if "off" levels off and "on" does not, softening is the obstacle, and the closed length route gets a
reason to be reopened. If both agree, softening is not the issue.

The 3D softening-off run at R/32 (bond note, section 6) waits for this result.

## 7. Self-attack

- **A cylinder is not a sphere.** The flow is two-dimensional and there is no hoop stretch. A good result does not prove 3D;
  "keeps growing" is strong evidence against 3D, not proof. Gate G checks only that the symptom is the same.
- **Weakening the spring is not refining.** The collapse check tests that at x = 1/4 and 1/8. x = 1/16 rests on one run.
- **The reference is at another speed.** Agreement at V_q does not carry over to 600 m/s, where the edge deforms far more. It
  may also be too gentle to show the drift.
- **The quads have a contact edge of their own** that can fail; hence the convergence rule for V_q.
- **Waves decay more slowly in two dimensions,** so reflections from the block matter more. They are the same on all meshes, and
  the quads use the same block.
- **The guard limit of 0.05 s is a choice.** S3 shows only that it catches 0.1 s.
- **t_rb shifts with α;** hence the reported u at a fixed time.

## 8. Prediction (modeller, before any run)

floor 0.20, not only the spring 0.15, levels off 0.30, keeps growing 0.15, unclear 0.20. Separately: gate G passes 0.85; V_q is
at least 200 m/s 0.6.

## 9. Facts and relatives

- **Never read or used before; check the output first:** two parallel planes with TLSPH and facet contact in one deck; skin
  weights averaged over three layers with a y offset; `N2D3D = 2` with `Isolid = 17`, LAW4 and `/INTER/TYPE5`; blocked
  y motion on a whole TLSPH model; whether the starter's own SPH symmetry accepts planes 3 s apart; the F2 layers on a slice.
- **Closest relatives:** §64 (collapse), §77 (α ladder, floor on R/16), §76 (three boundary treatments), §48 and §63 (softening
  off), §8 and §25 (axisymmetric quads tangle), Gemini's 2D strip (2026-12-17, never built), outside review step 3 (quads
  against TLSPH at low speed, not done).
- Blind rules hold: simulation output only, nothing from `~/.schemeforge/`, CS-20c sealed.

## 10. Who computes

WSL A, after the freeze:
1. **Preflight**, committed before any run: the points of section 9, the deck builder, one starter run per deck type, the u,
   guard and class code with S3 and S4, a cost check on R/16, the disk plan. A failure here is a question to the modeller, not
   a workaround.
2. S1, S2, S5; then the quads and V_q.
3. Control and gate G. **Stop and report.**
4. Main grid, then the slice at V_q: run, validity and guard rows before any u.
5. Classes with committed scripts, reported items, write-up as §78 (deviations first).

## Amendment 1 (2026-12-22, modeller, pre-data; questions from WSL A at §78 interim 48bcc4f)

State of knowledge: preflight only. No rung S1, S2 or S5, no quad, control or grid run exists; no u of any run has been read.
Known were the deck and skin rows, S3, S4 and four short engine checks (set-up quantities and timings).

**Answers**

1. **Skins (Q1): option (a).** Raise `mw` in `hvi_facet.F90` from 16 to 40 on a new fork branch from `cs22-facetplane`
   e78eb43c1; `mp` = 6 mw follows. Nothing else changes. Read by the modeller in that source: `mw` sizes only the weight
   arrays, the read and the stop test, and a line of 40 weights fits the 4096-character buffer. The new build replaces
   e78eb43c1 for **every** slice run.
   - **Neutrality, before any rung:** T-A0, and the host B16 deck to 0.10 D/V on one thread with both builds. Every result file
     identical, in the sense of §65's amendment 1 item 1. Otherwise stop and ask.
   - Reason against (b): at R/16 five columns give Σ|w| 29.8 against 4.0–4.6 on the other meshes. That is a mesh effect made by
     the skin, in a check that is about mesh effects.
2. **Cylinder columns (Q2): 8,** on every mesh and for three and five layers. Their reach is about 2.3 s, close to the 2.0 s of
   host B's 16 particles (half-space count, own arithmetic). Six columns would match the reach but not the conditioning (up to 778
   against 88). The skin and deck rows are regenerated and committed before the rungs.
3. **S3 on R/8 (Q3): not required.** The u of R/8 enters no gate and no class. The 2.8·10⁻³ R is stated beside it wherever it
   is reported. S3 stays required on R/16, R/32 and R/64.
4. **Readings (Q4):** T1 confirmed. T3 confirmed: the largest of the six values, which is stricter than a pooled RMS; all six
   reported. The quad block is confirmed with item 7 below.

**Corrections to the spec (errors of the modeller, found while answering)**

5. **Gate G used two different denominators.** The 3D value 0.24 is Σ|u_B32 − u_B16| / Σ|u_B32| (§61 rows, γ 0.2, bins 0–18: 0.241).
   ε(R/32, R/16) as defined in section 4 divides by the coarse mesh, which gives 0.317 for the same rows. **The gate is
   ε(R/16, R/32) ≥ 0.12, divided by R/32,** which is half the 3D value as intended and stricter than the text. In addition the signed
   sum must be positive (R/32 flows further out than R/16); a drift inwards is not our problem. The same rule holds everywhere:
   divide by the finer mesh, so V_q's test is ε(R/64, R/128) ≤ 0.05, and by the quads in the reference class.
6. **Run times were given in D/V, but the contact time is not proportional to D/V across speeds.**
   - *Slice at 600 m/s:* 40 ns stays. If a control run has no t_rb by then, the end is raised for **all** runs to 1.3 times the
     latest control t_rb, before the main grid, and the control is rerun.
   - *Quads at 100–400 m/s:* end 80 ns; if a run has no rebound by then, double it. Frames every 0.333 ns, as the slice at 600 m/s,
     so the nearest-frame error is the same.
   - *Slice at V_q:* frames every 0.333 ns, end 1.3 times the latest quad t_rb at V_q.
   - *S5:* its own end time, long enough for the peak force; stated in its deck row.
7. **The graded quad block does not refine far out:** its outermost cell is about 0.3 R on all three meshes, so the convergence
   test cannot see an error from there. **Extra run at V_q:** R/64 with uniform h over the whole block (about 43 000 quads). If it
   differs from the graded R/64 by ε > 0.02, uniform blocks replace the graded ones at V_q on all three meshes, and V_q's test is
   repeated on them.
8. **Last judged bin:** "the control" in section 4 means R/16 and R/32; the smaller contact half-width of the two at t_rb decides.
   R/8 does not.

**Unchanged:** the grid, the classes and their limits, the guard limit, the outcome table, the prediction, the stop after gate G.
WSL A's two deviations (§78.4) are accepted.

## Amendment 2 (2026-12-22, modeller; questions from WSL A at §78.9, 00cc8e5)

State of knowledge: rungs passed, V_q = 200 m/s, controls R/8 and R/16 valid and their u read, S32-5 invalid by the 3 V limit.
**The u of S32-5 has not been read by anyone,** and no main-grid run exists. Items 1 and 2 change rules after S32-5's validity,
speed and contact rows were seen; that is their weakness, and the write-up says so.

1. **Speed limit (Q1): neither (a) nor (b) as proposed; the limit follows the contact edge.** A slice frame at time t may not hold a
   particle faster than

   > max( 3 V, 1.5 · v_edge(t) ),  v_edge = V √(R / (2 V t)).

   v_edge is the speed at which the edge of the undeformed cylinder's contact runs outward; it holds for a sphere as well.
   - **Why the early peak is not a blow-up** (modeller's check on `thin_slice_speed.csv`): from the moment a mesh resolves the
     edge, the fastest particle sits at the edge and moves at v_edge. The ratio is 0.63–0.83 on R/8 (from 2.3 ns), 0.83–1.02 on R/16
     (from 1.3 ns) and 0.83–1.09 on R/32 (from 1.0 ns, up to 4 ns). S32-5's 3.12 V is 1.08 v_edge. The peak grows with refinement because
     a finer mesh sees the edge earlier, when it is faster.
   - **The 3 V rule was never tested against this in 3D.** The 3D hosts wrote frames every 1.33 ns, the slice every 0.33 ns. Read
     at the 3D spacing, S32-5's largest speed is 2.06 V, against 1.98 V on B32.
   - **Why not (b):** it leaves the first 0.1 t_rb without any limit. This rule covers every frame, and from 2.1 ns on it is the
     old 3 V. The factor 1.5 is a choice; the largest ratio seen between 1.0 and 4.0 ns is 1.09.
   - Reported per run: the largest speed, the largest |v| / v_edge between 1 and 4 ns, and the largest speed after 0.1 t_rb.
   - S32-5 is re-decided from its output, without a rerun. Energy, mass, termination and guard rules are unchanged.
2. **Last judged bin (Q2): (b), bin 18, fixed for every run of the check.** The largest contact half-width up to t_rb decides
   (1.28 / 1.32 / 1.36 R). This is the 3D rule: §61 and §63 took every point that had been in contact **by** t_rb, not the ones still
   loaded at t_rb, and gate G's 3D figure rests on it. Item 8 of amendment 1 departed from that without a reason.
   - Safeguard: gate G, the ratios, C and the class are also computed on bins 0–14 and reported. If the class differs between
     the two ranges, the class is **unclear**.
3. **End time (Q3): 48 ns for every remaining slice run at 600 m/s.** The three controls are not rerun: they have a t_rb, and the end
   time does not change what happens before it. A run without t_rb by 48 ns is repeated to 60 ns. The slices at V_q end at
   1.3 × 22.42 = 29.2 ns (amendment 1 item 6).
4. **Go on without a stop if gate G passes.** Order: rules above in code, committed → S32-5 re-decided → its u → gate G. If it
   passes, start the main grid. If it fails, or S32-5 is still invalid, stop and ask.
5. **Second, rougher reference, reported only.** At V_q the quad surface moves by at most 0.028 R, less than half a particle
   spacing at R/16, so agreement there says little. After everything else: the slice at **300 m/s**, softening off, R/16 and
   R/32 at α 5, 2.5, 1.25, against Q128-300 (surface motion up to 0.11 R). The quads are **not** converged there: ε is 0.069 from R/32 to
   R/64 and 0.110 from R/64 to R/128. A difference below about 0.1 therefore means nothing. The reference class stays at V_q.
6. **Accepted:** the deviations of §78.10. S5 counts as passed by reading T7, which was fixed before the run; the write-up keeps the
   note that the outermost loaded node reads 1.15 a_H.

## Results (2026-12-23, §78; rows to e3f5480, class and reference recomputed by the modeller)

**Class: not only the spring** (softening off, judged; the same with softening on and on bins 0–14). **Reference at 200 m/s:
overshoots.** Gate G passed (0.174 ≥ 0.12). My prediction gave this class 0.15.

| Quantity (softening off, bins 0–18) | Value | Limit | Recomputed |
|---|---|---|---|
| C at x = 1/4, 1/8 | 0.473, 0.668 | ≤ 0.25 | yes |
| q16, q32, q64 | 0.785, 0.892, 0.816 | – | yes |
| ε against the quads at 200 m/s, R/32, α 5 / 2.5 / 1.25 | 0.437 / 0.606 / 0.738 | ≤ 0.10 at x = 1/8 | yes |

**The assumption behind this check was wrong.** It took the spring for the thing that hides a limit. At 200 and 300 m/s a weaker
spring moves the slice **further from** the independent quads, on both meshes. The spring holds back an outward flow that is already
too large. At 200 m/s refining at fixed α moves the slice towards the quads, but at R/32 it is still 44 % off at α 5.

**Observations by the modeller, post hoc, no rule set** (`scripts/surface_layer_check.py`, from the committed rows):

1. **At 200 m/s the excess sits in the top three to four particle layers, not in a fixed depth.** At 0.5 R the slip between
   neighbouring layers falls off within about four layers on R/16 **and** on R/32 (α 1.25: 0.018 / 0.010 / 0.004 R and
   0.012 / 0.007 / 0.003 R). Below that the slices agree to about 10 % whatever α is. A layer that follows the spacing is numerical.
2. **At 600 m/s the slip per layer hardly depends on the mesh** (0.5 R, α 5: 0.033 / 0.028 / 0.024 R on R/16 / R/32 / R/64). The shear
   strain at the surface therefore grows with refinement (0.5 / 0.9 / 1.6). At 0.23 R depth u is 0.36 / 0.38 / 0.35 R.
3. **The mean flow is settling, its shape is not.** At fixed α the bin mean's step from R/32 to R/64 is 0.48–0.64 times its step
   from R/16 to R/32 (softening off; 0.50–0.71 on). The peak keeps rising and moves inwards.
4. **The bulk agrees with the quads:** t_rb at 200 m/s is 22.33 ns (R/32) against 22.42 ns.
5. **One candidate cause tested on paper and refuted:** the particle operator does not have a soft layer at a free surface by itself.
   Under a uniform surface shear the slip between layers 1 and 2 is 0.5–0.8 of the exact value and layer 1 as a whole moves less than exact, with and without spring.
   Not covered: varying load along the surface, plastic flow, the contact.

**What it does not show:** whether the quads have such a layer too (their depth profile was not read), and what drives it. The quads
are one method. A cylinder is not a sphere.

**Consequences (modeller):** stress points are no longer supported as the next build: they were meant to remove the spring's error, and
the spring is not the main error. Reason 2 of the proposed stopping rule is not met to the letter ("keeps growing" did not come out), but
its purpose is: no result here gives a route to a converged surface flow. Peter decides.
