# Viscous hourglass check: preflight (task 2026-12-17-a; spec viscous-hourglass-check-2026-12-16.md, frozen as drafted in 4c37bdc)

Spec §9.1. Committed before any code. Nothing has been built or run. Deck rows: `hg_visc_decks.csv`, line diff
`hg_visc_deck_diff.md` (written by `hvi/decks/vh_cs18.py decks`, fork branch `cs14-bondpt`).

## P1. The existing spring at c63b488c0 (`engine/source/elements/sph/tl_mod.F90`, `tl_force`)

l. 914–925, per reference pair e = (n, j), j image-reflected where `code(e) /= 0`:

```fortran
        ! hourglass: delta = (F X_ij - x_ij) . x_ij / |x_ij| from both ends
        r = xr(:, e) + uj - ui
        rn = norm2(r)
        if (rn <= 0.0d0) call tl_stop('two particles of a TL body coincide, particle '//itoa(uid_sp(n)))
        d2 = dot_product(xr(:, e), xr(:, e))
        di = dot_product(matvec(tl_fdef(:, n), xr(:, e)) - r, r) / rn
        dj = dot_product(matvec(fj, xr(:, e)) - r, r) / rn
        fn = -0.5d0 * tl_alpha * v0(n) * v0(j) * wk(e) / d2 * (ehg(n) * di + ehg(j) * dj)
        fhg = fn * r / rn
        fo = fo + fhg
        tl_whg(n) = tl_whg(n) + 0.5d0 * dt1 * dot_product(fhg, vi - vj)
```

- `xr(:, e)` = X_j − X_i (reference, image), `r` = x_j − x_i (current), `wk(e)` = W(|X_ij|), `ehg` = Young's modulus
  for LAW4 unless `tl.hg_plastic = all` (`tl_sethg`, l. 626–641).
- Plastic strain per particle: `pla(n) = eps_p(i)` set in `tl_sethg` every cycle when the law has a plastic strain
  (`npla > 0`), before the force stage (called from `spstres.F:288`). Elastic-only laws leave `pla = 0`.

## P2. The existing LAMMPS pair viscosity at c63b488c0 (`tl_visc_form == 1`, l. 925–940)

```fortran
        vij = vi - vj
        vr = -dot_product(vij, r)
        if (tl_visc_form == 1) then
          hl = h0(n) + h0(j)
          c0 = 0.5d0 * (wa(8, n) + wa(8, j))
          mu = max(-0.01d0 * c0, min(0.01d0 * c0, vr / (rn + 0.1d0 * hl)))
          mu = hl * mu / (rn + 0.1d0 * hl)
          pij = (-tl_q1 * c0 * mu + tl_q2 * mu * mu) / (0.5d0 * (rho0(n) + rho0(j)))
          wp = -norm2(gw(:, e))
          fv = m_sp(n) * m_sp(j) * pij * wp * r / (rn + 0.01d0 * hl)
          fo = fo + fv
          wvis(n) = wvis(n) + 0.5d0 * dt1 * dot_product(fv, vij)
          spbuf(11, n) = spbuf(11, n) + min(0.0d0, 0.5d0 * dot_product(fv, vij))
```

Conventions this branch fixes, which the viscous hourglass force takes over unchanged (spec §1):
- **h** = h₀,i + h₀,j (`hl`); **c₀** = ½ (`wa(8, n)` + `wa(8, j)`); **ρ₀** = ½ (ρ₀,i + ρ₀,j);
  **W′** = −|∇W| of the uncorrected reference kernel gradient (`gw(:, e)` = W′(d) X_ij / d, so −|gw| = W′ < 0).
- dx·dv = `vr` (= (x_j − x_i)·(v_j − v_i)); ṙ = `vr / (rn + 0.1 hl)`, capped at ±0.01 c₀; μ = hl ṙ / (rn + 0.1 hl).

## P3. The LAMMPS source (spec §1)

`~/oc_runs/lit/dl/tljournal/pair_smd_tlsph.cpp`, sha256 `30a9dc923d9e86ed…` (the file SPEC-TL read; matches the spec's
`30a9dc92…`). l. 516–523 the pair viscosity, l. 527–529 γ and hg_err, l. 533–547 the viscous hourglass branch
(gate `delVdotDelR * delta < 0.0` with `delta = gamma.dot(dx)`, `hg_err = MAX(hg_err, 0.05)`,
`hg_mag = -hg_err * AMPLITUDE * SIGNAL_VELOCITY * mu_ij / REFERENCE_DENSITY`,
`f_hg = rmass[i] * rmass[j] * hg_mag * wfd * dx / (r + 1.0e-2 * h)`), l. 548–559 the elastic spring, l. 565–573: the
sum is added to particle i only (full neighbour list), as the fork does. `delVdotDelR` in the gate is the capped
value (l. 518); `mu_ij` uses it. γ uses `Fincr` (= F here: the fork never updates the reference).

## P4. Does `tl_whg` enter B? Yes

- `tl_output` (l. 1023): `ehgb(b) = ehgb(b) + tl_whg(n)`, written as `w_hourglass` of body b in `tl_diag.csv`.
- B (`fi_cs13._B`, the I1 validity of the facet-impact check): B = (e_kin + e_int + e_contact − w_hourglass − w_viscous
  − w_wall + w_contact_damping) / e_kin(0). Work booked in `tl_whg` therefore enters B with the spring's sign.

## P5. Do the I1 decks use `tl_visc_form = 1`? Yes (reported)

All five §57.4 source decks (B8, B16, B32, J16, J32) carry, identically: `tl.visc = lammps`, `tl.visc_q1 = 0.1`,
`tl.visc_q2 = 0`, `tl.hg_alpha = 5`, `tl.bct = off`, `tl.bodies = all`, `tl.out_interval = 3.333333e-10`,
`contact.mode = facet`, `contact.stfac = 3`. No `tl.hg_plastic` line (so `ehg` = E for LAW4).

## P6. c₀ and the cap value 0.01 c₀

- `wa(8, n)` at the force stage is the material sound speed SSP of the current cycle: `spback3.F:65`
  (`WA(8,N)=SSP(I)`), after the material call and before `TL_FORCE` (`forintp.F:888`). For LAW4,
  `m4law.F:98–99`: `DPDM = DPDM + 4/3 G`, `SSP = sqrt(|DPDM| / RHO0)`, with DPDM from the Grüneisen EOS.
- The four LAW4 cards of the I1 decks are identical: ρ₀ 2700 kg/m³, E 70 GPa, ν 0.35 (G 25.93 GPa); EOS
  `/EOS/GRUNEISEN` C₀ 5305.5 m/s, s 1.339, γ₀ 2.17. At the reference state dP/dμ = ρ₀C₀² = 76.00 GPa, so
  **c₀ = √((76.00 + 34.57) GPa / 2700) = 6399 m/s**, and **the cap 0.01 c₀ = 64.0 m/s** (impact speed 600 m/s).
- c₀ is the current value: it rises with compression (the EOS slope) and is per particle. LAMMPS uses one constant
  signal velocity per material. The spec fixes the fork's convention (spec §1: "exactly as the existing
  `tl_visc_form == 1`"), so this is reported, not changed.

## P7. Decks (`hg_visc_decks.csv`, `hg_visc_deck_diff.md`)

Source hashes equal the §57.4 run decks (B16 60a0e2972b0b6c92, J16 1454a719a6874bad, B8 8a13025e4db6f2d0, B32
90b2c424b8c86b07 = B32 attempt 2) and the coupons' committed rows (I0-A05 239e27b355dbc4da, I0P-A05
cf21ff13d7e6fa3d).

| Case | Source | Changed lines | Deck sha256 |
|---|---|---|---|
| V16 | §57.4 B16 | `+tl.hg_form = viscous` | 888103fb25b5bd1d |
| V16v2 | §57.4 B16 | `+tl.hg_form = viscous`, `+tl.hg_visc_alpha = 2` | c8f5a18a51dab919 |
| V16v10 | §57.4 B16 | `+tl.hg_form = viscous`, `+tl.hg_visc_alpha = 10` | 2d5c98f81fd271ef |
| VJ16 | §57.4 J16 | `+tl.hg_form = viscous` | 838a71f0c61ff980 |
| V8 | §57.4 B8 | `+tl.hg_form = viscous` | 4f75dd7119323f4c |
| V32 | §57.4 B32 | `+tl.hg_form = viscous` | 205b44b1582cd577 |
| B0 (and B0c) | §57.4 B16 | `/RUN` end 6.667e-08 → 1.667e-08 s (0.5 D/V); keys absent | fc7f6ad0453b79e4 |
| B1a | §57.3 I0P-A05 | none | cf21ff13d7e6fa3d |
| B1b | §57.3 I0P-A05 | `+tl.hg_form = viscous` | 02484eb491fd0224 |
| B2 (B3 reads it) | §57.2 I0-A05 | `+tl.hg_form = viscous`, `+tl.hg_dump = 100 200 300`, `/RUN` end 1.7e-08 → 2.0e-09 s | 91b20d6c9d8364c4 |

Key lines go directly after `tl.hg_alpha`. With α_v = α = 5 the key `tl.hg_visc_alpha` is left out (its default).

## P8. Build verification plan (spec §2)

- **B0:** the B0 deck on `ocroot_c63b488c0` (case B0c) and on the new build (case B0), 1 thread each. Identical
  output: every result file byte-identical; restart files identical except a trailer of at most 16 bytes that also
  differs between two runs of an identical deck (§65 amendment 1 item 1).
- **B1:** I0P-A05 (LAW2, ε_p stays 0 in §57.3), keys absent (B1a) and `viscous` (B1b), new build, 1 thread. Identical
  as B0, except `tl_hg.csv`, which only B1b writes; its viscous-mode count must be 0 at every record.
- **B2:** the §57.2 I0-A05 block (LAW2, one load F₁; in the §57.2 run ε_p max passes 10⁻³ at cycle 42, 0.25 ns),
  `viscous`, to 2.0 ns (about 330 cycles), 1 thread, per-pair dump at cycles 100, 200 and 300 (output-only key
  `tl.hg_dump`). A Python evaluation of spec §1 from the dumped quantities must equal the Fortran force to relative
  10⁻¹⁰ on every viscous-mode pair, with identical gate and cap decisions. The dump also holds the particle states,
  so for pairs without an image (code 0) dx, dX, dv and F_j are rebuilt from the particles and compared.
- **B3:** on the B2 run, every viscous-mode pair power f_i·(v_i − v_j) ≤ 0 to round-off, and B within 0.98–1.02
  (see reading R2).

## P9. Cost and run plan

| Case | Threads | §57.4 cost of its source | Expected |
|---|---|---|---|
| B0c, B0 | 1 each, in parallel | B16 4564 s on 8 threads to 2 D/V | about 2 h each |
| B1a, B1b | 1 | short (§65 ran them) | minutes |
| B2 | 1 | 2 ns of a 2304-particle coupon | minutes |
| V16, V16v2, V16v10, VJ16 | 8 (VJ16 12 as §57.4) | 4564 / 5107 s | 1.3–1.5 h each, plus the viscous term |
| V8 | 8 | 270 s | minutes |
| V32 | 24, VMEM 64 GB | 74 284 s, 13.3 GB RSS | about 21 h |

Disk: 614 GB free on `/`; RAM 23 GB (V32 runs alone). Order as spec §3: V16 alone first; its validity and guard rows
committed before any u is read; then V16v2, V16v10, VJ16, then V8, then V32.

## P10. Readings, stated before any code (for the modeller)

- **R1 (cap flag needs per-particle counts).** Spec §1 puts the viscous-mode, gated and capped counts per body in
  `tl_hg.csv`. The §4 cap flag needs the counts of substrate layers 1–3 at t_rb, which per-body totals cannot give.
  The build therefore also writes, under `viscous` only and at the same records, a per-particle file
  `tl_hg_pp.bin` (particle id and its three counts, only particles with a viscous-mode pair). Output only.
  A "pair evaluation" is one (n, j) entry of particle n's neighbour loop in one cycle; a pair is counted from both
  ends. The counts are those of the output cycle. The cap flag uses the record nearest t_rb.
- **R2 (B on the B2/B3 coupon is undefined).** The §57.2 I0 coupon starts at rest (e_kin(0) = 0) and is driven by
  `/IMPVEL` (prescribed velocities), whose work is not in `tl_diag.csv` (w_wall 0). B as defined for I1 divides by
  e_kin(0) and has no external-work term, so "B stays within 0.98–1.02" (spec §2 B3) cannot be evaluated on this
  coupon. **Question for the modeller; B3's B is not judged until answered.** The pair-power half of B3 does not
  depend on it.
- **R3 (c₀).** As P6: the current per-particle sound speed, as the existing LAMMPS viscosity; at reference 6399 m/s,
  cap 64.0 m/s.
- **R4 (combination with `tl.hg_plastic = all`).** `tl.hg_form = viscous` together with `tl.hg_plastic = all` is made
  fatal (the elastic branch must be the E spring of every earlier run). `tl.hg_visc_alpha` without
  `tl.hg_form = viscous` is fatal.
- **R5 (switch).** "max plastic strain > 10⁻³" is `max(pla(n), pla(j)) > 1.0d-3` with `pla` as P1 (strict).
- **R6 (energy).** The viscous force's work is booked in `tl_whg(n)` with the spring's expression
  (½ dt f·(v_i − v_j)). It is also accumulated in a separate output-only array, reported per body as `w_hg_visc`
  in `tl_hg.csv`.
- **R7 (guard baselines).** The B16 baseline is A_hg of the §57.4 B16 run (`hvi_fi/runs/I1/B16`) at its t_rb, computed
  with the §66 function (`hs_check.a_hg`), since spec §4 names "the existing §57.4 runs". J16, B8 and B32 are copied
  from `hg_switch_guard.csv` (f5830e0, the same function on the same runs), as §66 did.
