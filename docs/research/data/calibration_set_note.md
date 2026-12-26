# Calibration set: screen and extraction (task 2026-12-01-b14)

WSL B, 2026-12-01. Split: [calibration_split_2026-12-01.csv](calibration_split_2026-12-01.csv), the 8 rows with
`role = calibration` only. B1 is waived for these (DECISIONS 2026-12-01); every value written is labelled
`extraction = calibration`.

**Status:** 7 of 8 sources obtained and screened; Sugihara 2021 not obtained. Rows written: 12 in
`vcr_lipit.csv` (ids `C-…`), 2 in `ring_radii_calibration.csv`.

## Hard rule (held-out sources)

- No held-out source was opened, searched for by title, or seen in a snippet. No value from Song 2021, Reddy 2022,
  Tang 2026, Tiamiyu 2022 or Nastic 2021 reached me.
- Reference lists of the seven obtained sources were checked for the held-out papers: none is cited. Similar names
  that are other papers: Li2026 cites Tiamiyu 2021 (Acta Mater. 202), Tiamiyu 2022 (Nat. Mater. 21), Tiamiyu 2024
  (Mater. Today 72), Tang 2024 (Nat. Commun.), Reddy (co-author of Msolli 2021, Int. J. Solids Struct.), Song
  (Chakrabarty & Song 2017, JTST); Chen2023 cites Meng … Song 2016 (Mater. Des. 109) and Tiamiyu 2021 (Acta Mater.).
  Khan2026 cites Tang, Ichikawa, Hassani 2025 (PNAS 122) and other Song/Tang/Tiamiyu papers, none held out.
  None is a held-out DOI.
- Access was by DOI only (Crossref and OpenAlex metadata for the 8 calibration DOIs; publisher links). No general
  web search was run.
- **Risk to note, not an exposure:** `coldspray-papers/Fw_ Antw_ [EXTERN] Fw_ Papers, please.zip` holds a 2022
  Surf. Coat. Technol. PDF, `1-s2.0-S0257897222000354-main.pdf`, that may be Reddy 2022 (held out). Only the zip's
  file listing was read; nothing in it was opened. None of its PIIs matches a calibration source.

## Per source

| Rank | Source | Access | v_cr, single metallic particles | Ring / unbonded-centre radius | Rows |
|---|---|---|---|---|---|
| 6 | Khan 2026, Acta Mater. 306, 121888, doi:10.1016/j.actamat.2025.121888 | accepted manuscript (OSTI 3367681), Peter's download `3367681.pdf`, sha256 `31e43a63b3d56b7d9f83dcc055b9d63775ecfc25aadb4cb94fed8f2087836352` | **yes** (point value) | **no** | C-Khan2026-c1 |
| 7 | Chen 2023, Mater. Des. 226, 111603, doi:10.1016/j.matdes.2023.111603 | published version (OA, CC BY-NC-ND), Peter's download `1-s2.0-S0264127523000187-main.pdf`, sha256 `3c693d2b4081dbc52d0a9fb60498adab28d2aa30e6e98f07fce2856b9046a41b` | **no** | **no** | none |
| 8 | Sugihara 2021, Proc. JSME Mech. Eng. Congress 2021, J133-04, doi:10.1299/jsmemecj.2021.j133-04 | **not obtained** (J-STAGE requires a subscription; Japanese). Related document read instead, see below | not screened (probably no) | not screened | none |
| 9 | Li 2026, Mater. Des. 263, 115615, doi:10.1016/j.matdes.2026.115615 | published version (OA, CC BY), Peter's download `1-s2.0-S0264127526001851-main.pdf`, sha256 `fac25baeaec41bddcd8ac7e1583ab7d64a4ddf7cf98e93cf85a32286f8d56328` | **yes** | **partial** (bound only, no radius) | C-Li2026-c1…c3; C-Li2026-r1, r2 |
| 10 | Nikbakht 2024, Surf. Coat. Technol. 483, 130752, doi:10.1016/j.surfcoat.2024.130752 | published version with corrigendum (486, 130905) appended, Peter's download `1-s2.0-S0257897224003839-mainext.pdf`, sha256 `b0c7ba1c4a4ab8622fb3d19f7c3a98636b4d58010bf1e5208f073ec7c289c621` | **no** | **no** (qualitative only) | none |
| 11 | Sun 2020, Appl. Phys. Lett. 117, 134105, doi:10.1063/5.0018681 | accepted manuscript, OSTI https://www.osti.gov/servlets/purl/1668721, sha256 `4e39b38aba11e36ccf34eec7d4beba3640e56d57b0166c362bbec7c117668f38`; supplementary not obtained | **yes** | **no** | C-Sun2020-c1 |
| 12 | Mohanty 2022, J. Therm. Spray Technol. 31, 1695–1701, doi:10.1007/s11666-022-01391-3 | published version, Peter's download `s11666-022-01391-3.pdf`, sha256 `9da19da4667d91008dce9a1d7105d6d1cb5c090ec6d8596c50ede8aaebf32c1f` | **yes** (fitted onset of bonding, no window) | **no** | C-Mohanty2022-c1…c3 |
| 13 | He 2022, Surf. Coat. Technol. 441, 128591, doi:10.1016/j.surfcoat.2022.128591 | accepted manuscript (Elsevier user license), Peter's download `1-s2.0-S0257897222005126-am.pdf`, sha256 `7668f7161a6f7f995f354241411c16b24a92461a4ad7d8a7d33661ff876b63c8` | **yes** | **no** (qualitative only) | C-He2022-c1…c4 |

### Khan 2026
LIPIT, AA7075 (Valimet, 13–15 µm, eutectic-rich cell walls) on mirror-polished IF steel (POSCO, HV 102.9).
"1180 m/s is identified as a critical bonding velocity beyond which particle adhesion began to occur; most
particles tested above this value adhered (6 out of 8)" (p. 6). Point value, no window, no velocity uncertainty.
Bonding attributed to a ~20 nm resolidified interfacial melt layer, not solid-state mechanisms. No ring radius
(central splat region smooth, periphery fractured; no bonded/unbonded map).

### Sugihara 2021 (not obtained) and the KAKEN report
Peter supplied `kaken.nii.ac.jp_20K04211seika.pdf`, sha256
`00e8d32f1b24a70357ad3fa5e5df1b5607a48bc3752ef61bff4cd4c12b53be15`: the KAKEN final report of grant 20K04211
(PI Y. Harada, Univ. of Hyogo, 2020–2022), "Joining of magnesium alloy with resin laminate containing hard
particles". Its method is shot peening: cast-steel shot (mean 1.0 mm, 450 HV) at 60 m/s onto Al foil / resin /
ceramic-particle laminates on Mg alloys AZ31–AZ80, heated to 300 °C. No single-particle v_cr and no ring radius.
Sugihara is co-author of many of its listed talks, and the J133-04 title ("Joining of dissimilar materials to
magnesium alloy by particle impact") matches this line of work, so Sugihara 2021 most likely reports no v_cr.
That is my inference; the abstract itself was not read. This report is not one of the 8 or the 5.

### Chen 2023
Drop-weight test: a 130 kg weight falling 0.20–1.00 m (1.98–4.43 m/s) onto two stacked Cu flakes (10 mm diameter,
2 mm thick), not single particles. A "critical bonding height" of 0.31 m (2.466 m/s) is given (p. 5); no row
written, because it is not a microparticle impact. Bonding is described as "scattered bonding dots", denser at the
periphery near the critical height (p. 5); no bonded-ring radius.

### Li 2026
LIPIT, ~16 um Al particles (single crystal vs polycrystalline) on single-crystal Al(111) and on polycrystalline Al.
Three windows (p. 3–4). The third (SC particle on PC substrate) is printed only as 765 ± 68 m/s; bounds left blank.
The SC particles are made by the same treatment as B06 (vacuum, 200 °C, 3 h), with the same Tohoku co-authors.
Unbonded centre: TEM shows a gap at the south pole and a continuous bond at ~0.47 and ~0.85 of the interfacial arc
length, with gaps and oxide pile-up again at 0.85–1 (pp. 3–4, Figs. 6–7). No radius is printed, so `r_in_um` is
blank and the bound is in `r_in_definition`.

### Nikbakht 2024
Cold-sprayed splats (not LIPIT) of CoCrFeMnNi (FCC) and AlCrFeMnNi (BCC) HEA on SS304. No per-particle velocity is
measured; the mean particle velocity of 726 m/s is a model value from a prior study (p. 4). No v_cr.
Interface: BCC splats are bonded only in the sheared periphery, with a gap and no bonding at the bottom (Fig. 6,
Fig. 9); FCC splat fracture surfaces have no bonding at the centre in one case (Fig. 10a). The bonded fracture area
is 5–10 µm smaller in diameter than the splat because of unbonded jetting lips (p. 11–12). No inner radius printed
and no velocity per splat, so no ring row.

### Sun 2020
LIPIT, Al (Valimet, nominal 31 µm; 30 ± 3 µm used) on Al plate. Fig. 2(a) prints "Vcr = 705 ± 14 m/s"; the text
does not define the ± 14. Bounds blank, mid 705, `velocity uncertainty +-14 m/s` in notes with that caveat.
The data pool this study with Ref. 21 (Hassani-Gangaraj 2018, Scripta Mater. 145), the source of row P18-Al30.

### Mohanty 2022
LIPIT, Al6061 particles (UTRC, annealed 230 °C 1 h, 15–25 µm) on Al6061 with native oxide, +10 nm and +20 nm
ALD alumina. No rebound/bonding window is printed. Table 1 gives v2, "the onset velocity of bonding", the centre
of a sigmoid in the fit Eq. 2: 841 ± 22, 873 ± 7, 871 ± 28 m/s; the ± are fit errors. Written as mid only, with that
definition; not comparable to equal-count windows without care. The native-oxide data are reproduced from Xie et
al. 2017 (Sci. Rep. 7, 5073; not in `vcr_lipit.csv`). No radius: Fig. 3 (rebound crater, 617 m/s) shows tensile
oxide fracture at the centre and buckling near the perimeter; Fig. 4c a bonded particle with considerable gaps.
No held-out paper cited.

### He 2022
LIPIT, W-Cu core-shell (15 and 30 wt% Cu), W and Cu particles on Cu. Windows for W-Cu15 (552–558) and W-Cu30
(583–642) are new. The Cu/Cu window (560–590) and the W/Cu "no window" come from the authors' earlier work (refs
[8, 10]); [10] is Hassani 2020, so C-He2022-c3 duplicates H20-10 and is not independent. Velocity uncertainty is not
stated. Fig. 4d shows a central gap in a bonded Cu/Cu particle with no radius printed.

## Not obtained: needed from Peter (or skip)

Also received but not on the list: `pnas.202424355.pdf` (PNAS 2025, "Microparticle impact-induced bond strength
in metals peaks with velocity"; title read from PDF metadata only, not opened). It is not one of the 8 or the 5.

- Sugihara 2021 (JSME, Japanese). If it arrives later, the screen continues on this branch.
