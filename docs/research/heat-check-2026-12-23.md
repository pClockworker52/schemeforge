# Heat check, 2026-12-23: does the edge flow still settle when the metal softens as it heats up? (frozen)

Status: **Frozen 2026-12-23 (Peter: "Freeze the heat check"), as drafted in 90d8960; amendment 1 and the result at the end.** Nothing had been run at the freeze. `kind = check`. No hunch, no budget slot, no bond anywhere in it.
Origin: result of [rate-speed-check-2026-12-23.md](rate-speed-check-2026-12-23.md) (§80). Asked for by Peter, 2026-12-23: "Draft the heat test". The literature
search waits for this result (Peter: premature before it).

## In plain words

- **What we know:** with a strength that keeps growing with the rate, the edge flow settles at 600 and 800 m/s. But the metal in those runs never got softer from heat.
- **Question:** does it still settle when it does? Heat works against settling: the hottest spot gets softest, so it deforms more and heats more.
- **How:** the same runs again with heat, in two versions. In the hard one heat weakens everything. In the mild one it weakens only the ordinary strength, not
  the extra resistance from the rate.
- **Why this comes first:** if even the mild version fails, nobody needs to search for strength data.
- **What it cannot do:** say which version is true, or give a bond.

## 1. Paper test (`scripts/heat_layer_check.py`, one sheared layer, our card)

Share of the motion in the last cell on 32 / 64 / 128 cells at a mean plastic strain of 0.6. An even spread is 0.031 / 0.016 / 0.008.

| Mean rate, s⁻¹ | Hard version H1 | Mild version H2 |
|---|---|---|
| 2.3·10⁷ | 0.036 / 0.018 / 0.009: even | 0.031 / 0.016 / 0.008: even |
| 4.6·10⁷ | **0.65 / 0.72 / 0.75: collects in one cell** | 0.032 / 0.016 / 0.008: even |
| 9.2·10⁷ | 0.84 / 0.85 / 0.86 already at strain 0.3 | **0.99 on all: also collects** |

- **Melting is what ends it.** Up to about 930 K the mild version stays even. Where a cell melts it loses all strength, and the motion collects there on every mesh.
- With heat conduction the hard version stays even at 4.6·10⁷ s⁻¹ (0.040 / 0.020 / 0.010), but not at 9.2·10⁷.
- **The layer is not the impact.** There the largest rates last about a nanosecond and strains stay near 0.3–0.5, so melting is not certain.

## 2. Cases

The quads and law L of §80 unchanged: half cylinder R = 10 µm, plane strain, `Isolid = 17`, frictionless, LAW44 with the implicit rate update, D = 10⁷ s⁻¹, k = 0.857, no cap.
S₀ = k (A + B ε_pⁿ).

| Case | Strength | Meaning |
|---|---|---|
| **H1** hard | S₀ · CT · (1 + rate/D) | heat weakens everything, as the usual engineering law (Johnson–Cook) assumes |
| **H2** mild | S₀ · CT + S₀ · rate/D | heat weakens the ordinary strength only |
| L | §80's rows | control without heat, no new run |

- **CT = 1 − T*^0.895,** T* = (T − 293 K)/(933 K − 293 K), our card's values. At 933 K and above the strength is zero in both, rate part included.
- **Heat:** ρ c_p dT = σ dε_p, all plastic work, c_p = 896.9 J/(kg K), start 293 K. No heating by compression or bulk viscosity.
- **Why H2 is reasonable:** at these rates the extra resistance is thought to come from atomic vibrations dragging on moving dislocations, and hotter metal vibrates more. So it should not
  fall with heat. General knowledge, no source checked here (INFERENCE); H2 keeps it constant.
- **k is not refitted.** Then heat is the only change against §80.
- **No conduction:** the 2D quads have none (§11). Real aluminium conducts over about 0.7 µm in 5 ns, so these runs are harsher than reality on fine meshes.
- **No capped law:** it fails without heat already.

## 3. Runs

| Stage | Runs | Meshes | Time (estimated from §80's rows) |
|---|---|---|---|
| Rungs | section 4 | – | under 1 h |
| **A** | H1 and H2 at 600 and 800 m/s | R/32, R/64, R/128 | about 1 h, four at a time |
| **B** | every case that settles in A | R/256 | about 1.5–3 h each |

End time 45 ns, doubled if there is no rebound by then. Frames every 1/3 ns, with temperature. In all a few hours to half a day, plus the build.

**Read first, from §80's L frames, before any run:** the temperature those runs would have reached, T = 293 K + Σ σ Δε_p/(ρ c_p) per element, on R/64: largest value, and share of elements above
933 K, at both speeds. Reported beside the verdicts; it changes no run.

## 4. Build and rungs (all must pass; a failure stops the work)

**Build** (`sigeps44.F`, implicit branch, fork `cs24-fric2d`): temperature per integration point in the free user variable of LAW44, taken at the start of the step; CT on S₀ and its
slope; for H2 the rate part without CT. Equation of the step: σ_trial − 3G Δε_p = S + H Δε_p + (S_D + H_D Δε_p) Δε_p/(D Δt), positive root; S_D, H_D with CT (H1) or without (H2), zero at melting.
Card fields: WSL A's choice, named in the preflight, echoed in the listing; unset means off. Temperature goes to the animation output.

| Rung | Test | Limit |
|---|---|---|
| R1 one point | one element in shear to 0.3 at 10⁷ and 10⁸ s⁻¹, k = 0.857. Stress H1 500.0 / 1844.7 MPa, H2 512.9 / 2162.7 MPa; temperature H1 325.0 / 399.9 K, H2 325.4 / 404.5 K | stress 1 %, temperature rise 2 % |
| R2 column | §79's column (64 quads, 5 µm) with our card, k = 0.857, top at 200 m/s, at mean ε_p 0.3: mean stress H1 941, H2 1117 MPa; largest T 446 and 449 K | stress 2 %, temperature rise 5 % |
| **R3 known contrast** | the same column at 400 m/s, 32 and 64 quads, mean ε_p 0.6: largest over mean strain. Paper: H1 3.6 and 7.1, H2 1.14 and 1.15 | H2 below 1.3 on both; H1 above 2 and larger on 64 than on 32 |
| R4 off switch | heat off: L64-600 of §80 gives identical u and rebound time | identical |
| R5 time step | H1 and H2 on R/64 at 600 m/s, factor 0.9 against 0.45: ε(u). If a case stops there: at 400 m/s instead; such a stop is not a rung failure | 0.02 |
| R6 known answer | the rule of section 5 on §80's rows: L settles at 600 and 800 m/s, C does not at 600 | all right |

If an R3 column stops early because it has concentrated, that counts as H1's expected behaviour, not as a failure; for H2 it is a failure.

## 5. Quantity and rule

Exactly as rate-speed-check section 5: u(b), ε₁, ε₂, ε₃; judged bins 0 to the larger of 18 and the outermost touched bin on R/64, fixed before any ε; size limit the unrounded largest u of N at 300 m/s
on R/64 (0.11891 R). Verdicts in this order: **breaks**, **too small**, **settles** (ε₂ ≤ 0.05 and ε₂ ≤ 0.8 ε₁, ratio waived if both ≤ 0.02), **does not settle**. **Confirmed** = settles, and ε₃ ≤ 0.05
and ε₃ ≤ ε₂ (waived if both ≤ 0.02). Second label "bond inputs settle" (stretch and slip), reported.

**How it could pass trivially:** the metal hardly heats up (reported: temperatures; R3 shows that the build can concentrate). **How it could fail for unrelated reasons:** the mesh tangles once a spot is
soft ("breaks"; reported: temperature of the element that stops the run).

## 6. Reported, not judged

- Largest temperature per mesh, where and when; share of elements and of plastic work above 933 K; whether the largest temperature settles.
- Stretch, slip, top-row ε_p with their ε; largest rate per mesh; largest u against L's.
- Rebound time, indentation, contact half-width, energies, smallest time step; where and when a run stops.

## 7. Outcome (Peter decides)

"Passes" = confirmed at 600 or 800 m/s.

| Result | Reading | Next question |
|---|---|---|
| **H1 passes** (with or without H2) | heat does not destroy the settling even in the hard version | is the growing strength real (literature), and does the particle code follow? |
| **only H2 passes** | it settles only if heat leaves the rate resistance alone | the literature search then has two targets: the strength at these rates, and how it changes with temperature |
| neither passes, runs complete | rate resistance alone is not enough once the metal heats up | would heat conduction rescue it? Answer that on paper first; if not, **my advice would be to stop resolving the bond directly** and use the reduced model |
| mostly "breaks" at 600 m/s | the mesh fails in the soft spot | temperature at the stop: melted, or only soft? No conclusion on the physics without it |

If a law passes at 600 but not at 800 m/s, it passes, with the speed limit stated. A pass is **not** a converged bond.

## 8. Self-attack

- **H2 assumes the convenient answer.** That is on purpose: it is the best case. A pass of H2 alone has its own row.
- **Neither version is measured.** H1 is a habit of engineering laws, H2 an argument.
- **No conduction** makes a failure weaker evidence than a pass. The paper test says conduction helps H1 at 4.6·10⁷ s⁻¹ and helps neither enough at 9.2·10⁷.
- **All plastic work becomes heat,** a little too much; compression heating is left out, a little too little.
- **Zero strength at melting is a switch.** Elements that melt will probably end the run, so "breaks" at 800 m/s would not surprise.
- **The block is too shallow at 800 m/s** (§80.8). Kept, so that heat is the only change; sizes at 800 m/s are not those of a thick block.
- **The growing law itself is still unproven** beyond 3·10⁷ s⁻¹.

## 9. Prediction (modeller, before any run)

| | 600 m/s | 800 m/s |
|---|---|---|
| H1 confirmed | 0.35 | 0.15 |
| H1 breaks | 0.25 | 0.55 |
| H2 confirmed | 0.65 | 0.40 |
| H2 breaks | 0.10 | 0.35 |

"Too small" 0.03 everywhere. Rows of section 7: H1 passes 0.35, only H2 0.35, neither 0.15, mostly breaks 0.15.

## 10. Facts and relatives

- **Checked:** LAW44 has no temperature; its one user variable is allocated and never filled (`hm_read_mat44.F`, §79.5); the quads' ε_p output no longer reads it (03dcdeae0). Card values:
  problem-formalism eq. 7–8. Quads have no conduction (§11).
- **Never done before; check first:** heat in LAW44; temperature output from a user variable on quads; LAW44 with zero strength.
- **Closest relatives:** §8 and §25 (quads with heat and no rate term: tangle), §13 (conduction on 3D bricks without a rate term: refuted as a cure), §48 and §63 (softening off removes at most about a fifth of
  the drift there), bond-proof-question section 4 (softening without rate resistance has no reachable length). New here is only the combination with a strong rate term.
- Blind rules hold: simulation output only; nothing from `~/.schemeforge/`; CS-20c stays sealed.

## 11. Who computes

WSL A, after the freeze: preflight, build, rungs, stages A and B, reported items, write-up as §81. Run rows are committed before any u is read. If all rungs pass, no further stop.

## Amendment 1 (2026-12-23, modeller; at the freeze, before any build or run)

Section 7 did not say how mixed results are read. If no case passes, **H2 at 600 m/s decides the row,** because it is the best case at the milder speed: "does not settle" gives the
row "neither passes", "breaks" gives the row "mostly breaks", whatever the other three cases do. "Too small" there gives no row: tables to Peter. If a case passes, the first two rows apply
as written, even if other cases break. Nothing else changes.

## Result (2026-12-24, modeller; §81 at 1a036e0)

Recomputed from the committed u rows: every judged ε and verdict of §81.4 agrees (ε₃ of H1 at 800 m/s is 0.0025; the write-up's 0.0026 is a rounding slip). All rungs passed.

| Speed | H1, heat weakens everything | H2, heat spares the rate part |
|---|---|---|
| 600 m/s | settles, confirmed (0.0041 / 0.0014 / 0.0005), largest u 0.184 R | settles, confirmed (0.0038 / 0.0020 / 0.0005), 0.167 R |
| 800 m/s | settles, confirmed (0.0154 / 0.0044 / 0.0025), 0.341 R | settles, confirmed (0.0044 / 0.0009 / 0.0004), 0.284 R |

**Outcome row: "H1 passes".** Heat does not destroy the settling, even in the hard version. Next questions by the row: is the growing strength real, and does the particle code follow? Peter chose the
particle code first (2026-12-24).

**Modeller's reading, post hoc, changes no verdict:**

- **The pass does not come from a build that cannot concentrate:** in rung R3 the same build melts a cell and collects the motion there.
- **Why it holds:** the metal stays about 200 K or more below melting (largest 733 K), and the high rates last only about a nanosecond. At speeds where metal melts nothing is shown.
- **H1 at 800 m/s has no sharp rebound:** the particle is almost at rest from 37 ns and is pushed again from about 46 ns. The judged moment jumps between meshes, the flow does not (ε 0.0057 / 0.0020 / 0.0008 at 38 ns,
  §81.5; not recomputed, no rows for that time in the u file). A later check at this speed should judge at a fixed time as well.
- **Slip with H1 misses the bond-input label** (ε₂ 0.023 and 0.028, not below ε₁); ε₃ is 0.010 at both speeds. Reported, not judged.

**Prediction:** the row "H1 passes" had 0.35, level with "only H2 passes". H1 at 800 m/s was given 0.15 and came true: the paper layer made heat look worse than it is in the impact.
