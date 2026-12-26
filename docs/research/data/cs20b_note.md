# CS-20b test data: method screen and extraction of the 13 held-out ring candidates (task b17)

WSL B task 2026-12-02-b17, 2026-12-02. CS-20b is registered and frozen ([../coldspray-hunch-cs20b.md](../coldspray-hunch-cs20b.md)),
so the 13 `held_out` rows of [ring_split_2026-12-02.csv](ring_split_2026-12-02.csv) may be opened, in two steps.
Role: extraction only; no q computed, nothing judged.

**Status: CLOSED (Peter, 2026-12-02: "close b17 as it stands").** 6 of 13 screened (Reiser from arXiv; Evans, Vidaller, Kim, Razavipour and Drehmann via his 2017
thesis from Peter); 7 not obtained and never screened (Zhang 2025, Kumar 2016, King 2008, Wang 2023, Zhang 2012, Zhou 2024, Sharma 2021). Step-1 rows committed before any step-2 look at each source (commits
35744b3, e525c37). **No source passes C1-C3 so far**, so there are no `held_out_test` rows. `ring_radii_heldout.csv`:
5 rows labelled `held_out_failing_C1C3` (Evans 1, Kim 1, Vidaller 3), all with nominal (not per-particle) R and V.

## Still closed (hard rules)
The 5 held-out v_cr sources, `coldspray-papers/HELDOUT_*` and the zip that may hold Reddy 2022 were not opened.

## Logged
- Reiser 2024 cites the held-out v_cr source Tiamiyu 2022 (Appl. Surf. Sci. 574, 151673) as its ref. 8, twice, both
  generic: LIPIT has "elucidated the influence of oxide layers" (refs 7, 8; introduction) and later bonding events "are
  quite influenced by interface layers at the particle level" (refs 7, 8, 26). No value. Seen while checking the
  reference list after the screen; not passed on.
- Evans 2019 figure captions, read in step 1, state qualitative outcomes ("equatorial interface is metallurgically
  bonded", "No bonding occurred ... polar"): no value.
- Reiser 2024, Fig. 3 caption: quotes a single-particle Au critical velocity for 16 µm particles from its ref. 5. That
  value is already in the project (row P19-Au, from HG2019b, read earlier) and is not from a held-out source. No
  radius, ratio or bonded fraction reached me during the screen.

## Per source

| Rank (stratum) | Source | Access | C1 | C2 | C3 | C4 | Rows |
|---|---|---|---|---|---|---|---|
| 9 (half) | Reiser & Schuh 2024, Acta Mater., doi:10.1016/j.actamat.2024.120301 | arXiv 2404.05601, sha256 `97fc8480dacf594e0c9c51f24c9bc1e62a7808ede5a8bb3a42951b958cf544bb` | no | yes | yes | yes | none |
| 1 (yes) | Evans et al. 2019, Metall. Mater. Trans. A 50, 3937 | Peter, sha256 `842973483dc063310f714a0af2c60e9ec30ff95b4e5b810c3e84698e50cb4688` | no | no | yes | no | H-Evans2019-1 (failing) |
| 2 (yes) | Vidaller et al. 2015, JTST 24, 644 | Peter, sha256 `7933904139447900ce7dea4743c1308ab48572b217a7ea3a93c6ed203bffaa82` | unclear | no | no | no | H-Vidaller2015-1…3 (failing) |
| 3 (half) | Kim, Kuroda, Watanabe 2010, JTST 19, 1244 | Peter, sha256 `06b380746ad1589392f1310946d22714c1785d0c522bf329f9b672fecd7e821b` | no | no | no | no | H-Kim2010-1 (failing) |
| 4 (half) | Drehmann et al. 2013/14, JTST 23, 68 | journal not obtained; Drehmann PhD thesis TU Chemnitz 2017 (Peter), sha256 `5a776dadf0f5bdc4c5cbe8091752176c3628bbc7d7b99094496c762f6e999d13` | no | no | no | no | none |
| 6 (half) | Razavipour et al. 2020, JTST 30, 304 | Peter, sha256 `acb43abc4555bf35b061ccbfd69c239909cca29b8a22fd003c23c2a2671c381b` | yes | no | no | no | none |
| 1, 2, 5, 7, 8, 10, 11 (half) | Zhang 2025, Kumar 2016, King 2008, Wang 2023, Zhang 2012, Zhou 2024, Sharma 2021 | not obtained; asked Peter | – | – | – | – | – |

### Reiser & Schuh 2024
**Step 1** (methods Sec. 2 and captions only): LIPIT of Au microparticles (9–20 µm, size measured before launch,
velocity per particle ±5 %) onto Au films on Si, built into multi-particle stacks ("deposits") by repeated impacts at
one spot. C1 no: four FIB sections "cut at roughly equidistant intervals across the width of a deposit" (Fig. 6a),
parallel, so at most one near the axis; no 3D map. C2, C3, C4 yes (Fig. 3b plots each particle's diameter and
velocity).
**Step 2** (after the step-1 commit; failing source, so only an unbonded centre with R and V would be extracted):
Fig. 6a shows stacks of about 25 particles with inter-particle pores highlighted; the first-particle/substrate
interface is drawn as a baseline only. The interfaces are particle–particle and were re-loaded by later impacts, and
no single particle's interface shows an unbonded centre attributable to that particle's own R and V. No row.

### Evans et al. 2019
Step 1: cold-sprayed Al6061 (35–44 µm) on Al6061, stream velocity estimated; one polished section of one splat with
two FIB/TEM lamellae (equatorial and polar). C1 no, C2 no, C3 yes, C4 no.
Step 2: unbonded at the pole, bonded at the equatorial lamella (captions of Figs. 4, 10, 14). Row H-Evans2019-1: side a
`le` 14.1 µm (position of the equatorial lamella from the pole, Fig. 1), side b not visible; R and V nominal.

### Vidaller et al. 2015
Step 1: wipe-test single impacts of Ti-6Al-4V on Ti grade II, Al 7075, AZ31 and Ti-6Al-4V, impact conditions
calculated per size class; particles later removed by cavitation. C1 unclear, C2 no, C3 no (as a source), C4 no.
Step 2: removed particles show "a smooth surface around the center, surrounded by rough, fractured rings"; EDS puts
substrate titanium in the ring and powder composition in the centre (p. 649). Rows H-Vidaller2015-1…3 from Figs. 8 and
9 (smooth-centre radius about 5.5, 8.8 and 7.9 µm; particle outlines about 11.6, 25 and 17 µm). V nominal from the
calculated Fig. 3 (about 700 m/s for 36 µm at 1000 °C / 50 bar); particle sizes not printed. Viewing tilt not stated.
The substrate-side ring patterns (Figs. 6, 7) were not measured (crater centre and particle identity unknown).

### Kim, Kuroda, Watanabe 2010
Step 1: warm-sprayed Ti on steel, velocity about 700 m/s estimated for a 30 µm particle; FIB lamella of one splat.
C1 no, C2 no, C3 no, C4 no.
Step 2: TEM shows "a thin void" in the centre-bottom region (d) and an intimately bonded region (b). Row H-Kim2010-1:
bonding starts no farther than 12.4 µm from the centre on one side (`le`), the other side not in the lamella.

### Razavipour et al. 2020
Step 1: cold-sprayed Cu (20–32 µm) on SA516 steel; velocities measured for the stream (box plots), not per particle;
pull-off lift-off with fracture-surface analysis. C1 yes, C2 no, C3 no, C4 no.
Step 2: the authors state that "none of the detached particles has any signs of ductile fracture at the splat
center" (p. 315), but the ductile (bonded) zones in Fig. 12 are one or two small patches per particle, some within a
few µm of the projected splat centroid, not a ring; no per-particle size or speed. Not extracted.

### Drehmann (thesis 2017, for Drehmann et al. 2013/14)
Step 1: cold-gas-sprayed Al splats (wipe tests) on Al2O3 and other ceramics, velocities calculated; SEM top views, one
metallographic and one FIB section of single splats. C1 no, C2 no, C3 no, C4 no.
Step 2: the FIB section (Abb. 31) shows a gap with bonding "nur an wenigen Stellen" (only at a few points); no
unbonded-centre/bonded-rim geometry and no R or V per splat. Not extracted.

### Closure (2026-12-02)
Closed at Peter's instruction with 6 of 13 sources screened. Result for the scorer: **no source passes C1-C3**, so
`ring_radii_heldout.csv` has **no `held_out_test` row**; it holds 5 `held_out_failing_C1C3` rows (Evans 1, Kim 1,
Vidaller 3), all with nominal R and V. The 7 unscreened sources are cold-spray splat or mainly simulation studies by
title; they were not opened, so their C1-C4 answers are unknown.

