# Substrate sensitivity check: preflight (task 2026-12-14-b item 2; spec substrate-sensitivity-check-2026-12-14.md, frozen as drafted in 2adce9a)

Written 2026-12-14 by WSL A before any run of this check. Sources read: the fork source at `cs14-bondpt`
(`hvi_facet.F90`, `hvi_mod.F90`, `hvi_out.F90`, `hm_read_mat04.F`), the committed I1 B16 deck
(`~/oc_runs/hvi_fi/decks/B16`), its starter listing from §57.4, and the committed rows `facet_impact_i1_runs.csv` and
`facet_impact_decks.csv`. No animation frame, T01 record or interface file was opened, and no u was read.
Deck rows: `substrate_sens_decks.csv`; full deck diff: `substrate_sens_deck_diff.md`. Builder:
`hvi/decks/ss_cs15.py` (fork `cs14-bondpt`).

## P1. Build and branch

- **Branch** `cs14-bondpt` (HEAD 1d5d06aea). The engine source last changed in **2bcd9546b**. That build is installed
  at `~/oc_runs/ocroot_2bcd9546b` (§60's engine), and all eight runs use it. No build is made.
- **Against a9d2b18b4 (the §57.4 I1 engine)**, the engine diff touches three files (`hvi_facet.F90`, `hvi_mod.F90`,
  `hvi_out.F90`; 344 lines added, 7 removed). Every changed statement is one of these:
  - bond code gated on `bond.model = cs12` with `bond.rule = point`;
  - the existing pair-first bond branch, which gains the condition `bond.rule == 'pair_first'`;
  - new parser keys (`bond.rule`, `bond.point_m`, `bond.point_body`, `out.points`, `out.points_ext`), which the I1
    deck does not set;
  - output written only when `out.points` is set.

  The I1 deck has `bond none`, so by source reading the run path is unchanged. **M0 decides** (spec §10): the M0 run
  is compared with §57.4's B16 run (its `facet_impact_i1_runs.csv` row, and its output files byte for byte), and its u₀
  with §61's B16 rows (spec §3).

## P2. The I1 B16 deck: keys and values

Deck `~/oc_runs/hvi_fi/decks/B16`, deck_sha256 60a0e2972b0b6c92 (with `facets.txt`); hash re-checked by the builder.
§57.4 B16 ran a copy of it.

| Key | File:line | Value in use | Parser (fork `cs14-bondpt`) |
|---|---|---|---|
| `contact.stfac` | `AL16_hvi.inp:3` | 3 | `hvi_mod.F90:203` |
| `tl.hg_alpha` | `AL16_hvi.inp:14` | 5 | `hvi_mod.F90:279` (default 10, :49) |
| `contact.master` | not set | 1 (default, `hvi_mod.F90:83`): the particle skin, body 1 (`bodies = 1:part 1 ; 2:part 2 3 4`) | `hvi_mod.F90:260–262`; facet loop `hvi_facet.F90:146–156` |
| `MAT_TMELT` | `AL16_0000.rad:159090`, `:303801`, `:321387`, `:324861` (field 4, columns 61–80, of the 6th line after `/MAT/LAW4/1`–`/4`) | 933 on all four LAW4 cards; starter echo "MELTING TEMPERATURE DEGREE K = 933" four times (§57.4 B16 `AL16_0000.out:222/258/294/330`) | `hm_read_mat04.F:124` |

The spec's expected values hold: stfac 3, α 5, master 1, T_m 933 K. So V3 uses 1.5 and 6, V4 uses 2 and 10, and V5
uses 10²⁰.

## P3. The decks and the byte diff (`substrate_sens_deck_diff.md`)

Each deck is a byte copy of the baseline with one edit. The four engine-read files are `AL16_0000.rad`,
`AL16_0001.rad`, `AL16_hvi.inp` and `facets.txt`.

| Case | Change | Diff against the baseline | deck_sha256 |
|---|---|---|---|
| M0 | none | byte-identical in all four files | 60a0e2972b0b6c92 |
| V1 | substrate vertex lines of `facets.txt` | `facets.txt`: lines 467–3602 (the 3136 substrate vertices) replaced; the 465 sphere vertices, the 6891 facet lines and the header line are unchanged; the other three files are identical | af051898b7ffee12 |
| V2 | `contact.master = 2` | `AL16_hvi.inp`: one line added after `contact.facets = facets.txt`; nothing else | 494a04c9a174e958 |
| V3a | `contact.stfac = 1.5` | `AL16_hvi.inp:3` only | 5e2024bdd546f13b |
| V3b | `contact.stfac = 6` | `AL16_hvi.inp:3` only | 63fdda4bb3aabfad |
| V4a | `tl.hg_alpha = 2` | `AL16_hvi.inp:14` only | a833b3cd73d274e3 |
| V4b | `tl.hg_alpha = 10` | `AL16_hvi.inp:14` only | 1728276cf9af6c3f |
| V5 | `MAT_TMELT` = 1e+20 | `AL16_0000.rad`: the four T_m lines, field 4 only (933 → 1e+20, same width); file size unchanged | c58f2e6031487cfe |

The V1 header line still says "substrate F2 face skin". The engine skips it as a comment. It is left unchanged so
that the vertex lines are the only diff.

## P4. The V1 skin build

- **Script:** `ss_cs15.py` `v1_skin`.
  - Reference points: each substrate vertex's F2 reference position, Σ w x over the deck's F2 weights. These lie on
    z = 0.
  - Weights: linear MLS on the 16 nearest body-2 particles, from `/SPHCEL` parts 2, 3 and 4 (4 269 particles are in
    part 1). The routine is `fi_cs13.mls()`, unchanged, as in §53's I0-M build, with the support ordered nearest
    first.
- **Weights:**
  - The new weights run from −0.2106 to 1.2786, with Σ|w| at most 2.883.
  - The F2 weights they replace run from −1.106 to 3.317.
  - §53's I0-M build had −0.21 to 1.31.
- **Condition number** of the scaled moment matrix: at most 65.9 (median 49.3). §53's I0-M build had at most 67.
- **Reference positions:** linear reproduction moves no vertex by more than 2.4·10⁻¹³ s.
  - So the reference skin is the same as F2's to round-off.
  - So are the §59 material points, given by facet and barycentrics.
- **First particle:** every vertex keeps the same first particle, from layer 1 (part 3). That is the particle from
  which the engine takes a facet's s, B and flow stress (`vprim`, `hvi_facet.F90:610`; used at `:117`, `:655–656`).
- **Engine change:** none needed for V1 or V2.
  - V1 is a deck change: 16 weights per vertex is exactly `mw`.
  - V2 sets an existing key: `contact.master` is parsed, checked as a body id (`hvi_mod.F90:400`) and checked to have
    facets (`hvi_facet.F90:623–624`).

## P5. Coefficient limits (`mw` = 16, `mp` = 96, `hvi_facet.F90:55`)

**Overflow is detected and stops the run. Nothing is truncated silently.**

- **`mw`:** the facet reader stops with "contact.facets: bad vertex line" if a vertex line has more than `mw`
  weights (`hvi_facet.F90:598`). So a vertex can never hold more weights than `mw`.
- **`mp`:** the stiffness gather `stiff` stops with "facet stiffness: particle coefficient slots exceeded (mp)"
  before it would write a 97th coefficient (`:364`, `:372`; `fstop` → `arret(2)`, `:982–987`).
- **Worst case for V1:** both facets of a pair have 16-weight vertices (the MLS sphere skin, and the V1 substrate
  skin). That gives 3·16 + 3·16 = 96 coefficients, which is exactly `mp`. The check `nn >= mp` fires only before a
  97th, so it is never reached.
- **The §57 concern** (`hvi_facet.F90:285` at a9d2b18b4) is this same `stiff` routine. It is now at lines 356–378,
  and its checks are as above.
- **Other limits:** `mpoly` (`:189`, `:215`) and `maxc` (`:391`, bond only) also stop the run on overflow.
- **What I count as silent truncation:** a run that reaches normal termination after an overflow. That cannot
  happen, so any overflow shows up as an abnormal termination, which makes the run invalid.

## P6. Cost: §57.4 I1 B16 wall time and memory

| Run | Engine | Threads | Engine wall time | Max RSS |
|---|---|---|---|---|
| §57.4 B16 (`facet_impact_i1_runs.csv`) | a9d2b18b4 | 8 | 4 564 s (76 min) | 1 366 388 kB (1.37 GB) |

- **Eight runs:** about 10.1 h if run one at a time. V1's contact gather does more work per pair (16-weight
  substrate vertices instead of 2–8), so V1 may take longer.
- **Order:**
  - M0 runs alone first. Its row, the identity check and the u₀ check are committed before any other run starts.
  - Then V1–V5 (seven runs), at most three at a time, each with 8 threads (24 of the 32 logical CPUs) and a 20 GB
    virtual-memory cap. Running them side by side changes only the wall time, which is reported, not judged. The
    thread count per run is the §57.4 B16 value.
- **Disk:** about 0.63 GB per run (§57.4 B16 directory); WSL has 632 GB free and Windows C: 41 GB.

## P7. Readings adopted before any run (for the modeller; spec §2 says "Taken from §61 unchanged")

- **R1. Point set and weights.** These follow §61 amendment 2 (`ik_check_a2.ur`), applied to each run's own cast:
  - u(b) is the w-weighted mean of u_r over the §59 bond points (C16's `.last`) in bin b that are in contact by the
    run's own t_rb (γ = 0.2: t₁ ≤ k_rb);
  - u_r is the current radius minus the reference radius of the point on the run's own substrate skin;
  - t_rb is the run's own frame nearest t_rb.

  W in S and T is B16's §61 bin weight (`interface_kinematics_bins.csv`, γ = 0.2, B16, `W_um2`).
- **R2. Skin for V1.** The points X lie on V1's own (MLS) substrate skin, which is the surface the engine contacts.
  - Their reference positions equal F2's to 2.4·10⁻¹³ s (P4).
  - The other reading is to rebuild the F2 skin on the V1 run's particles. That would measure the particle flow
    under the F2 interpolation rather than the contact surface. I do not use it. I flag it here in case the
    modeller reads the spec the other way.
- **R3. Δ_ref and S_lat** come from §61's committed rows (`interface_kinematics_ur_rb.csv`, γ = 0.2, `u_r_X_over_R`):
  - Δ_ref = B32 − B16;
  - S_lat uses J16 − B16;
  - all over bins 0–18, each run at its own t_rb, as §61.
- **R4. M0 check (spec §3).** Every bin present in §61's B16 row (0–21) must agree to 10⁻⁶ R, not only the judged
  bins.
