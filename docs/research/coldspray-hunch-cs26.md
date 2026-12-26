# Cold spray: hunch CS-26 (opening-only bond: slip is free, only normal opening breaks a bond), registration (registered, never frozen; PARKED 2026-12-14)

Drafted 2026-12-14 by claude, at Peter's request, after §59–§61.

Status:
- **Parked 2026-12-14 (Peter: "Park CS-26").** The retrospective law check (§62, spec §5 row 4) found that the facet
  host does not supply converged normal opening (Q2 0.22–1.48 N, 0.27–0.50 C), so an opening-only law cannot be
  judged at R/16–R/32. It was never frozen; nothing was built or run under it. The slot is freed (3 of 5). Unparking
  needs a host that converges the opening, and a redraft with the four required YAML fields and the reviewers' rules.
- **Registered 2026-12-14 (Peter: "Register"), as drafted in 3b5320b; not yet frozen.** It takes budget slot 4 of 5
  (open: CS-10, CS-17, CS-20c, CS-26). The predictions below are fixed as of registration.
- **Outside review** (Gemini, Astra) comes before the freeze. Changes the modeller adopts from it go into "Proposed
  before the freeze" (the CS-23 pattern) and are frozen together. Nothing is built or run before the freeze.
- **Post hoc by construction.** The law and the test were chosen after these were seen:
  - §59: the bonded area does not converge under the isotropic law;
  - §60: the rim fails in shear during the rebound;
  - §61: relative slip does not converge on the facet host, and only opening-only laws remain numerically
    admissible.
- **The risk this draft guards against:** this is exactly the law class the host can still judge. Its case must rest
  on the physics below, not on the host's limit. If the physics is not convincing without §61, the hunch should not
  be registered.

## Why (physics, Peter and modeller, 2026-12-14)

1. **Slip is nearly free while the interface is hot.** Bonding coincides with adiabatic shear instability: the
   interface layer's shear strength collapses by heating, which is what lets the jet form. In that phase tangential
   motion meets little resistance and is not what breaks a bond.
2. **A bond breaks in opening.** What holds is a material bond (Stoffschluss), mostly metallurgical, where clean metal
   met clean metal; mechanical interlocking matters mainly well above v_cr. Interface cracks are commonly tougher in
   shear than in opening (G_IIc > G_Ic, interface fracture mechanics). So a bond is torn mainly by normal opening, as
   in the rebound.

**Known simplification.** The hot layer cools within nanoseconds and regains shear strength, so in the rebound the
interface can carry shear again. §59–§60 found a radial shear mismatch during the rebound. This law ignores it: a
bonded point carries no shear at any time. That is the hunch's weakest point, stated here so a kill can be traced to
it.

## The law (facet host, `bond.rule = point`)

- **Activation:** unchanged from the bonded-impact check: CS-22b contact-only keys, `bond.t_on` = 11.78 ns, points on
  the substrate skin (`bond.point_body = 2`).
- **Opening:** g⁺ = max(g, 0), the normal gap only. κ is the running maximum of g⁺. Damage D follows the D-3
  bilinear law on κ alone (d₀ = σ_B / k_p, δ_c from the ladder below). G_c = ½ σ_B δ_c per area, in pure opening.
- **Traction:** (1 − D) k_p g⁺ n while g > 0, along the normal only. There is no tangential bond traction, and the
  tangential offset is neither stored nor counted.
- **Compressed contact (g ≤ 0):** unchanged, frictionless facet penalty, with no bond force.
- **A failed point never re-bonds.**

## Statement

With the opening-only law on the facet host, the bond's **normal-opening field converges under refinement and is
registration-free** for at least one δ_c at which bonds fail in part. With the isotropic law of §59, the bonded area
converged in neither.

## Test

**Decks:** the §59 decks (C16, CJ16, C32, CJ32; C8 reported), with only the law changed (new key, for example
`bond.mode = opening`).

**δ_c ladder** (as CS-22b and CS-23): 3×, 10× and 30× (93.75, 312.5 and 937.5 nm).

**Model checks** on coupons, before any impact run:
- **M-a:** a pure normal pull of a bonded patch dissipates G_c A₀ within 1 %.
- **M-b:** a pure tangential slide of a bonded patch (g held at 0⁺) gives zero bond force and zero damage.
- **M-c:** with the key off, the output is byte-identical to the current engine on the §59 C8 deck, at run-to-run
  level.

**Stage gate (cost control):**
1. R/16, B and J, for all three δ_c: 6 runs of about 1.5 h.
2. **Determinable δ_c:** at R/16 (B), 0.05 ≤ A_end/A_ever ≤ 0.95, so bonds fail in part.
3. R/32, B and J (about 26 h each), for **one** δ_c only: the determinable δ_c whose A_end/A_ever at R/16 (B) is
   closest to 0.5, and only if it passes Q1 below.
4. If no δ_c is determinable, CS-26 is inconclusive and nothing runs at R/32.

**Judged quantity: the opening field.** Per 0.05 R bin, q(r) is the bin mean of min(κ_end, δ_c)/δ_c. This is the
largest normal opening, censored at failure, so failed points count as 1. ε is the weighted relative difference over
the bins with A_ever > 0 on all runs compared, as §59. Judging the continuous field, not the area, follows the lesson
of §60: a threshold amplifies small field differences.

- **Q1, lattice:** CJ16 against C16, at every determinable δ_c.
- **Q2, mesh:** C16 → C32 and CJ16 → CJ32, at the chosen δ_c.

**Kill criterion:**
- **Supported:** the chosen δ_c has ε ≤ 0.05 in Q1 and in both Q2 comparisons.
- **Refuted:** every determinable δ_c has ε > 0.10 in Q1, or the chosen δ_c has ε > 0.10 in either Q2 comparison.
- **Inconclusive:** otherwise, or if no δ_c is determinable, or if a judged run is invalid by the §59 validity rules
  (amendment 4, B_full).

**Reported, not judged:**
- A_ever, A_end and φ(r) with the §59 ε (area convergence, which is threshold-sensitive);
- e(on) and dR against §57.4's e(off);
- where and when points fail (expected: centre first, since the opening there is largest in §60);
- W_b against G_c times the failed area.

## Prediction (modeller, judgment)

- Some δ_c is determinable at R/16: 0.6. In §60, under the isotropic law, normal opening peaked at about 0.4 δ_c
  (30×) in the centre; with tangential traction removed, the 3× and 10× rungs should fail in part.
- Q1 passes at the chosen δ_c: 0.55.
- Q2 passes at the chosen δ_c: 0.35. The normal opening follows the rebound, and §57.4's rebound drift (about 8 % of
  e) is unexplained.
- **CS-26 supported: 0.25.**
- If points fail, the centre fails first: 0.6.

## What a result would and would not mean

- **Supported:** the host can carry a bond whose failure is judged on converged quantities. The physical claim (slip
  free, opening breaks) is **not** tested by this. It needs data: single-splat pull-off against shear tests, or
  interface toughness in both modes (b20 strata T-L2 and T-Gc).
- **Refuted:** even opening alone is not converged on this host. The rebound drift of §57.4 becomes the blocker.
  Recorded in multi-particle-tried.md.

## Cost

- A small law build (one key, normal-only branch).
- The coupon checks M-a to M-c: minutes.
- Six R/16 runs: about 9 h.
- Two R/32 runs: about 52 h, only if the stage gate allows.

```yaml
- id: CS-26
  registered: 2026-12-14 (Peter: "Register"); freeze after outside review
  assumption_broken: >-
    That tangential motion of a bonded interface counts toward its failure (the isotropic opening
    sqrt(g^2 + |delta_t|^2) of D-3, cs12 and the facet point law).
  statement: >-
    With an opening-only bond law (traction and damage from max(g, 0) only; no tangential bond traction;
    activation unchanged) on the facet host, the normal-opening field min(kappa_end, delta_c)/delta_c per
    radial bin converges under refinement (R/16 -> R/32) and between lattices (B, J) for at least one delta_c
    of the 3x/10x/30x ladder at which bonds fail in part.
  mechanism: >-
    During bonding the interface is in adiabatic shear instability, so slip meets little resistance and does
    not break the bond; the bond is metallurgical (Stoffschluss) and, like most interface cracks, weakest in
    opening, so it is torn by the rebound's normal opening. On the host, the normal opening avoids the
    substrate-side slip error of §61.
  predicted_effect:
    - {metric: "epsilon of the opening field, Q1 (CJ16 vs C16) and Q2 (C16->C32, CJ16->CJ32)",
       direction: same, size: "<= 0.05 at the chosen delta_c"}
  kill_criterion: >-
    Refuted if every determinable delta_c has epsilon > 0.10 in Q1, or the chosen delta_c has epsilon > 0.10
    in either Q2 comparison. Supported if the chosen delta_c has epsilon <= 0.05 in Q1 and both Q2
    comparisons. Otherwise, or if no delta_c is determinable (0.05 <= A_end/A_ever <= 0.95 at R/16 B), or a
    judged run is invalid (§59 rules), inconclusive.
  known_relatives:
    - mode-I-only cohesive zone laws; mixed-mode laws in the limit G_IIc -> infinity (e.g. Benzeggagh-Kenane)
    - interface fracture mechanics, mode dependence of toughness (Hutchinson & Suo 1992)
    - adiabatic shear instability as the bonding mechanism (Assadi et al. 2003)
    - CS-22b (isotropic, free slip), CS-23 (stick, cap sigma_B/sqrt 3), §59-§61 (facet host)
  label: none yet (referee); expected "variant of a mode-I cohesive law"; never "novel"
  status: registered (not frozen)
  author: claude (draft), Peter (physics picture)
```

## Proposed before the freeze (from the outside review; empty until the reviews are filed)
