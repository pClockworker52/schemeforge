# Hourglass reading, 2026-12-14: how the fork's hourglass force acts in the plastic surface layer

Kind: source reading (zero compute), at Peter's request ("Hourglass reading first") after §63. Fork `sph-hvi-contact`
at 2bcd9546b (`cs14-bondpt`), the build of §59–§63. Nothing was run, and no existing row was read for this note
beyond the records cited. Everything below the "Facts" section is the modeller's reading, not a finding.

## Facts (source and records)

1. **The force** (`tl_mod.F90:902–911`, SPEC-TL §3.5, Ganzenmüller eq. 32): for each reference pair,
   δ_i = (F_i X_ij − x_ij)·x̂_ij, the error of particle i's own linear prediction, and
   f_i = −½ α V⁰_i V⁰_j (W_ij / d²)(E_i δ_i + E_j δ_j) x̂_ij. It is a penalty spring on non-affine pair motion.
2. **The modulus** (`tl_sethg`, `tl_mod.F90:615–629`): E_i = Young's modulus (`pm(20)`), switched to the current
   yield stress once ε_p > 0 **only for LAW2** (`mtn == 2`, :626). **Our impact decks use LAW4** (§63 preflight:
   `MAT_TMELT` on the four LAW4 cards), so **the hourglass spring keeps Young's modulus in the plastic layer.**
   - This was known: SPEC-TL difference item 1, verification §40 (line 3749), solver-facts row 111, and the
     dissipation-sweep spec §5 ("which is why α matters so much"). It was never linked to the surface flow.
   - LAW4's current flow stress is available in the same routine: `tl_sethg` already stores `sigy` as
     `sflow_sp` for every law (:623), and the cs12 bond uses it (CS12-DESIGN §3; §60 σ_B 333 MPa). So the
     LAW2-only restriction is no longer forced by the data flow.
3. **Design intent:** SPEC-TL §3.5 and Ganzenmüller p. 27 switch to the yield strength when plastic. SPEC-TL item 5:
   with the switch, the control in plastic zones is "almost off" (factor √(σ_y/E) ≈ 0.05 on the frequencies).
   α = 10 was chosen on an elastic lattice analysis that does not cover surfaces or plasticity.
4. **Open from the fork review** (SPEC-TL item 8, not reproduced): at α = 10 the linearised free block shows slightly
   complex eigenvalues; the hourglass force may not be derivable from a potential at surfaces.
5. **Records that fit:** §63 (α 2 / 10 move the R/16 substrate surface by +1.14 / −0.89 refinement steps, in a
   surface layer half at 4 s); §41 (ε_p peak in the outermost substrate layer; substrate |W_hg| 29.7 → 11.9 nJ from
   R/8 to R/32).

## Reading (modeller; a hypothesis, not tested)

**Scaling.** Per unit volume the hourglass force is about α E (V_j W_ij / d²) δ ~ α E e / s, with e = δ/d the
pair's non-affine strain. It acts like an extra stress of about **α E e**.
- For a smooth field, e ≈ |∇F| s, so that stress is about α E |∇F| s: it fades linearly with s. At a fixed
  field, **α and s enter only as the product α·s**.
- With LAW4 it carries E (about 70 GPa) where the material flows at a few hundred MPa. At α = 5,
  α E / σ_flow ≈ 5 × 70 / 0.33 ≈ 10³. So a non-affine strain of 0.1 % is enough to resist like the flow stress
  itself. With the intended yield-stress switch the ratio would be about α ≈ 5.

**What it would explain.**
- Refinement weakens the hourglass resistance in the surface layer just as lowering α does. So both move the
  surface outward, which is §63's sign (T > 0 for α = 2).
- The sizes agree roughly: in §63, one factor of 2 in α moved the surface by 0.86 to 0.89 refinement steps
  (α 5 → 10: 0.89; α 5 → 2, a factor 2.5: 1.14, which is 0.86 per factor 2).
- Convergence would need α E |∇F| s ≪ σ_flow in the layer. With E that means sub-nm spacing (unreachable).
  With the yield-stress switch it means s ≪ 1/(α|∇F|), about 0.1 µm for a unit-strain gradient over 1 µm. That is
  still below R/32 (0.31 µm) but no longer absurd.
- It is generic to TLSPH plus LAW4, so it would follow us to **particles as substrate**. A fix would be a
  candidate small upstream contribution.

**What it does not explain or could get wrong.**
- The estimate of e and |∇F| in the layer is rough.
- The hourglass force is mostly elastic (it stores and returns work), so W_hg understates it.
- §63's V1 (skin) effect and V5 (softening) are separate.
- Kernel truncation at the free surface (about half the neighbours) weakens the spring there; this is not included.

## Next checks proposed (not run, not frozen; Peter decides)

1. **α·s collapse on existing rows (zero compute).** If α·s is what matters, then:
   - R/16 at α = 10 should match R/8 at α = 5 (§61 B8), since α·s = 0.625 R in both;
   - R/16 at α = 2 should come close to R/32 at α = 5 (§61 B32): α·s = 0.125 R against 0.156 R, so it should
     slightly overshoot.

   Judge per bin with §63's S form, against the refinement step. This is a test and needs a frozen spec with a kill
   criterion first. I have not looked.
2. **The intended modulus switch for LAW4** (a one-line change: drop `mtn == 2` at `tl_mod.F90:626`, behind a key
   so the default stays byte-identical). Rerun I1 at R/16 and R/32:
   - Does the surface flow converge (§61 Q2)?
   - Does the α-sensitivity drop?

   This is a new build: spec, preflight and verification first.
