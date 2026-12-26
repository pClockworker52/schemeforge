# Cold spray: literature-blind hold-out set (frozen)

Frozen 2026-11-03 (DECISIONS "Cold-spray track: local first"). Built from titles, venues and DOIs (Crossref
metadata) only. No abstract or full text of a listed paper has been opened for this purpose. The commit of this
file is the timestamp.

## Purpose

All data in `data/vcr_lipit.csv` have been seen. These papers have not. Models and simulation setups are frozen
first, then these papers are read and scored. This is weaker than a new experiment (exposures below), but it is
out-of-sample evidence that can be produced locally.

## Rules

- **B1.** No listed paper is opened (abstract or full text) before the predictions for it are frozen and
  committed. Crossref metadata (title, venue, year, DOI) is allowed.
- **B2, two-step extraction.** Inputs and outputs sit in the same paper, so extraction is role-separated:
  - **Step 1:** someone other than the modeller (Peter, or an agent Peter approves that reports inputs only)
    extracts the inputs: materials, temper, oxide state, particle size, substrate preparation, temperatures,
    and any strength or property data. Measured critical velocities, restitution data and figures showing them
    are not passed on.
  - **Step 2:** predictions are frozen and committed.
  - **Step 3:** outputs are extracted into `data/vcr_lipit.csv` with prefix `B-` and scored.
- **B3.** Scoring follows the frozen rules of the retrospective test (P1, P2, Q, S1–S3, D1), with models and
  simulation setups as committed at step 2. A material that a model was calibrated on is flagged in-sample
  even when the condition is new.
- **B4.** Any value from a listed paper that reaches the modeller before step 2 is logged below, and the
  affected rows are reported separately.
- **B5.** The list is closed. Papers found later go to a new list with its own freeze date.
- **B6 (adopted 2026-11-04, DECISIONS "Blind test rule B6").** If a paper prints no window bounds and they cannot
  be digitized, the window is v_cr ± the paper's stated velocity uncertainty. If no uncertainty is stated, only
  sign- and rank-based verdicts are scored. B6 applies only to papers whose predictions are frozen after
  2026-11-04; B10 stays scored as in coldspray-results-b10.md.

## Hold-out papers (experimental, single-particle, metallic)

| # | Year | First author | Title (abridged) | Venue | DOI | Known exposure |
|---|---|---|---|---|---|---|
| B01 | 2024 | Lucas | Microstructure effects on high velocity microparticle impacts of copper | Acta Mater. 280 | 10.1016/j.actamat.2024.120329 | none |
| B02 | 2025 | Lucas | Single particle impact study on substrate strength and ductility | Int. J. Mech. Sci. 303 | 10.1016/j.ijmecsci.2025.110676 | Panova2026b quotes "half-hard Cu v_cr 539–588 m/s" from B02, B03 and HG2018b together |
| B03 | 2021 | Tiamiyu | Site-specific study of jetting, bonding and local deformation | Acta Mater. 202 | 10.1016/j.actamat.2020.10.057 | as B02 |
| B04 | 2022 | Lienhard | Tin and zinc microparticle impacts above the critical adhesion velocity | Surf. Coat. Technol. 432 | 10.1016/j.surfcoat.2021.128053 | Sn and Zn v_cr already in the table from other papers |
| B05 | 2022 | Chen | Additional hindrances to metallurgical bonding from impurities | Surf. Coat. Technol. | 10.1016/j.surfcoat.2022.128114 | none |
| B06 | 2026 | Wu | Mechanisms of oxide layer fracture during microparticle impact bonding | Scripta Mater. | 10.1016/j.scriptamat.2026.117444 | none |
| B07 | 2025 | Liu | Impact bonding between titanium particle and substrate | Surf. Interfaces | 10.1016/j.surfin.2025.107537 | none (may be simulation only) |
| B08 | 2026 | Chen | Substrate surface roughness and single-particle impact, bonding and critical velocity | Results Surf. Interfaces | 10.1016/j.rsurfi.2026.100939 | none |
| B09 | 2025 | Ağır | Single-particle impact of Ti6Al4V and Ti-5553 in cold spray | J. Therm. Spray Technol. | 10.1007/s11666-025-02063-8 | none (may be wipe tests, i.e. process quantity) |
| B10 | 2025 | Na | Single particle impact explorations on powder heat treatments | J. Mater. Res. Technol. 36 | (title via Schuh2026; DOI to fetch) | none |
| B11 | 2019 | Imbriglio | Adhesion strength of titanium particles to alumina substrates | Surf. Coat. Technol. 361 | 10.1016/j.surfcoat.2019.01.071 | a web-search summary gave ~580 m/s (Ti on alumina) |
| B12 | 2020 | Tiamiyu | Particle flattening during cold spray: single particle impact tests | Surf. Coat. Technol. | 10.1016/j.surfcoat.2020.126386 | none |
| B13 | 2024 | (OSTI 2377827) | Surface oxide and impact ratio dictate interfacial adhesion of cold spray bulk metallic glass single particles | Surf. Coat. Technol. | 10.1016/j.surfcoat.2024.131057 | none; amorphous, so a domain-claim test |
| B14 | 2020 | Lienhard | Surface oxide and hydroxide effects on aluminum microparticle impact bonding | Acta Mater. 197 | 10.1016/j.actamat.2020.07.011 | relative effect seen (+14 % at 95 % RH) via Veysset2021; absolute values not seen |
| B15 | 2025 | Khan | Eutectic melting of alloy microparticles upon low velocity impact | Scripta Mater. 265 | 10.1016/j.scriptamat.2025.116763 | none (may contain no v_cr) |
| B16 | 2024 | Kajihara | Velocity measurement method for a microparticle projectile and high-speed impact testing | Acta Mater. | 10.1016/j.actamat.2023.119467 | none (may contain no v_cr) |

Excluded as already exposed: Tang2025 (Al v_cr 800 m/s seen in the abstract), Panova2024 (Cu 540 m/s quoted in
Panova2026b), HG2018b (values quoted in three papers read).

## Model and simulation papers, unread (zoo candidates)

Read only after the blind scoring, because they may quote measured values: Palodhi 2020 (J. Therm. Spray
Technol., v_cr vs material properties, 10.1007/s11666-020-01105-7); Wiehler 2024 (J. Therm. Spray Technol.,
calibration of the critical velocity description, 10.1007/s11666-024-01892-3); Moonga 2024 (engrXiv, interfacial
energy at v_cr, 10.31224/3491); Hirmand 2024 (J. Therm. Spray Technol., particle-based bonding model,
10.1007/s11666-024-01803-6); Suresh 2020 (Acta Mater., mesoscale jet initiation, 10.1016/j.actamat.2019.10.039);
Zhang 2025 (J. Therm. Spray Technol., peridynamic v_cr and spray-angle window, 10.1007/s11666-025-02097-y); Sandhu
2026 (preprint, simulation of rebound, flattening and penetration regimes, 10.21203/rs.3.rs-8930301/v1).

## Access (to be checked at step 1, by the extractor)

Schuh-group papers often have accepted manuscripts on OSTI. J. Mater. Res. Technol. and Results in Surfaces and
Interfaces are open access. The rest via Peter.

## B4 exposure log

| Date | Paper | What reached the modeller | Route | Consequence |
|---|---|---|---|---|
| 2026-11-05 | B14 (Lienhard 2020) | Model form only, second-hand: an additive oxide barrier term scaling with t_ox/d_p, separated from a baseline bonding velocity. No values. | External literature search (docs/research/coldspray-literature-interface.md, Q2.3 and Q5) | B14 predictions are reported as exposed (as already required for its known +14 % relative effect). CS-10's oxide term is probably a variant of this form. |
| 2026-11-05 | B03, B05, B11 | Titles in search sidebars; for B11 a snippet value that the searcher suppressed | Same | None (nothing reached the modeller beyond metadata). |
| 2026-11-05 | Not on the list (Bae 2008, King 2010, Panova & Schuh 2024, Tang 2025, Rahmati 2021, Tiamiyu 2022) | Bonded-area pattern (bonded ring, unbonded centre); Tiamiyu 2022's conclusion on oxide delamination below v_cr | Same | CS-12 test T1 is exposed and cannot be scored blind. Not a B4 matter for the blind list itself. |
| 2026-11-05 | B14 (Lienhard 2020) | As printed in Na2025 (unblinded B10): jet model of Eq. 5 (rule of mixtures), jet thickness about 100 nm "measured" in B14, oxide strength 870 MPa, and the statement that thicker oxides raise v_cr "even with changes as small as a few nanometers". No values of v_cr. | Na2025 full text (coldspray-reading-na2025.md) | Direction already known (+14 %, Veysset2021). Corrects the earlier second-hand form ("t_ox/d_p"): Lienhard's oxide term is t₀/t with t the jet thickness. B14 predictions stay reported as exposed. |
| 2026-11-07 | B03, B12 (and B05) | Step-1 inputs (WSL B task b5, merged b6d21c6). No outcome. **Possible exposure through shared material:** B03, B05 and B12-c1 use Alfa Aesar ~10 µm Cu on OnlineMetals 3.175 mm Cu plates, as HG2018b did (rows P18, read 2026-11-07). B12-c2 uses Valimet Al on OnlineMetals Al, and its Al impacts are "LIPIT data from the authors' earlier refs. [27,31]", possibly HG2018b itself. The Panova2026b quote "half-hard Cu 539–588" (B02, B03, HG2018b together) was already logged. | input extraction | Report B03 and B12 separately as possibly exposed and in-sample (Cu and Al are Z6 calibration materials). Before freezing, WSL B is asked to identify refs. [27,31] of B12 by citation only. |
| 2026-11-08 | Panova & Schuh 2024 (Acta Mater. 276, 120105; thesis ch. 2) | **Released by Peter**, taken off the blind-list-2 candidates. Already partly exposed (Cu 540 m/s via Panova2026b; the bonded-ring pattern via the literature search). The thesis screen found no oxide-thickness series in it. | decision in chat | Its own values may be read (WSL B task b7). Values it shows from pending blind papers stay excluded (B03 on thesis pp. 56–57). Tiamiyu 2022 remains a blind-list-2 candidate. |
| 2026-11-08 | B12, B03 | Provenance, citations only (WSL B task b6, merged). **B12-c2 (Al) reuses impacts from HG2018b and HG2019b**, both read: exposed. B12-c1 (Cu) is stated as newly launched, but B03 reproduces B12 data and has the same first author and suppliers, so B03 and B12-c1 are probably not independent. B03 cites HG2018b only for method and comparison. | WSL B b6 | B12-c2 is not a blind test; if scored at all, report it as exposed. B03 and B12-c1 are scored as one partly exposed Cu result, not as two. |

- **B4 log, 2026-12-22:** Astra's answer to the bond brief (scout/astra-2026-12-22.md) cites the held-out Tiamiyu 2022 and
  states its qualitative conclusion (cracking without successful bonding). No value, no figure; the link was not opened. The
  conclusion was already exposed on 2026-11-05. It stays held out; its rows are reported separately, as before.

## Closure of B03, B05 and B12 without a pre-registration (Peter, 2026-11-08)

No frozen model or hunch can be discriminated on these papers, so no predictions are frozen for them:
- **B03:** one Cu-on-Cu condition, no oxide data, no powder strength, plate temper not stated. Only Z6 (Cu is
  in-sample) and the baseline could run, and the likely range is already known from seen sources (HG2018b 539–568,
  Panova 2024 540, the joint "539–588" quote).
- **B05:** no single-impact v_cr.
- **B12:** B12-c1 (Cu) is probably not independent of B03; B12-c2 (Al) reuses HG2018b and HG2019b impacts (exposed).

Their outcomes are extracted into `data/vcr_lipit.csv` for completeness (WSL B task b8), labelled **exposed**, with
no verdicts. For the end point of the single-impact phase (DECISIONS 2026-11-07), they count as done. Remaining:
B06, B07 and B16 (closed access, with Alex).

**Merged 2026-11-11** (d67f72c, leak-scanned clean): rows B-B03-c1 (588–590 m/s as printed, Cu, D = 12 µm), B-B12-c1 and
B-B12-c2 (no v_cr printed), all labelled exposed, no verdicts.

## Calibration split (2026-12-01, DECISIONS "Unblind the data needed to calibrate free parameters" and "Held-out split")

Correction to the "Remaining: B06, B07 and B16" line above: list 1 is spent (B06 scored 2026-11-17; B07 and B16
report no v_cr, `blind_inputs.csv`).

The 13 blind-list-2 candidates with N_v yes or half are split by `scripts/calibration_split.py` (rank by sha256 of the
DOI; first third held out), committed before any of them is opened:
[data/calibration_split_2026-12-01.csv](data/calibration_split_2026-12-01.csv). 8 calibration, 5 held out.

- **Calibration sources:** B1 is waived. They may be opened and extracted. Every extracted value is labelled
  `calibration`, with the parameter it calibrates when used.
- **Held-out sources:** B1–B6 apply in full. Nobody opens them (abstract or full text) until a hunch's prediction
  for them is frozen and committed; then they are opened once, as the test. Search snippets showing them are
  suppressed and logged under B4.
- Known risk: all five held-out titles are "half" (v_cr plausible, not named), so the test set may hold few or no
  usable windows. That is only known after opening.
- **Held-out source already partly exposed (noted 2026-12-02):** Tiamiyu 2022 (held out, rank 4). Its conclusion
  (oxide delamination below v_cr) reached the record on 2026-11-05 through the external literature answer
  (coldspray-literature-interface.md exposure header, B4). No value from it was seen. It stays held out; any of its
  rows is reported separately (B4).

## Ring-radius split (2026-12-02)

`scripts/ring_split.py` splits the 36 ring candidates of b15 part B (`data/ring_candidates.csv`; 4 yes, 32 half) by
DOI hash within each stratum, a third held out: [data/ring_split_2026-12-02.csv](data/ring_split_2026-12-02.csv),
13 held out, 23 calibration. Committed before any is opened. Same rules as the v_cr split.

**Hazard (WSL B, b15):** `coldspray-papers/notlisted_Tiamiyu_oxide-delamination_OSTI1976871.pdf` is the held-out
Tiamiyu 2022 under a wrong name. Not opened. Renamed 2026-12-02 (Peter's request) to
`coldspray-papers/HELDOUT_Tiamiyu_oxide-delamination_OSTI1976871.pdf`.
- **B4 log, 2026-12-02 (b16):** Imbriglio 2018 (calibration) cites three held-out ring candidates, Vidaller 2015,
  Drehmann 2013/14 and Kumar 2016. Their qualitative conclusions (ASI linked to adhesion; interface gapping of single
  splats and the role of roughness and porosity; bond strength against roughness) reached WSL B and, through its
  note, the modeller. No value or figure. They stay held out; their rows are reported separately.
