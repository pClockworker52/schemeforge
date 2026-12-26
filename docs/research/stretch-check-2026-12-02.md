# Stretch check, 2026-12-02: where does the material at the switch radius end up? (CS-20c option E; frozen)

Status: **frozen 2026-12-02 (Peter: "freeze"), as drafted in f348ec8.** Nothing below had been computed at the freeze. `kind = check`; no hunch, no budget slot.

**Why.** Peter, chat 2026-12-02, on the CS-20c options ([cs20c-options-2026-12-02.md](cs20c-options-2026-12-02.md)):
"E of course B is also okay." CS-20c's constant k = 2.72 is calibrated on six particles after all ring values had been
seen. Its mechanism says the unbonded centre is the material inside the switch radius a_c ≈ 1.14 R sin β_c
(switch-check-2026-11-18, quads, converged), stretched outward as the particle flattens. The only stretch number so
far is "about 1.9", the linear stretch of the particle's pole in one Ti-6Al-4V run (§26, A/A₀ ≈ 3.6). So
1.13 × 1.9 ≈ 2.15 is a rough coincidence, not a prediction. This check asks whether the simulation gives a converged
stretch **at a_c itself**. If it does, k_sim = (a_c / R sin β_c) × λ is a constant derived without any ring
measurement.

**Where this sits (Peter's two-run idea, switch-check-2026-11-18).** The goal is a contact that bonds or rebounds by
itself, so that v_cr comes out of the model (route R-b, options note). The chain:
1. a run **without bonding** gives the kinematics: a(t), the switch radius a_c, where surface material moves;
2. CS-20c gives **where bonding is allowed**: not inside r_in = k R sin β_c, where the oxide stays;
3. a run **with bonding** (the cs12 law of §26 / §30 / CS-23) bonds only outside r_in, then holds or breaks during
   spring-back; bond or rebound, and so v_cr, follow. Today its thresholds Y′, p_E are placeholders, and §26 found that
   none gives a ring.

This check is step 1 feeding step 2: if it passes, step 3 needs no k fitted to the literature. **Assumption, one-way:**
the stretch of the centre is taken from a run without bonding, so bonds forming in the ring are assumed not to change
how the centre spreads. The bonded runs of §30 / CS-23 that could test this are deleted; a bonded rerun is the
follow-up if this check passes.

**Resolution concern (options note, E).** a_c = 1.285 µm is about 1, 2 and 4 spacings at R/8, R/16 and R/32. The
check does not need TLSPH to resolve the switch: a_c comes from the quads. TLSPH only has to give a smooth Lagrangian
map from the initial to the final radius of surface material near the axis, and that map is evaluated at a_c.

## 1. Data (existing runs, no new engine time)

The §45 runs AL08off, AL16off and AL32off: Al–Al, P-HG-Al, R = 10 µm, 600 m/s, θ0, engine `f01cf5b79`, `out.energy`
on. They are still on WSL A under `~/oc_runs/hvi_energy` (kept, HANDOFF). `tl_energy.bin` holds float64 per-particle
x per record; 51 / 51 / 50 records to t_end ≈ 66.7 ns (1.99 D/V); frame 0 is the undeformed lattice.

Only these fields are read: body id, x at frame 0, x at A019 and at t_L (§2 item 4). Nothing else (no w, h, q,
σ, J, v).

## 2. Quantity

For each mesh m ∈ {R/8, R/16, R/32}:

1. **Axis.** r = distance of a particle from the impact axis, in the quarter model's frame (WSL A states the axis
   and origin from the deck before computing).
2. **Particle skin S_p.** Particle-body particles of the outermost layer of the frame-0 lattice (criterion taken from
   the F2 lattice builder, stated by WSL A before computing), on the hemisphere facing the substrate.
3. **Map points.** For each i in S_p: r₀,i = r at frame 0, r_f,i = r at the judged record.
4. **Judged record t_J = A019** (t = 24.0 ns on all three meshes, §45; about the end of penetration, t_p = 23.6 ns).
   Judged here, not at the end, because the runs have no bonding: after penetration the particle unloads and
   rebounds (e(off) 0.094 / 0.065 / 0.057, §30), which a bonded particle does not. Also reported at the last record
   whose time is common to all three runs (within 1 ps; t_L ≈ 66.7 ns).
5. **Fit.** Odd polynomial through the axis, r_f = b₁ r₀ + b₃ r₀³, unweighted least squares over the points with
   r₀ ≤ 3 a_c (3.855 µm). The form is odd because the map is symmetric about the axis.
6. **Judged quantity:** **λ = r_f(a_c) / a_c**, with a_c = 1.285 µm fixed (quads, R/256, 600 m/s;
   switch-check-2026-11-18 §6). Then **k_sim = 1.1434 λ** (a_c / a_c,rigid, a_c,rigid = R V / √(V² + C₀²) = 1.1237 µm).

## 3. Rule

The §25 rule on λ (as in switch-check §3):

|λ₃₂ − λ₁₆| ≤ 3.5 % |λ₃₂| and ( |λ₃₂ − λ₁₆| ≤ 0.8 |λ₁₆ − λ₈| or |λ₁₆ − λ₈| ≤ 3.5 % |λ₁₆| ).

**Pass** if λ converges at t_J. **Fail** otherwise. **Not determinable** if any mesh has fewer than 4 points in the
window, or if a model check (§4) fails.

**Reported only (not judged):**
- b₁, b₃, the number of points and the largest fit residual per mesh;
- λ and k_sim at t_L (after rebound);
- the window sensitivity: windows 2 a_c and 4 a_c;
- λ with a_c from the R/128 quads (1.315 µm), to show how the switch-check margin carries through;
- **the substrate side:** the same map for the substrate's outermost layer (d = 0.5 s, solver-facts §3, F2 layers),
  with the same fit and rule, reported, not judged;
- k_sim against 2.15 (CS-20c mechanism text) and 2.72 (CS-20c calibration). Post hoc and not a CS-20c verdict: CS-20c
  is judged only on its own test sources.

## 4. Model checks (before any final record is read)

- **M0 identity:** frame 0 against itself gives λ = 1 to round-off on every mesh.
- **M1 synthetic stretch:** frame-0 skin with r mapped to 1.9 r + 0.02 r³/µm² gives back b₁, b₃ to 10⁻⁹.
- **M2 point count:** the number of points in the 3 a_c window per mesh is printed (expected about 7 / 30 / 120 in
  the quarter model).

## 5. Outcome rule

- **Pass:** k_sim (R/32, A019) is recorded as a **simulated constant** with its label: Al–Al, 600 m/s, frictionless,
  no bonding, TLSPH. It is not a CS-20c verdict and does not change CS-20c (frozen). What it may lead to (Peter
  decides; a later spec or hunch): (a) the same map in a bonded run (tests the one-way assumption); (b) the same map at in-scope speeds and materials (Cu 700 / 779, Al 1336 m/s; new
  runs, R/16 and R/32 about 10 h each); (c) a hunch that uses k_sim instead of a fitted k, with its own label (the
  route was chosen after the data were seen; the number was not fitted to them).
- **Fail:** option E is closed; recorded as a negative result in DECISIONS and multi-particle-tried.md. CS-20c
  waits for its literature test (option B).

**Scope limits, stated now:**
- **No bonding and no friction** (bond `none`; the hvi contact is frictionless and repulsive only, solver-facts §3).
  Surface material can slide freely along the interface, so λ is the stretch of a sliding interface. A sticking or
  frictional interface may stretch less. With the one-way assumption above, this is the main reason a pass is a
  simulated constant and not yet a bond rule.
- 600 m/s is below the matched Al LIPIT v_cr (about 800 m/s, zoo register), so the runs
sit just below CS-20c's "near and above v_cr". The stretch is mostly geometric, but a speed dependence is expected.

## 6. Who computes what

WSL A, task 2026-12-02-b, after this spec is frozen: confirm the files (record counts, deck hashes); script
`hvi/scripts/stretch_check.py` with the definitions in its docstring, committed before any final record is read; run
the model checks; commit their rows; then compute. Rows `results/stretch_check_{model,map,verdict}.csv`; write-up
verification **§49** on `coldspray/opencourant-sph`. Cost: minutes.

## 7. Facts check (coldspray-procedure.md, before the freeze)

- **Covered:** `out.energy` writes float64 per-particle x per record (solver-facts §3); 51 / 51 / 50 records and frame
  0 (§45); F2 substrate layers (solver-facts §3); a_c on quads (switch-check, converged with thin margins).
- **Never read or used before:**
  - **per-particle positions at late records** (only a(t) from the interface files, and energy sums, were read);
  - the **particle's** outermost-layer selection on the F2 lattice (only the substrate layers are in solver-facts);
  - the quarter-model axis and origin as coordinates;
  - the time of AL08off's last record (50 records against 51).

**Exposure disclosure.** Read before drafting: a(A019) = 11.5 / 12.2 / 12.6 µm (§45 Q1, not converging by 0.094);
§26's pole stretch (Ti-6Al-4V, 1584 m/s, R/16); a(t) and the contact-force distribution from the §45 interface files
were shown on a private explainer page for Peter (no positions near the axis). No position-based number for these
runs is known to the modeller. Also known: e(off) per mesh (§30).

## 8. Prediction (modeller, judgment, before computing)

- **Pass: 0.4.** For: the map is smooth and every mesh has points in the window; λ is an interpolation, not an
  extrapolation like the switch-check's a_c, which passed. Against: a(A019) did not converge (spread 0.094;
  Δ16,32 2.9 %), and near the axis the pole sees the largest strain and the jet-root collapse (solver-facts §1, on quads).
- **λ (R/32, A019) within 1.5–2.2: 0.6.** So k_sim within 1.7–2.5: 0.6.
- **Particle λ larger than substrate λ: 0.7.**
- **λ at t_L within 5 % of λ at A019: 0.6** (spring-back after penetration is small).

## Amendment 1 (2026-12-02, before any position after frame 0 was read): records matched by index

*Found by WSL A at task step 2 (record times only; no position read).* §2 item 4 cannot be met as written:
- AL08off has 50 records and ends at 65.340 ns, so no R/8 record lies near 66.7 ns;
- records land on the first cycle after each output time, so no record time agrees across the three meshes within
  1 ps: the closest triple near the end spreads 7 ps, and A019 spreads 10 ps.

*Amended reading (WSL A's proposal, adopted):*
- **Records are matched by index, not by a time tolerance.** The 1 ps clause is dropped.
- **Judged record: A019** on each mesh, as named in §2 item 4 (24.0 ns to within 10 ps). Unchanged in substance.
- **t_L = A050** (record 49 counted from 0; 65.340 / 65.335 / 65.333 ns at R/8 / R/16 / R/32), the last record all
  three runs have. "t_L ≈ 66.7 ns" is replaced by this.
- The prediction "λ at t_L within 5 % of λ at A019: 0.6" stands, with t_L = A050.

*Why it changes nothing judged:* t_L enters only a reported item. A 10 ps offset at A019 moves material by at most
V × 10 ps = 6 nm, 2 % of the R/32 spacing.

## Verdict (2026-12-02, cloud, from WSL A's rows; verification §49)

**Fail.** Particle skin, A019, 3 a_c window: λ = 1.317 / 1.475 / 1.662 (R/8 / R/16 / R/32); |λ₃₂ − λ₁₆| / λ₃₂ =
0.113 > 0.035, and the step grows (0.158, then 0.187). Checked by the modeller against
`results/stretch_check_verdict.csv` (judged row). Model checks M0–M2 passed (8 / 30 / 117 points). By §5, option E is
closed. Reported only: k_sim (R/32) 1.90 (0.88 of 2.15, 0.70 of 2.72), not a converged constant; the substrate skin
meets the rule at 3 a_c (D16,32 0.031) but not at 4 a_c (0.037); spring-back on the particle side +2.2 % (R/32).
Prediction: pass 0.4, wrong; the four reported predictions right.
