# Ring radii for CS-20's k: part A (exposed sources) and part B (title-only search)

WSL B task 2026-12-02-b15, 2026-12-02. Purpose: measured inner radii of the bonded ring (radius of the unbonded
centre), labelled `calibration`. Rows: [ring_radii_calibration.csv](ring_radii_calibration.csv); candidates:
[ring_candidates.csv](ring_candidates.csv). Nothing is fitted or judged here.

**Status: part A complete.** All named sources read (Bae 2008 via Bae's PhD thesis ch. 3, which reproduces it). Rows:
7 new (`R-…`) plus the two Li 2026 bound rows (kept, columns extended). Tang 2024 Scripta, Bae 2008 and King 2010
give no r_in.

## Hard rules

- No held-out v_cr source was opened. The zip `Fw_ Antw_ [EXTERN] Fw_ Papers, please.zip` was not opened.
- **Hazard found and fixed:** `coldspray-papers/notlisted_Tiamiyu_oxide-delamination_OSTI1976871.pdf` was the
  held-out Tiamiyu 2022 (Appl. Surf. Sci. 574, 151673; OSTI 1976871 is named as its record in
  coldspray-literature-interface.md, line 109) under a wrong "notlisted" name. Renamed on 2026-12-02 (Peter's
  request) to `coldspray-papers/HELDOUT_Tiamiyu_oxide-delamination_OSTI1976871.pdf`. The file was not opened.
- Part B opened nothing: Crossref titles and venue metadata only (no abstracts requested). The excluded DOIs (blind
  list 1, blind-list-2 candidates, the 13 split sources, the part A sources) were dropped inside the script before
  anything was printed, so no held-out title was displayed. No number reached me from a title.

## Conventions used in the CSV

- `R_um`: particle radius as printed (d/2), or nominal when the paper does not print that particle's size (`V_note`
  or `notes` says so).
- `r_in_um`: horizontal distance from the impact axis on the final interface. In 2D sections the axis is taken as the
  deepest point of the interface (south pole) unless the paper marks it; in 3D top-down maps it is the
  equivalent-area radius of the unbonded patch (patch offset given in `notes`). For asymmetric sections `r_in_um`
  is one side, the other side is in `notes`.
- `extraction`: printed, or digitized with the scale bar (pixels in the embedded image) and a reading error.
- `through_axis`: as stated by the paper; `n/a` for 3D maps.

## Per source

| Source | Access (file, sha256) | Measurable | Rows |
|---|---|---|---|
| Panova & Schuh 2024, Acta Mater. 276, 120105 | accepted manuscript, OSTI 3367671, `notlisted_Panova_3D-FIB-SEM_OSTI3367671.pdf`, `0a625d0c2e5c5c55638ec958f0fed6c6259fd09a6f153a81b2d7d653925ef7df` | 2 of 10 particles (700, 779 m/s) | R-Panova2024-1, -2 |
| Tang, Ichikawa, Hassani 2025, PNAS 122, e2424355122 | published (CC BY-NC-ND), `pnas.202424355.pdf` = `notlisted_PNAS2025_…pdf`, `88f017a6cb8b7e0baec4673c65f00ef28ea7f887a0537eb7e8a570b85e0df664` | 1 particle (1,336 m/s) | R-Tang2025-1 |
| Tang et al. 2024, Scripta Mater. 244, 116008, doi:10.1016/j.scriptamat.2024.116008 | published (open access, CC BY-NC-ND), Peter's download `10497724.pdf`, `7bee4d526ddbbb5c571fb96280b8fe71b7b60f02ee5ac24c5397a4b8afd142f7` | none (quasi-static compression, no bonding) | – |
| Bae et al. 2008, Acta Mater. 56, 4858, doi:10.1016/j.actamat.2008.06.003 | journal version not obtained; read as ch. 3 of G. Bae, PhD thesis, Hanyang Univ., Feb. 2013 ("slightly modified version" of the paper, p. 31), Peter's download `200000421737_20261202160405.pdf`, `561663814cda363fd16a96c04469a90ab00bb86ae58d5c8482af97263b2b9c6c` | none | – |
| King et al. 2010, J. Therm. Spray Technol. 19, 620, doi:10.1007/s11666-009-9454-7 | published, Peter's download `s11666-009-9454-7.pdf`, `7bb81606b2e7ad5c130c10e8d9ef611dc60fe8574f0171fe44e5727e9f420da6` | none | – |
| Li 2026, Mater. Des. 263, 115615 | as in b14 (`fac25bae…56328`) | bound only (already in) | C-Li2026-r1, -r2 (kept) |
| Tiamiyu 2021 (B03), Acta Mater. 202, 159 | published, `B03_Tiamiyu_2021_published.pdf`, `ab89767c5f445198b3bf338c5435a8ac9e412d49cf20ae6074099270f5eb6b2c` | 3 of 8 sections | R-Tiamiyu2021-1…3 |
| Wu 2026 (B06), Scripta Mater. 283, 117444 | published, `B06_Wu_2026_published.pdf`, `188dadc36e0ee3a01f1cf45d4aaa61ad1e13da856f226af2405b8f7cccec8b2b` | bound only, 1 of 2 particles | R-Wu2026-1 |
| Tang et al. 2024, Nat. Commun. 15, 9630 | published, `notlisted_Tang_NatCommun2024_s41467-024-53990-z.pdf`, `8de2577f0b1a77ad0410d4077de71945079d2e9f2db2ba03124be0e2fcfb737d` | none (centre bonded) | – |
| He 2022, Mohanty 2022 (b14 calibration sources) | as in calibration_set_note.md | none | – |
| Panova thesis 2026 chs. 2–5; Lucas thesis 2025; Lienhard thesis 2022; Sun thesis 2021 | Peter's copies (keyword screen only) | none new | – |

### Panova & Schuh 2024
3D FIB-SEM of ten Cu-on-Cu particles (552–875 m/s, Table I gives R, V, contact radius R0 and crater depth h for each).
Unbonded = dark BSE band (lower bound on unbonded area). Fig. 4 row 3 shows top-down maps. Only 700 and 779 m/s
have an unbonded patch near the centre with bonded surroundings, and the text says both are off-centre. Measured
as the equivalent-area radius of the green patch (3.4 and 5.2 µm). The 779 m/s patch probably merges with the
peeling patch at the upper left that the text describes. **Not measurable:** 552 (bonded only in one corner), 585, 600,
656, 660, 678 (unbonded on one side or nearly everywhere; no centred patch), 823 (one side), 875 (almost wholly
unbonded). The 2D sections in Fig. 4 row 2 were not used.

### Tang, Ichikawa, Hassani 2025 (PNAS)
Al on Al, ~20 µm. The 1,336 m/s particle shows a gap across the impact centre in two perpendicular FIB sections
(Fig. 2E, oblique 3D rendering). Measured on the near-frontal face: about 7.2 µm from the centre to the end of the
authors' "Gap" line (±1.5 µm, perspective). **Not measurable:** the four micro-tensile particles (874–1,190 m/s): the
centre is bonded (35–115 MPa). 1,135 m/s: a ~200 nm gap at the centre in TEM (Fig. 4C), no extent.

### Tiamiyu 2021 (B03)
Cu on Cu, nominal 10 µm powder (paper uses D = 12 µm). Fig. 5: centreline FIB lamellae at 590, 605, 647, 768, 870,
918, 990, 1,058 m/s, white lines = no metallurgical bonding. Axis taken as the deepest point of the interface.
- 590 and 605 m/s: unbonded from the left rim through the axis to 4.2 and 5.0 µm on the right; bonded beyond (one-sided
  bonding, as the text says for Fig. 5a–b).
- 768 m/s: unbonded centre, 6.6 µm (right) and 5.9 µm (left), bonded periphery; the text describes exactly this ("leaving
  a gap at the south pole").
- **Not measurable:** 647 (unbonded nearly everywhere); 870 (a short central unbonded segment between bonded stretches,
  but the panel cuts off the right side, so the axis cannot be located); 918, 990, 1,058 (no metallurgical bond; the
  paper calls it mechanical interlocking).

### Wu 2026 (B06)
Two single-crystal Al particles, TEM along half the interface. For the native-oxide particle (789 m/s, D 17.0 µm), the
gap box (Fig. 3c) and the first continuously bonded box (Fig. 3e) bound r_in between about 2.0 and 4.9 µm (positions
from Fig. 4a). The centre is taken as the montage's left end (box 3a); the paper does not state it. **Not measurable:**
ZnO-coated particle (bonding "extremely localized" everywhere).

### Tang, Ichikawa, Hassani 2024 (Scripta)
Quasi-static in-SEM compression of single 10 µm Al particles (single crystal, 30 nm ZnO coat) against a sapphire
plate; no impact and no bonding, so no r_in. Relevant to the mechanism only: oxide cracking runs meridian →
radial → circumferential, and FE shows both stress components stay below 2 GPa "in the central area on the top
surface", consistent with "no significant cracking activities in this region at 70 % strain" (p. 3, Fig. 1e–f, 3).
No radius of the uncracked zone is printed.

### Bae et al. 2008 (Bae thesis ch. 3)
Mostly FE (Al/Al, Ti/Ti, Al/steel, Ti/Al; critical velocities from the ASI criterion). Experiments: cold-sprayed
single Ni particles (nominal 35 µm, velocity estimated 760 m/s from an empirical equation, not measured per
particle) on Cu, Al 6061-T6 and SKH 51 steel; bond ratios 63, 33, 52 % (fraction of deposits among impacts).
Fig. 23d–f shows one SEM section per substrate, too coarse to show bonded and unbonded parts, and the text does not
describe where bonding sits. The FE result that the interface edge is hotter than the centre (Fig. 16) is model
output. Chs. 4–5 (particle temperature, deposits, nanostructure) have no single-particle interface maps.

### King et al. 2010
Cold-sprayed Cu (d50 15.2 µm) on CP Al and Al 7050; velocities are calculated nozzle-exit values (550–660 m/s for a
15 µm particle), not per particle. FIB sections of embedded particles serve penetration depth only; partial loss of
contact is mentioned (Fig. 6d) without position. TEM of one Cu/CP Al interface: "No real difference could be
discerned between the base of the particle and the periphery"; CuAl2 forms intermittently. Rebound craters show
dimpled floors with sliding grooves at the edges (Fig. 11), no radii.

### Tang et al. 2024 (Nat. Commun.)
Micro-tensile strength profiles from centre to edge: the centre is weakest but bonded (finite strength), weak up to
~0.16 of the arc length, TEM shows "extremely localized" bonding near the centre. No unbonded centre, so no row.

### He 2022, Mohanty 2022
He Fig. 4d shows a central gap in a bonded Cu/Cu particle, but that particle's velocity is not given. Mohanty Fig. 4c
(16.4 µm, 1,000 m/s, +20 nm ALD) is a tilted section with a gap along nearly the whole interface (bonding "by
mechanical arrest"). Neither gives an r_in row.

### Theses
Panova ch. 2 is the 2024 paper (used via the manuscript); chs. 4–5 are two-particle stacks, not single impacts.
Lucas's "south pole" mention is about simulations. Lienhard and Sun theses: no unbonded-centre language. Not
extracted further.

## Part B
Crossref, 2000–2026, 25 title queries (single-particle impact, splat interface, bonded area, FIB/TEM, oxide at the
interface, lift-off/adhesion). 643 unique hits after exclusions, keyword-filtered, then rated by title only:
**36 candidates, 4 yes, 32 half**, all `seen_values = none`. Left out as already read: Hassani 2020 (and its SSRN
copy and corrigendum), Dowding 2020, Hassani-Gangaraj 2018 (HG2018b), Chaban 2021, Panova 2026 (Materialia,
Surf. Coat. Technol., Materialia "decoupling"). These could be part-A sources in a later task. Duplicates
(proceedings or preprint versions of the same work) were reduced to one row where obvious; a few
proceedings/journal pairs by the same group may remain. One candidate (King 2008, ITSC) is probably a precursor of
King 2010.

Stop: the modeller splits the yes/half rows by DOI hash before any is opened.

## b16

WSL B task 2026-12-02-b16, 2026-12-02. Sources: the 23 `calibration` rows of
[ring_split_2026-12-02.csv](ring_split_2026-12-02.csv). B1 waived; every value labelled `calibration`.

**Status: CLOSED (Peter, 2026-12-02: "close b16 with the 17 rows").** 7 of 23 obtained directly (2 open copies, 5 from
Peter); Ito 2014/2015 covered through Ito's open PhD thesis (Tohoku 2016); **14 not obtained and not screened**: Li 2016,
Kim 2009, Chen 2018, Zhang 2024, Cavallaro 2017, Fukumoto 2007, Liu 2018 (abstract), Chen 2016, Ichikawa 2018, King
2014, King 2010, Rahimi 2026, Kim 2015, Xie 2017. Final table: 17 rows (2 from b14, 7 from b15, 8 from b16), all with
per-side columns. Rows: 8 new (R-Imbriglio2018-1, R-Ichikawa2015-1,
R-Ito2016-1…6). Also added the word "one-sided" to the notes of R-Tiamiyu2021-1 and -2, as the task's
convention requires (no value changed).

**Hard rules:** the 13 held-out ring candidates and the 5 held-out v_cr sources were not opened or searched; only
the calibration rows of the split were listed (titles joined from ring_candidates.csv, filtered to role =
calibration). `HELDOUT_*` and the zip were not opened. Reference lists of all five sources were matched by script
against the DOIs and first authors of the 13 held-out ring candidates and the 5 held-out v_cr sources; name-only
matches were checked by year and venue (Nautiyal's King 2008 is the Acta Mater. FIB paper, the Kim citations in
Ichikawa and Imbriglio are other Kim/Kuroda papers: none held out).
- **Logged (hard rule):** Imbriglio 2018 cites the held-out ring candidate Vidaller et al. (2015, single-impact
  bonding of Ti-6Al-4V) as its Ref. 36, only qualitatively: among works linking adiabatic shear instability to
  adhesion (p. 27, "Ref 28, 36") and among the references for "While the center of the powder is exposed to the
  highest hydrostatic pressure, adhesion does not occur. Rather, shear forces within the adiabatically sheared jet are
  associated with bonding (Ref 8, 23, 36, 37)" (p. 27). No value or figure from it appears. Note: the
  `r_in_definition` of R-Imbriglio2018-1 quotes the first half of that sentence.
- **Logged (hard rule):** Imbriglio 2018 also cites the held-out ring candidate Drehmann et al. (Al splats on
  Al2O3, J. Therm. Spray Technol., online 2013, issue 2014) as its Ref. 19, and the held-out ring candidate Kumar et
  al. 2016 (substrate roughness and bonding) as its Ref. 41. Through Imbriglio's text (pp. 3, 25, 27-28) their
  qualitative conclusions reached me (Drehmann: interface gapping of single splats and the role of roughness and
  porosity; Kumar: how bond strength depends on roughness). No value or figure. Not passed on.
- Ito 2016, Guetta 2009, Nautiyal 2021 and Ichikawa 2015 cite no held-out source.

| Rank | Source | Access | Screen (sectioned / lifted-off / mapped interface with unbonded centre) | Rows |
|---|---|---|---|---|
| 19 | Ito et al. 2016, Mater. Trans. 57, 525, doi:10.2320/matertrans.t-m2016803 | published (J-STAGE, free), sha256 `6a9194ea345ec7305e793986ad2a7b822e0957e463ad3246d9e7c54365c826a2` | no | – |
| 32 | Imbriglio et al. 2018, J. Therm. Spray Technol. 27, doi:10.1007/s11666-018-0743-x | submitted/accepted manuscript, McGill eScholarship, sha256 `2ed4defa18a2a3e7649aff21db2eaf3d70e3e211bba9ad98b1b2ea8d544a1801` | yes (lift-off ring) | R-Imbriglio2018-1 |
| 12 | Guetta et al. 2009, J. Therm. Spray Technol. 18, 331, doi:10.1007/s11666-009-9327-0 | published, Peter's download `s11666-009-9327-0.pdf`, sha256 `fbf90b6d6046866c16aeab24b4c81083e4cf2c58f3e77f4c02b77f2322fa5a3a` | no | – |
| 26 | Ichikawa & Ogawa 2015, J. Therm. Spray Technol. 24, 1269, doi:10.1007/s11666-015-0299-y | Springer HTML print, Peter's download `article.pdf`, sha256 `a5582339b01ee88d670e7bec774ebecf682e41fd620df13a2dfb4e142c01b93a` | yes (one-sided gap) | R-Ichikawa2015-1 |
| 31 | Nautiyal et al. 2021, Mater. Sci. Eng. A 824, 141828, doi:10.1016/j.msea.2021.141828 | accepted manuscript, Peter's download `1-s2.0-S0921509321010947-am.pdf`, sha256 `2a50206f80db2ee8135156d231ec78b620fe4fd85fcf7860cceb436e5b9e228b` | no | – |
| 3, 4, 13–18, 20–25, 27–30 (18 sources) | see list below | **not obtained** (closed; OpenAlex and Semantic Scholar by DOI: no open copy except the Liu 2019 accepted manuscript on ScienceDirect, which curl cannot fetch); asked Peter | not screened | – |

### Ito et al. 2016
Single-particle shot system with **1 mm** Al spheres (not microparticles) on Al, Cu, Ni, Ti and steel; deposition vs
measured velocity (laser gates) and critical velocities per substrate. One crater cross-section (Fig. 4) for the
new-surface estimate; no bonded/unbonded map of a deposited particle's interface. Screen: no.

### Imbriglio et al. 2018
Cold-sprayed single Ti splats on Al2O3 (three roughnesses) and SiC, sheared off by the splat adhesion (scratch)
test. On polished Al2O3 (Rpk 0.16 µm), "Case 1" failed interfaces leave "a circular ring of Ti"; the authors state
that at the centre "adhesion does not occur" (p. 27). Measured on the representative Case 1 image (Fig. 10 inset):
Ti-free centre 8.0 µm equivalent radius, ring outline 15.9 µm. **Not measurable:** particle size and velocity of the
imaged splat (not printed; powder mean 29 µm, process N2 4 MPa / 800 °C); Case 2 and 3 (pores, scattered Ti, no
centred hole); Al2O3 0.33 / 0.78 (Ti in pores); SiC (Fig. 13: little or no Ti; Fig. 14: rings of fine Ti traces from
rebounded or detached splats, no measurable boundary). Cross-sections (Figs. 8, 9) show continuous contact on rough
Al2O3 and gaps on SiC, no centre/rim distinction.

### Guetta et al. 2009
Cold-sprayed Cu on Al; velocity classes from the radial position in the jet (no per-particle measurement); LASAT
removes whole splats (empty craters, no fracture-surface map). STEM of two FIB sections (Fig. 6): a 20 µm splat with
no gap and a 10 µm splat with "Decohesion" marked at one side near the rim, not at the centre. Screen: no.

### Nautiyal et al. 2021
Cold-sprayed 6061 Al splats (powder 38.7 µm) on 6061-T6, in-situ indentation. FIB trenches (Fig. 3, tilted views)
show "intimate interface", or local "incomplete bonding", "microcrack" or "interface separation" at one side or edge;
He-sprayed splats fully bonded. No unbonded centre, no axis reference. Screen: no.

### Ichikawa & Ogawa 2015
Cold-sprayed CoNiCrAlY on Inconel 625, mirror-polished vs oxidized (0.35 µm film). FIB sections (Fig. 11): no gap on
the polished substrate; on the oxidized one a gap "caused by particle rebound" runs from the left rim through the
deepest point to about 6.1 µm on the right (one-sided). Particle size and velocity not printed (velocity
distribution not measured). Low-resolution print of the figure.

### Liu, Leazer, Brewer 2019 (rank 16)
Acta Mater. 168, 13, doi:10.1016/j.actamat.2019.01.054; accepted manuscript, Peter's download
`1-s2.0-S1359645419300692-am.pdf`, sha256 `3f717c2a49a9320fb8157393647a89efa607273254442c590c71cedba26466b6`.
Cold-sprayed single Al-2Cu and Al-5Cu particles (14–30 µm) on 4340 steel, low-pressure He; no per-particle velocity
(gas temperature 225–325 °C). Ten FIB lift-out TEM foils of whole particles (Figs. 6, 7, 9): "The Al-Cu alloy
particles were well bonded to the steel substrate", with a 10–15 nm amorphous interface layer; no gap or
bonded/unbonded distinction along the interface. Screen: no.
Hard rule: cites the held-out ring candidate Vidaller 2015 as ref. [14], only inside "[6,9,11–15]" for "ASI is often
used to describe the bonding mechanisms"; nothing from it reached me. Its "Song" reference is Song et al. 2018
(Mater. Lett. 230), not the held-out Song 2021.

### Manap et al. 2019 (rank 23)
Int. J. Adv. Manuf. Technol. 103, 4519, doi:10.1007/s00170-019-03846-4; published, Peter's download
`s00170-019-03846-4.pdf`, sha256 `7abb5e2fe4dd89f1b9801b31a3b3386d2923e9d3e4ed3a99df7ce8be95c290c5`.
Cold-sprayed 20–30 µm Al on Al (PCS-203, mean velocities 680–880 m/s measured by particle imaging) plus SPH with a
cohesive zone. Experiment: tilted top views of splats (Fig. 5), bond ratio vs velocity (Fig. 6), one local TEM Fresnel
image of a "diffuse" Al-Al interface at 780 m/s (Fig. 7). No section along the interface, no unbonded centre.
Screen: no. Reference list: no held-out source (name matches are other Kim, Kumar, King, Song, Wang papers by year).

### Ito, PhD thesis, Tohoku University 2016 (for calibration rows 13 Ito 2015 and 22 Ito 2014)
Found by searching the Tohoku institutional repository (WEKO API, record 71616, open):
https://tohoku.repo.nii.ac.jp/record/71616/files/160325-Ito-5170-1.pdf, 167 pp., sha256
`3bcb67ba43f1f219a6df59e60e077290a5a04ff9815ced846742336d8f184d42` (5-page summary, record 123088, sha256
`373688a461c1602a2657a13f48e32ac1a4c9a556ddb9ef2798b72c021b1095ef`). The thesis contains the same group's
single-particle impact testing system (SPITS) work: **1 mm** Al and Cu spheres, velocity measured per particle by laser
gates, on Al, Cu, Ni, S15C and Ti. The ITSC 2015 and book-chapter 2014 papers themselves were not obtained; the thesis
is used in their place, and rows are labelled R-Ito2016-….
- Ch. 3.3.3: cross-sections of one deposited particle per pair near the critical velocity (Figs. 3.9–3.18: adhesion
  "hardly observed", not measured) and about 100 m/s above it (Figs. 3.19–3.27). Adhesion = "no gap area"; each figure
  has a schematic (d) with the "Adhesion area" encircled; "non-adhesion areas seem to be frequently formed at the bottom
  of particle" (p. 72).
- Unbonded centre with adhesion on both sides: 3.19 Al/Ni 440, 3.23 Al/Ti 595, 3.24 Cu/Cu 313, 3.25 Cu/Ni 399,
  3.27 Cu/Ti 446; 3.20 Al/Cu 432 nearly one-sided. Not an unbonded centre: 3.21 Al/Al 479 and 3.26 Cu/S15C 380
  (adhesion at the centre), 3.22 Al/S15C 586 (no adhesion).
- Measured: inner ends of the schematic ellipses as fractions of the contact half-width from the deepest point; for
  the three Al pairs converted to µm with the contact half-width in SEM (a) (500 µm = 159 px). For the Cu pairs the
  interface is not distinguishable in (a), so only the fraction is given (r_in_um blank). Schematic-based and
  approximate; the high-magnification points A/B in Fig. 3.19 agree.
- Reference list: no held-out source (checked; name matches King, Kim, Zhang, Zhou are other papers).

### Other access routes tried for the 16 still closed (2026-12-02)
- OpenAlex (all locations) and Semantic Scholar by DOI: open copies only for Liu 2019 (accepted manuscript on
  ScienceDirect, which scripts cannot fetch).
- HAL (French open archive) for the Belfort/Xi'an group papers: records exist for Chen 2016 (hal-05508025) and Chen
  2018 (hal-05508016) without files; Xie 2017 not found.
- Tian Liu's PhD thesis (University of Alabama, for Liu 2018/2019): the repository ir.ua.edu returns HTTP 403 to
  scripts and to the fetch tool; needs a browser.
- OpenAlex dissertation search found no thesis versions for Manap 2019, Rahimi 2026, Kim 2009 or the King papers.
  A. Hulton's MS thesis (Northeastern 2013, open) is by a co-author of Cavallaro 2017 but on multi-particle impact
  modelling; not used.
- Not tried: shadow libraries (not legitimate), Unpaywall (needs a real e-mail address; Peter's would be needed),
  CORE (needs an API key).

### Possible further source (not in the split, not opened)
Imbriglio 2018 cites Kim, Watanabe, Kuroda, Surf. Coat. Technol. 204 (2010) 2175 for a Ti single splat on zirconia
that "only showed gaping near the center of the particle and bonding near the edge". Not held out (different from the
held-out Kim 2010 J. Therm. Spray Technol. paper); not in ring_candidates.csv.

### Requested from Peter (18; since received: Guetta 2009, Ichikawa 2015, Nautiyal 2021, Liu 2019, Manap 2019; Ito 2014/2015 covered by the thesis)
Li 2016 (ITSC), Kim 2009 (J. Phys. D 42, 065304), Guetta 2009 (JTST 18, 331), Ito 2015 (ITSC), Chen 2018 (Mater. Lett.
210, 199), Zhang 2024 (Mater. Lett. 373, 137157), Liu 2019 (Acta Mater. 168, 13), Cavallaro 2017 (IMECE), Fukumoto
2007 (ITSC), Liu 2018 (Microsc. Microanal. 24 S1, 2180), Chen 2016 (Mater. Lett. 173, 76), Ito 2014 (Recent Adv.
Struct. Integrity, 519), Manap 2019 (IJAMT 103, 4519), Ichikawa 2018 (ITSC), King 2014 (Surf. Coat. Technol. 239,
191), Ichikawa 2015 (JTST 24, 1269), King 2010 (ITSC, TEM of cold sprayed Ti), Rahimi 2026 (Surf. Coat. Technol.
520, 132999), Kim 2015 (Appl. Surf. Sci. 357, 1720), Xie 2017 (ITSC), Nautiyal 2021 (Mater. Sci. Eng. A 824, 141828).

### b16 amendment (2026-12-02): per-side columns
Added to all 17 rows (b14, b15, b16): `side_{a,b}_um`, `side_{a,b}_status`, `side_{a,b}_hi_um`, `rim_{a,b}_um`,
`ratio_{a,b}`, per ring-k-rule-2026-12-02.md §1. Values re-read from the measurements already made for each row; no new
source, nothing fitted; each row's `notes` ends with a "Per-side:" sentence saying which side is a and how rim was
taken. Points to check:
- **Li 2026 (C-Li2026-r1, -r2):** only the arc-length fraction 0.47 is printed and no contact radius, so `ratio_a` =
  0.47 with status `le` and `side_a_um` blank; the arc fraction is used as r / contact half-width under a
  shallow-interface approximation (stated in notes). Side b `not_visible` (one side sampled).
- **3D or top-view maps** (Panova 2024 x2, Imbriglio 2018 lift-off): side a = equivalent-area radius, side b `n/a`.
- **Tang 2025:** side b (left face) is shown but too foreshortened to measure; status `not_visible`.
- **Tiamiyu 2021 rows 1-2:** right-rim distances (`rim_b_um` 7.3, 6.9) are the eye readings noted in b15, not
  pixel measurements.
- **Ito 2016 rows 1-3:** `rim` is the mean contact half-width from SEM (a) on both sides (row 3: crater half-width).
  Rows 4-6: `ratio_a`/`ratio_b` only. R-Ito2016-2's note no longer says "close to one-sided" (it has small adhesion
  spots near the left rim; status `observed`), so the word `one-sided` now marks exactly the rows unbonded from one
  rim through the axis: R-Tiamiyu2021-1, -2 and R-Ichikawa2015-1.

### Closure (2026-12-02)
Closed at Peter's instruction with 17 rows. The 14 sources above remain unread; the most promising by title were Li
2016, Kim 2009 and King 2014. Also checked and not used: coldspraydata.com (start page only; process- and coating-level
data, no single-particle interface data described; possible held-out hazard since it aggregates literature values, so
no records were opened). Not in the split and not opened: Kim, Watanabe, Kuroda, Surf. Coat. Technol. 204 (2010) 2175
(cited by Imbriglio 2018 for a central gap under a Ti splat on zirconia).

