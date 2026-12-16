# Viscous hourglass check, 2026-12-16: does the LAMMPS viscous hourglass form hold the plastic substrate layer without setting its flow? (frozen)

Status: **frozen 2026-12-16 (Peter: "Freeze viscous check"), as drafted in 4c37bdc; amendment 1 adopted 2026-12-16 (modeller, pre-data
definition fix of a build check, see the end).** `kind = check`, a fork build plus I1 runs. No
hunch, no budget slot. Nothing below has been built or run.

## Why

- §63–§64: on our LAW4 decks the hourglass spring keeps Young's modulus in plastic material, and the substrate surface
  flow scales with α·s: the stiff spring sets it.
- §65–§67: the same spring with the yield stress collapses when particles melt (§65), and with softening off lets the
  layer fill with a coherent, growing disorder (§66, §67 "mixed").
- §68: the excess belongs mainly to the TLSPH substrate, not to the contact (pair law 0.725 of the facet step).

The author's own TLSPH code (LAMMPS SMD, Ganzenmüller) does neither: once either particle of a pair has plastic
strain above 10⁻³, it replaces the spring by a **viscous hourglass force** (SPEC-TL §3.10 difference item 5). It has
no stiffness, so it cannot hold a plastic flow back permanently, and it does not use the yield stress, so it does not
vanish when a particle melts. It is the one hourglass form named in our own sources that we have not tried.

## 1. The form (source: LAMMPS `src/MACHDYN/pair_smd_tlsph.cpp`, branch `develop`, sha256 `30a9dc92…`, the file SPEC-TL read; l. 516–558, reread 2026-12-16)

Per reference pair (i, j), with dx = x_j − x_i, dX = X_j − X_i, dv = v_j − v_i, r = |dx|, r₀ = |dX|,
h = h_i + h_j (sum of kernel radii), c₀ the signal speed, ρ₀ the reference density:

- γ = ½ (F_i + F_j) dX − dx; hg_err = |γ| / r₀.
- ṙ = dx·dv / (r + 0.1 h), limited to |ṙ| ≤ 0.01 c₀; μ = h ṙ / (r + 0.1 h).
- **Gate:** active only while ṙ · (γ·dx) < 0 (the relative motion is increasing the error); otherwise zero.
- hg_mag = −max(hg_err, 0.05) · α_v · c₀ · μ / ρ₀.
- f_i = m_i m_j hg_mag W′ dx / (r + 0.01 h), and f_j = −f_i, with W′ the reference kernel derivative (negative).

The pair power f_i·(v_i − v_j) is ≤ 0 for every pair (it is ∝ W′ (dx·dv)² ≤ 0): the force only dissipates.

**What we build** (fork branch `cs16-hgvisc` from `cs15-hgplastic` c63b488c0):
- Key `tl.hg_form = spring | viscous`, default `spring` (byte-identical to c63b488c0).
- With `viscous`: a pair with max(ε_p,i, ε_p,j) > 10⁻³ uses the form above; every other pair keeps the existing
  spring (preprint eq. 32, Young's modulus, `tl.hg_alpha`) unchanged. This is LAMMPS's switch with our elastic
  spring; only the plastic-pair branch is new.
- Key `tl.hg_visc_alpha` (α_v), default = `tl.hg_alpha`.
- The quantities W′, h, c₀ and ρ₀ are taken exactly as the fork's existing LAMMPS pair viscosity
  (`tl_visc_form == 1`, `tl_mod.F90` ~l. 927–940 at c63b488c0), so the two LAMMPS terms share one convention. F is
  the total deformation gradient (the fork never updates the reference, so LAMMPS's Fincr equals F).
- The work goes into the existing hourglass accumulator `tl_whg`, so the energy balance B stays closed.
- Output only, in `tl_hg.csv`: per body and output step, the number of pair evaluations in viscous mode, the number
  gated on, and the number at the ṙ cap.
- `hvi/scripts/check_untouched.sh` green; a design note before code (`hvi/CS16-DESIGN.md`).

## 2. Build verification (before any I1 run; stop on a failure)

- **B0:** key absent, I1 B16 to 0.5 D/V: output identical to c63b488c0 (restart trailer read as §65 amendment 1).
- **B1:** `viscous` on an elastic coupon with no plastic particle (the §57.3 I0′ press): identical to `spring`.
- **B2:** a small plastic coupon (the §57.2 I0 block at one load, a few hundred cycles) with a per-pair dump at three
  cycles: the Fortran force equals a Python evaluation of §1 from the dumped x, X, v, F, ε_p, h, c₀, ρ₀ and W′ to
  relative 10⁻¹⁰ on every viscous-mode pair; gate and cap decisions identical.
- **B3:** on the same coupon every viscous-mode pair power is ≤ 0 (to round-off), and B stays within 0.98–1.02.

## 3. Runs (I1 no-bond deck, facet contact, P-HG-Al 600 m/s, to 2.0 D/V, **thermal softening on**)

| Run | Mesh, lattice | `tl.hg_form` | α (spring) | α_v | Role |
|---|---|---|---|---|---|
| **V16** | B16 | viscous | 5 | 5 | first; validity and guard; convergence |
| V16v2, V16v10 | B16 | viscous | 5 | 2, 10 | amplitude sensitivity |
| VJ16 | J16 | viscous | 5 | 5 | lattice floor |
| V8 | B8 | viscous | 5 | 5 | reported |
| V32 | B32 | viscous | 5 | 5 | convergence |

Each deck differs from its §57.4 source only in the key lines. The preflight gives the byte diff. Softening stays on:
unlike §65, the viscous branch does not use the yield stress, so melting does not remove it.

**Order:** V16 first; judge its validity and guard before any other run starts. If V16 fails, stop and ask. Then the
other R/16 runs, then V8, then V32.

## 4. Checks and validity (before any u is read)

- **Validity per run:** the I1 limits of the facet-impact check, amendment 4 (normal termination at 2.0 D/V, mass, B
  within 0.98–1.02 at every record, no particle above 3 V). An engine stop is invalid.
- **Guard:** A_hg as in the §65 spec §4 (top 3 substrate layers, r ≤ 1.0 R, linear fit within 2 s, at t_rb),
  computed with the §66 script. It passes if A_hg ≤ 2 × the E-spring baseline of the same mesh and lattice (the
  existing §57.4 runs, softening on).
- **Cap flag (reported):** if more than half of the viscous-mode pair evaluations in substrate layers 1–3 at t_rb are
  at the ṙ cap, the run is flagged "cap-limited".

## 5. Quantities and judged items

u(b) as in §61 and §63: the substrate skin point X, u_r/R at the run's own t_rb, 0.05 R bins 0–18, B16 weights.

- **Amplitude sensitivity:** R_v = Σ W |u_V16v2 − u_V16v10| / Σ W |u_V4a − u_V4b|, the denominator being §63's E-spring
  α 2 / 10 pair (existing rows). **≤ 0.2:** removed; **> 0.5:** remains; between: reduced.
- **Convergence:** ε_V = Σ W |u_V32 − u_V16| / Σ W |u_V16|. **≤ 0.05:** converged; **> 0.10:** not converged;
  between: intermediate.
- **Reported:** the E-spring ε of the same pair (§61 B16, B32) beside ε_V; the step ratio
  Q = Σ W |u_V32 − u_V16| / Σ W |u_B32 − u_B16|; the lattice floor Σ W |u_VJ16 − u_V16| / Σ W |u_V16|; ε of V8 → V16;
  u per bin of every run and u_V16 − u_B16; A_hg per layer; the §67 correlations C_in and C_cross (1.06 s pairs) for
  V16; e(off), a(t_rb), t_rb; substrate W_hg and W_visc up to t_rb; the viscous-mode, gated and capped counts.

## 6. Outcome rule (names the next question, not a fix)

| V16 validity and guard | R_v | ε_V | Meaning | Next question (Peter decides) |
|---|---|---|---|---|
| fail | – | – | none of the three hourglass forms (E spring, yield spring, viscous) holds the plastic layer without setting it | step back on the host (reduced-order route), or a stabilisation of another kind (stress points); no more hourglass variants |
| pass | ≤ 0.2 | converged | the hourglass spring was the mechanism, and the viscous form removes it | repeat the §61 interface kinematics on this form; candidate upstream contribution |
| pass | ≤ 0.2 | intermediate or not | the amplitude no longer controls the surface, but another error remains | what is left: the contact share (§68, about 0.3), the skin (§63 V1), or kernel truncation at the free surface |
| pass | > 0.2 | any | the viscous amplitude controls the surface flow as the spring did | why? a source and theory question, no more runs |

## 7. How this check could mislead (self-attack)

**Could pass trivially:**
- Over-damping could freeze the surface (small u, small differences). Flag "frozen" if Σ W |u_V16| is below
  Σ W |u_B8| (the coarsest E-spring run); R_v and ε_V are then reported with the flag.
- The ṙ cap (0.01 c₀; the preflight states c₀ from the deck) may make the term almost inactive in a 600 m/s impact; then a pass says
  little. The cap flag (§4) catches this.

**Could fail for unrelated reasons:**
- The 10⁻³ switch is a jump in the pair force (once per pair, since ε_p does not decrease).
- A viscous force does not resist a slow drift. The coherent growth seen in G16 (§67) could return; the guard and the
  §67 correlations show it.
- Our elastic branch is the preprint spring, LAMMPS's is half of it (SPEC-TL difference item 4). The elastic branch is
  the same as in every earlier run, so a difference to them comes from the plastic branch only.
- V32 costs about a day; a late crash costs a day.

**Not blind:** the §57.4, §61 and §63 values are known; no measured data are involved.

## 8. Prediction (modeller, before any build)

- Build verification B0–B3 passes: 0.85.
- V16 valid and guard passes: 0.45 (the viscous form has no restoring force; §66's disorder may return).
- Given a pass: R_v ≤ 0.2: 0.5; ε_V converged: 0.2.
- Overall row "pass, ≤ 0.2, converged": about 0.05.

## 9. Who computes

WSL A, in order, stopping at the first failure:
1. **Preflight** (committed before any code): source lines of the spring and the LAMMPS pair viscosity at c63b488c0;
   whether `tl_whg` enters B; whether the I1 decks use `tl_visc_form = 1` (reported); c₀ and the cap value; the deck diffs.
2. **Design note and code** on `cs16-hgvisc`, committed before any run; B0–B3 rows committed.
3. **V16**, validity and guard rows committed before any u is read; then the other runs in §3's order, each row
   committed before reading.
4. Rows `hg_visc_{decks,checks,runs,verdict}.csv`; write-up **§69**: deviations first, build, checks, judged table,
   the §6 row, the §8 prediction against the result, what was read. Push and stop.

Blind rules hold: simulation output only, no measured data, nothing from `~/.schemeforge/`, CS-20c sealed.

## Amendment 1 (2026-12-16, modeller; ADOPTED as a pre-data definition fix, reported to Peter; answers WSL A's stop before any V run)

**What WSL A found** (preflight 2d1ad9c, rows 7e6461b): B1, B2 and the pair-power half of B3 pass. B is undefined on
the B2/B3 coupon: it starts at rest (KE₀ = 0, B divides by it), and its `/IMPVEL` drive work is not booked in
`tl_diag.csv`. B2 also exercised neither the ṙ cap (no pair reached it) nor the symmetry-image path. The coupon was
the modeller's choice; the miss is the modeller's.

**Fix (WSL A's option (a), extended):**
1. **B3′:** run the B0 deck (I1 B16 to 0.5 D/V) with `tl.hg_form = viscous`. B within 0.98–1.02 at every record is
   the energy half of B3. No u, A_hg or interface quantity is read from this run.
2. **B2′:** in the same run, a pair dump (`tl.hg_dump`) at one cycle near the end of compression, chosen by cycle
   number before the run. Python against Fortran as B2 (relative 10⁻¹⁰, gate and cap decisions identical), reported
   separately for capped pairs and for pairs with a symmetry image. If either set is empty at that cycle, say so; it
   is not a failure.
3. The output-only additions `tl_hg_pp.bin` (per-particle counts, needed for the cap flag) and `tl.hg_dump` are
   accepted as deviations, listed in §69.

**Why the modeller may adopt it:** it fixes the definition of a build check; no V run exists and nothing judged changes.

## Results so far (rows merged 2026-12-17; checked by the modeller; §69 not yet written)

- **Build:** B0 (keys absent, identical to c63b488c0 except restart trailers), B1, B2 (299 664 pairs exact), B2′ at
  cycle 6000 of the I1 viscous run (2 994 476 pairs, max rel 2.8·10⁻¹²; 172 capped, 86 796 with an image; gate and cap
  identical), B3 pair power ≤ 0, B3′ (B 1.0000–1.0016): **all pass** (rows 83bec79, c2609a1).
- **V16** (c83f8f7, 77b3adc): **valid** (normal termination at 2 D/V, B 1.0000–1.0017, v ≤ 1.41 V, mass ok;
  W_hg/KE₀ 0.125 at the end). **Guard fails:** A_hg 0.2776 against the B16 E-spring baseline 0.0583, ratio 4.76 > 2
  (recomputed from the rows). Layers 0.212 / 0.388 / 0.226 s (layer 2 the largest, as G16). Cap flag 0: no capped
  evaluation in layers 1–3 at t_rb, so the cap is not the reason. No u read.
- **§6 row: "fail"** — none of the three hourglass forms (E spring, yield spring, viscous) holds the plastic layer
  without setting it. Next question (Peter): step back on the host, or a stabilisation of another kind; no more
  hourglass variants.
- Minor: V16's t_rb (24.667 ns) lies almost midway between frames 19 (24.000) and 20 (25.334); frame 19 was used,
  frame 20 is nearer by 0.4 ps. A_hg grew monotonically in G16 (§67), so a later frame would not lower the ratio
  of 4.76 below 2; not re-read.
- Prediction (§8): build checks 0.85, met; V16 valid and guard 0.45, guard not met.

## Amendment 2 (2026-12-17, Peter: "With correlations, and I want to try the two runs you proposed"; a rule changed after V16's guard was seen)

The frozen §6 row "fail" said no more hourglass variants. Peter reopens one question: **does a stronger viscous
amplitude hold the layer, and if so, does the surface flow then depend on the amplitude?**

**Runs** (B16, I1 no-bond, softening on, `tl.hg_form = viscous`, spring α 5; decks as V16 except the α_v line):

| Run | α_v |
|---|---|
| V16v10 | 10 |
| V16v20 | 20 |

They replace V16v2, V16v10 of §3 (V16v2 is dropped: α_v 5 already fails). VJ16, V8 and V32 stay unrun.

**Checks per run:** validity and guard as §4 (A_hg ≤ 2 × the B16 E-spring baseline 0.0583), cap flag; rows committed
before any u is read. u is read only for runs that pass the guard.

**Judged (only if both pass):** one doubling of the amplitude against one doubling of the E-spring α:
R_2 = Σ W |u_V16v20 − u_V16v10| / Σ W |u_α10 − u_α5|, where u_α5 is the §63 M0 run (B16, E spring, α 5) and u_α10 the
§63 V4 α 10 run (existing rows). **≤ 0.2:** removed; **> 0.5:** remains; between: reduced.

| Guards | Meaning | Next (Peter) |
|---|---|---|
| both fail | no viscous amplitude up to 20 holds the layer | the hourglass route is closed |
| only V16v20 passes | holding needs α_v ≈ 20; dependence not judgeable with one passing value | report u_V16v20 − u_B16; Peter |
| both pass, R_2 > 0.5 | the amplitude sets the flow, as the spring did: a tuning knob, not a fix | the hourglass route is closed |
| both pass, R_2 ≤ 0.2 | the amplitude no longer sets the flow | V32 at the passing α_v (convergence), then §61 kinematics |
| both pass, between | reduced | Peter |
| only V16v10 passes | unexpected (non-monotone) | stop and ask |

**Reported:** A_hg per layer, the §67 correlations C_in and C_cross (1.06 s pairs) for V16, V16v10 and V16v20, e(off),
t_rb, W_hg, the viscous-mode, gated and capped counts; for runs that pass the guard, u per bin and u − u_B16.

**Prediction (modeller):** V16v10 passes the guard 0.3, V16v20 0.5; given both pass, R_2 ≤ 0.2: 0.2 (the expectation is
"remains").

**§69** covers the original check (V16 fail) and this amendment, original first.

## Results of amendment 2 and §69 (merged 2026-12-17; recomputed by the modeller from the committed rows)

Rows bf56bf8–74c3be4; write-up §69 (72cd08d). All three runs valid; none cap-limited (cap fraction 0 in layers 1–3).

| Run | α_v | A_hg | ratio to 0.0583 | layers 1 / 2 / 3 | guard | C_in | C_cross (1–2 / 2–3) | e(off) |
|---|---|---|---|---|---|---|---|---|
| V16 | 5 | 0.278 | 4.76 | 0.21 / 0.39 / 0.23 | fail | 0.89 | 0.13 / 0.28 | 0.0915 |
| V16v10 | 10 | 0.192 | 3.30 | 0.17 / 0.27 / 0.13 | fail | 0.93 | 0.24 / 0.38 | 0.0903 |
| V16v20 | 20 | 0.128 | 2.19 | 0.14 / 0.18 / 0.07 | fail | 0.95 | 0.34 / 0.42 | 0.0906 |

- **Amendment 2 row: both fail** → the hourglass route is closed. No u read; R_2 not judged.
- Each doubling of α_v lowers the guard ratio by a factor of about 0.68 (4.76 → 3.30 → 2.19). Extrapolated (not
  measured), α_v of roughly 30–40 would pass; that is 6–8 × the amplitude, and whether the flow then depends on it is
  untested. The pre-set row closes the route regardless.
- The disorder is coherent in every run (C_in 0.89–0.95, more coherent as α_v rises), with layers moving partly
  together (C_cross 0.13–0.42); no zig-zag noise.
- e(off) is 0.090–0.092 with the viscous form against 0.064 with the E spring (B16, §57.4): the hourglass form changes
  the rebound by about 40 %. Reported only.
- Predictions: guard pass 0.3 (α_v 10) / 0.5 (α_v 20), both not met.
- Verification: the three guard ratios recomputed from A_hg / 0.058322; all 21 correlation values recomputed from
  sum_dot / sum_abs (difference < 10⁻¹²).
