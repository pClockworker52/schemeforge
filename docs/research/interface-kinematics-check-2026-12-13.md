# Interface-kinematics check, 2026-12-13: do slip and opening at the interface converge on the facet host, with no bond? (frozen)

Status: **frozen 2026-12-13 (Peter: "Freeze"), as drafted in 959ead0.** Nothing below had been built, run or read at the freeze. `kind = check`, post-processing
only: no build, no run, no hunch, no budget slot.

## Why, and what this check does not decide

Every candidate bond law we are weighing reads the motion of the two surfaces against each other:
- the free-slip law, where slip under pressure counts as damage;
- sticking;
- slip-activated bonding (E);
- a weld torn only by the rebound.

Before any law is chosen, the host has to deliver that motion converged. §27 found that on 2D quads a pressure–slip
history did not converge; only the contact radius did. The facet host now gives a converged contact history (§57.4),
but slip and opening have never been measured on it.

This check measures them with **no bond at all**, on the existing §57.4 runs, so no law choice enters.

It decides nothing about the physics of bonding. It does not compare with measured or literature data, and in
particular it makes **no comparison with CS-20c** and reports no unbonded-centre radius.

## 1. Runs read

The §57.4 I1 no-bond runs (facet contact, engine a9d2b18b4, 51 frames each to 2.0 D/V):
- **judged:** B16, J16, B32 and J32;
- **reported:** B8.

Reported only, as a law-in-the-loop reference: the same quantities on the §59 bonded runs C16 and C32, over the
compression phase.

**Preflight** (WSL A, committed before any frame is read):
- the run directories exist and hold all 51 frames;
- the frame times;
- `facets.txt` for both skins.

If a judged run's frames are missing, stop and ask Peter. A rerun costs time and is his call.

## 2. Definitions

**Material points.** Use the bond points of the bonded-impact check (§59): 16 per substrate skin facet (m = 2),
with weights w and reference radius r. They are fixed material points on the substrate skin (body 2). Rebuild both
skins at every frame with §60's Part A machinery, which passes the two-part frame-0 check of amendment 1. The
particle skin is the embedded MLS sphere skin (body 1).

**Partner.** For a substrate point X at frame k, cast a ray from x_X(k) along the current substrate facet normal n_X.
The partner Y(k) is the hit on the particle skin with the smallest |g| among hits with |g| ≤ s; record its facet and
barycentric coordinates (material). The signed gap g(k) is positive when open. If there is no hit within s, X has no
partner at k.

**In contact.** X is in contact at frame k if it has a partner and g(k) ≤ 0, as the facet penalty acts on overlap.
Then:
- t₁(X) is the first frame in contact;
- t_sep(X) is the first frame after t₁ that is not in contact and is followed by no further contact frame.

**Quantities per point** (all in µm and ns):
- **s_off(X, t):** the tangential offset since first contact.

  s_off = |P_t (x_{Y₁}(t) − x_X(t))|, where Y₁ is the partner at t₁ (a fixed material point of the particle skin)
  and P_t projects onto the plane normal to n_X(t).

  This is the tangential opening a bond formed at first contact would see under free slip. Read it at:
  - t_rb, the particle's rebound onset (the first T01 record with z-momentum ≥ 0, as amendment 1 Q-4 of the
    diagnostic);
  - t_sep.
- **L(X):** the slip path length while in contact, Σ |P_t (x_{Y(k)}(t_k) − x_{Y(k−1)}(t_k))| over consecutive
  frames both in contact. Each step is measured as the distance between the two successive partners' positions at
  the current frame. This is the scrubbing distance.
- **g_open(X, t):** the gap at fixed times after t_rb. Read it at t_rb + 5 ns and t_rb + 10 ns, only for points in
  contact at t_rb. This is reported only: without a bond the particle leaves, so the opening mainly follows e(off),
  whose drift §57.4 already reports.
- **t₁ and t_sep** themselves.

**Per bin.** Use 0.05 R bins of reference r, as §59. In each bin take the weight-weighted mean of each quantity over
the points that are defined. The **judged bins** are those where at least 95 % of the weight is in contact at some
frame, on all four judged runs.

**Sampling check (reported).** Recompute L from every second frame. If the two differ by more than 5 % in a judged
bin, flag it. Frames 1.333 ns apart may cut corners of the slip path.

## 3. Judged items

For a quantity q, with per-bin means q_a and q_b over the judged bins:

  ε(q; a, b) = Σ_bins W |q_a − q_b| / Σ_bins W |q_b|,  where W is the bin's reference weight.

The judged quantities are:
- s_off at t_rb;
- s_off at t_sep;
- L;
- t₁;
- t_sep.

- **Q1, lattice:** J16 against B16.
- **Q2, mesh:** B16 → B32 and J16 → J32.

For each quantity and each comparison:
- ε ≤ 0.05: **converged**;
- ε > 0.10: **not converged**;
- in between: **intermediate**.

**Gate.** t₁ must come out converged in Q1 and Q2, consistent with §57.4's converged contact history. If it does
not, the partner definition is broken. Stop and ask before judging anything else.

## 4. Outcome rule (fixed now)

| s_off and L | Meaning | Next |
|---|---|---|
| all converged | the facet host delivers law-neutral slip; laws that read slip can be judged numerically in this host | step 2 (data that constrains the law); then each candidate law as its own hunch |
| L converged, s_off not (or the reverse) | only the converged one can drive a law | recorded; candidate laws restricted accordingly |
| none converged | no law that reads slip can be judged in this host; only opening-only laws remain numerically admissible | recorded in multi-particle-tried.md as the facet-host repeat of §27; host question for Peter |

Intermediate results are reported per quantity and do not move the row.

## 5. Reported only

- B8, all quantities.
- g_open per bin.
- The sampling check.
- C16 and C32: s_off at t_rb (during compression the bond carries no force under the §59 law), as a check that the
  bonded runs follow the no-bond kinematics up to rebound.
- L split at the time the contact edge passes, if the preflight finds a clean way to define it.

## 6. Prediction (modeller, before any data)

- t₁ gate passes: 0.85.
- L converged in Q1 and Q2: 0.4. It is an integral over the whole contact phase, so it may average out edge noise.
- s_off at t_rb converged: 0.35. §60's R/16 rows show a smooth rise with r; mesh dependence near the rim is likely.
- Everything slip-related not converged: 0.3.

## 7. Cost

A script (Part A machinery plus a ray cast) and minutes per run. No engine time.

## 8. Not in this check

- Any bond law, stick, friction, t_on or δ_c.
- Any physical threshold (slip length ℓ, or Y′).
- New runs.
- The rebound drift of §57.4.

## Amendment 1 (2026-12-14, Peter, adopted after the t₁ gate was read; no judged quantity had been read)

*Found by WSL A* (§61 gate stop, `coldspray/opencourant-sph`):
- The t₁ gate failed under the frozen rule: ε(t₁) is 0.030 (Q1), 0.113 (Q2 B) and 0.097 (Q2 J).
- The cause is the contact test, not the contact. The faceted skins leave gaps of a few nm inside the patch: the
  mean is within ±0.007 s, and 10–40 % of the weight sits at 0 < g ≤ 0.1 s, against about 0.4 s at the patch edge.
- So "g ≤ 0" flickers (14–40 % of the weight in bins 6–12), and the R/16 pole never registers as in contact.

*Change* (replaces §2 "In contact"):
- **One contact interval:** X is in contact from t₁, the first frame with a partner and g ≤ γ·s, to t_sep, the
  first frame after which no frame has g ≤ γ·s.
- **γ = 0.2, judged.** It is twice the largest interior gap seen and half the edge gap. γ was chosen after the gap
  rows were read, so the gate and the whole check are also run at γ = 0.1 and 0.3, reported only. A judged item
  whose class differs across the three values is marked γ-sensitive.
- **Inside the interval:** L sums the slip over consecutive frames that have a partner, and s_off and Y₁ are taken at
  the new t₁.

*Unchanged:* the gate thresholds, the 95 % judged-bin rule, ε, the classes, the outcome table and the predictions.

*Reported addition:* the pole gap during compression per mesh, and whether the engine applies a contact force there
(file:line of its contact test).

## Amendment 2 (2026-12-14, Peter, adopted after the amendment-1 gate was read; no s_off, L, t_sep or g_open value had been read)

*Found by WSL A* (§61.8, 854485b and 5edd1df):
- The t₁ gate fails at γ = 0.1, 0.2 and 0.3. At γ = 0.2, Q1 is 0.041 (converged) and Q2 is 0.182 / 0.144.
- The partner and contact test find the contact edge consistently in space: paired by time, the current radius at t₁
  agrees across meshes.
- What differs is the substrate surface material. Before the edge reaches it, it is carried farther outward at R/32:
  u_r/R in bin 18 is 0.205 against 0.311, and it is the same on B and J. So the material-point t₁ takes up the mesh
  dependence of the surface flow ahead of the edge.
- The modeller's spec had assumed that a converged a(t) implies a converged per-point t₁. That is the modeller's
  design error.

*Change:*
1. **The gate is read as what it showed.** The partner definition finds the edge consistently, and that is the
   purpose §3 gave the gate. It is no longer a stop condition.
2. **t₁ becomes a reported finding:** "the substrate surface material's arrival at the contact edge is
   lattice-independent but not mesh-converged (Q2 0.18 / 0.14 at γ = 0.2)". The failed gates (frozen rule and
   amendment 1) stay on record.
3. **s_off (at t_rb and t_sep), L and t_sep are judged** exactly as in §3–§4. γ = 0.2 is judged, 0.1 and 0.3 are
   reported, and the γ-sensitivity marks of amendment 1 apply.
4. **Reported addition:** u_r at t_rb for the particle-skin partner Y₁ alongside the substrate point X, per bin and
   mesh. This shows whether the two surfaces' outward motion differs together.

*Unchanged:* ε, the classes, the 95 % judged-bin rule, the §4 outcome table and the §6 predictions.

## Results (2026-12-14, cloud, from WSL A's rows; §61.11–61.17)

Recomputed by the modeller from `interface_kinematics_bins.csv` (γ = 0.2); it agrees with WSL A to 10⁻⁴.

| Quantity | Q1 J16/B16 | Q2 B32/B16 | Q2 J32/J16 |
|---|---|---|---|
| s_off at t_rb | 0.187 | 1.183 | 1.213 |
| s_off at t_sep | 0.080 | 1.033 | 1.022 |
| L | 0.049 | 0.314 | 0.279 |
| t_sep | 0.005 | 0.048 | 0.049 (γ-sensitive) |
| t₁ (finding) | 0.041 | 0.182 | 0.144 |

- **§4 row: "none converged"**, at every γ. No law that reads slip can be judged on the facet host at R/16–R/32. Only
  opening-only laws remain numerically admissible. Contact timing (t_sep) converges.
- **Predictions:** gate 0.85 (no); L converged 0.4 (no); s_off converged 0.35 (no); nothing slip-related converged
  0.3 (yes).

**Where the mesh dependence sits** (reported u_r at t_rb, §61.15):
- The particle surface's outward motion barely changes with the mesh: Y₁ within 0.03 R over R/8–R/32.
- The substrate surface's motion grows by about 0.1 R per refinement at mid-radius (bin 12: 0.197 / 0.309 / 0.419 R).
- Both lattices agree to 0.002 R.

So the relative slip inherits a substrate-side surface-flow error that is mesh-dependent and lattice-free.

**Modeller's reading:** this is the §41 surface-layer non-convergence, now seen as motion, and it is on the
substrate side only. The two skins are built differently:
- the particle carries the embedded MLS sphere skin;
- the substrate carries the flat F2 skin by trilinear extrapolation (weights 1.5 / −0.5), on layers whose first
  volume is 0.71 s³ (solver-facts row 57).

That difference is a candidate host lead, not a finding.

Recorded in solver-facts.md and multi-particle-tried.md as the facet-host repeat of §27.
