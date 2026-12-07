# Facet-impact I0' preflight (task 2026-12-06-b item 5', amendment 3)

Engine cs13-facet a9d2b18b4 (no code change). Decks not yet written.

## Wave speed and times

- Material card: `/MAT/LAW2/1` of the I0 deck `~/oc_runs/hvi_fi/decks/I0/CWFA05tlb/CWFA05tlb_0000.rad`, line 3474: rho = 2700 kg/m^3, E = 7e+10 Pa, nu = 0.3 (builder `hvi/decks/cw_cs12.py:69`; same card for both blocks and both bases).
- c_L is the dilatational speed the engine's LAW2 uses: `SSP = SQRT((ONEP333*G + BULK)/RHO0)` (`engine/source/materials/mat/mat002/m2law.F:194`).
- K = 5.833333e+10 Pa, G = 2.692308e+10 Pa, **c_L = 5907.6463 m/s** (bar speed sqrt(E/rho) = 5091.7508 m/s, reported only).
- L = 2 LZ = 8 um (the two 4 um blocks). **T1 = 4 L / c_L = 5.416709 ns.**
- **t_r = 4 T1 = 21.666835 ns; hold 2.5 T1 = 13.541772 ns; t_end = 35.208607 ns.** Judged window: t >= t_end - 0.5 T1 = 32.500253 ns.

## A05 (section 53 FA05 geometry)

- s = 0.5 um, 12 x 12 x 8 particles per block, 2304 particles; aligned.
- A_cap = 36.000000 um^2; **F1' = 30 MPa x A_cap = 1.0800000e-03 N** (amendment 3 rounds it to 1.080e-3 N); 144 top-layer particles, 7.500000e-06 N each, direction -z.
- Constraint groups: 3003 = lower block bottom layer (144 particles, z = 0.25 um), /BCS 111; 3004 = upper block top layer (144 particles), /BCS 110 (z free), and the /CLOAD group; every other particle free in x, y, z from t = 0. No /IMPVEL, no plane groups, no stretch /FUNCT, no /RLINK.
- Face gap of the skins on the builder geometry (before the deck is written): F2 -3.388e-21 m, MLS -2.033e-20 m; skin z spread F2 2.5e-21 m, MLS 3.5e-20 m. The two blocks are stacked at lattice distance s (face layers s apart), so the skins touch by construction; the rigid z shift of the upper block is set on the written deck (coordinates rounded to 12 digits) so that the measured gap is in [0, 1e-15 m], and recorded in the deck rows.

## U05 (section 53 FU05-1 geometry)

- s = 0.5 um, 12 x 12 x 8 particles per block, 2304 particles; upper block rotated 9.6 deg about the face centre.
- A_cap = 33.445363 um^2; **F1' = 30 MPa x A_cap = 1.0033609e-03 N** (amendment 3 rounds it to 1.003e-3 N); 144 top-layer particles, 6.967784e-06 N each, direction -z.
- Constraint groups: 3003 = lower block bottom layer (144 particles, z = 0.25 um), /BCS 111; 3004 = upper block top layer (144 particles), /BCS 110 (z free), and the /CLOAD group; every other particle free in x, y, z from t = 0. No /IMPVEL, no plane groups, no stretch /FUNCT, no /RLINK.
- Face gap of the skins on the builder geometry (before the deck is written): F2 -3.388e-21 m, MLS -1.525e-20 m; skin z spread F2 2.5e-21 m, MLS 2.6e-20 m. The two blocks are stacked at lattice distance s (face layers s apart), so the skins touch by construction; the rigid z shift of the upper block is set on the written deck (coordinates rounded to 12 digits) so that the measured gap is in [0, 1e-15 m], and recorded in the deck rows.

## Load table /FUNCT/4

201 points on [0, t_r], F/F1' = 0.5 (1 - cos(pi t / t_r)), then (t_end + 1 ns, 1). Both bases use the same t_r. Full table: `facet_impact_i0p_funct.csv`.

| k | t (ns) | F/F1' |
|---|---|---|
| 0 | 0.000000 | 0.000000000 |
| 1 | 0.108334 | 0.000061684 |
| 50 | 5.416709 | 0.146446609 |
| 100 | 10.833418 | 0.500000000 |
| 150 | 16.250127 | 0.853553391 |
| 199 | 21.558501 | 0.999938316 |
| 200 | 21.666835 | 1.000000000 |

## Pair reference I0'-P

A05 with the same cards and the sidecar's `contact.mode = facet` and `contact.facets` lines removed (pair mode, bond none); reported only.

