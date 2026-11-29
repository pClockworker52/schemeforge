# Edge-energy check r2, 2026-11-28 (does the energy delivered to the interface layer converge on TLSPH?), frozen

**Frozen 2026-11-28, approved by Peter ("Freeze r2"), as drafted in d2c3611, before any impact energy was read.**
Was: draft. `kind = check`; the hunch budget is unaffected. Drafted 2026-11-28 (cloud, modeller) on
Peter's choice "(a), draft r2", after r1 ([edge-energy-check-2026-11-28.md](edge-energy-check-2026-11-28.md), frozen
929afee, amendment 1) came out **not determinable**: its estimator failed the model checks. Stage 0 of r1 passed and
carries over unchanged.
- **No Stage A energy output has been read.** r2 is designed with the r1 model-check rows and WSL A's F2 lattice facts
  in view, which are about the estimator and the lattice, not about the impact.
- Spec, rule and prediction are fixed before any number from the impact runs is computed.

## 1. What r1 taught (the design inputs)

| r1 finding (rows) | Consequence in r2 |
|---|---|
| M2: an integrable d^−0.5 field converges as s^½ (Δ ratio about 0.71 per halving); r1's bar of 0.6 could not be met | bars set by the convergence order a field class actually has (section 4) |
| The substrate's F2 surface layers carry V⁰ 0.71 / 0.89 s³ at d 0.5 / 1.554 s (bb336da); sums of surface-concentrated fields are first-order | energies are integrated as solver density × geometric cell volume (section 3) |
| The volume-fitted excess cancels only a uniform bulk; a laterally confined bulk leaks into it | the judged quantity is a fixed-thickness layer energy, with no extrapolation; the excess is ring-local, quadratic, and judged only second |
| A_c in the model checks: per mesh or fixed, not stated | model checks use one fixed A_c on every mesh |

**Two items from r1's brief to Peter are replaced, and why:**
- The **ring-local excess** is kept, but it is now the second, conditional item.
- A bulk that decays with depth over R (the real plastic zone) also leaks into a *linear* intercept. For e^(−d/R)
  with R = 10 µm, the linear form 2F(2.5) − F(5) gives a spurious share of about 0.22, right at r1's share bar. A
  quadratic intercept through 2.5, 3.75 and 5 µm reduces this to about 0.03, at the price of about 10× noise
  amplification (Lagrange weights 6, −8, 3). So the excess can only be judged once the layer energies themselves
  converge.

## 2. Question

On the Al–Al 600 m/s TLSPH off runs (R/8, R/16, R/32; the r1 Stage A reruns with `out.energy`):
1. Does the energy delivered to a physical interface layer of fixed thickness, per unit contact area, converge for
   each body?
2. If so, does the part concentrated at the interface converge?

## 3. Definitions (committed in the script before any impact profile is read)

Unchanged from r1 §4 unless stated: runs, engine, judged frame A019, depth d in the reference configuration, A_c = π a² / 4
from the interface file, ΔE_i = (w + k + h + q)_i(t) − (w + k + h + q)_i(0), Δ_ab and the Q1 check on a(A019).

- **Layers.** For each body, group particles into depth layers by their reference depth d (distinct values within
  10⁻³ s).
  - Each layer k gets a geometric cell [z_k⁻, z_k⁺]: z₀⁻ = 0 (the free surface), and the boundary between layers k and
    k + 1 lies midway between their depths.
  - Its geometric volume G_k is the exact volume of that cell in the quarter model: a slab of the block's area for the
    substrate, a spherical shell sector for the particle.
- **Geometric weights.** A particle i in layer k gets V_g,i = G_k · V⁰_i / Σ_{j ∈ k} V⁰_j. Its energy density is
  e_i = ΔE_i / V⁰_i (the solver's own value). Its geometric energy is e_i V_g,i.
  - On a regular layer this equals ΔE_i. It differs only where V⁰ ≠ the cell volume, which is the F2 layers.
- **Cumulative profile.** C_b(z) = Σ_{layers with z_k⁺ ≤ z} Σ_i e_i V_g,i, linearly interpolated inside a layer (exact
  for a piecewise-constant density).
- **Judged item 1:** the layer energy ε_b(ρ) = C_b(ρ) / A_c [J/m²] at ρ = 2.5 µm (two R/8 cells; the thinnest
  thickness every mesh resolves with at least two layers). Reported: ρ = 1.25, 3.75, 5 µm.
- **Judged item 2 (only if item 1 converges):** the ring-local quadratic excess.
  - Rings by reference cylindrical radius r_ref = √(X² + Y²): [kΔr, (k+1)Δr) with Δr = 1.25 µm for k = 0 … 9, plus one
    outer ring r_ref ≥ 12.5 µm.
  - In each ring, compute C_ring(ρ) at ρ = 2.5, 3.75 and 5 µm and the ring's geometric volume V_ring(ρ) to the same
    depths. The intercept at V = 0 of the quadratic through the three points (Lagrange in V) is E_ex,ring.
  - ε_ex,b = Σ_rings E_ex,ring / A_c. Share: |ε_ex,b| / ε_b(2.5).
- **Reported:**
  - r1's quantities (solver weights V⁰, the linear excess) for comparison;
  - ε without h + q, and h + q alone, per layer;
  - the partner share ε_ex,p / (ε_ex,p + ε_ex,s);
  - Part B (domain J) and Part C (plastic content) as r1 defined them;
  - the 0.5 t_p frame and the time series.

## 4. Classes (set by the convergence orders the model checks represent)

With three meshes a rate below about s^0.3 cannot be told from log-divergence. "Converging" is defined accordingly.
- **converged:** Δ_16,32 ≤ 0.05 and Δ_16,32 ≤ 0.6 Δ_8,16 (a rate of about first order or better);
- **converging:** Δ_16,32 ≤ 0.15 and Δ_16,32 ≤ 0.8 Δ_8,16 (consistent with a power-law rate of at least about s^0.32);
- **not converging:** otherwise.

## 5. Model checks (on the real frame-0 lattices; centre sampling; fixed A_c = π (5 µm)² / 4 on every mesh)

Manufactured density fields (units of w₀) placed at the frame-0 particle centres. "Lateral" means only for
r_ref ≤ 8 µm.

| Check | Field | Required |
|---|---|---|
| G0 geometry | ΣG_k against the body's geometric volume; V_g sums | equal to 10⁻⁹ relative |
| M0 uniform bulk | 0.2 everywhere | ε_ex = 0 to round-off; ε(ρ) equal to the exact value to 10⁻⁹ |
| M0L confined bulk | 0.2, lateral | share ≤ 0.05 on every mesh |
| M0D decaying confined bulk | 0.2 e^(−d / 10 µm), lateral | share ≤ 0.05 on every mesh |
| M1 smooth band | M0L + exp(−d / 1 µm) | ε(2.5) converged on both bodies; within 2 % of the exact integral on R/32 |
| M2 integrable singular front | M0L + 0.5 (d / 1 µm)^−0.5 | ε(2.5) converging or converged |
| M3 rising surface spike | M0L + P exp(−d / 0.75 µm), P = 0.8 / 1.3 / 2.1 | ε(2.5) not converging |
| M4 log-divergent wake | M0L + 0.5 (d / 1 µm)^−1 | reported (with three meshes it may read "converging"; see section 4) |

If any required check fails: stop, **not determinable** for r2. No further revision is decided here.

## 6. Outcomes (judged at A019)

- **Interface-concentrated energy converges:** item 1 converged or converging on both bodies, **and** item 2
  converged or converging on both bodies with share ≥ 0.2 on R/32.
- **Near-interface layer energy converges:** item 1 converged or converging on both bodies; item 2 not (or share
  < 0.2).
- **Only thicker layers converge:** item 1 not, but ε(5) converged or converging on both bodies.
- **Nothing converges.**
- **Not determinable:** Stage 0 of the reruns fails (r1's S0-1 to S0-3 on each rerun), Q1 fails, or a model check
  fails.

## 7. Prediction (judgment; before any impact number)

- Model checks pass: 0.75. The F2 weights and the ring-local quadratic are new code. M0D's share depends on curvature
  the quadratic may not catch on the particle's shells.
- Given that they pass:

  | Outcome | Probability |
  |---|---|
  | Interface-concentrated energy converges | 0.12 |
  | Near-interface layer energy converges | 0.25 |
  | Only thicker layers converge | 0.25 |
  | Nothing converges | 0.38 |

- Why:
  - Instrument facts stay. Numerical dissipation is the largest drift (it is booked into ΔE, but whether it sits
    near the surface is unknown), and the outer-layer ε_p spike rises at a fixed width.
  - r2 removes the estimator's own drift, so whatever drift is left belongs to the impact. That is the point of r2.

## 8. What follows (stated now)

- **Interface-concentrated energy converges:** a hunch on whether bonding needs ε_ex above an interface energy G_c,
  with the partner share as the contact's model of its partners. Peter decides.
- **Near-interface layer energy converges:** a finite interface-layer quantity exists at 2.5 µm (0.25 R), but not at
  the front. It is usable as a driver only with a length (cohesive zone) of that order.
- **Only thicker layers converge / nothing converges:** the drift is near the surface. Compare it with h + q per
  layer. If it sits in h + q, the dissipation sweep (hourglass coefficient, pair viscosity) comes next.
- **Open question raised by the F2 facts, not judged here:** whether part of §41's outer-layer ε_p spike is a feature
  of the F2 surface layers. ε_p is a point value, so the volume deficit does not enter it directly. A check of that
  would be its own spec.

## 9. Cost and facts check

- No new solver build. Stage A reruns of r1 (about 100 s, 0.5 h, 11–12 h), with r1's Stage 0 items S0-1 to S0-3
  repeated on each rerun. Post-processing as r1.
- **Facts checked:** r1's list, plus the F2 surface weights (bb336da; to go into solver-facts at the merge).
- **Not covered: never read/used before; check the output first:**
  - (i) layer grouping by distinct d on the particle's shells (spread 2.5·10⁻¹¹ m at R/16 and R/32, 5·10⁻¹⁰ m at
    R/8; r1 lattice rows);
  - (ii) the block's lateral extent for the substrate slab volume;
  - (iii) a(A019) from the interface file (as r1).

## Amendment r2-A1 (2026-11-29, approved by Peter: "I approve r2-A1"; before any impact profile was read)

**Reason.** "Layers by distinct d" assumed a layered lattice. The particle's interior is a cubic lattice; only its
outer conformed layer is a shell. Read literally, each particle at one exact radius would get a share of a whole thin
shell's volume over all polar angles. That is exact for fields of d alone but wrong for fields concentrated near the
contact. Raised by WSL A before step 5 (task 2026-11-28-b, reading 1).

**Change (particle only; the substrate keeps the layered geometric cells of section 3):**
- V_g,i = V⁰_i (the spec's intent: on a regular lattice V_g equals V⁰).
- Each particle counts in C(ρ), and in each ring's V_ring(ρ), with the ramp f_i(ρ) = clamp((ρ − (d_i − s/2)) / s, 0,
  1): a cell of thickness s about its depth, linear in d. The outer conformed layer (d ≈ s/2) follows the same rule,
  with its cell [0, s].
- M0 on the particle: ε(ρ) within 1 % of the exact shell volume (value reported), instead of 10⁻⁹. The excess stays
  exactly 0 for a uniform density.
- New required model check **M1P:** M1's band confined to r_ref ≤ 4 µm on both bodies (M0L + exp(−d / 1 µm) for
  r_ref ≤ 4 µm); ε(2.5) converged.

Everything else is unchanged: classes, outcomes, the prediction.

## Amendment r2-A2 (2026-11-29, Peter: "(b), amend the normalisation"; after Q1, before any layer energy was read)

**Reason.** Q1 failed: a(A019) = 11.50 / 12.23 / 12.58 µm at R/8 / R/16 / R/32, a spread of 0.094 against 0.05 (WSL A
row `edge_energy_r2_a.csv`, 37203fc). a is the largest radius of a particle with contact force, so on R/8 it is
quantised by one spacing (1.25 µm, about 10 % of a). The 5 % bar was set below the coarse mesh's resolution: the
modeller's error. Q1 protected only the division by A_c, which serves the units, not the question.

**Change.**
- The judged quantities become the energies themselves, at A019 and per body:
  - item 1: ΔE_b(2.5) = C_b(2.5) [J, quarter model];
  - item 2: E_ex,b = Σ_rings E_ex,ring [J]. Its share |E_ex,b| / ΔE_b(2.5) is unchanged, since the normalisation
    cancels in the ratio.
- Classes, thresholds and outcomes are as frozen, applied to these quantities.
- Q1 is reported, not a stop condition. ε = ΔE / A_c (J/m²) is reported beside them.

**Caveat, fixed now.** This is r2's third change after its freeze: r2-A1, the M0 ruling and r2-A2. None was made with
an impact energy in view. Any converging result of r2 is labelled "after three pre-data amendments". It is not
called a finding until the same frozen quantities converge on a case nobody designed around: Al–Al at 850–900 m/s
(above v_cr; r2's runs at 600 m/s are about 0.7–0.75 v_cr), with its spec frozen before the run.

## Result of r2 (2026-11-29): NOTHING CONVERGES

Verification §45 (WSL A, 732dc5b; rows cdb8656). The model checks passed (with r2-A1 and the M0 ruling) and the
rerun rungs passed. Q1 failed and was made a reported item by r2-A2. WSL A confirms that no layer energy of an impact
run was computed or read before r2-A2.

| Judged (J, quarter model, A019) | R/8 | R/16 | R/32 | Δ8,16 / Δ16,32 | Class |
|---|---|---|---|---|---|
| ΔE particle (2.5 µm) | −1.574·10⁻⁷ | −1.792·10⁻⁷ | −1.724·10⁻⁷ | 0.122 / 0.040 | converged (after three pre-data amendments) |
| ΔE substrate (2.5 µm) | 4.884·10⁻⁸ | 7.553·10⁻⁸ | 1.005·10⁻⁷ | 0.353 / 0.249 | not converging |
| ΔE particle (5 µm) | −2.705·10⁻⁷ | −2.752·10⁻⁷ | −2.632·10⁻⁷ | 0.017 / 0.046 | not converging (ratio condition) |
| ΔE substrate (5 µm) | 8.775·10⁻⁸ | 1.308·10⁻⁷ | 1.583·10⁻⁷ | 0.329 / 0.173 | not converging |

Item 2 was not judged. The excess is not converging on either body; R/32 shares 0.008 / 0.033.

**Outcome by spec §6: nothing converges.** This was the most likely outcome in the prediction (0.38).

**Modeller's reading (not a verdict):**
- **The substrate's energy near the interface grows with refinement**, by factors 1.55 and 1.33. The growth reaches
  at least 5 µm (0.5 R) deep (Δ16,32 0.24 → 0.17 from 1.25 to 5 µm), so it is not a surface-layer artefact.
- **Locally, about three quarters of the R/16 → R/32 rise is physical energy** (w + k) and one quarter numerical work.
- **Globally, the numerical sinks fall with refinement while the substrate's internal energy rises** (§41: |W_hg|
  substrate 29.7 → 11.9 nJ; substrate E_int 224.6 → 255.5 nJ). The energy the numerical dissipation stops taking
  plausibly ends up in the substrate. That is a reading, not shown.
- **The impact itself does not converge on R/8–R/32** (e 0.094 / 0.065 / 0.057; a(A019) 11.50 / 12.23 / 12.58 µm). An
  interface quantity on this host cannot converge before the global energy partition does.
- **The particle's converged ΔE(2.5)** is dominated by its lost kinetic energy, and it sits beside a non-converging
  ΔE(5). Not a finding; r2-A2's caveat stands.

**Consequence as fixed in §8:** the drift is near the surface and reaches into the bulk. It sits in h + q only in
part, so the dissipation-sweep branch is met only in part. Next step: Peter.
