# Rate resistance at high speed, 2026-12-23: does the edge flow still settle when it is large? (frozen)

Status: **Frozen 2026-12-23 (Peter: "Freeze the rate check"), as drafted in 3c066da; amendment 1 and the result at the end.** Nothing had been run at the freeze. `kind = check`. No hunch, no budget slot, no bond anywhere in it.
Origin: result of [friction-rate-check-2026-12-23.md](friction-rate-check-2026-12-23.md) (§79). Asked for by Peter, 2026-12-23: "Draft the rate check".

## In plain words

- **What we know:** with rate resistance the edge flow hardly depends on the mesh at 300 and 400 m/s. But only a quarter to a third of today's
  flow is left, so it did not count.
- **Question:** does it still settle when the flow is as large as where today's model fails?
- **How:** the same 2D mesh at 600 and 800 m/s, with two rate laws. One keeps growing for ever (as before). The other follows the measurements and then
  stays flat, because nobody has data beyond.
- **What counts:** the largest flow must reach 0.119 R. At that size today's model stops settling (300 m/s). A tiny flow settles trivially.
- **What it cannot do:** say which law is true, or give a bond.

## 1. What the two laws can and cannot show (paper test, `scripts/rate_cap_check.py`)

A sheared layer whose strength grows only with the rate, on 32, 64 and 128 cells:

| Law | Mean rate | Share of the motion in the last cell | Reading |
|---|---|---|---|
| growing | 2.3·10⁷ and 4.6·10⁷ s⁻¹ | 0.031 / 0.016 / 0.008 | even spread, no mesh dependence |
| flat above 3·10⁷ | 2.3·10⁷ s⁻¹ | 0.031 / 0.016 / 0.008 | the same |
| **flat above 3·10⁷** | **4.6·10⁷ s⁻¹** | **0.37 / 0.36 / 0.36** | the surplus motion collects in one cell, however thin it is |

- **So the flat law is the real test.** Where the metal is deformed faster than the cap, the flat law gives no resistance to concentration, as in today's model.
- **The growing law will probably settle, almost by construction:** its length V/D is 60–80 µm at 600–800 m/s, far more than the particle. It is needed as the upper end.
- In the impact, hardening and the surrounding metal also spread the flow. The layer has neither. It shows the mechanism, not the result.

## 2. Cases

The quads of §79 unchanged: half cylinder R = 10 µm on a 3.5R × 3R block, plane strain, `Isolid = 17`, frictionless TYPE5 both ways, LAW44, implicit rate
update, thermal softening off. Strength: σ_y = k (A + B ε_pⁿ) · factor. Rate = plastic strain rate.

| Case | Factor | At 10⁷ s⁻¹ | Largest | k |
|---|---|---|---|---|
| **L** growing (D of §79) | 1 + rate/D, D = 10⁷ s⁻¹ | 2 | none | 0.857, as §79 |
| **C** capped | 1 + min(rate, 3·10⁷ s⁻¹)/D | 2 | 4 | new, same rule as §79 |

- **Why this cap:** measured hardness of pure aluminium grows by a factor of 2–4 up to about 10⁷ s⁻¹ and is flat above 360 m/s; no strength data were found above about
  3·10⁷ s⁻¹ (triage section 10). C has the low end (2) at 10⁷ s⁻¹ and reaches the high end (4) where the data stop. It is a bracket, not a calibration.
- **k for C:** on R/32 at 400 m/s, rebound within 1 % of N's; from rebound times only, committed before any u of C is read.
- **No N and no friction runs.** N's rows of §79 are the comparison.

## 3. Runs

| Stage | Runs | Meshes | Time (estimated from §79's rows) |
|---|---|---|---|
| Rungs | section 4 | – | under 1 h |
| **A** | L at 600 and 800 m/s; C at 400, 600 and 800 m/s | R/32, R/64, R/128 | R/128 13 min at 400 m/s, up to about 45 min if the elements distort; 1–2 h, four at a time |
| **A2** | only for a law that is "too small" at 600 and "breaks" at 800: 700 m/s | R/32, R/64, R/128 | under 1 h |
| **B** | every case that settles in A or A2 | R/256 | about 2–5 h each |

End time 45 ns, doubled if there is no rebound by then. Frames every 1/3 ns. In all about half a day of machine time, plus the build.

## 4. Build and rungs (all must pass; a failure stops the work)

**Build:** one more line of the implicit update in `sigeps44.F` (fork `cs24-fric2d`): if Δε_p/Δt exceeds the cap, solve again with the constant factor 1 + cap/D
and keep Δε_p at least cap·Δt. The cap comes in through the LAW44 card (field: WSL A's choice, named in the preflight, echoed in the listing). Zero means off.

| Rung | Test | Limit |
|---|---|---|
| R1 capped law | one element in shear at 10⁶, 10⁷, 10⁸ s⁻¹ (C, k = 1) against the exact solution of the capped law (`rate_cap_check.py`, part 1; at shear 0.3: 420.5 / 624.8 / 1573.7 MPa) | 1 % |
| R2 column | §79's column (64 quads, 5 µm, A 360 MPa, B 0) with the cap: top at 200 m/s, stress factor 3.31, even profile; top at 400 m/s, stress factor 4.00 | 2 % |
| | reported at 400 m/s: share of the motion in the last cell (paper: 0.36) | – |
| R3 off switch | cap 0: D64-400 of §79 gives identical u and rebound time | identical |
| R4 time step | C and L on R/64 at 600 m/s, factor 0.9 against 0.45: ε(u) | 0.02 |
| R5 known answer | the rule of section 5 on §79's rows: N at 200 m/s "too small" by size but passes the ε rule, N at 300 does not settle, D at 400 "too small" | all right |

Order: R1, R2, R3, R5 → k for C → R4 → A.

**Read first, from §79's existing D runs (if the frames are kept; otherwise from L's R/64 runs):** the share of plastic work done at rates above 3·10⁷ s⁻¹, from ε_p between frames. If
the cap is hardly touched (below 1 % at 800 m/s), C and L are the same test; then say so beside the verdict.

## 5. Quantity and rule

**u(b), ε₁, ε₂, ε₃** as §79: displacement of the substrate surface at the run's own rebound, bins of 0.05 R, ε(a, b) = Σ|u_a − u_b| / Σ|u_b|.

**Judged bins:** 0–18 reach 0.95 R only. At high speed the contact may reach further, and the edge must not drop out. So bins 0–b, b = the larger of 18 and the bin that
contains the outermost substrate node touched before rebound on R/64. Fixed per case before any ε is computed. ε on bins 0–18 is reported too.

| Verdict per case and speed (first that applies) | Rule |
|---|---|
| **breaks** | a run stops early or does not rebound |
| **too small** | largest u on R/64 below **0.119 R**, the largest u of N at 300 m/s on R/64, where today's model fails |
| **settles** | ε₂ ≤ 0.05 and ε₂ ≤ 0.8 ε₁ (the ratio is waived if both are ≤ 0.02) |
| **does not settle** | anything else |

**Confirmed** = settles, and ε₃ ≤ 0.05 and ε₃ ≤ ε₂ (waived if both are ≤ 0.02). Settling without confirmation counts as "does not settle" for the outcome.
"Too small" replaces "suppressed": N breaks at 400 and 600 m/s, so a share of N's flow has no meaning there. For "too small" cases ε₁ and ε₂ are reported.

**Second label, reported, not judged: "bond inputs settle"** if surface stretch and slip both meet the "settles" rule. A bond needs those two, and a settled u does not
guarantee them (§79.18: N at 200 m/s).

**How it could pass trivially:** a tiny flow (0.119 R); the edge outside the judged bins (b); a strong law that smooths everything (L; hence C). **How it could fail for
unrelated reasons:** the mesh tangles ("breaks").

## 6. Reported, not judged

- Stretch, slip, ε_p in the top element row, each with ε₁, ε₂ and ε₃; share of plastic work above 3·10⁷ s⁻¹; largest rate at the edge.
- Rebound time, indentation, contact half-width, energies, smallest time step; where and when a run stops.
- ε_p at the bottom and the outer side of the block at 800 m/s (is the block large enough?).
- C at 400 m/s against N and D of §79: how much flow does the cap give back?

## 7. Outcome (Peter decides)

"Passes" = confirmed at 600, 700 or 800 m/s; by the rule the flow is then large.

| Result | Reading | Next question |
|---|---|---|
| **C passes** (with or without L) | the edge flow settles with a law inside the measured range | does the particle code follow, and does it survive thermal softening? |
| **only L passes** | it settles only if the metal keeps getting stronger beyond all data | is there evidence for the strength above 3·10⁷ s⁻¹? Without it a "converged bond" would rest on an assumption |
| neither passes, runs complete, flow large | rate resistance is not the cure either | **my advice would be to stop resolving the bond directly** and use the reduced model |
| both "too small" at every speed that completes | the flow never gets large with rate resistance | is today's flow simply too large? Compare with measured shapes (open data only) |
| mostly "breaks" | the mesh fails, not necessarily the physics | tables to Peter; no conclusion on the physics |

If the two laws fall into different rows, the row of C counts and L is stated beside it, except for "only L passes". A pass is **not** a converged bond.

## 8. Self-attack

- **L is nearly decided beforehand** (section 1). A pass of L alone is weak evidence and has its own row for that reason.
- **The cap is a kink, not physics.** Real metal may bend more gently. A smooth law between L and C is a later question.
- **Which side C falls on depends on the cap.** 3·10⁷ s⁻¹ is where the data stop, not where the metal changes. The share of work above the cap shows how much that matters.
- **Thermal softening is off,** and it works against settling. At 600–800 m/s the impact energy would heat the particle by about 200–360 K if it all stayed there. So a pass here
  is necessary, not sufficient.
- **k is set at 400 m/s.** At 600 and 800 m/s the rates are higher, so L is harder than the average it was matched to.
- **0.119 R is measured on a model that fails.** It is a size at which trouble was seen, not a true flow.
- **The rule was written after §79 was seen,** including that D settles well at small flow. The limits for ε are unchanged; new are the
  size limit, the wider bins and the waiver for ε₃ ≤ ε₂ when both are tiny.
- **A cylinder is not a sphere,** as before.

## 9. Prediction (modeller, before any run)

| | 600 m/s | 800 m/s |
|---|---|---|
| L confirmed | 0.50 | 0.50 |
| L too small | 0.30 | 0.05 |
| L breaks | 0.10 | 0.35 |
| C confirmed | 0.20 | 0.10 |
| C breaks | 0.25 | 0.60 |

C at 400 m/s: too small 0.45, confirmed 0.20. Rows of section 7: C passes 0.25, only L passes 0.40, neither 0.15, too small 0.05, mostly breaks 0.15.
Basis for L's size: u grows about as V^1.7 between 300 and 400 m/s, which would give about 0.14 R at 600 and 0.23 R at 800. Two points only.

## 10. Facts and relatives

- **Checked:** the implicit update (e3cc7d106, `sigeps44.F`) and the LAW44 reader (`hm_read_mat44.F`) hold no cap, so a small build is needed, starter included if a new field
  is read; run times, u, rebound times and touched radius from §79's committed rows; N at 600 m/s stops early on all three meshes.
- **Never done before; check first:** quads that complete at 600 m/s or above; judged bins beyond 18; D at any speed above 400 m/s.
- **Closest relatives:** §79; §8 and §25 (quads tangle at 600 m/s without a rate term); the closed material-length route (DECISIONS 2026-12-02: a length in the *bond* rule, not a rate
  law).
- Blind rules hold: simulation output and the open strength papers only; nothing from `~/.schemeforge/`; CS-20c stays sealed.

## 11. Who computes

WSL A, after the freeze: preflight, build, rungs, k, stages A, A2, B, reported items, write-up as §80. Run rows are committed before any u is read. If all rungs pass, no
further stop.

## Amendment 1 (2026-12-23, modeller; at the freeze, before any build or run)

A gap in R4: it needs R/64 runs at 600 m/s that finish. If a law's R/64 run at 600 m/s stops early or does not rebound, its time-step rung is judged at 400 m/s instead, same limit, and
the 600 m/s verdict for that law follows from section 5 ("breaks"). L has already passed at 400 m/s (§79.15, 0.00007). Such a stop is not a rung failure. Nothing else changes.

## Result (2026-12-23, modeller; §80 at 222aff1)

Recomputed from the committed u rows: every ε and verdict of §80.5 agrees. All rungs passed.

| Speed | L growing | C capped at 3·10⁷ s⁻¹ |
|---|---|---|
| 400 m/s | too small (§79) | too small |
| 600 m/s | settles, confirmed (0.0045 / 0.0027 / 0.0006), largest u 0.153 R | does not settle (0.021 / 0.021), 0.187 R |
| 800 m/s | settles, confirmed (0.0044 / 0.0016 / 0.0009), 0.253 R | breaks on R/128 |

**Outcome row: "only L passes".** The edge flow settles only if the metal keeps getting stronger beyond the data. The next question is the evidence for that strength.

**Modeller's reading, post hoc, changes no verdict:**

- **C at 600 m/s is close for u only.** It misses the waiver by 0.0012, but stretch changes 8 % and ε_p 16 % per refinement without shrinking, and the largest rate grows 1.6–1.9-fold per
  refinement (0.9 / 1.7 / 2.7·10⁹ s⁻¹).
- **The missing data window is narrow.** With L the largest rate anywhere does not run away: 0.9–1.0·10⁸ s⁻¹ at 600 and 1.2–1.4·10⁸ at 800 m/s on R/32 to R/256. So the question is the strength
  between 3·10⁷ and about 1.4·10⁸ s⁻¹, a factor of 5, not "beyond all data" without end.
- **L is near a physical ceiling at 800 m/s (INFERENCE, rule of thumb).** 13 times a static strength of about 390 MPa is 5 GPa, or 2.9 GPa in shear, 0.11 of the shear modulus; a perfect crystal
  fails at roughly a tenth of it. At 600 m/s: 3.3 GPa, 0.07. These combine the largest rate with the final strain, so they are upper values.
- **The truth may lie between L and C.** Where a law starts to settle was not tested.
- **Limits:** thermal softening off; block too shallow at 800 m/s (§80.8), so sizes there are not those of a thick block; plane strain.

**Prediction:** "only L passes" had the highest odds (0.40) and came true.
