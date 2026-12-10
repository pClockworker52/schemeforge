# Bonded-impact check: preflight (WSL A, task 2026-12-10-b item 2; spec bonded-impact-check-2026-12-10.md as drafted in 921b71d)

No engine code was written. Rows: `bonded_impact_preflight.csv`, from fork `hvi/scripts/bi_preflight.py` (reads the I1
decks of 837f2c1 in `~/oc_runs/hvi_fi/decks`). Engine source: fork `cs14-bondpt` at f11de10c5 (unchanged since).
Merge: `claude/exciting-fermi-qy077p` (2cd7938) into `coldspray/opencourant-sph`, fast-forward, pushed.

## A. fy and fsf on the embedded MLS sphere skin (spec §1): defined

- **fy** is geometric: `fy(f) = 1 − fa0(f)/fa(f)` for every facet of `contact.facets`, each cycle
  (`hvi_facet.F90:103`). fa0 is the facet area at the first call (:617–620); a zero reference area is fatal (:619).
  So fy is defined on every sphere-skin facet. With Y′ = −10⁶ the test `yab > hvi_yp` (:252) passes unless a facet
  shrinks to below 10⁻⁶ of its reference area.
- **fsf** is `min` over the facet's three vertices of `sflow_sp(vprim(v))` (:104). `vprim(v) = vn(1, v)` is the
  first-listed particle of the vertex's MLS weight list (:576). `sflow_sp(n)` is SIGY of particle n's last material
  call, set for every TL particle (`tl_mod.F90:623`; `tl.bodies = all` on the I1 decks). It is 0 before the first
  material call (`hvi_mod.F90:419`) and 0 at T ≥ T_m (LAW4, solver-facts §4). Otherwise it is > 0 and finite.
  bond.t_on = 11.78 ns lies well after the first cycle.
- Reported, not a blocker: fsf reads one particle per vertex, not the MLS combination. On every deck that primary
  particle belongs to the vertex's body. On B8–J16 its weight is the largest or a positive one (0.073–0.97). On J32,
  16 sphere vertices list a negative-weight support particle first (weight down to −0.402); that particle is still a
  sphere particle within the support.

## B. Energy balance B and the bond work (spec §1)

- The engine computes the facet bond energies: E_b (`fct_eb`, `hvi_facet.F90:517`) and the cumulative dissipation
  W_b (`fct_dwb`, :509). They reach the globals `hvi_eb` and `hvi_wb` (`hvi_contact.F90:236–237, 261–262`) and are
  written to the interface file globals (`hvi_out.F90:199–200`).
- **The §57.4 B does not include them.** Amendment 4's B is
  (KE + E_int + E_c − W_hg − W_visc − W_wall + W_d)/KE₀ from `tl_diag.csv` (fork `cs13-facet`
  `hvi/decks/fi_cs13.py` `_B`). `tl_diag` writes only E_c and W_d of the contact (`tl_mod.F90:1026–1038`).
- A bonded run therefore needs B_full = B + (E_b + W_b)/KE₀. The precedent is CS-23's `balance_full`
  (`hvi/decks/al_cs23.py:172`): the bond terms are evaluated at the interface records, against the nearest `tl_diag`
  record. W_s = 0 with stick off. → **Question Q-B.**

## C. CS-22b key lines in the §31 decks (spec §1)

The §31 30× decks are `~/oc_runs/hvi_cs22b/runs/dc30/on/AL{08,16,32}/AL{08,16,32}_hvi.inp`, built by
`hvi/decks/al_cs22b.py` (δ_c) on `al_cs22.py:100–101`. Lines 5–10 are identical on all three meshes:

```
5:bond.model = cs12
6:bond.Yp = -1e+06
7:bond.pE = 0
8:bond.skin = skin.txt
9:cohesive.delta_c = 9.375000000e-07
10:bond.t_on = 1.178333333e-08
```

Line 19 is `tl.bct = off`. No `bond.stick` line appears (default off, `hvi_mod.F90:67`).

- **Line 8, `bond.skin = skin.txt`, is not in spec §2's list, but the engine needs it.** cs12 without `bond.skin` is
  fatal (`hvi_mod.F90:312`).
- In facet mode the cs12 skin feeds only two things:
  - the per-particle skin Y (`hvi_bond.F90:284–347`), which is read by the pair path alone (`hvi_contact.F90:295`).
    That path is skipped in facet mode (:167, :190);
  - the skin fields of the interface output (`hvi_out.F90:298`).
- Its file: the B decks' starter decks are byte-identical to the §31 30× decks (sha256 3ed9ca2f…, aa80f72c…,
  10e2ade3… for R/8, R/16, R/32), so the §31 `skin.txt` applies unchanged. The J decks (`hvi_align` J16, J32) have
  no `skin.txt`; one would be built on the J lattice with `al_cs22.py:98` (`ti.sphere_skin` + `ti.plane_skin`).
  → **Question Q-C.**

## D. Substrate skin, exact reference area, and which skin carries the bond points (spec §1, §3, §5 M2)

`bonded_impact_preflight.csv`: a facet's body is the body of its vertices' primary particle, as `fbd`
(`hvi_facet.F90:584`). Reference vertex = Σ w x(uid) on the starter deck.

| run | I1 deck | substrate (body 2) facets | substrate A_ref (µm²) | points at m = 2 | particle (body 1) facets | particle A_ref (µm²) | points |
|---|---|---|---|---|---|---|---|
| C8 | B8 | 1458 | 1225.0000000000002 | 23 328 | 225 | 156.4948 | 3 600 |
| C16 | B16 | 6050 | 1225.0000000000007 | 96 800 | 841 | 156.9226 | 13 456 |
| CJ16 | J16 | 6050 | 1225.0000000000007 | 96 800 | 841 | 156.9226 | 13 456 |
| C32 | B32 | 24 642 | 1224.9999999999998 | 394 272 | 3364 | 157.0403 | 53 824 |
| CJ32 | J32 | 24 642 | 1224.9999999999998 | 394 272 | 3364 | 157.0403 | 53 824 |

- **The exact reference area of the substrate skin is 1225 µm²** = (35 µm)²: the flat quarter face x, y ∈ [0, 35] µm
  at z = 0, on every deck.
- **The point rule, as built, puts its points on body 1's facets.** `bond_points` keeps `fbd(f) == 1` (`hvi_facet.F90:684`);
  the point test takes its facet `lfac` on body 1 (:220–222). On the I1 decks body 1 is the **particle**:
  `bodies = 1:part 1 ; 2:part 2 3 4`, and `/PART/1` is titled "particle". So, built as is, the bond points sit on the
  sphere skin (≈ 157 µm²). The engine's M2/M3 line would report that sum, and M2 against 1225 µm² would fail by
  construction.
- The spec's quantities (§3: A_ever, A_end, φ(r) on the substrate skin; §5 M2) need the points on body 2. That takes
  one of:
  - (a) a deck change beyond the bond lines: body order swapped, plus `contact.master = 2` to keep the sphere as facet
    master;
  - (b) an engine change beyond the output record: the point body made a key, default 1;
  - (c) the quantities read on the particle skin instead.

  Spec §1 ("No other engine change") and §2 ("change only in the bond lines") exclude (a) and (b), and §3 excludes
  (c). → **Question Q-A (blocking).**

## E. Size of the point record at R/32, against free disk (spec §1)

- **Point record** (per point: x, y, weight, t_act, t_fail as float64, state as int32 = 44 B; written once, at the
  last record):
  - with the points on the substrate: 394 272 points, **17.35 MB** at R/32 (4.26 MB at R/16);
  - with the points on the sphere: 53 824 points, 2.37 MB.
- **A_ever(t) and A_bond(t):** 2 float64 per interface record, 101 records (t_end 66.67 ns, `out.interval`
  0.667 ns): 1.6 kB.
- **Existing patch output:** 60 B per bonded patch per record (`hvi_out.F90:232–234`). The bound, with every
  substrate point bonded at every record, is 2.39 GB per R/32 run. The §57.4 B32 run directory was 4.3 GB.
- **Free disk (2026-12-10):** 661 GB on the WSL disk, 82 GB on Windows C:, which the WSL disk grows into. The §57.4
  harness takes the smaller and requires ≥ 40 GB before each R/32 run. Two R/32 runs at ≤ 7 GB each fit.

## F. Other notes (no question)

- **M1 deck.** Spec §1 says "(B8 deck)"; the task says "(C8 deck)". The spec holds. Both will be run: B8 (bond none:
  the record must be inert) and C8 (bonded: the record is written while bonds form).
- **M0.** B16 with `bond.model = none` on the cs14 build, against §57.4's e = 0.063897. The B16 deck of 837f2c1 is
  `bond.model` none already.

## Questions to the modeller (via Peter); stopped before any code

- **Q-A (blocking):** On the I1 decks body 1 is the particle, so the point rule would place its bond points on the
  sphere skin. Which is meant? (a) the deck swap, with `contact.master = 2`; (b) a key `bond.point_body`
  (default 1, so every earlier deck is unchanged; M0/M1 cover the default); or (c) the particle skin. (b) is the
  smallest change: the point test already handles both master cases (§58.1, preflight B).
- **Q-B:** Is amendment 4's "B within 0.98–1.02 at every record" to be read as B_full = B + (E_b + W_b)/KE₀ at
  every interface record (CS-23 `balance_full`)?
- **Q-C:** May the decks gain `bond.skin = skin.txt` (CS-22b line 8, required by the engine) with a `skin.txt`
  (the §31 file on B, built on the J lattice by `al_cs22.py:98` on J)? It affects only the skin output.
