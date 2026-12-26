# Hourglass yield-stress switch, 2026-12-14: does a plastic-aware hourglass modulus remove the α sensitivity and converge the substrate surface flow? (frozen)

Status: **frozen 2026-12-14 (Peter: "Freeze switch spec"), as drafted in f7826f1.** `kind = check` with a small build (one
key-gated line in the fork). No hunch, no budget slot. Nothing below had been built, run or read at the freeze.

## Why

- **§63:** the hourglass coefficient α moves the R/16 substrate surface by about one refinement step per factor 2.
- **§64:** α and s enter mainly as α·s, so refining acts like weakening the hourglass spring.
- **The hourglass reading:** on our LAW4 decks the spring keeps Young's modulus (about 70 GPa) where the metal flows
  at a few hundred MPa. The intended switch to the yield stress (SPEC-TL §3.5, Ganzenmüller p. 27) is coded for LAW2
  only (`tl_mod.F90:626`).

This check tests the mechanism directly. It turns the intended switch on for LAW4 and asks two questions:
1. Is the α sensitivity gone?
2. Does the surface flow converge from R/16 to R/32?

It decides nothing about bonding or physics, and nothing against measured data (no CS-20c, no unbonded-centre
radius). It does not tune α.

**Facts checked:**
- the force and modulus code (`tl_mod.F90:612–629`, `:902–911`);
- that LAW4's current flow stress already reaches `tl_sethg` (`sflow_sp`, :623; CS12-DESIGN §3; used for §60's σ_B);
- SPEC-TL §3.5 items 5–6: with the switch, hourglass frequencies in plastic zones fall by √(σ_y/E) ≈ 0.05; α does
  not enter the step;
- SPEC-TL review item 8: possibly non-potential at free surfaces, not reproduced;
- §46: α = 0.5 broke the energy balance with E, so a weak spring can fail validity;
- the I1 run costs (§57.4: B16 4564 s on 8 threads, B32 about 74 000 s on 24).

**Not covered:**
- the switch has never run with LAW4;
- with the switch on, hourglass modes in the plastic layer are almost unchecked, and whether plastic flow keeps them
  down was never tested on this host (the "T-large-strain" question of SPEC-TL item 5).

**Closest relatives:**
- §46 (α sweep with E);
- §63 V4 (α 2 and 10 with E);
- §64 (α·s collapse);
- the LAW2 path of the same switch (built and reviewed in SPEC-TL, never used on our decks).

## 1. Build

On fork `sph-hvi-contact`, a new branch off `cs14-bondpt` at 2bcd9546b. Committed and pushed before any run.
- **New key `tl.hg_plastic = law2 | all`, default `law2`.**
  - `law2` is today's behaviour, byte for byte.
  - `all` sets ehg = sigy for any law once ε_p > 0. The current flow stress of the law includes its rate and
    temperature factors, as for `sflow_sp`.
- There is no floor on ehg. The count of TL particles with ehg < 0.01 E is reported, which covers flow-stress
  collapse near T_m.
- Nothing else changes. `check_untouched.sh` stays green.

## 2. Verification (before any judged run; stop at the first failure)

- **B0, default unchanged:** the §63 M0 deck (key absent) on the new build gives outputs equal to §63 M0, with the
  same rule as §63.4: per-point interface fields and `tl_diag.csv` identical.
- **B1, elastic neutral:** a deck with no plastic strain, run with `tl.hg_plastic = all` and with the key absent,
  gives identical output. The preflight names the deck: an elastic TL rung of the fork ladder, or the §53 I0′
  elastic press.
- **B2, LAW2 unchanged:** if a LAW2 TL deck exists in the fork, `all` and `law2` give identical output on it. If none
  exists, this is stated and skipped.
- **B3, switch acts:** on a short I1 B16 run with `all` (to the first frame after contact), ehg equals sigy on every
  particle with ε_p > 0 and E elsewhere. This is checked from a one-off debug dump or from `tl_diag` hourglass work
  per body, whichever the preflight finds possible without a second code change.

## 3. Runs (I1 no-bond deck, facet contact, P-HG-Al 600 m/s, to 2.0 D/V; `tl.hg_plastic = all`)

| Run | Mesh, lattice | α | Role |
|---|---|---|---|
| H16 | B16 | 5 | judged (convergence, α) |
| H16a2 | B16 | 2 | judged (α) |
| H16a10 | B16 | 10 | judged (α) |
| HJ16 | J16 | 5 | lattice floor |
| H32 | B32 | 5 | judged (convergence) |
| H8 | B8 | 5 | reported |

Order: H16 first. Then its guard and validity (§4) are judged before any other run starts. If H16 fails, stop and
ask; the R/32 run costs about a day.

## 4. Validity and the hourglass-mode guard (per run, before any u is read)

- **Validity:** the I1 limits of the facet-impact check, amendment 4, unchanged. Those are normal termination at
  2.0 D/V, body mass unchanged, B within 0.98–1.02 at every record, and no particle above 3 V. An engine stop
  ("two particles coincide", det F) is invalid.
- **Guard: hourglass-mode amplitude A_hg** at the run's t_rb, on substrate particles in the top 3 reference layers
  with reference r ≤ 1.0 R.
  - For each particle i, fit the displacement linearly (least squares, a + B X) over its reference neighbours
    within 2 s, i included.
  - d_i = |u_i − (a + B X_i)| / s.
  - A_hg is the volume-weighted mean of d_i.
  - **Guard passes if A_hg(H) ≤ 2 · A_hg(baseline)** on the same mesh and lattice. The baselines are §63 M0 for
    B16, and §57.4 for J16, B32 and B8.
  - A run failing the guard is invalid for judging: the surface would converge, or not, on hourglass noise.

## 5. Quantities and judged items

u(b): the §61 / §63 definition (substrate skin point X, u_r/R at the run's own t_rb, 0.05 R bins, B16 weights).
- **Convergence:** ε_H = Σ W |u_H32 − u_H16| / Σ W |u_H16| over bins 0–18 (the §61 Q2 form). Classes: ≤ 0.05
  converged, > 0.10 not converged, in between intermediate.
- **α sensitivity, against the old one:**
  R_α = Σ W |u_H16a2 − u_H16a10| / Σ W |u_V4a − u_V4b|, where V4a and V4b are the §63 runs with E.
  - **R_α ≤ 0.2:** the α sensitivity is removed.
  - **R_α > 0.5:** it remains.
  - In between: reduced.
- **Lattice floor** (reported): Σ W |u_HJ16 − u_H16| / Σ W |u_H16|.

## 6. Reported only

- the level of u per bin against the E runs (how much more the surface flows);
- e(off), a(t_rb), t_rb and the largest penetration;
- substrate W_hg and W_visc from `tl_diag`;
- A_hg per layer;
- the count of particles with ehg < 0.01 E;
- H8's u, and ε of H8 → H16;
- the depth profile of u_H16 − u_M0 at 0.7 R and 0.9 R (as §62 item D).

## 7. Outcome rule (names the next question, not a fix)

| Guard and validity | R_α | ε_H | Meaning | Next question (Peter decides) |
|---|---|---|---|---|
| fail on H16 | – | – | with a yield-stress spring the plastic layer is not held together on this host | is a different hourglass form needed (the LAMMPS viscous form, SPEC-TL difference item 5), or a floor on ehg? |
| pass | ≤ 0.2 | converged | the Young's-modulus spring was the mechanism, and the surface flow converges | do slip and opening (§61, §62) converge with the switch? If so, bond-law work can resume, and the switch is an upstream candidate |
| pass | ≤ 0.2 | not converged or intermediate | the spring was a controlling term, but another error remains | what is left at the switch setting: the skin (§63 V1) or kernel truncation at the free surface? |
| pass | > 0.2 | any | the switch does not remove α control | why not (σ_y still large against the layer's stress, or a non-modulus path)? A source and theory question, no more runs |

## 8. How this check could mislead (self-attack)

**Could pass trivially:**
- With a weak spring the surface may flow much further and saturate, for example the contact edge reaching the
  lateral boundary or the jet leaving the skin. Then R_α and ε_H fall because nothing can move any more.
- The reported u levels, a(t_rb) and the depth profile show this. A pass with a(t_rb) or u at bin 18 grown by more
  than 50 % against M0 is flagged "saturation possible", and Peter reads it before any next step.

**Could fail for unrelated reasons:**
- Hourglass noise in the weakened layer could fail the guard even if the mechanism is right.
- The guard factor 2 is a choice.
- The current flow stress near T_m can drop to near zero and switch the spring off locally. This is reported.
- R/32 costs about a day per run, so a crash late in H32 costs a day.

## 9. Prediction (modeller, before any build)

- Guard and validity pass on H16: 0.7.
- R_α ≤ 0.2 given a pass: 0.6.
- ε_H converged given a pass: 0.2; intermediate 0.25; not converged 0.55.

## 10. Preflight (WSL A, committed before the build)

- The branch name and the exact diff (one key, one condition).
- The B1 elastic deck and the B2 LAW2 deck (or none).
- The B3 method.
- The A_hg script (committed before any run is read).
- The I1 decks with the key added (byte diff against §57.4 and §63).
- The expected cost: five R/16-class runs of about 1.5–3 h each, plus H32 at about 21 h on 24 threads.

## 11. Not in this check

- Any bond.
- The J32 run.
- R/32 runs at other α.
- Tuning α or the guard factor after data.
- Heat conduction.
- The skin route (§63 V1).
- An upstream pull request (a later step, Peter's call).

## Amendment 1 (2026-12-14, modeller; ADOPTED 2026-12-15, Peter: "Adopt #1"; answers WSL A's stop at B1/B2, before any judged run)

WSL A stopped after B0–B3 (`hg_switch_verify.csv`, `hg_switch_rst_diag.csv`, 58bdb7a):
- B0 passes (the §63.4 rule; only the global force sums differ, at 10⁻¹⁷).
- B3 passes: ehg = sigy on every plastic particle and E on every elastic one, at all 10 records and on both bodies.
- **B1 and B2 "fail" only in the restart files.** `tl_diag.csv`, `T01.csv` and the other output files are
  identical. The two `.rst` files differ in their last 6–15 bytes only and are identical without the last 16 bytes.
  The same trailer differs between two runs of the *identical* M0/B0 deck on the same binary (control row). So the
  bytes are run-specific, not data.

The spec's "identical output" did not say whether restart files count. This was my omission.

1. **Reading of "identical output" in B1 and B2.** Every result file the run writes is byte-identical: `tl_diag`,
   `T01`, animation frames, interface files and `tl_hg.csv` where written. Restart files must be identical except for
   a trailer of at most 16 bytes that also differs between two runs of an identical deck on the same binary. Under
   this reading B1 and B2 pass, as the committed rows show.
2. **The reported count "ehg < 0.01 E" (§1) is mis-set.** B3 shows σ_y/E ≈ 0.0021, so the count is every plastic
   particle. The intent was to find flow-stress collapse near T_m. It is replaced by the count of plastic particles
   with **ehg < 0.1 A** (A = 148.4 MPa, the JC initial yield of P-HG-Al), with its minimum ehg. This is reported only.

Nothing judged changes. No H run had started.

## Results (§65, WSL A; merged and checked by the modeller 2026-12-15)

**§7 row "fail on H16".**
- **Build and verification pass:** b066e5aa5, then c63b488c0 for the amendment 1 count; B0–B3 pass under
  amendment 1.
- **H16 is invalid** (`hg_switch_runs.csv`, `hg_switch_h16_stop.csv`):
  - the time step collapsed at 13.81 ns (0.41 D/V), and simulation time stopped advancing;
  - B was already 1.048 at the last record before the collapse (13.67 ns);
  - the engine was stopped by WSL A.
- **Nothing was judged:** no t_rb, so no guard, R_α or ε_H. No other H run was started.
- **Before the collapse** (`hg_switch_tl_hg_H16.csv`; the modeller checked the first zero):
  - the smallest substrate flow stress on plastic particles falls from about 150 MPa at 7.33 ns to 33 MPa at
    9.67 ns, and is **0 from 10.00 ns on** (4 particles below 0.1 A, rising to 14 at 13.67 ns);
  - the projectile never drops below 150 MPa.

  Flow stress 0 is what LAW4 gives at or above T_melt; the temperature was not read.
- **Prediction** (pass 0.7) missed. The others are not testable.
- **Modeller's reading (not tested):**
  - With the switch on, substrate particles near or at melting lose all hourglass resistance, and the run breaks
    down within 4 ns.
  - In the E runs, those same particles are held only by the Young's-modulus spring, a numerical stiffness. This
    fits §63–§64 (α·s controls the surface flow) and V5 (softening off moved it by 0.23 of a step).
  - The underlying gap may be that the host has no physical resistance for near-molten material (no viscosity, no
    conduction), rather than the hourglass form itself.
