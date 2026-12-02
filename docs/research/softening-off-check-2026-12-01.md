# Softening-off check, 2026-12-01 (is the TLSPH mesh drift carried by thermal softening?), frozen

Status: **frozen 2026-12-01, approved by Peter ("Freeze"), as drafted in 4499588, before any run.** `kind = check`; the hunch budget is unaffected. Drafted 2026-12-01 (cloud, modeller)
at Peter's request ("draft both"), as the gate before any length-scale (ℓ) build. This is the softening-off test
shelved on 2026-11-24 (length-scale-note §9, §11 (iii); DECISIONS 2026-11-24), now on TLSPH instead of quads.

## 1. Question

On the Al–Al 600 m/s TLSPH off runs (θ0: α 5, q1 0.1) the global response drifts with the mesh (§30, §45, §46):

| Quantity | R/8 | R/16 | R/32 | D8,16 | D16,32 |
|---|---|---|---|---|---|
| X₁ e(off) at t_end | 0.0936 | 0.0649 | 0.0571 | 0.442 | 0.137 |
| X₂ substrate E_int at A019 (J, quarter model) | 2.269·10⁻⁷ | 2.441·10⁻⁷ | 2.590·10⁻⁷ | 0.071 | 0.057 |

(D_ab = |X_b − X_a| / |X_b|, b the finer mesh; from `dissipation_sweep_x.csv` and `_g.csv`, rows d4368cb.)

An ℓ in the material model regularises one specific failure: localisation driven by thermal softening (adiabatic
JC loses hardening from ε_p ≈ 0.37, problem-formalism §2(b)). **Question:** with JC's thermal softening switched off,
does the drift of X₁ and X₂ shrink? If yes, softening-driven localisation carries it and an ℓ build has a case. If
no, an ℓ aimed at thermal localisation cannot fix it.

## 2. Runs

Decks AL08off, AL16off, AL32off as §45 (θ0: `tl.hg_alpha = 5`, `tl.visc_q1 = 0.1`; engine `f01cf5b79`,
`out.energy = on`). **One change:** JC thermal softening off, CT ≡ 1, by the means the preflight (§7 (i)) finds,
without a code change. Preferred: the LAW4 card's T_m raised to a value where T*ᵐ < 10⁻⁶ for every temperature the
run reaches. Not preferred: `/HEAT/MAT` T1 = 0 (read as T_melt = 10²⁰, §13.2), because it adds a heat card.
Everything else byte-identical to §45; checked by a deck diff committed before any run.

Cost: about 2 min (R/8), 0.5 h (R/16), 10.4 h (R/32, as θ0's §45 run), 24 threads.

**Validity** (decided before any quantity is read; the §46 rule and code unchanged):
- normal termination, last `tl_diag` record within one interval of t_end;
- energy balance B within 0.98–1.02 at every record;
- no particle above 3 V at any `out.energy` frame.

Externally killed runs are rerun, not counted.

**Softening-off check, per run, before the quantities** (from the listing and outputs only):
- the starter echo of the changed field;
- the maximum temperature T_max over the run, and T*ᵐ at T_max under the changed card (must be < 10⁻⁶).

A run failing this check is invalid.

## 3. Quantities (the §46 script `dissipation_sweep.py`, `quantities()` unchanged)

- **Judged:** X₁ = e(off) at t_end; X₂ = substrate E_int at A019.
- **Reported:** X₃ = ΔE_sub(2.5 µm); a(A019); W_hg, W_visc per body at A019 and t_end; particle E_int; T_max per
  body; the time series; every quantity's difference to θ0 on the same mesh.

## 4. Rule (applied once, after all three runs)

S = the softening-off runs. For X ∈ {X₁, X₂}: D16,32(S) and Δ16,32(S) = |X_32 − X_16|, Δ8,16(S) likewise.

- **Softening-driven:** for X₁ and X₂, D16,32(S) ≤ 0.5 D16,32(θ0) **and** Δ16,32(S) ≤ 0.8 Δ8,16(S) (the drift is
  at most half θ0's and it shrinks).
- **Not softening-driven:** for X₁ and X₂, D16,32(S) ≥ 0.8 D16,32(θ0).
- **Mixed:** otherwise; say which quantity goes which way.
- **Not determinable:** any S run invalid.

Thresholds against θ0: X₁ 0.5 × 0.137 = 0.068, 0.8 × 0.137 = 0.109; X₂ 0.5 × 0.057 = 0.029, 0.8 × 0.057 = 0.046.

**Reported, not judged:** whether S meets the converged bar of the R/32 θ5 check (D16,32 ≤ 0.035 and the 0.8
shrink); X₃ classed the same way.

## 5. Case against (written before the prediction)

- **Ge 2026 Fig. 7** already shows edge drift without thermal softening (length-scale-note §11 (iii)).
- **No band narrows with the mesh** on TLSPH (§41); the drift sits in a surface-layer ε_p spike.
- **e(off) did not respond to the numerical dissipation** (§46), so the e drift may be resolution of the rebound
  itself, which softening-off does not touch.
- The edge field is singular (problem-formalism §2(c)) with or without softening.
- **Softening-off removes more than localisation:** the melt cut-off (strength zero at T ≥ T_m) goes with it, and
  the impact becomes stiffer (higher flow stress, likely higher e). The twins differ in physics, not only in
  regularity.

## 6. Prediction (judgment, before any run)

| Outcome | Probability |
|---|---|
| Softening-driven | 0.20 |
| Mixed | 0.30 |
| Not softening-driven | 0.35 |
| Not determinable | 0.15 |

For softening-driven: h_eff ≤ 0 from ε_p ≈ 0.37, and the surface-layer ε_p reaches about 2 at A019 (§46 diagnostic),
so softening acts over most of the impact. Not determinable: a stiffer impact at α 5 has never been run; θ0's R/32
B max was 1.011.

## 7. What follows (stated now)

- **Softening-driven:** the ℓ path (stopped 2026-11-24) has a case. A build spec is drafted for Peter: Ge-type
  nonlocal ε_p and T on TLSPH, 4–8 task sessions, with ℓ chosen per length-scale-note §3 and a mesh that resolves
  it (several spacings per ℓ). Nothing is built without Peter's decision.
- **Not softening-driven:** an ℓ aimed at thermal localisation is closed for this host; recorded as a negative
  result. Option 5 (ℓ) is dropped.
- **Mixed:** recorded; Peter decides, with the split by quantity.
- **Not determinable:** recorded; no rerun at another setting.

## 8. Facts check (coldspray-procedure.md)

- Covered: decks AL08/16/32off at θ0 and `out.energy` (§44, §45); `dissipation_sweep.py` quantities and validity
  (§46); θ0 values (rows d4368cb); cost at R/32 θ0 (§47: 37 329 s); LAW4 JC form and CT = 1 − T*ᵐ with σ_y = 0 for
  T ≥ T_m (problem-formalism eq. 7, §35); `/HEAT/MAT` T1 = 0 → T_melt = 10²⁰ on bricks (§13.2).
- **Not covered: never read/used before; check first (preflight, source and deck reading only, stop if a code change
  is needed):**
  - (i) how T_m (or another field) switches CT off for LAW4 on TLSPH particles: card field, parser bounds, starter
    echo, and every use of T_m in the source (file:line), so that nothing else changes with it;
  - (ii) a TLSPH impact with softening off (never run);
  - (iii) T_max in a TLSPH impact run (`out.energy` or animation temperature; which output holds it).

## Amendment S-A1 (2026-12-01, approved by Peter, before any run; no quantity read)

**Trigger:** WSL A's preflight question: the spec asks for decks byte-identical to §45 except T_m **and** a measured
T_max, but TLSPH temperature output needs a deck change (`/ANIM/ELEM/TEMP`) and is untested (solver-facts line 74:
it needs its own check against the plastic-work lower bound before a spec relies on it).

**Change:**
- §2 softening-off check, per run: (1) the starter echo of the changed T_m; (2) **an energy bound instead of a
  measured T_max**: no particle holds more internal energy than 1.02 KE₀ (validity band of B), so with the smallest
  particle mass (R/32) and c_p the temperature rise is at most about 7·10⁶ K, and T*ᵐ ≤ about 10⁻¹² at T_m = 10²⁰.
  The script computes and states the bound per mesh from the deck's mass, c_p, T_m, m and KE₀. A run whose bound
  gives T*ᵐ ≥ 10⁻⁶ is invalid.
- §3: T_max per body is dropped from the reported items.
- §2: decks byte-identical to §45 except the T_m field; no output line is added.

**Unchanged:** judged quantities, rule, prediction, what follows.

**Why:** the bound proves CT ≈ 1 for every particle at every step (margin about six orders), without an untested
output. Only a reported item is lost.

## Result (2026-12-02): MIXED

Verification §48 (WSL A, 4ddf550; rows 0ff4783; fork scripts `84d89c9f3`, `55c8c6760`, judge `2661dc1d9`). All three
runs valid; T_m = 10²⁰ is the only deck change (deck diff committed before the runs); S-A1 bound T*ᵐ ≤ 2.3·10⁻¹².

| Quantity | S: R/8 / R/16 / R/32 | D16,32(S) | D16,32(θ0) | Class |
|---|---|---|---|---|
| X₁ e(off) | 0.1035 / 0.0851 / 0.0789 | 0.079 | 0.137 | between (above the half bar 0.068) |
| X₂ substrate E_int(A019) | 232.3 / 248.2 / 260.4 nJ | 0.0470 | 0.0574 | not softening-driven (≥ 0.0459) |
| X₃ ΔE_sub(2.5 µm), reported | 53.3 / 82.7 / 107.3 nJ | 0.230 | 0.249 | not softening-driven |

Recomputed in the cloud from `softening_off_verdict.csv`: agree. **Outcome by §4: mixed**, as the second most likely
outcome in the prediction (0.30).

**Modeller's reading (not a verdict):**
- **e's drift is barely smaller in absolute terms.** The R/16 → R/32 step of e is 0.0063 without softening against
  0.0078 with it (0.80 of θ0's). D16,32 falls from 0.137 to 0.079 mostly because e itself is larger (+0.022 at R/32),
  i.e. the denominator. With softening, e's steps already shrink (0.0287 → 0.0078, ratio 0.27), so the shrink clause
  does not separate the two settings either.
- **The substrate energy does not respond** (D16,32 0.047 against 0.057; step ratio 0.77 against 0.86).
- So thermal softening carries at most a small part of the drift. An ℓ aimed at thermal localisation would be
  expected to remove at most that part.

**Consequence by §7:** "Mixed: recorded; Peter decides, with the split by quantity."
