# Bonded-impact check, 2026-12-10: is the bonded area of an impact mesh-converged with facet contact and the point bond rule? (frozen)

Status: **frozen 2026-12-10 (Peter: "Freeze"), as drafted in 921b71d.** Nothing below had been built or run at the freeze. `kind = check` (an
output-only build extension); no hunch, no budget slot. Basis:
- the facet-impact check (§57.4: registration removed, contact history converged, rebound drift unchanged);
- the facet bond-rule check (§58: the `point` rule passes);
- CS-22b (§31), the bonded-impact precedent with the pair law.

**Scope.** This is a numerical question only: with fixed bond keys, does the bonded area of a single impact converge
with the mesh, and is it independent of lattice registration? Nothing here concerns the physics of bonding. There is
no calibration, no comparison with any measured or literature value, and in particular **no comparison with the
sealed CS-20c ring rule.**

## 0. Why these keys

The bond needs activation keys. Two sets exist:
- **D-3 thresholds** (Y′ = 0.2, p_E = 175 MPa). These read the skin stretch Y and the contact pressure at the
  interface, which are edge-local fields that do not converge (§26–§27, §49). With them, a failure to converge could
  not be told apart from the thresholds' own drift.
- **CS-22b's contact-only keys** (Y′ = −10⁶, p_E = 0, `bond.t_on` = 11.78 ns = 0.354 D/V). Every point in contact
  after t_on bonds, with σ_B = σ_flow(T). Activation then follows the contact history, which converges with facet
  contact (§57.4).

This check uses **CS-22b's keys at its passing rung, δ_c = 937.5 nm (30×).** At that rung the pair law kept the
particle bonded at R/16 and R/32 and gave a bonded area with a mesh step (table below). So the check has a
non-trivial bonded area to converge and a pair-law reference to compare it with. The physical activation thresholds
are a later question (§4).

**Pair-law reference** (§31, quarter model, aligned lattice; booked area = pairs × s², which is registration-biased,
solver-facts §4):

| mesh | e(on) | A_b end / max (µm²) |
|---|---|---|
| R/8 | 0.0462 | 0 / 77.0 |
| R/16 | −0.0087 | 96.7 / 101.9 |
| R/32 | −0.0178 | 113.3 / 113.3 |

The R/16 → R/32 step is 0.146 on A_b end and 0.10 on A_b max.

## 1. Build (WSL A, fork branch `cs14-bondpt`, from f11de10c5; output only)

- **Point-state record.** For every bond point on the substrate skin, record its reference position (x, y on the
  skin), weight, state (0 never bonded, 1 bonded, 2 failed), t_act and t_fail. Written at the last record, plus the
  global series A_ever(t) and A_bond(t) at every interface record.
- **M1 (neutrality):** with the record on, the run's existing outputs equal a run with it off, byte for byte (B8
  deck).
- No other engine change. `bond.rule = point`, `bond.point_m = 2`.
- **Preflight**, committed before any code, stating with file:line:
  - that the facet Y (fy) and flow stress (fsf) are defined on the embedded MLS sphere skin. With Y′ = −10⁶,
    f_B ≈ 1 whatever Y is, but σ_flow must be > 0 and finite;
  - that the energy balance B includes the bond work (fct_dwb, fct_eb);
  - the CS-22b key lines in the §31 decks, and the size of the point record at R/32.

  **If fy or fsf is undefined on the sphere skin, stop and ask.**

## 2. Runs

The I1 decks of 837f2c1 (§57.4: P-HG-Al, 600 m/s, quarter model, to 2.0 D/V, `contact.mode = facet`, embedded MLS
sphere skin). They change only in the bond lines:
- `bond.model = cs12`, `bond.rule = point`, `bond.point_m = 2`;
- `bond.Yp = −1e6`, `bond.pE = 0`, `bond.t_on = 11.78 ns`;
- `cohesive.delta_c = 937.5 nm`;
- stick off, BCT off.

The card-level diff against 837f2c1 is committed before any run.

| Run | Lattice | Mesh | Role |
|---|---|---|---|
| C8 | B | R/8 | reported |
| C16, CJ16 | B, J | R/16 | judged |
| C32, CJ32 | B, J | R/32 | judged |

R/32 uses the §57.4 settings (24 threads, `VMEM_GB=64`, MemAvailable watchdog). An attempt stopped by the harness or
an OS restart before t_end is recorded as an attempt and rerun from t = 0 (the §57.4 precedent); it is not a failure
of the rung.

**Validity:** amendment 4 of the facet-impact spec:
- normal termination and 2.0 D/V reached;
- mass unchanged;
- B within 0.98–1.02 at every record;
- |v| ≤ 3 V at every frame.

An invalid C8 is reported only. An invalid C16, CJ16, C32 or CJ32 fails the rung.

## 3. Quantities and rule

All quantities are on the substrate skin, in reference coordinates, for the quarter model. r = √(x² + y²) is measured
from the impact axis.
- **A_ever:** the summed weight of the points ever bonded by 2.0 D/V.
- **A_end:** the summed weight of the points bonded (not failed) at 2.0 D/V.
- **φ(r):** the fraction of point weight bonded at the end, in annular bins of width 0.05 R.
  - r_out is the outermost bin centre with φ ≥ 0.5.
  - r_in is the innermost bin centre with φ ≥ 0.5. It is the first bin if the centre is bonded.
- **Determinable:** A_end is judged only if A_end,C16 ≥ 0.05 A_ever,C16. Otherwise "all bonds fail" is recorded,
  A_end is reported, and only A_ever is judged.

The relative differences are ε(X; a, b) = |X_a − X_b| / X_b.

**Q1, registration (R/16):** ε(A_ever; CJ16, C16) and ε(A_end; CJ16, C16), together with |Δr_in| and |Δr_out|.
- **Removed:** both ε ≤ 0.05, and both radii within 0.05 R (one bin).
- **Persists:** either ε > 0.10, or a radius differs by ≥ 0.15 R.
- **Between:** reported, and Peter decides.

**Q2, mesh (R/16 → R/32, on both lattices):** ε(A_ever; 32, 16) and ε(A_end; 32, 16) on B and on J, with the radii.
- **Converged:** all four ε ≤ 0.05, and the radii within 0.05 R.
- **Not converged:** any ε > 0.10 or any radius ≥ 0.15 R. Context: the pair law's steps were 0.146 (A_end) and 0.10
  (A_max).
- **Between:** reported, and Peter decides.

**Reported:**
- e(on) per run, and dR = e(on) − e(off), with e(off) from the §57.4 facet runs. Whether the particle stays bonded
  (e(on) ≤ 0).
- φ(r) and the maps of t_act and t_fail.
- A_ever(t) and A_bond(t).
- W_b, B, dt and wall time against §57.4.
- The ratio A_ever / (π a(A019)² / 4) (§57.4's a).
- The pair-law table above.

## 4. Outcome rule (fixed now)

| Q1 | Q2 | Next (Peter decides each) |
|---|---|---|
| removed | converged | The facet host gives a mesh-converged, registration-free bonded area under fixed keys. Next: the activation thresholds. Each candidate (stretch, pressure, a time or rate gate) needs its own convergence check, because the edge-local fields did not converge on earlier hosts. Then a speed series A_ever(V), A_end(V). Any comparison with measured rings or v_cr goes to Peter first (CS-20c is sealed). |
| removed | A_ever converged, A_end not | Activation converges but failure does not. The cohesive opening under rebound (bulk recovery, d₀ ∝ s) is then the open part. Recorded; the modeller reports where (φ(r), t_fail). |
| removed | A_ever not converged | The point rule does not converge in an impact. Recorded in multi-particle-tried.md. |
| persists | any | The facet route is not registration-free in a bonded impact. Recorded; the modeller reports which quantity shows it. |

Recorded in solver-facts.md and, for a failure, in multi-particle-tried.md.

## 5. Model checks (before any judged run is read)

- **M0:** with `bond.model = none`, the cs14 build reproduces §57.4's B16 e = 0.063897 to the last digit.
- **M1:** the point record is neutral (§1).
- **M2:** at t = 0, the point weights sum to the reference area of the substrate skin to 10⁻⁹ relative. The exact
  area is stated in the preflight.

## 6. Prediction (modeller, before any build)

- A_end is determinable (not all bonds fail): 0.6.
- Q1 removed: 0.6.
- A_ever converged (ε ≤ 0.05 on both lattices): 0.65.
- A_end converged, given that it is determinable: 0.35.
- The particle stays bonded at R/16 and R/32 (e(on) ≤ 0): 0.5.

## 7. Who does what, cost

- **WSL A:**
  - preflight, then the output build;
  - M0–M2;
  - the decks and their diff;
  - runs in the order C8, C16, CJ16, C32, CJ32, each run row committed before any area or e is read;
  - rows `bonded_impact_{decks,runs,points,verdict}.csv`; write-up **§59**.
- **The modeller:** recomputes the verdict from the rows.
- **Cost:** an output-only build (about a day), then about 1.5 h for each R/16 run and about 20 h for each R/32 run
  (§57.4). That is about 45 h of runs in all. The R/32 point records need disk space, stated in the preflight.

## 8. Not in this check

- Physical activation thresholds, and any speed series.
- Stick on (`bond.stick`).
- Bulk rebound drift (§57.4).
- Any comparison with measured data or held-out sets.

## Amendment 1 (2026-12-10, modeller; answers WSL A's preflight §59.1 / afcc7f0, before any engine code, deck or run)

*Found by WSL A:*
- **Q-A.** The `point` rule seeds bond points only on body 1's facets (`hvi_facet.F90:220–222, 684` at f11de10c5).
  On §58's coupons body 1 was the lower block. On the I1 decks body 1 is the **particle**, so the points would sit on
  the sphere skin (about 157 µm²), not on the substrate skin (1225 µm²) that §3 measures. The modeller confirmed this
  in the source. The spec's "lower skin" silently assumed that body 1 is the substrate, which was the modeller's
  error.
- **Q-B.** §57.4's energy balance B comes from `tl_diag.csv`, which contains neither the stored bond energy E_b nor
  the bond work W_b.
- **Q-C.** `bond.model = cs12` requires `bond.skin = skin.txt` (`hvi_mod.F90:312`), and §2 left that line out. In
  facet mode the file feeds only the skin output: the facet Y is geometric (`hvi_facet.F90:103`), and with
  Y′ = −10⁶ activation does not read Y.
- M1's deck: §1 says B8 and the task says C8.

*Amended (no limit changed; adopted by the modeller as a pre-code correction of the build scope, and reported to
Peter):*
1. **Q-A, option (b).** A new key `bond.point_body = 1 | 2` (default 1) chooses the body whose facets carry the bond
   points. The I1 bond lines add `bond.point_body = 2` (the substrate). The facet contact master is unchanged (body 1,
   the sphere).
   - This is the one engine change allowed besides the output record.
   - **M3 (new; before any impact run):** with the default, `cs14` reproduces f11de10c5 byte for byte on K1A05.
   - **M4 (new; before any impact run):** K1A05 and K1U05 rerun with `bond.point_body = 2`, so that the points sit on
     the upper block. ρ_A and ρ_W must be within 5 % of 1. If M3 or M4 fails, stop.
   - M2 is then checked against the substrate skin's 1225 µm².
2. **Q-B.** The validity limit uses B_full = B + (E_b + W_b)/KE₀, evaluated at every interface record (CS-23's
   `balance_full`). B_full must stay within 0.98–1.02. B from `tl_diag.csv` is reported.
3. **Q-C.** The bond lines add `bond.skin = skin.txt`. The B decks reuse CS-22b's 30× `skin.txt` unchanged (their
   starter decks are byte-identical). The J decks get one written by the same generator on the J lattice; its diff
   against the B file is reported.
4. **M1** runs on the C8 deck. Running B8 as well is fine and is reported.
5. The prediction (§6) is unchanged.

## Amendment 2 (2026-12-10; Peter: "Yes, record both"; answers WSL A §59.2 Q-D, before any C deck or run)

*Found by WSL A:* the `skin.txt` generator (`ti_cs12.py:77`) needs a perfectly spherical outer shell, and the J jitter
(±0.2 s) breaks that. Its shell selection by radius would also drop 10 of 734 shell particles at R/16, and 11 of 3029
at R/32 plus one wrong particle. The substrate is not jittered.

*Amended:* **option (a).** The J decks use the `skin.txt` of the B deck of the same mesh, unchanged. The particle ids
and order are the same, because J is B with particles moved in place.
- In facet mode the file feeds only the skin output. With Y′ = −10⁶, activation does not read Y, and the facet Y is
  geometric. The J particles' actual surface enters through the embedded MLS skin (`facets.txt`, built for J in
  837f2c1, as in §57.4).
- Consequence: the J runs' skin output is computed on the B shell topology. It is output only and not judged; this
  is stated in §59.
- J stays in this check: CJ16 against C16 is the only test of registration for bonding (Q1).

## Amendment 3 (2026-12-10; Peter: "Record"; answers WSL A §59.3 Q-E, after the M1 rows and before any C run)

*Found by WSL A (§59.3, 71d8f10):* M1 cannot be met "byte for byte", even by two runs of the same unchanged deck.
- At 1 thread, record on against off: `hvi_interface.bin`, `tl_diag.csv` and the time-history values are
  byte-identical. Only the time-history date line (3 bytes) and 8–10 bytes per animation frame, 7–28 bytes after its
  `GLOBAL MODEL` label, differ.
- Two record-off runs differ in exactly the same places.
- At 8 threads the interface sums also differ: 207 bytes on against off, and 211–232 bytes between identical runs.
  This is thread-order summation (§37).

*Amended:* **M1 is judged at run-to-run level**, the standard of §30 amendment A2 and §37. Record on against off may
differ only:
- where two identical record-off runs also differ (the date line, and the frame-header window 7–28 bytes after
  `GLOBAL MODEL`);
- at 8 threads, in the interface sums at round-off.

On that reading **M1 passes**. "Byte for byte" in §1 was the modeller's wording for this standard. The rule is relaxed
after the M1 rows were read; Peter decided. Nothing else changes.

## Amendment 4 (2026-12-11, modeller; answers WSL A's Q-F before any judged run's area, radius or e is read)

*Found by WSL A:* §3 leaves two cases open.
- **No bin with φ ≥ 0.5.** A_end can pass the 5 % determinability test and still be spread thinly, for example as a
  partly failed ring. Then r_in and r_out do not exist, yet Q1's "removed" and Q2's "converged" need them.
- **All bonds fail.** In that branch the spec does not say whether the radii count.

*Amended (WSL A's option a; no definition changed, no limit changed):*
1. If no bin of a run reaches φ ≥ 0.5, that run's r_in and r_out are **undefined**. Any Q1 or Q2 comparison that
   involves an undefined radius is classed **between**, and Peter decides. The area criteria are applied as written.
2. **All bonds fail** (A_end,C16 < 0.05 A_ever,C16): the radii from φ_end are reported, not judged. Q1 and Q2 are then
   judged on A_ever alone.
3. **Reported only, in every run:** r_in,ever and r_out,ever from φ_ever(r), the fraction of point weight ever bonded
   per bin, with the same 0.5 rule. They are not judged.

This was adopted by the modeller before any judged quantity was read (the judge script is tested on C8 only, which is
reported and not judged), and reported to Peter, who may overrule it.

## Results (2026-12-13, cloud, from WSL A's rows; §59.6, engine 5e7b24e14)

Recomputed by the modeller from `bonded_impact_{runs,verdict,points}.csv`; it agrees with WSL A. All five runs are
valid: B_full stays within 1.0000–1.0172, and |v| ≤ 2.06 V. C16 is determinable (A_end/A_ever = 0.763).

| Run | A_ever (µm²) | A_end (µm²) | r_in, r_out (R) | e(on) | dR |
|---|---|---|---|---|---|
| C8 (reported) | 56.69 | 0 (all fail) | undefined | 0.0617 | −0.0148 |
| C16 | 62.88 | 47.97 | 0.075, 0.925 | −0.0325 | −0.0964 |
| CJ16 | 62.95 | 42.94 | 0.075, 0.725 | −0.0248 | −0.0882 |
| C32 | 61.64 | 61.64 (none fail) | 0.025, 0.875 | +0.0024 | −0.0669 |
| CJ32 | 61.97 | 61.97 (none fail) | 0.075, 0.875 | +0.0024 | −0.0658 |

- **Q1, registration: persists.** ε(A_ever) = 0.0011, but ε(A_end) = 0.105, against the 0.10 limit, and r_out
  differs by 0.20 R (C16 0.925 R, CJ16 0.725 R; limit 0.15 R). Both triggers sit at the rim. Inside 0.75 R the two
  lattices agree bin by bin within 0.073.
- **Q2, mesh: not converged.** A_ever is converged (B 0.020, J 0.016). A_end is not (B 0.285, J 0.443).
- **§4 row: persists / any.** The facet route is not registration-free in a bonded impact as judged. The quantity that
  shows it is A_end, together with r_out at R/16: failure at the rim.

**Against the prediction (§6):**
- A_end determinable (0.6): yes;
- Q1 removed (0.6): no;
- A_ever converged (0.65): yes;
- A_end converged (0.35): no;
- the particle stays bonded at R/16 and R/32 (0.5): no. It stays at R/16 (e −0.03); at R/32, e is +0.0024 with no
  point failed.

**Modeller's reading (reported quantities; it does not change the label):**
1. **Activation is converged and registration-free.** A_ever agrees within 0.1 % between the lattices and within 2 %
   between the meshes. A_ever/(πa²/4) is 0.48–0.49 on all four judged runs. The point rule does in an impact what the
   coupons showed.
2. **Failure is what is not converged, and it falls with refinement.** Every point fails at R/8, a rim annulus fails
   at R/16 (around 0.8–0.9 R, t_fail 40–47 ns), and nothing fails at R/32. The registration difference at R/16 lives
   in that marginal rim (φ_end 0.67 against 0.49 at 0.925 R). At R/32, where nothing fails, the lattices agree within
   0.5 %, though that comparison is not judged. So "persists" is a property of the rim failure, not of the bond
   representation.
3. **The rebound load does not explain the trend.** e(off) is 0.077 / 0.064 / 0.069 (§57.4), so R/32 rebounds more
   strongly than R/16, yet nothing fails there.
4. **Candidates for the failure trend** (not findings):
   - σ_B = σ_flow(T, ε_p) of the rim particles, frozen at activation. It inherits the edge-local, unconverged flow
     state.
   - Facet distortion at the rim.
   - The opening geometry at the rim.

   All three can be read from existing outputs (the patch σ_B, the per-point opening, and the facet geometry rebuilt
   from the animation frames) without a new run.

Recorded in solver-facts.md and multi-particle-tried.md.
