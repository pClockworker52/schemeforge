# α-ladder check, 2026-12-21: does the substrate surface flow level off as the hourglass spring weakens? (frozen)

Status: **frozen 2026-12-21 (Peter: "Freeze"), as drafted in 380efd9.** `kind = check`. No hunch, no budget slot.
Nothing below has been run or computed.

## Why

The I1 substrate surface displacement u(b) has not converged from R/8 to R/32, and §76 ruled out the boundary: three
boundary treatments all keep the R/16 → R/32 step (1, 0.94, 0.97). The strongest remaining lead is §64:
- u depends on the product α·s of the hourglass spring stiffness α (`tl.hg_alpha`, deck value 5) and the spacing s:
  R/16 at α 10 matches R/8 at α 5 (C 0.199), and R/16 at α 2–2.5 matches R/32 at α 5 (C 0.139–0.158);
- each halving of α·s adds about 0.11 R in bin 12;
- the spring keeps Young's modulus on plastic LAW4 particles (solver-facts, `tl_sethg`), so it is an elastic stiffness
  opposing the plastic flow.

**If the collapse holds further down**, lowering α at a fixed mesh acts like refining it. A ladder at R/16 then
reaches α·s values that refinement cannot (R/64, R/128 at α 5). It is a cheap stand-in for refinement.

**The question:** as α·s → 0, does u level off (a limit exists, and the drift is the spring's), or does it keep
growing?

**Known limit:** at α 0.5 the energy balance broke on the older AL decks (§46, B up to 1.22). The other hourglass
forms disordered the surface layer (§65, §66, §69). A floor in α is likely; finding it is part of the answer.

## 1. Host and runs

**Host:** the I1 no-bond B decks of §61 / §63:
- P-HG-Al at 600 m/s, quarter model, R = 10 µm;
- B lattice, F2 substrate, facet contact, bond off;
- E spring, softening on, `tl.visc_q1` 0.1.

This is the host with the existing α rows (§63, §64). **Engine:** the §63 build (2bcd9546b, or the fork build that
§63 showed byte-identical with the bond off; the preflight names it). One change per run: `tl.hg_alpha`.

| Run | Mesh | α | α·s (units of R/16 at α 5) | Role | Status |
|---|---|---|---|---|---|
| L16-5 | R/16 | 5 | 1 | ladder | exists (§61 B16 / §63 M0) |
| L16-2.5 | R/16 | 2.5 | 1/2 | ladder | **new** |
| L16-1.25 | R/16 | 1.25 | 1/4 | ladder | **new** |
| L16-0.625 | R/16 | 0.625 | 1/8 | ladder | **new** |
| L32-2.5 | R/32 | 2.5 | 1/4 | collapse partner of L16-1.25 | **new** |
| L8-2.5 | R/8 | 2.5 | 1 | collapse partner of L16-5, reported | **new** |

Existing rows used as they are: B8, B16, B32 (§61), V4a (R/16, α 2) and V4b (R/16, α 10) (§63).

**Order:**
1. L16-2.5, L16-1.25 and L16-0.625, together with L8-2.5.
2. L32-2.5 last (about 14 h, as K32).
3. Every run row committed before any u is read.

## 2. Validity and guard (per run, before any u is read)

- **Validity:** the I1 limits (facet-impact check, amendment 4): normal termination at 2.0 D/V, body mass unchanged, B
  within 0.98–1.02 at every record, no particle above 3 V. An engine stop is invalid.
- **Guard:** A_hg at the run's own t_rb (hourglass-yield-switch-check §4 definition: top 3 layers, r ≤ 1.0 R, linear
  fit over 2 s). Passes if A_hg ≤ 2 × the α 5 baseline on the same mesh: §63 M0 for R/16, §57.4 B8 and B32 for
  R/8 and R/32.
- A run that fails validity or the guard is not used in any judged sum. The ladder stops at the lowest valid,
  guard-passing α ("floor").

## 3. Quantities

**u(b):** §63's code and definition (F2 surface point, 0.05 R bins 0–18, B16 weights W, the run's own t_rb, γ 0.2
contact selection as §61). M0 check: L16-5 recomputed by the code equals §61 B16 within 10⁻⁶ R. A judged bin
without a selected point in any judged run: stop and ask.

The unit is the old refinement step, Σ W |Δ_ref| = 6.1999 (Δ_ref = u_B32 − u_B16, §61).

- **Ladder increments** at R/16 (α halved each step):
  - I₁ = Σ W |u(2.5) − u(5)| / 6.1999;
  - I₂ = Σ W |u(1.25) − u(2.5)| / 6.1999;
  - I₃ = Σ W |u(0.625) − u(1.25)| / 6.1999.
  - Each comes with its direction T_k (positive = the way refinement moves, §63's sign convention).
  - Ratios: r₂ = I₂ / I₁ and r₃ = I₃ / I₂.
- **Collapse at small α·s:** C₃ = Σ W |u(L32-2.5) − u(L16-1.25)| / 6.1999, in the old step's units as §64's P2
  (Δ₂ = Δ_ref). C₃ ≤ 0.25 means "collapses", as §64.
- **Reported:**
  - C at α·s = 1: L8-2.5 against L16-5, in the units of Δ₁ = u_B16 − u_B8 (§64);
  - the raw V4a (α 2) against L16-2.5 (a consistency check of the ladder);
  - e(off) per run;
  - A_hg per layer;
  - the hourglass work W_hg / KE0;
  - ε_p,max;
  - contact radius at t_rb;
  - per-bin u tables.
- **If the class is "levels off":** the geometric limit u_∞(b) = u(0.625) + (u(0.625) − u(1.25)) · r₃ / (1 − r₃), per
  bin, and its distance from B32 in step units. This is reported, not judged.

## 4. Classes (judged; first that applies)

| Class | Rule | Meaning |
|---|---|---|
| **floor** | L16-1.25 or L16-0.625 fails validity or the guard | the spring cannot be lowered far enough on this host to see the limit |
| **collapse breaks** | C₃ > 0.25 | below α·s = 1/4 the ladder no longer stands in for refinement; the scaling of §64 holds only at coarser α·s |
| **levels off** | C₃ ≤ 0.25, r₃ ≤ 0.5 and r₂ ≤ 0.8 | u approaches a limit as the spring weakens: the drift is the spring's, and a converged estimate exists |
| **keeps going** | C₃ ≤ 0.25, r₂ ≥ 0.8 and r₃ ≥ 0.8 | u grows at an unchanged rate per halving: no limit within reach of this stabiliser |
| **partial** | anything else | |

**Why the order:** a floor or a broken collapse makes the ratios uninterpretable, so they are tested first. The 0.5
and 0.8 thresholds follow §71 / §76. A geometric series with ratio ≤ 0.5 has a limit at most one increment away.

## 5. Outcome (Peter decides)

| Class | Next |
|---|---|
| levels off | the drift is the hourglass spring's. u_∞ is a converged estimate of the surface flow (methods paper). Peter decides whether in-solver work resumes: a host with α scaled down at each mesh and a guard, and a_f for the reduced-order model from it |
| keeps going | the stabiliser's stiffness sets the surface flow at every reachable α·s. No converged surface flow in this solver; the only in-solver route left is a formulation without hourglass springs (large effort). The step back is confirmed as the physics route |
| floor | as "keeps going" for practice; the floor α and its guard ratio are recorded |
| collapse breaks | the spring is not the whole story at small α·s; the drift's mechanism stays open; the step back is unchanged |
| partial | the tables go to Peter |

The step-back work (the reduced-order model) goes on whatever the result.

## Self-attack

- **The surrogate assumption.** Lowering α is not refining: it weakens a stabiliser and leaves the kernel, the contact
  facets and the time step at R/16. C₃ tests the assumption at one point (α·s = 1/4). Below that (α 0.625) it is
  assumed, not tested.
- **"Levels off" could be the floor in disguise.** As α falls, zero-energy modes grow and may stiffen or disorder the
  surface, slowing u's growth for the wrong reason. The guard (A_hg ≤ 2×) is the protection, and A_hg per layer is
  reported. The guard factor 2 is a choice carried over from §65.
- **"Keeps going" could be hourglass noise.** The guard covers this as well.
- **One mesh for the ladder.** A ladder at R/32 would be the stronger test, but it costs about 14 h per rung. R/16 is
  the affordable mesh. L32-2.5 checks the step.
- **Three increments are few.** r₂ and r₃ are two ratios. "Levels off" needs both to fall, which protects against a
  single noisy rung.
- **The F2 host, not the VCIMR host.** The α rows exist only on F2. §76 showed the boundary treatment moves u, not
  the step, so the mechanism tested here should carry over. That is not shown.
- **e(off) does not follow α·s** (§64). This check is about the substrate surface flow only.
- **α is tuned here for diagnosis only.** No α found here is adopted for a judged host without a new spec.

## Prediction (modeller, before any computation)

floor 0.3, keeps going 0.3, levels off 0.2, collapse breaks 0.1, partial 0.1.

## Who computes

WSL A, in order:
1. **Preflight**, committed before any run:
   - the engine build and its identity with §63's;
   - the five decks with a byte diff against the §61 B decks;
   - the u code (§63's) with the M0 check;
   - the A_hg code and its baselines;
   - run costs and the disk plan.
2. **M0:** rows committed.
3. **Runs in the order of §1.** Each run row and validity / guard row is committed before any u is read.
4. **u, I_k, T_k, r_k, C₃ and the class:** script committed before evaluation.
5. **Reported items.**
6. **Write-up §77:** deviations first, model checks, runs and guard, the judged table, class, outcome row, the
   reported items, the prediction against the result, what was read. Push and stop.

Blind rules hold: simulation output only, nothing from `~/.schemeforge/`, CS-20c sealed.

## Amendment 1 (2026-12-22, modeller; question from WSL A at §77 interim e8ef852)

Adopted as WSL A proposed (option a), with one addition, and reported to Peter. At the stop, no increment, ratio or
collapse value had been computed or read; only validity, the guard and the per-run reported rows (§77.3–77.4) were
known. The class does not depend on the choice below.

1. **Class.** §4's first row applies: L16-0.625 fails the guard (2.58 > 2), so the class is **floor**. It uses
   validity and the guard only, so the §3 stop rule does not block it. Floor α at R/16: 1.25 (guard ratio 1.92).
2. **I₁** as specified, over bins 0–18 (L16-5 and L16-2.5). If either run lacks a selected point in a bin, that bin is
   dropped from the sum and the range is stated.
3. **I₂** over the bins that L16-5, L16-2.5 and L16-1.25 all share (0–16 by the §77.5 report), with the range and
   bin 16's W fraction stated. It is **reported, not judged** (the class is fixed by row 1).
4. **Addition: I₁ over the same common range**, and r₂ = I₂ / I₁ on that range, both reported, not judged, so the two
   increments are compared on equal bins. The unit stays 6.1999 for both ranges.
5. **Not computed:** I₃ and r₃ (L16-0.625 fails the guard and enters no sum), C₃ (L32-2.5 stopped), u_∞ (only for
   "levels off").
6. **Other reported items** as §3, each over the bins both of its runs share, with the range stated: C at α·s = 1
   (L8-2.5 against L16-5), V4a against L16-2.5, and the per-bin u tables of every finished run, L16-0.625 included.
