# Host brief triage, 2026-12-17 (modeller)

Answers: `gemini-2026-12-17.md`, `astra-2026-12-17.md` (both passes each). Blind checks in those files: no held-out
source, no measured value quoted, no B4 exposure. Every [source] claim below is **unchecked** until marked otherwise.

## 1. Where both agree (2 of 2)

1. **Leading diagnosis: the Young's-modulus spring resists resolved curvature at the free surface.** The pair error of
   a smooth field is O(s² ∇²u); its cancellation fails at a one-sided boundary, leaving an artificial surface traction
   of order α E s ∇²u. That is our α·s scaling (§64). Gemini 75 %, Astra 45 % as the dominant cause.
2. **Our disorder guard is flawed.** A local straight-line fit over 2 s scores real curvature as "disorder", and its
   threshold (2 × the stiff-spring value) is circular. Astra adds: at the surface the fit sees only two depths, so it
   also absorbs a uniform layer slip exactly. **Consequence:** the guard failures of §65 (count), §66 and §69 show
   that the softer forms change the surface; they do not by themselves show the change is numerical. The frozen
   verdicts stand as recorded; their reading "the layer disorders" needs this qualification.
3. **The surface layers are light.** Layers 1–2 hold 1.60 s³ per column for 2.054 s of depth: a 0.454 s deficit (22 %).
   Already in solver-facts row 57 as an integration fact; never tested as a cause of the surface flow.
4. **Artificial viscosity** has an O(s) shear part; test ×0.5 / ×2 at R/16 (both list it, low priority).
5. **Stress points** remove rank-deficient modes, not a physical softening band; placement and free surfaces are the
   known weak spot (both cite Belytschko et al. 2000; Astra adds Fries & Belytschko 2008, Chalk et al. 2020). Both
   rank them below the step back for the near term and want a cheap offline test before any build. Astra's own stencil
   test: body-centred stress points are blind to a checkerboard mode.
6. **Step back (B) ranks first for the blind physics goal** (Gemini ~75 %, Astra ~70 %), with conditions: the blind
   observables must depend on converged quantities (Gemini); an **ablation test** against impact conditions alone and
   an empirical baseline (Astra, 40 % to beat it).
7. **One diagnostic week before choosing.** Neither recommends building anything new first.

## 2. Where they differ

| Point | Gemini | Astra |
|---|---|---|
| Heat conduction | first lever (35 %); R/32 resolves √(Dt) ≈ 1.3 µm | low (5–20 %); cites Ge et al. 2026 (Eulerian Cu): conduction alone insufficient |
| Second cause | adiabatic localisation onto lattice planes (65 %) | boundary integration inconsistency (25 %) |
| Long-term solver | MPM (65 %) or upwind TLSPH | boundary-consistent nodal integration (Hillman et al. 2014), Wu's non-hourglass TLSPH, mode-selective stabilisation |
| Convergence | "the surface may be converging slowly": u = U_max/(1 + α s/ℓ), U_max ≈ 0.62 R | no such claim |

## 3. Modeller's quick check of Gemini's saturation claim (existing rows, reported, not judged)

Bin-12 substrate u at t_rb for the five α·s points we have (B8 α5, B16 α2/5/10, B32 α5; §61, §63 rows):

| α·s (units of α·R/16) | 2 | 2.5 | 5 | 10 | 10 |
|---|---|---|---|---|---|
| run | B16 α2 | B32 α5 | B16 α5 | B16 α10 | B8 α5 |
| u/R | 0.431 | 0.419 | 0.309 | 0.220 | 0.197 |

- Saturating form 1/u linear in α·s: fits within 5.5 % (U_max 0.61 R for bin 12; 0.51 R for the weighted mean).
- Power law u ∝ (α·s)^−0.47: fits within 7.5 %.
- **The two cannot be told apart on α·s 2–10.** They differ at R/64 (α 5) by 0.07 R (0.49 against 0.56 R). Gemini's
  "converging slowly" is possible, not shown.

## 4. Proposed diagnostic week (for Peter; no build of a new method)

All post-processing or small offline tests, except item 5:

1. **Re-score the disorder** of G16, V16, V16v10, V16v20 against the axisymmetric mean profile ū_r(r, z) (not a local
   linear fit), and check for uniform layer slip. Decides whether the softer forms are wrong or just honest.
2. **Manufactured curvature test** (Astra): impose u_x = κ Z²/2 on an undeformed substrate slab with our F2 layers;
   evaluate the hourglass forces without time stepping; measure surface traction against s, α and depth. Tests the
   leading diagnosis directly, no impact, no plasticity.
3. **Constant-stress patch test** (Astra): a uniform first Piola stress with matching skin tractions; inspect residual
   forces at the surface, F2 layers against plain cubic layers. Tests the boundary-integration explanation.
4. **Volume audit** of layers 1–3 (both): is the 0.454 s deficit in the mass too, and where.
5. **Two R/16 runs** (optional, about 2 h each): artificial viscosity ×0.5 and ×2.

Then choose: if 2–3 show a boundary defect → a boundary repair is a real candidate; if 1 shows the softer forms give
a smooth, honest profile → the guard was wrong and the viscous form deserves a convergence run; if neither → step back.
The step back (B) can start in parallel: its training/held-out partition and the ablation design do not depend on the
diagnostics.

## 5. Sources to check before acting

Ganzenmüller 2015 §§3.2, 4.5 (does it warn that the stabilisation suppresses plastic localisation?); Belytschko et al.
2000 (rank deficiency, stress-point placement); Rabczuk, Belytschko & Xiao 2004; Randles & Libersky 2005; Hillman,
Chen & Chi 2014; Wu et al. 2025; Ge et al. 2026 (in our sources as methods reading: conduction insufficient?).
