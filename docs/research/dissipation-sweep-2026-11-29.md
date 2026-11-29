# Dissipation sweep, 2026-11-29 (is the TLSPH mesh drift carried by the numerical dissipation?), frozen

**Frozen 2026-11-29, approved by Peter ("freeze"), as drafted in 0aed1d6, before any run.** Was: draft. `kind = check`; the hunch budget is unaffected. Drafted 2026-11-29 (cloud, modeller) on
Peter's choice "option 1" after edge-energy r2 (nothing converges; §45). Spec, rule and prediction are fixed before
any run.

## 1. Question

On the Al–Al 600 m/s TLSPH off runs, the whole impact drifts with the mesh:
- e(off) = 0.094 / 0.065 / 0.057 at R/8 / R/16 / R/32 (§30);
- a(A019) = 11.50 / 12.23 / 12.58 µm (§45);
- the substrate's internal energy at t_end = 224.6 / 240.9 / 255.5 nJ (§41);
- the substrate's interface-layer energy rises by factors 1.55 and 1.33 (§45).

Meanwhile the numerical sinks shrink: |W_hg| substrate 29.7 → 11.9 nJ, |W_visc| particle 20.2 → 9.1 nJ (§41). Both
were calibrated on elastic cases only: α = 5 on T-S0 (§17, §18), and the LAMMPS pair viscosity with q1 = 0.1 on T-S1
(§18.3).

**Question:** if the hourglass coefficient α and the viscosity coefficient q1 are lowered at fixed mesh, does the
R/8 → R/16 drift of the global response shrink, and do the coarser meshes move toward the R/32 baseline? If so, the
drift is carried mainly by numerical dissipation. If not, it is under-resolution of the impact itself.

## 2. Runs

Decks AL08off and AL16off as §30 / §45 (engine `f01cf5b79`, `out.energy = on`). Only `tl.hg_alpha` and q1 change.

| Setting | α | q1 |
|---|---|---|
| θ0 (baseline, = §45 runs; not rerun) | 5 | 0.1 |
| θ1 … θ8 | {5, 2, 0.5} × {0.1, 0.03, 0.01} without θ0 | |

That is 8 new runs per mesh, 16 in all: about 8 × 100 s at R/8 and 8 × 0.5 h at R/16. **No R/32 run.** The R/32
baseline (θ0) of §45 is the reference.

**Validity of a run** (each decided before its quantities are read):
- it reaches t_end;
- the energy balance B of `tl_diag.csv` stays within 0.98–1.02 at every record;
- no particle's speed exceeds 3 V at any frame, read from `out.energy` v (a guard against zero-energy modes and
  blow-up);
- an invalid run is reported with its reason and carries no quantity.

## 3. Quantities (from existing outputs; definitions committed in the script before any sweep run is read)

- X₁ = e(off) at t_end (TH, as §30);
- X₂ = substrate E_int at A019 (`tl_diag.csv`);
- X₃ = ΔE_substrate(2.5 µm) at A019 (r2's definition with r2-A1 and r2-A2; the r2 script unchanged).

Reported:
- a(A019);
- W_hg and W_visc per body at A019 and t_end;
- the particle's E_int;
- ΔE_particle(2.5), ΔE(5);
- the share of h + q in X₃;
- every setting's time series.

## 4. Rule (applied once, after all runs)

For each quantity X and setting θ:
- D(θ) = |X_16(θ) − X_8(θ)| / |X_16(θ)|, the R/8 → R/16 drift;
- G(θ) = |X_16(θ) − X_32(θ0)| / |X_16(θ0) − X_32(θ0)|, the R/16 gap to the R/32 baseline relative to the baseline
  gap.

θ_min is the valid setting (valid on both meshes) with the smallest total numerical work W_hg + W_visc (both bodies)
at t_end on R/16.

- **Dissipation-driven:** for X₁ and X₂, D(θ_min) ≤ 0.5 D(θ0) and G(θ_min) ≤ 0.5.
- **Not dissipation-driven:** for X₁ and X₂, D(θ_min) ≥ 0.8 D(θ0).
- **Mixed:** otherwise. Say which quantity goes which way.
- **Not determinable:** θ_min is θ0 (no valid reduced setting), or fewer than 3 of the 8 settings are valid on both
  meshes.

X₃ is judged the same way but reported separately. It is the quantity the interface line cares about, but on a
single near-surface layer.

## 5. Prediction (judgment, before any run)

- Not determinable 0.15: α = 0.5 or q1 = 0.01 may be unstable in a plastic impact. With LAW4 the hourglass modulus is
  E (solver-facts §5), which is why α matters so much.
- Given that it is determinable:

  | Outcome | Probability |
  |---|---|
  | Dissipation-driven | 0.30 |
  | Mixed | 0.40 |
  | Not dissipation-driven | 0.30 |

- Why "mixed" is the most likely: the numerical sinks fall with refinement by 17.8 nJ (substrate W_hg) and 11.1 nJ
  (particle W_visc) between R/8 and R/32. That is the same order as the substrate's E_int rise (31 nJ). But §45 found
  three quarters of the local interface-layer drift in physical energy, and the edge band (§41) is a resolution
  effect that no dissipation setting removes.

## 6. What follows (stated now)

- **Dissipation-driven:** α and q1 are re-chosen for impact runs (a calibration with its own spec, checked against
  the elastic rungs, which they were tuned on). The edge-energy check and the §30 / CS-22 / CS-23 rebound comparisons
  become worth rerunning under the new setting: the earlier non-convergence would have had a common numerical cause.
- **Not dissipation-driven:** the drift is under-resolution of the impact at R/8–R/32. With R/64 out of reach (about
  100 GB), no interface quantity on this host can be expected to converge. The convergence line on TLSPH stops;
  Peter decides what replaces it.
- **Mixed:** recorded; Peter decides, with the split by quantity.

## 7. Facts check (coldspray-procedure.md)

- Covered: `tl.hg_alpha` 5 and `tl.visc = lammps` (q1 0.1, q2 0) on the §30 decks (§35 listing); the T-S0 α and
  viscosity cases (§17); the `out.energy` build and its checks (§44); `tl_diag.csv` E_int, W_hg, W_visc per body
  (§41).
- **Not covered: never read/used before; check the output first:**
  - (i) the sidecar key and bounds for q1 (name as the §30 deck writes it);
  - (ii) α < 5 or q1 < 0.1 in a plastic impact (never run);
  - (iii) the 3 V speed guard (new).
