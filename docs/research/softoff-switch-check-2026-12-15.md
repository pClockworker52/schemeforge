# Softening-off switch check, 2026-12-15: with melting taken out, does a yield-stress hourglass modulus remove the α sensitivity and converge the substrate surface flow? (frozen)

Status: **frozen 2026-12-15 (Peter: "Freeze softoff spec"), as drafted in 3e5caab.** `kind = check`, no build
(the §65 engine), deck changes only. No hunch, no budget slot. Nothing below had been run or read at the freeze.

## Why

§65 tried to test the hourglass mechanism and could not: with the LAW4 yield-stress hourglass modulus, a few
substrate particles reached flow stress 0 from 10 ns (melting inferred). Their spring dropped to zero, and H16
collapsed at 0.41 D/V. Nothing was judged.

The mechanism question does not need melting. The Young's-modulus spring is about 10³ times stiffer than the flow
stress in every plastic particle (about 87 000 in H16), while only 4–14 ever reached zero. This check removes
melting and thermal softening (`MAT_TMELT` = 10²⁰, the §48 and §63 V5 method), so the flow stress stays at or above
the JC yield A (148.4 MPa) and the switch can never set a spring to zero. Then it asks the §65 questions again:
1. Is the α sensitivity gone?
2. Does the surface flow converge from R/16 to R/32?

**Limits, stated now:**
- A metal that never softens is not the real material. This is a diagnostic of the numerics, not a physics model.
- A pass would confirm the hourglass mechanism on non-softening material only. How to keep it with softening
  (molten-material resistance, conduction) would be a separate question.
- No comparison with measured data, no CS-20c, no unbonded-centre radius, no bonding, no tuning of α.

**Facts checked:**
- §65 (the build c63b488c0, key `tl.hg_plastic = all`; B0–B3 pass under amendment 1; H16's flow-stress record);
- §63 V5 (`MAT_TMELT` 10²⁰ on the four LAW4 cards; valid; S 0.226);
- §48 (softening off on the pair-law host);
- solver-facts row 63 (T_m enters only T* and the melt cut-off);
- the guard baselines (`hg_switch_guard.csv`).

**Not covered:**
- the switch with softening off was never run;
- E-spring α sensitivity with softening off was never measured;
- the softening-off host at R/32 was never run.

**Closest relatives:** §65 (same build, softening on), §63 V4 and V5, §64.

## 1. Runs (I1 no-bond deck, facet contact, P-HG-Al 600 m/s, to 2.0 D/V; all with `MAT_TMELT` = 10²⁰)

Engine: `ocroot_c63b488c0` (the §65 build), unchanged.

| Run | Mesh, lattice | Hourglass modulus | α | Role |
|---|---|---|---|---|
| **D0** | B16 | E (key absent) | 5 | check: equals §63 V5 |
| **G16** | B16 | yield (`all`) | 5 | first; validity and guard; convergence |
| G16a2, G16a10 | B16 | yield | 2, 10 | α sensitivity (numerator) |
| N16a2, N16a10 | B16 | E | 2, 10 | α sensitivity with E and softening off (denominator) |
| GJ16 | J16 | yield | 5 | lattice floor |
| G32 | B32 | yield | 5 | convergence |
| G8 | B8 | yield | 5 | reported |

Each deck differs from its §57.4 or §63 source only in the four `MAT_TMELT` fields, the key line and the α line where
named. The preflight gives the byte diff.

**Order:**
1. D0, then G16. Judge G16's validity and guard before any other run starts. If G16 fails, stop and ask.
2. Then the five other R/16 runs, then G8, then G32.

## 2. Checks and validity (before any u is read)

- **D0:** u per bin equals §63 V5 to 10⁻⁶ R. If not, stop and ask.
- **Validity per run:** the I1 limits of the facet-impact check, amendment 4 (normal termination at 2.0 D/V, mass,
  B within 0.98–1.02 at every record, no particle above 3 V). An engine stop is invalid.
- **Guard:** A_hg as in the §65 spec §4 (top 3 substrate layers, r ≤ 1.0 R, linear fit within 2 s, at t_rb).
  - It passes if A_hg ≤ 2 × the baseline on the same mesh and lattice.
  - The baselines are D0 for the B16 runs and the existing §57.4 runs for J16, B32 and B8 (softening on; stated as a
    limitation, since no softening-off run exists there).
- **Count (reported, from `tl_hg.csv`):** plastic particles with ehg < 0.1 A and the minimum ehg. With softening off
  the minimum should stay at or above A. A value below A means the flow stress falls for another reason, and is
  flagged.

## 3. Quantities and judged items

u(b) is as in §61 and §63: the substrate skin point X, u_r/R at the run's own t_rb, 0.05 R bins 0–18, B16 weights.

- **Denominator check (judged first).** D_E = Σ W |u_N16a2 − u_N16a10|. If D_E < 0.3 × Σ W |u_V4a − u_V4b| (the §63
  E-spring sensitivity with softening on), then with softening off the E spring no longer controls the surface, and
  the α question changes. In that case R_α is not judged, only reported, and §5 row "denominator small" applies.
- **α sensitivity:** R_α = Σ W |u_G16a2 − u_G16a10| / D_E.
  - **≤ 0.2:** removed.
  - **> 0.5:** remains.
  - In between: reduced.
- **Convergence:** ε_G = Σ W |u_G32 − u_G16| / Σ W |u_G16|.
  - **≤ 0.05:** converged.
  - **> 0.10:** not converged.
  - In between: intermediate.
- **Lattice floor** (reported): Σ W |u_GJ16 − u_G16| / Σ W |u_G16|.

## 4. Reported only

- u per bin of every run, and u_G16 − u_D0 (how much the yield-stress spring changes the softening-off surface);
- D_E against the §63 softening-on sensitivity;
- e(off), a(t_rb), t_rb and the largest penetration;
- substrate W_hg and W_visc up to t_rb;
- A_hg per layer;
- ε of G8 → G16;
- the depth profile of u_G16 − u_D0 at 0.7 R and 0.9 R.

## 5. Outcome rule (names the next question, not a fix)

| G16 validity and guard | D_E | R_α | ε_G | Meaning | Next question (Peter decides) |
|---|---|---|---|---|---|
| fail | – | – | – | even with strength kept, a yield-stress spring does not hold the plastic layer; melting was not the reason | is a different hourglass form needed (viscous, SPEC-TL difference item 5)? |
| pass | small | reported | any | without softening the E spring does not control the surface; the α sensitivity needs softening | how do softening and the spring combine (the thermal route)? |
| pass | not small | ≤ 0.2 | converged | the Young's-modulus spring was the mechanism (on non-softening material), and the surface flow converges once it is set physically | what physical resistance should hot and molten material have (viscosity, conduction), so that the switch runs with softening on? |
| pass | not small | ≤ 0.2 | intermediate or not | the spring was a controlling term, but another error remains | what is left: the skin (§63 V1) or kernel truncation at the free surface? |
| pass | not small | > 0.2 | any | the yield-stress switch does not remove α control | why not? A source and theory question, no more runs |

## 6. How this check could mislead (self-attack)

**Could pass trivially:**
- Softening off makes the substrate stronger, so the surface flows less and every difference shrinks. Normalising
  R_α by the softening-off E sensitivity D_E (not by §63's) and ε_G by u_G16 corrects for that. D_E itself is
  reported against §63.
- Saturation, as in the §65 spec §8: a pass with a(t_rb), or u at bin 18, grown by more than 50 % against D0 is
  flagged "saturation possible".

**Could fail for unrelated reasons:**
- With ehg ≈ A, hourglass frequencies in the plastic layer are still only about √(A/E) ≈ 0.05 of the elastic ones.
  The layer may still fill with hourglass noise. The guard catches this, and then §5's first row applies, which is
  a real answer, not an accident.
- The R/32, J16 and B8 guard baselines have softening on.
- G32 costs about a day, so a late crash costs a day.

## 7. Prediction (modeller, before any run)

- G16 valid and guard pass: 0.75.
- D_E not small: 0.8.
- Given a pass and D_E not small: R_α ≤ 0.2 with p = 0.55.
- ε_G converged 0.25, intermediate 0.25, not converged 0.5.

## 8. Preflight (WSL A, committed before any run)

- The engine (`ocroot_c63b488c0`) and the key echo.
- The nine decks, with their byte diff against the §57.4 and §63 sources (`MAT_TMELT`, key, α only).
- The A_hg and judging script (reusing `hs_check.py`), committed before any run is read.
- Cost: seven R/16-class runs (D0 included) at about 1.5–3 h each, G8 in minutes, and G32 at about 21 h on 24 threads.

## 9. Not in this check

- Any build.
- Conduction, viscosity or melt handling.
- R/32 runs at other α, and J32.
- Bonding.
- An upstream pull request.

## Results (§66, WSL A; merged and checked by the modeller 2026-12-16)

**§5 row "fail".**
- **D0** reproduces §63 V5 (0.0 R in all 22 bins).
- **G16** (yield-stress spring, softening off) is **valid**: normal termination at 1.99 D/V, B ≤ 1.0025, v ≤ 1.48 V,
  plastic ehg ≥ 150.1 MPa, no flag.
- **Its guard fails:** A_hg 0.4959 against D0's 0.0546, a ratio of 9.09 (recomputed). Per layer: 0.39 / 0.70 / 0.39
  spacings, against D0's 0.074 / 0.061 / 0.035. In G16 layer 2 is the highest; in every baseline A_hg falls with
  depth.
- No u of G16 was read, and no other run started (modeller's ruling). D_E, R_α and ε_G are not computed.
- **Predictions:** "G16 passes 0.75" missed; the others are not testable.
- **Modeller's reading:**
  - With strength kept, the physically scaled spring does not keep the surface layer ordered; melting was not the
    reason.
  - With §63–§65: at R/16 this TLSPH host has a stiff spring that sets the surface flow (α·s) and a physically
    scaled spring that lets the layer disorder. Neither gives a surface layer free of the numerical setting.
  - **Caveat:** A_hg cannot tell hourglass noise from a genuinely sharp shear layer about one spacing thick. Layer
    2 peaking hints at disorder; that is weak evidence, and checking it would be a post-hoc check (Peter's call).
