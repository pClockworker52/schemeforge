# Tasks for WSL B (extraction)

Procedure: [../coldspray-procedure.md](../coldspray-procedure.md). Pull `claude/exciting-fermi-qy077p`, do the
newest open task, push to the branch named in the task. Write only the files the task names. Blind rules
(coldspray-blind-literature.md) bind you as before.

## Task 2026-12-06-b23 (closed: merged 2026-12-06, 29 yes/half, split 10 held out / 19 calibration, switch_split_2026-12-06.csv): title-only search for formation-vs-survival and interface-switch evidence

**Basis:** scout round 2, synthesis [../scout/synthesis-2026-12-06.md](../scout/synthesis-2026-12-06.md) §4 item 2.
Branch `coldspray/switch-search` from `claude/exciting-fermi-qy077p`. **Opens nothing**: titles and venue metadata
only, as b13, b15 part B, b19 and b20.
**Purpose:** find out whether data exist that separate bond formation from bond survival (A_ever(V)) and that show
when the interface film gives way. Calibration thirds are screened by method later; held-out thirds stay closed for
any later test of a switch-type capture rule.

1. Crossref (or similar) title and venue search, 2000–2026, single-particle or single-splat impacts of metals (cold
   spray, LIPIT, micro-ballistic, gas-gun), one `target` per hit:
   - **T-ever:** interfaces of particles that **rebounded or were detached**: the particle underside and the crater or
     substrate imaged as a pair, material transferred between them, torn or fractured metallic ligaments, adhesion
     marks in craters below the critical velocity;
   - **T-switch:** the state of the interface film across impact velocity on single impacts: oxide fragmentation,
     extrusion or retention at the interface (TEM, FIB cross-sections), or the onset of material jetting observed
     during or after impact (high-speed imaging, rim morphology) against velocity;
   - **T-flat:** final contact, footprint or crater radius against impact velocity for single particles, with particle
     size stated (listed for completeness; Peter closed the flattening route with model spec 1, so these are
     recorded and split, not extracted).
2. Drop every DOI and title already in `docs/research/data/sources.csv` (any role, held-out included) inside the script
   before anything is printed, as b19 and b20.
3. Write `docs/research/data/switch_candidates.csv`: title, first author, year, venue, DOI, `target`, `likely`
   (yes / half / no, from the title only), one-line reason, `seen_values`.
4. Add the yes/half rows to `sources.csv` with role `blind_list_switch_candidate`, `open_status = closed_held_out`,
   until the modeller's split is committed.
5. **Push and stop.** The modeller leak-scans against every held-out list and splits yes/half by DOI hash per target
   (a third held out, pattern `scripts/param_split.py`) before any is opened.

Commit only those files. **Do not merge.**

## Task 2026-12-05-b22 (closed: merged 2026-12-06, 200 shots): extract measured rebound e(V) for the rebound-law check

**Basis:** DECISIONS 2026-12-05 ("Thornton judged; predictions committed"). Spec
[../e0-law-check-2026-12-05.md](../e0-law-check-2026-12-05.md), frozen, amendment 1. The predictions are already
committed (`data/e0_law_predictions_2026-12-05.csv`); **do not open that file or `scripts/e0_law_predict.py`**
until your rows are pushed. Branch
`coldspray/e0-extract` from `claude/exciting-fermi-qy077p`.

1. Sources: HG2018b (Scripta Mater. 145 (2018) 9; may_open) and HG2018a (Acta Mater. 158 (2018) 430, read as arXiv
   1612.08081; may_open). Matched pairs Al–Al (all sizes), Cu–Cu, Ni–Ni; Zn–Zn as reported.
2. Every rebound point (impact speed V, rebound speed or e = V_r / V) for those pairs, from tables if printed, else
   digitised from figures. For digitised points: tool, axis calibration points, and an estimated read-off uncertainty
   per axis. One row per point: source_key, figure/table, pair, particle size, V_mps, e, how obtained, uncertainty.
   Bonded impacts (e = 0 or marked as adhered) are rows with `bonded = 1`.
3. If both papers show the same shots, take each shot once (state which source) and say how duplicates were matched.
4. Write `docs/research/data/e0_law_observed_2026-12-05.csv`; set `read_in_tasks` = b22 and `rows_derived` in
   `sources.csv`. Push and stop. **Do not merge. Do not compare with any prediction.**

## Task 2026-12-04-b21 (closed: merged 2026-12-04, 12 of 20 screened, 8 not obtained): method screening of the b20 calibration papers

**Basis:** DECISIONS 2026-12-04 ("In-solver bonding parked; reduced-order model next"); draft
[../rom-draft-2026-12-04.md](../rom-draft-2026-12-04.md) §4. Branch `coldspray/param-screen` from
`claude/exciting-fermi-qy077p`. Only the 20 rows with role `calibration_param` in `docs/research/data/sources.csv`
(list: `docs/research/data/param_split_2026-12-03.csv`, role calibration / calibration_exposed). **Held-out rows
(`held_out_param`) stay closed.**

1. For each calibration paper Peter has supplied: read abstract, methods, figure and table captions only. Papers not
   supplied are listed with `local_file = none` and `usable = not obtained`.
2. Write `docs/research/data/param_screen.csv`: source_key, target, material pair, particle size, speed range, oxide
   state, what is measured (G_c with crack growth / e(V) below v_cr / single-splat map / other), method, whether
   numbers are in tables or only in figures, `usable` (yes / half / no) with a one-line reason.
3. **Extract no measured value** (not even in the reason column). Note in `sources.csv` `read_in_tasks` = b21 for each
   paper screened; `local_file` and sha256 as usual.
4. Push and stop. **Do not merge.**

## Task 2026-11-05-b1: Na et al. 2025 (B10), Eq. 6 (closed: done in the cloud session from Peter's PDF, docs/research/coldspray-reading-na2025.md)

B10 is unblinded and scored, so the full text may be read. From your PDF (sha256 a4cdccfe...), extract:
1. Eq. 6 (the combined strength + oxide model) **exactly as printed**, with every symbol defined as in the paper;
2. its fitted constant(s), with how and on which data they were fitted;
3. the reference(s) it builds on (the Lienhard rule of mixtures), as citations only. Do **not** report anything from
   B14 (Lienhard 2020) beyond what Na et al. print about its model form.

Write `docs/research/data/na2025_eq6.md` on branch `coldspray/b10-eq6` and push.

## Task 2026-11-07-b2: step 3, outcomes of B02 and B14 (closed: add80b8, scored)

Predictions are frozen: commit 27e7eea (`docs/research/coldspray-preregistration-b02-b14.md`,
`docs/research/data/predictions_b02_b14.csv`) and the CS-16 addendum in the commit that adds this task
(`docs/research/data/predictions_b02_cs16.csv`). Do not edit those files or any code.

Use the step-3 prompt (`docs/research/coldspray-extraction-prompt-step3.md`) with these changes:
- **Papers and rows:** B02 conditions c1, c2 → ids `B-B02-c1`, `B-B02-c2`; B14 conditions c1 … c8 → ids
  `B-B14-c1` … `B-B14-c8`, matching `blind_inputs.csv`.
- **Source:** the same thesis chapters you used in step 1 (Lucas 2025 ch. 4 for B02; Lienhard 2022 ch. 2 for B14).
  Say in `read_from` which table, figure or page.
- **Window:** v_cr_low / v_cr_high / v_cr_mid exactly as printed, and `vcr_definition` exactly as the source defines
  it. If no bounds are printed, leave them blank and write the stated velocity uncertainty in `notes` in exactly
  this form: `velocity uncertainty +-X m/s` or `velocity uncertainty +-X %` (rule B6; the scoring script reads it). If
  values exist only in a figure, digitize them and say so (`digitized (+-x m/s)`).
- **Notes:** the items withheld in step 1. For B02: Table 2 of ch. 4 (failure strain, bulk sound speed, bulk
  modulus). For B14: the treatment table (thesis Table 2.1). Also anything the source says about why the
  conditions differ.
- **Interface observations** (oxide fracture, fragments, bonded-area maps) may now be recorded in `notes`. They are
  outcomes, and these papers are frozen.

Commit only `docs/research/data/vcr_lipit.csv` on a new branch `coldspray/b02-b14-outcomes` from
`claude/exciting-fermi-qy077p`, push, and stop. **Do not merge into `claude/exciting-fermi-qy077p`;** the modeller
merges after the scoring script is committed.

## Task 2026-11-07-b3: Panova PhD thesis (MIT DMSE 2026): screen, then the Panova2026a chapter

**Source:** Peter's PDF `C:\Users\peter\schemeforge\panova-vpanova-phd-dmse-2026-thesis Veera Panova.pdf` (in WSL:
`/mnt/c/Users/peter/schemeforge/`). Do not commit the PDF. Report its sha256.

**Why you and not the modeller:** the thesis probably contains the two Panova & Schuh 2024 papers (candidates for a
blind list 2) and quotes pending blind papers in its review. The modeller wants only Panova2026a (Panova & Schuh,
Materialia 46 (2026) 102742, doi:10.1016/j.mtla.2026.102742: two-particle Cu stacks, bonded fraction of the
particle–particle interface by FIB tomography). Rules B1–B6 bind you as before. Pending blind papers (predictions not
frozen): **B03, B05, B06, B07, B12, B16** (coldspray-blind-literature.md).

### Part 1: screen (yes/no only, no values)

Write `docs/research/data/panova_thesis_screen.md` with:
1. Title, author, year, degree, page count, sha256.
2. Chapter list. For each chapter, the publication it corresponds to (citation only), or "none".
3. For each of **B03, B05, B06, B07, B12, B16:** is it cited (yes/no)? Does the thesis reproduce a numeric value
   from it (critical velocity, window, oxide thickness, bonded fraction)? Answer yes/no, with page numbers but
   **without the value**.
4. For each **Panova & Schuh 2024** paper: is it a chapter (yes/no, which)? Does it contain (a) critical velocities
   on oxide layers of different thickness but the same oxide type, or (b) bonded-area or interface maps against
   impact velocity? Answer yes/no only. Do not report anything else from these chapters.
5. **Panova2026a:** which chapter, and do its pages reproduce values from the pending blind papers (yes/no, pages)?
   **Panova2026b:** which chapter (already seen, so no restriction).

Commit part 1 on its own.

### Part 2: the Panova2026a chapter (only if part 1, item 5 allows it)

If the chapter quotes values from pending blind papers, cut those passages (note page and paragraph, not content) and
extract the rest. If you cannot separate them, stop after part 1 and say why.

Write `docs/research/data/panova2026a_stacks.md` with:
- **Set-up:** powder (material, temper, size and spread, oxide state if stated), substrate, how the stacks were
  made (first particle on the substrate, second on the first; lateral offset), LIPIT details, velocity uncertainty.
- **What was measured and how:** FIB tomography, slice spacing, how "bonded" is defined, how the bonded fraction is
  computed, and its stated uncertainty.
- **Results:** for each specimen, impact velocities of particle 1 and particle 2, sizes, and the bonded fractions of
  the substrate–particle and particle–particle interfaces. Use the printed tables. If values exist only in figures,
  digitize them and say so (`digitized (+-x)`, with axis calibration).
- **The authors' interpretation**, in two or three sentences, labelled as theirs.
- **Supplementary or thesis-only material** (data not in the journal paper), flagged as such.

Exclude: anything from the Panova & Schuh 2024 chapters; values from pending blind papers.

### Delivery

Branch `coldspray/panova-thesis` from `claude/exciting-fermi-qy077p`. Commit only the two files above (part 1, then
part 2), push, and stop. **Do not merge;** the modeller leak-scans and merges.

## Standing rule for fetching papers (from 2026-11-07)

You may fetch papers yourself, but only from legitimate open copies, in this order: MIT DSpace (search by title),
OSTI, arXiv, an author or institutional page, then the publisher's free-to-read version (in a browser if scripted
downloads are blocked). Nothing paywalled, and no shadow libraries. For each PDF, record the URL, the version
(accepted manuscript or published; values can differ) and its sha256 in your result file. Never commit a PDF. List
anything you could not obtain, so Peter can ask for it.

## Task 2026-11-07-b4: powder properties from three theses

**Why:** no LIPIT powder in the repository has a measured failure strain or hardening exponent, and only three row
groups have any strength value for the impacted powder (inventory: `docs/research/data/README.md`, "Particle-property
gap inventory"). Z7 (spall law) and the strength terms of CS-10 and Z18 need them.

**Sources** (you used the first and third before; the second is Peter's copy, sha256 `5a809e42…0538b00`):
1. Lucas PhD thesis (MIT, 2025): ch. 3 (Cu-on-sapphire impacts, the 383 ± 65 MPa dynamic yield strength of the
   19 µm Alfa Aesar Cu powder) and ch. 4 Table 2 (Y_d, C₀, B, failure strain ε_c per material). **Key question: does
   Table 2, or any part of ch. 3–4, give a failure strain, hardening exponent or stress–strain curve for the
   powder itself**, not only for the soft and hard plates?
2. Panova PhD thesis (MIT, 2026): ch. 3 and 4 (Cu-on-Cu impacts, 15–38 µm Alfa Aesar Cu). **Do not read pp. 56–57 or
   p. 146** (values from the pending blind paper B03).
3. Lienhard PhD thesis (MIT, 2022): the Al powders of ch. 2 (B14) and the Sn and Zn powders of B04.

**Report, per powder** (manufacturer, nominal and measured size, which chapter or paper uses it):
- hardness (method, load);
- dynamic yield strength Y_d, and how it was obtained (CoR fit, sapphire impacts, other);
- static or tensile strength, and how (micro-compression, nanoindentation, bulk handbook);
- failure strain, hardening exponent n, or a stress–strain curve (if only a figure: digitize it, with axis
  calibration and reading error);
- grain size and temper, if stated.

Do the same for the substrates where a thesis gives a failure strain or n.

**Do not report:** critical velocities; bonding or rebound outcomes; and any value attributed to a pending blind
paper (B03, B05, B06, B07, B12, B16). For those, give the citation and page only, flagged `pending blind paper`.

**Write** `docs/research/data/powder_properties_theses.md` on a new branch `coldspray/powder-properties` from
`claude/exciting-fermi-qy077p`. Commit only that file, push, and stop. **Do not merge.**

## Task 2026-11-07-b5: step 1 for B03, B05 and B12 (fetch them yourself)

**Why:** Alex has not sent the PDFs yet. OpenAlex lists these three as free to read on the publisher's site
("bronze"); B06, B07 and B16 are closed and still need Alex.

| Id | Paper | DOI |
|---|---|---|
| B03 | Tiamiyu 2021, site-specific study of jetting, bonding and local deformation, Acta Mater. 202 | 10.1016/j.actamat.2020.10.057 |
| B05 | Chen 2022, additional hindrances to metallurgical bonding from impurities, Surf. Coat. Technol. | 10.1016/j.surfcoat.2022.128114 |
| B12 | Tiamiyu 2020, particle flattening during cold spray: single particle impact tests, Surf. Coat. Technol. | 10.1016/j.surfcoat.2020.126386 |

1. **Fetch** under the standing rule above. Your earlier scripted attempt was blocked by the publisher, so try MIT
   DSpace first (B03 and B12 are MIT papers), then the publisher's page in a browser. If a paper cannot be
   obtained, leave its `-pending` row and write why in `access`.
2. **Step 1** exactly as `docs/research/coldspray-extraction-prompt.md` says: inputs only, nothing that reveals or
   hints at an outcome. Replace the rows `B03-pending`, `B05-pending` and `B12-pending` in
   `docs/research/data/blind_inputs.csv` with one row per condition (`B03-c1`, …).
3. Under the access column, give the URL, version and sha256 of the PDF you used.

Commit only `docs/research/data/blind_inputs.csv` on a new branch `coldspray/blind-inputs-b03-b05-b12` from
`claude/exciting-fermi-qy077p`, push, and stop. **Do not merge;** the modeller leak-scans and merges.

Order: do b5 first (it unblocks the blind test), then b4.

## Task 2026-11-08-b6: where do the B03 and B12 data come from? (citations only)

**Why:** B03 and B12 use the same suppliers as HG2018b (Alfa Aesar ~10 µm Cu, Valimet Al, OnlineMetals 3.175 mm
plates), which the modeller has read (rows P18). B12-c2 says its Al impacts are "LIPIT data from the authors' earlier
refs. [27,31]". If those impacts are HG2018b's, their v_cr is already seen, and B12-c2 is exposed. This must be
settled before predictions are frozen (B4 exposure log, entry of 2026-11-07).

From the PDFs you used in task b5 (sha256 in `blind_inputs.csv`), report **citations and yes/no answers only, no
values**:
1. **B12 refs. [27] and [31]:** full citations (authors, year, journal, volume, pages, DOI).
2. **B12, Cu and Al separately:** does the paper say its impacts are new, reused from earlier work, or both? Quote
   the sentence (it must not contain a velocity or an outcome; if it does, paraphrase without them) and give the
   page.
3. **B03:** the same question. Are its Cu impacts new, or taken from earlier work (which refs)?
4. **B03 and B12:** does either paper cite HG2018b (Hassani-Gangaraj et al., Scripta Mater. 145 (2018) 9,
   doi:10.1016/j.scriptamat.2017.09.042) or HG2018a (Acta Mater. 158 (2018) 430)? Give the reference numbers, and say
   for what each is cited (method, data, comparison), without values.
5. **Powder and plate lots:** does either paper say its powder or plates are the same batch as in earlier work?

Write `docs/research/data/b03_b12_provenance.md` on a new branch `coldspray/b03-b12-provenance` from
`claude/exciting-fermi-qy077p`. Commit only that file, push, and stop. **Do not merge.**

## Task 2026-11-08-b7: Panova & Schuh 2024 (thesis ch. 2), released (do after b6)

**Why:** Peter released this paper on 2026-11-08 (B4 exposure log). It is no longer a blind-list-2 candidate, so
its own values may now be reported. It probably supplies the only powder strength for the Panova Cu powder (rows
PA-01…03 in `vcr_lipit.csv`).

**Source:** the Panova thesis, ch. 2 (pp. 41–72; Peter's copy, sha256 `5a809e42…0538b00`). If you can obtain the
journal paper (Acta Mater. 276 (2024) 120105, doi:10.1016/j.actamat.2024.120105) under the standing fetch rule, say
whether the two differ in any value you report.

**Still excluded:** values from pending blind papers. Thesis pp. 56–57 (Fig. 8a) plot B03 data against the thesis's
own data. Report only the thesis's own points, and only if they can be told apart from B03's without reading B03's
values; otherwise skip that figure and say so. Do not read p. 146.

**Report** in `docs/research/data/panova2024_ch2.md`:
1. **Powder and substrate:** supplier, size (nominal and as used), lot or temper if stated, preparation, hardness.
   Say whether the powder is the one used in ch. 3–6 and in Panova2026b.
2. **Dynamic yield strength of the powder** (the CoR fit): value, uncertainty, fit model and parameters, the data
   it was fitted to, and the velocity range.
3. **Critical velocity:** as printed, with its definition, bounds or uncertainty, and number of impacts. This is the
   value Panova2026b quotes.
4. **Bonded fraction against impact velocity:** per specimen, impact velocity, particle size and bonded fraction,
   with its uncertainty and its definition (as in your b3 extraction of ch. 5). Use tables where printed; else
   digitize, with axis calibration and reading error.
5. **Coefficient of restitution data**, if tabulated (velocity, CoR, size); do not digitize a CoR plot unless it is
   the only source for item 2.

Branch `coldspray/panova2024-ch2` from `claude/exciting-fermi-qy077p`. Commit only that file, push, and stop.
**Do not merge.**

## Task 2026-11-08-b8: outcomes of B03 and B12 for the data table (no scoring) (closed: merged d67f72c)

Peter closed B03, B05 and B12 without a pre-registration (coldspray-blind-literature.md, "Closure of B03, B05 and
B12"). Nothing is frozen against them, so their outcomes may be extracted now, for the data table only.

Use the step-3 prompt (`docs/research/coldspray-extraction-prompt-step3.md`) on the PDFs of task b5 (sha256 in
`blind_inputs.csv`), with these changes:
- **Rows:** `B-B03-c1`, `B-B12-c1` (Cu), `B-B12-c2` (Al). If a paper gives more than one critical velocity (sizes,
  definitions), one row each, with the condition in `notes`.
- **In `notes`, start with:** `exposed; no verdict (closed without pre-registration 2026-11-08)`. For B12-c2, add
  `impacts reused from HG2018b and HG2019b`; for B03 and B12-c1, add `probably shared impact sites (B03 reproduces
  B12 data)`.
- **Window, definition, uncertainty:** exactly as printed (rule B6 form if no bounds: `velocity uncertainty +-X %`).
- **Where B03 compares its Cu value with HG2018b or Sun 2020:** record the comparison as printed.
- B05 has no v_cr: no row.

Commit only `docs/research/data/vcr_lipit.csv` on a new branch `coldspray/b03-b12-outcomes` from
`claude/exciting-fermi-qy077p`, push, and stop. **Do not merge.**

## Task 2026-12-03-b20 (closed: merged 2026-12-03, 30 yes/half, split 10 held out / 20 calibration, param_split_2026-12-03.csv): title-only search for parameter-fixing observables (plan Step 2)

**Basis:** DECISIONS 2026-12-02 ("Scouts filed; plan after the scouts approved"); synthesis
[../scout/synthesis-2026-12-02.md](../scout/synthesis-2026-12-02.md) §4. Branch `coldspray/param-search` from
`claude/exciting-fermi-qy077p`. **Opens nothing**: titles and venue metadata only, as b13, b15 part B and b19.

1. Crossref (or similar) title and venue search, 2000–2026, one `target` per hit:
   - **T-L2:** single-splat or single-particle adhesion, pull-off or shear strength tests, ideally with a bonded-area
     or fracture-surface map of the same splat;
   - **T-Gc:** interfacial fracture toughness of cold-spray or impact-bonded metal interfaces with crack growth
     (microcantilever, wedge opening, peel, double cantilever);
   - **T-L7:** single-particle impacts across controlled oxide thickness or oxide state, with interface maps or
     rebound data;
   - **T-L8:** single-particle rebound coefficient or crater depth below the critical velocity (LIPIT,
     micro-ballistic);
   - **T-mark:** surface markers, grids or registered features across a single-particle interface (material
     transport);
   - **T-L1:** rebound coefficient against velocity across the critical velocity.
2. Drop every DOI and title already in `docs/research/data/sources.csv` (any role) inside the script before anything is
   printed, as b19.
3. Write `docs/research/data/param_candidates.csv`: title, first author, year, venue, DOI, `target`, `likely`
   (yes / half / no, from the title only), one-line reason, `seen_values`.
4. Add the yes/half rows to `sources.csv` with role `blind_list_param_candidate`, `open_status = closed_held_out`,
   until the modeller's split is committed.
5. **Push and stop.** The modeller leak-scans and splits yes/half by DOI hash per target (a third held out) before
   any is opened.

Commit only those files. **Do not merge.**

## Task 2026-12-02-b19 (closed: merged 2026-12-02, 29 candidates, split 4 held out / 6 calibration): title-only search for whole-interface ring sources (CS-20c option B)

**Basis:** CS-20c registered 2026-12-02 ([../coldspray-hunch-cs20c.md](../coldspray-hunch-cs20c.md)); options note
[../cs20c-options-2026-12-02.md](../cs20c-options-2026-12-02.md), option B. Branch `coldspray/ring-search-2` from
`claude/exciting-fermi-qy077p`. **Opens nothing**: titles and venue metadata only, as b13 and b15 part B.

1. Crossref (or similar) title and venue search, 2000–2026, for single-particle impacts (LIPIT, cold-spray splats, wipe
   tests) whose title points to a **whole-interface** view: 3D / serial FIB, tomography, lift-off, pull-off or adhesion
   tests of single splats, fracture surfaces of detached particles, bonded-area or interface maps.
2. Drop every DOI already in `docs/research/data/sources.csv` (any role) inside the script before anything is printed,
   so no held-out title is displayed again.
3. Write `docs/research/data/ring_candidates_2.csv`: title, first author, year, venue, DOI, `whole_interface_likely`
   (yes / half / no, from the title only), one-line reason, `seen_values`.
4. Add the yes/half rows to `sources.csv` with role `blind_list_ring2_candidate`, `open_status = closed_held_out`
   until the modeller's split is committed.
5. **Push and stop.** The modeller splits yes/half by DOI hash (a third held out, per stratum) and commits the split
   before any is opened.

Commit only those files. **Do not merge.**

## Task 2026-12-02-b18: one source index, `sources.csv` (closed: merged 2026-12-02, 170 sources; conflict 1 fixed)

**Why:** extracted data are spread over several tables (`vcr_lipit.csv`, `blind_inputs.csv`, `ring_radii_calibration.csv`,
`ring_radii_heldout.csv`, the two split files, `cs20b_screen.csv`) and many task notes. There is no single place that says,
for one paper: may it be opened, which local file is it, which tasks read it, and which rows came from it. Peter asked
for such an index (chat 2026-12-02). The source register in [../coldspray-data-and-zoo.md](../coldspray-data-and-zoo.md)
covers the early v_cr sources only.

**Branch:** `coldspray/sources-index` from `claude/exciting-fermi-qy077p` **after** b17 is merged (it is). Files:
`docs/research/data/sources.csv` and `docs/research/data/sources_note.md` only.

**Hard rules:**
- **No new reading.** Build the index only from what the repository already records (data tables, split files, task
  notes, reading notes, DECISIONS, coldspray-blind-literature.md, the register in coldspray-data-and-zoo.md). Do not open
  any PDF's content for this task.
- **Held-out sources stay closed:** the 5 held-out v_cr sources and the 7 never-opened held-out ring candidates are
  listed from repository metadata only (author, year, DOI, role). Do not hash, open or rename `coldspray-papers/HELDOUT_*`
  or the zip that may hold Reddy 2022; list them by file name only.
- Values are not copied into the index: it points to rows, it does not repeat them.

**`sources.csv`, one row per source (paper, thesis, report, preprint), columns:**
- `source_key`: the key already used in the tables where one exists (e.g. `Hassani2020`, `B03`, `C-Sun2020`), else
  `<FirstAuthor><Year>[a|b]`;
- `first_author`, `year`, `title`, `venue`, `doi`, `kind` (journal / proceedings / thesis / report / preprint / review);
- `role`: one or more of `blind_list1`, `blind_list2_candidate`, `calibration_vcr`, `held_out_vcr`, `calibration_ring`,
  `held_out_ring_opened` (screened in b17), `held_out_ring_closed` (never opened), `exposed`, `methods_reading`,
  `not_listed`;
- `open_status`: `may_open` / `closed_held_out` / `opened_as_test` (with the DECISIONS date that changed it);
- `local_file` (file name in `coldspray-papers/`, or "none"), `sha256` (as recorded in a note; leave blank if no note
  records it, do not compute it for held-out files), `version` (published / accepted manuscript / preprint / thesis
  stand-in for …);
- `read_in_tasks` (e.g. `b14;b16`), `notes_files` (paths of the notes that describe it);
- `rows_derived`: row ids or id prefixes in each table, `none` if read but nothing extracted, and why in one phrase;
- `stand_in_for` / `covered_by`: when one document is read in place of another (Ito 2016 thesis for Ito 2014/2015; Bae
  2013 thesis for Bae 2008; Drehmann 2017 thesis for Drehmann 2013/14);
- `logged_exposures`: dates of hard-rule (B4) log entries that mention this source.

**Also list:**
- files in `coldspray-papers/` that no note mentions, by file name only, with `role = not_listed`,
  `read_in_tasks = none`; no hashing or opening;
- sources requested but never obtained (b14, b16, b17), with `local_file = none`.

**`sources_note.md`:** how the index was built (which repo files were used), counts by role and open status, any
conflict found between notes (two sha256 values for one file, one key for two papers), and "how to keep it current":
each future WSL B task adds or updates its rows in the same commit as its data.

**Check before committing:** every `primary_source` value in `vcr_lipit.csv` and every source named in the ring tables'
`notes` resolves to exactly one `source_key`; list the unresolved ones in the note.

Commit only the two files, push, and stop. **Do not merge;** the modeller checks and merges.

## Task 2026-12-02-b17: CS-20b test — screen the 13 held-out ring candidates by method, then extract (closed at Peter's instruction: 6 of 13 screened, none passes C1–C3; merged; CS-20b not testable)

**Basis:** CS-20b registered and frozen 2026-12-02 ([../coldspray-hunch-cs20b.md](../coldspray-hunch-cs20b.md)); DECISIONS
2026-12-02. The prediction is frozen, so the 13 `held_out` rows of
[../data/ring_split_2026-12-02.csv](../data/ring_split_2026-12-02.csv) may now be opened, **in two steps**. Branch
`coldspray/cs20b-test` from `claude/exciting-fermi-qy077p`. Role: extraction only (B2); you do not compute q or judge.

**Still closed:** the 5 held-out v_cr sources (`calibration_split_2026-12-01.csv`), `coldspray-papers/HELDOUT_*`, and the
zip that may hold Reddy 2022.

### Step 1: method screen (methods section, figure captions and figure layout only; no values read)

For each of the 13 sources: access (file, sha256, or ask Peter). Then answer from the methods section and the figure
captions only:
- **C1:** is the whole particle–substrate interface mapped in 3D (serial sectioning, tomography, full lift-off map), or
  are at least two sections through the impact axis shown for the same particle? (yes / no / unclear)
- **C2:** microparticles with R about 5–15 µm (d about 10–30 µm), each with its own measured impact speed? (yes / no)
- **C3:** particle and substrate of the same material? (yes / no)
- **C4 (reported):** is each particle's own size printed? (yes / no)

Write `docs/research/data/cs20b_screen.csv` (rank, first_author, year, doi, access, sha256, C1, C2, C3, C4, reason per
criterion with page/figure) and **commit it before step 2**. If a value (a radius, a ratio, a bonded fraction)
reaches you while screening, log it in the note and do not pass it on.

### Step 2: extract (only sources with C1, C2, C3 all "yes")

For every particle with a visible unbonded centre: one row in `docs/research/data/ring_radii_heldout.csv` with exactly
the columns and conventions of `ring_radii_calibration.csv` after the b16 amendment (per-side columns; `one-sided` in
notes; ids `H-<author><year>-<n>`), `label = held_out_test`. Also rows for particles of passing sources whose centre
is **bonded** (no unbonded centre visible): record each side as `le` with `side_x_um` = the smallest distance you can
resolve in that figure (the reading error from the scale bar), and write "centre bonded" in notes. Never write 0.

For sources failing C1–C3: if they show an unbonded centre with R and V, extract them too into the same file with
`label = held_out_failing_C1C3` (reported separately by the hunch), after step 1 is committed.

### Note and commit

`docs/research/data/cs20b_note.md`: per source, access, screen answers, rows, anything logged. Commit only these
files, push, and stop. **Do not merge;** the modeller leak-checks and scores.

## Task 2026-12-02-b16 amendment (2026-12-02): per-side columns for every row

**Basis:** Peter, chat 2026-12-02 ("fix the rule and add the columns"); rule
[../ring-k-rule-2026-12-02.md](../ring-k-rule-2026-12-02.md) §1. Applies to **all rows** of
`ring_radii_calibration.csv`, the b14, b15 and b16 rows included, on the same branch `coldspray/ring-radii-2`.

Add these columns (keep all existing ones; `r_in_um` stays as written):
- `side_a_um`, `side_a_status`, `side_a_hi_um`, `rim_a_um`, `ratio_a`, and the same for side b.
- **Sides:** a and b are the two sides of the impact axis in a section (left/right as printed). For a 3D top-down map,
  side a = the equivalent-area radius, side b = `n/a`.
- **`side_x_status`:**
  - `observed`: bonding starts at `side_x_um` from the axis;
  - `ge`: unbonded out to the rim on that side; `side_x_um` = the rim distance (at least);
  - `le`: bonding starts no farther than `side_x_um` (at most; e.g. Li 2026's "before 0.47 of the arc", converted
    to a horizontal distance with the conversion stated in notes);
  - `interval`: between `side_x_um` and `side_x_hi_um` (e.g. Wu 2026);
  - `not_visible`: that side is not shown or cut off;
  - `n/a`.
- **`rim_x_um`:** contact half-width on that side, where visible.
- **`ratio_x`:** r / contact half-width when only that ratio is printed (Ito 2016 rows 4–6), with `side_x_um` blank.
- One-sided rows keep `one-sided` in `notes`.

Read the values from the figures already used. No new source; nothing fitted. Then continue the task as written.

## Task 2026-12-02-b16: ring radii from the 23 calibration candidates (closed at Peter's instruction with 17 rows; merged; leak scan clean)

**Basis:** DECISIONS 2026-12-02 ("Ring-radius candidates split before opening"); Peter, chat 2026-12-02: "yes, build
the task". Split: [../data/ring_split_2026-12-02.csv](../data/ring_split_2026-12-02.csv). Branch `coldspray/ring-radii-2`
from `claude/exciting-fermi-qy077p`.

**Hard rules:**
- Work only on the 23 rows with `role = calibration`. B1 is waived for these; label every value `calibration`.
- **The 13 `held_out` ring candidates and the 5 held-out v_cr sources stay closed:** no abstract, no full text, no
  title search. Do not open `coldspray-papers/HELDOUT_*` or the zip that may hold Reddy 2022. If a value from a
  held-out paper reaches you (snippet, citation, figure reproduced in another paper), log it in the note (paper, what,
  where) and do not pass it on.

For each of the 23 calibration rows:
1. **Access:** full text (or ask Peter); file and sha256. If unobtainable, say so and go on.
2. **Screen:** single-particle impact (LIPIT or cold-spray splat) with a sectioned, lifted-off or mapped interface
   showing an unbonded centre (yes / no)?
3. **Extract** every measurable particle into `docs/research/data/ring_radii_calibration.csv` with the b15 columns and
   conventions unchanged (ids `R-<author><year>-<n>`): R, V (per particle or nominal, say which), r_in (horizontal
   distance from the impact axis on the final interface; axis = deepest interface point unless marked; 3D maps:
   equivalent-area radius), r_out if visible, method, through_axis, the paper's "unbonded" criterion quoted,
   read_from, printed / digitized (scale bar, reading error), bonded. **Mark one-sided bonding** (unbonded from one
   rim through the axis) in `notes` with the words `one-sided`, as for R-Tiamiyu2021-1, -2.
4. Do not fit or judge anything.

**Note:** extend `docs/research/data/ring_radii_note.md` with a section "b16": per source, access, sha256, screen,
rows, what was not measurable and why, and anything logged under the hard rules.

Commit only those two files, push, and stop. **Do not merge;** the modeller leak-scans and merges.

## Task 2026-12-02-b15: ring radii, part A (extract from exposed sources) and part B (title-only search, stop before opening) (closed: part A 7 rows, Tang 2024 Scripta, Bae 2008, King 2010 give none; part B 36 candidates, split ring_split_2026-12-02.csv; merged)

**Basis:** DECISIONS 2026-12-01 ("Unblind the data needed to calibrate free parameters", "Held-out split") and
2026-12-02 ("Length-scale path closed"). Purpose: calibrate CS-20's k (r_in / R = k sin β_c,
coldspray-hunch-cs20.md) on measured inner radii of the bonded ring (the radius of the unbonded centre). Branch
`coldspray/ring-radii` from `claude/exciting-fermi-qy077p`.

**Hard rules:**
- The five held-out v_cr sources (`calibration_split_2026-12-01.csv`, role `held_out`) stay closed, as in b14. Do
  not open the zip in `coldspray-papers` that may hold Reddy 2022.
- Part B opens nothing: titles and venue metadata only, as in b13.

### Part A: extract r_in from sources already exposed (B1 does not apply; label `calibration`)

Sources: Panova & Schuh 2024 (Acta Mater. 276, 120105; released 2026-11-08), Tang et al. 2024 (Scripta Mater. 244)
and Tang, Ichikawa & Hassani 2025 (PNAS 122, e2424355122), Bae et al. 2008 (Acta Mater. 56, 4858), King et al. 2010
(J. Therm. Spray Technol. 19, 620), Li 2026 (already in `ring_radii_calibration.csv`, bound only), and any other
paper already read for this project that shows a sectioned or lifted-off single-particle interface (say which).
Ask Peter for any full text you lack.

For every particle with a measurable unbonded centre, one row in `docs/research/data/ring_radii_calibration.csv`
(extend the columns; keep the two Li 2026 rows):
- id `R-<author><year>-<n>`; particle, substrate, temper/oxide as printed;
- **R** (initial particle radius, or d/2 as printed), **V** (that particle's impact velocity; if only a nominal or
  mean velocity is given, say so);
- **r_in_um**: radius of the unbonded centre, measured from the impact axis, horizontal distance on the final
  interface. If only an arc length or a diameter is printed, give what is printed and convert in `notes`;
- **r_out_um** if visible (outer edge of the bonded ring or of the contact), else blank;
- **method**: TEM, FIB-SEM (serial / 3D), SEM section (etched or not), optical section, lift-off or fracture surface,
  micro-tensile map;
- **through_axis**: does the paper say the section passes through the impact axis (yes / no / not stated)? For 3D
  maps or lift-off surfaces write `n/a`;
- **r_in_definition**: the paper's criterion for "unbonded" (gap, retained oxide, no dimples, zero strength…), quoted;
- **read_from** (figure, panel, page) and `extraction`: printed / digitized (with the scale bar used and an estimated
  reading error in µm);
- `bonded`: did the particle stay bonded (yes / no / partly).

Do not judge or fit anything. Note per source in `docs/research/data/ring_radii_note.md`: access, sha256, what was
measurable, what was not and why.

### Part B: search for further ring-radius sources (metadata only), then STOP

1. Crossref (or similar) title and venue search, 2000–2026: single-particle impacts (cold spray splats, LIPIT) whose
   title points to the bonded interface, bonded area, interfacial microstructure, FIB/TEM of the interface, or
   adhesion maps. Skip the part A sources, the eight calibration and five held-out sources, and everything listed in
   coldspray-blind-literature.md.
2. Write `docs/research/data/ring_candidates.csv`: title, first author, year, venue, DOI, `r_in_likely` (yes / half /
   no, from the title only), one-line reason, `seen_values`.
3. **Push and stop.** The modeller splits the yes/half rows by DOI hash (as `calibration_split_2026-12-01.csv`) and
   commits the split before anyone opens one. A later task extracts the calibration part.

Commit only the files named here, push, and stop. **Do not merge;** the modeller leak-scans and merges.

## Task 2026-12-01-b14: calibration set, screen and extract (8 sources; closed: 7 of 8 screened, merged, leak scan clean; Sugihara 2021 not obtained)

**Basis:** DECISIONS 2026-12-01 ("Unblind the data needed to calibrate free parameters"; "Held-out split").
Split: [../data/calibration_split_2026-12-01.csv](../data/calibration_split_2026-12-01.csv). Branch
`coldspray/calibration-set` from `claude/exciting-fermi-qy077p`.

**Hard rule: the five `held_out` rows are not opened**, not even the abstract, and not searched for by title. If a
value from one of them reaches you (snippet, citation in another paper), log it (paper, what, where) in the note and
do not pass it on.

For each of the eight `calibration` rows:
1. **Access:** obtain the full text (or ask Peter); record the file and its sha256. If unobtainable, say so and go on.
2. **Screen:** does it report a measured critical or bonding velocity for single metallic particles (yes / no)?
   Does it report the inner radius of a bonded ring or an unbonded centre (yes / no)?
3. **Extract**, where yes:
   - v_cr windows into `docs/research/data/vcr_lipit.csv`, ids `C-<author><year>-c<n>`, `extraction = calibration`,
     all input columns as for the blind rows (materials, temper, oxide state, d_um, substrate, temperature), window
     exactly as printed (rule B6 for missing bounds), `read_from` with table, figure or page;
   - ring or unbonded-centre radii, with particle radius, V and materials, into a new
     `docs/research/data/ring_radii_calibration.csv` (columns: id, particle, substrate, d_um, V_mps, r_in_um,
     r_in_definition, read_from, notes).
4. **Note** `docs/research/data/calibration_set_note.md`: per source, access, screen answers, rows written, anything
   logged under the hard rule.

Commit only those files, push, and stop. **Do not merge;** the modeller leak-scans and merges.

## Task 2026-11-23-b13: metadata count for a blind list 2 (closed: merged; N_v 7, N_q 1.5, no list 2)

**Basis:** Peter, chat 2026-11-23; stop rule fixed in [../r1-status-2026-11-23.md](../r1-status-2026-11-23.md) §5.
Branch `coldspray/blind-list2-count`. The blind rules bind you as for list 1.

1. Search for single-particle impact papers (LIPIT or similar) from 2019–2026 that may report a measured critical
   or bonding velocity. Use titles and venue metadata only (Crossref or similar).
   - **Do not open any abstract or full text.**
   - Ignore or suppress any search snippet that shows numbers. If a value reaches you anyway, log it (paper, what was
     seen, where) and do not pass it on.
   - Skip list-1 papers (coldspray-blind-literature.md) and the excluded exposed ones (Tang2025, Panova2024,
     HG2018b).
2. Write `docs/research/data/blind_list2_candidates.csv` with columns: title, first author, year, venue, DOI, N_v
   (yes / half / no), N_q (yes / half / no), a one-line reason from the title only, and `seen_values` ("none" or the
   logged item).
3. Report the two counts N_v and N_q (halves included) at the top of a short note in the same commit. Do not judge
   the stop rule; the modeller applies it. Push and stop.

## Task 2026-11-17-b12: step 3, outcomes of B06 (closed: merged, scored; coldspray-results-b06.md)

Predictions are frozen: commit c484494 (`docs/research/coldspray-preregistration-b06.md`,
`docs/research/data/predictions_b06.csv`); the scorer `src/schemeforge/research/coldspray_blind_b06_score.py` is
committed before this task. Do not edit those files or any code.

Use the step-3 prompt (`docs/research/coldspray-extraction-prompt-step3.md`) with these changes:
- **Paper and rows:** B06 conditions c1, c2 → ids `B-B06-c1`, `B-B06-c2`, matching `blind_inputs.csv`.
- **Source:** the publisher version you used in step 1 (`coldspray-papers/B06_Wu_2026_published.pdf`, sha256
  188dadc3…b2b). Say in `read_from` which table, figure or page.
- **Window:** v_cr_low / v_cr_high / v_cr_mid exactly as printed, and `vcr_definition` exactly as the paper defines it.
  If no bounds are printed, leave them blank and write the stated velocity uncertainty in `notes` in exactly this
  form: `velocity uncertainty +-X m/s` or `velocity uncertainty +-X %` (rule B6; the scorer reads it). If values exist
  only in a figure, digitize them and say so (`digitized (+-x m/s)`).
- **Notes:** the items withheld in step 1: the particle diameters (and `d_um` itself), and anything the paper says
  about why the conditions differ.
- **Interface observations** (oxide fracture patterns, fragments, bonded-area or oxide-residue maps, where on the
  interface bonding occurs) may now be recorded in `notes`. They are outcomes, and the paper is frozen.
- **Ref. [31]** (Tang, Ichikawa, Hassani, Scripta Mater. 244, 2024): not needed; if you open it, blind-screen it first.

Commit only `docs/research/data/vcr_lipit.csv` on a new branch `coldspray/b06-outcomes` from
`claude/exciting-fermi-qy077p`, push, and stop. **Do not merge;** the modeller merges and scores.

## Task 2026-11-15-b11: boundary integration and patch tests in corrected particle methods (closed: merged 9d954b1)

**Why:** route review 2026-11-15 (DECISIONS, D5 step 1). The TLSPH face layer carries only 0.5–0.6 of the stress
under any point-loaded flat face (§22), and an external review claims that the literature proves strong-form
corrected particle methods fail the patch test at traction boundaries unless boundary integrals are evaluated over
surface cells. Neither independent reviewer could confirm "proves". The answer decides whether the deficit is a
known property of the method (then "rediscovery") and whether a known remedy exists. These are methods papers; none
is on the blind list. **Blind screen first:** check each source for numbers from B06, B07 or B16; if any appear,
note page and paragraph without the value, and leave them out.

**Papers** (standing fetch rule; record URL, version and sha256; never commit a PDF):

| # | Paper | Access |
|---|---|---|
| 1 | Chen, Wu, Yoon, You (2001), stabilized conforming nodal integration (SCNI), IJNME 50:435–466 | find an open copy |
| 2 | Chen, Hillman, Rüter (2013), variationally consistent integration (VCI), IJNME, doi:10.1002/nme.4512 | find an open copy |
| 3 | Hillman (2013), PhD dissertation, UCLA (eScholarship qt2s8848b6), the chapter on the patch test for collocation | open |
| 4 | Ganzenmüller (2015), TLSPH with hourglass control, Comput. Methods Appl. Mech. Eng.: what it says about boundaries | find an open copy |
| 5 | Up to three more found by a sweep for: Neumann / traction boundary conditions in kernel-corrected SPH or RKPM collocation; surface (boundary) integrals in corrected SPH; meshfree bodies with surface meshes or skins for contact | as found |
| 6 | Tang, J. (2021), MASc thesis, University of Waterloo (UWSpace 10012/17030), **full text** (moved here from b9) | open |

**For each paper, a section** in `docs/research/data/boundary_integration_reading.md`, with page references, stating
exactly what the text says and labelling your own reading as such:
1. Which formulation (Galerkin or collocation / strong form; kernel correction order) the result applies to.
2. What it shows at loaded boundaries: a patch-test failure, a proof, or a numerical observation; the size of the
   boundary error and how it scales with spacing.
3. The remedy (surface integrals, stabilised boundary cells, ghost particles, a corrected traction form) and what it
   requires from the code.
4. Whether it carries over to strong-form TLSPH with penalty contact applied to the outer layer, as the text says
   or as your reading (labelled).
5. For Tang 2021: what converges under refinement (bonded area, Y, p_n, shape), against what reference, and which
   length or regularisation it needs.

End with a short table: claim of the external review (inputs.md, input 2, point 4) against what the sources show.
Push to a new branch `coldspray/boundary-integration-reading` from `claude/exciting-fermi-qy077p` and stop; the
modeller leak-scans and merges.

## Task 2026-11-15-b10: step 1 for B06, B07 and B16 (closed: merged 5f7bf7d)

**Why:** Peter has filed the publisher versions in `coldspray-papers/` (your message of 2026-11-15, identified from
PDF metadata only). These are the last three blind papers. Their step 1 unblocks the end point of the single-impact
phase and, for B06, the decision on the T3 measurement request (CS-12 against CS-10).

| Id | File | sha256 (as you reported) |
|---|---|---|
| B06 | B06_Wu_2026_published.pdf (Scripta Mater. 283, 117444) | 188dadc36e0ee3a01f1cf45d4aaa61ad1e13da856f226af2405b8f7cccec8b2b |
| B07 | B07_Liu_2025_published.pdf (Surf. Interfaces 73, 107537) | 272e1e69d2e426fc7a1f0da5fa9adba3bceea58590eef85252e5c6e214ec4058 |
| B16 | B16_Kajihara_2024_published.pdf (Acta Mater. 262, 119467) | 351beb1c0bd89433f1d42ae670d4ea08deb9304af052be46ddb24506339f6d2d |

1. **Step 1 exactly as `docs/research/coldspray-extraction-prompt.md` says:** inputs only. Replace the rows
   `B06-pending`, `B07-pending` and `B16-pending` in `docs/research/data/blind_inputs.csv` with one row per condition.
   Re-hash each file first and give the hash in `access`.
2. **Extra care for B06 (oxide fracture).** The oxide state of each condition is an input: type, thickness,
   preparation. Do **not** pass on:
   - critical velocities, bonding or rebound outcomes;
   - descriptions of fracture patterns, bonded areas or oxide residue, and figures showing them;
   - the paper's conclusions or mechanisms.

   These are outcomes for CS-12 (T1, T3) and CS-10.
   - If B06 has a series of one oxide type over several thicknesses, write only that the inputs form such a series
     (types and thicknesses as inputs), nothing about the result.
3. **B07 and B16 may contain no v_cr** (the list says so). Then give one row with `measures_vcr = no` and nothing
   else, as the prompt says.
4. **B03 check (small; B03 is closed and exposed, so no blinding applies):** the list owner asks for it. Compare row
   B-B03-c1 in `data/vcr_lipit.csv` (588–590 m/s, from the accepted manuscript) with the published
   B03_Tiamiyu_2021_published.pdf (sha256 ab89767c…cb3). Report "same" or the published values, with page and
   figure, in a note on the same branch.
   - **Do not open B05 or B12** for this.

Commit only `docs/research/data/blind_inputs.csv` (and the B03 note) on a new branch
`coldspray/blind-inputs-b06-b07-b16` from `claude/exciting-fermi-qy077p`, push, and stop. **Do not merge;** the
modeller leak-scans and merges.

## Task 2026-11-13-b9: interface-bonding methods in cold spray, reading at F level (open)

**Status 2026-11-27:** the completion (2a8ad14, all but Dai 2025) is merged (cbe2d88, repository clean-up).

**Status 2026-11-13:** the partial note is merged (51f1e6d): Dai 2026, Ren & Song 2022/2024, the Khoei 2023 abstract,
and the comparison table. **Open:**
- Tang 2021 and Ge 2026: Peter downloads them in a browser into `coldspray-papers/` (Tang 2021 moved to task b11,
  2026-11-15);
- **Ge 2026: read in the cloud on 2026-11-20** from Peter's copy ([../data/ge2026_reading.md](../data/ge2026_reading.md));
  no longer open for WSL B;
- Dai et al. 2025, doi:10.1007/s00466-025-02714-1 (closed; this is the task's "Wang et al. 2025").

Continue on the same branch, then stop.

**Why:** CS-18b (Total Lagrangian SPH) is on hold (DECISIONS 2026-11-13, "CS-18b freeze on hold for a methods
literature step"). A search sweep on 2026-11-13 found recent method work that the project's literature checks had
missed. Several groups claim what the SPH route kept failing at: bonding that does not depend on the
discretisation, a regularised contact edge, and updated-Lagrangian SPH bonding at multi-particle scale. These papers
are methods papers; none is on the blind list.

**Blind screen first:** before extracting, check each source for numbers taken from the pending blind papers **B06,
B07 and B16** (coldspray-blind-literature.md). If any appear, note page and paragraph without the value, and leave
them out.

**Papers.** The open ones go first, under the standing fetch rule. Record the URL, version and sha256; never commit
a PDF.

| # | Paper | Access |
|---|---|---|
| 1 | Tang, J. (2021), *Predictive model of impact-induced bonding in cold spray using the Material Point Method*, MASc thesis, University of Waterloo (UWSpace handle 10012/17030) | open |
| 2 | Ge, Zhou, Bagherifard, Guagliano (2026), cold spray FE with nonlocal and over-nonlocal regularisation, Int. J. Mech. Sci. (Politecnico di Milano repository, re.public.polimi.it handle 11311/1314673) | open (repository) |
| 3 | Peridynamic simulation of particles impact and interfacial bonding in cold spray process (PMC9109757) | open |
| 4 | Dai, Xu, Wang, Ye, Feng (2026), "Investigation of interfacial adhesion and pore formation in cold spray using the updated Lagrangian SPH method", Comput. Mech. 78, doi:10.1007/s00466-026-02813-7 | closed: from Peter or Alex |
| 5 | Wang, J. et al. (2025), "Physically based interaction model of cold spray particle bonding via smoothed particle hydrodynamics" (cited by #4; find the exact reference) | probably closed: from Peter or Alex |
| 6 | Khoei (2023), ITSC abstract on MPM adhesion strength (extends #1) | abstract only; record what it states |

Do 1–3 now, and 4–5 when the PDFs arrive. If a source is not obtainable, list it.

**For each paper, write a section** in `docs/research/data/bonding_methods_reading.md`, with page references,
stating exactly what the text says and labelling your own reading as such:
1. **Method:** the formulation (SPH variant: total or updated Lagrangian, kernel correction, stabilisation against
   tensile instability and zero-energy modes; MPM variant; FE with remeshing, ALE or CEL; peridynamics), and the
   solver or code.
2. **Contact and interface:** how the bodies are kept separate; the contact algorithm; how surface normals and
   surface area are obtained.
3. **Bonding law:** activation criterion, cohesive or adhesion law, parameters, and how they are obtained (fitted to
   what).
4. **Regularisation or length scale:** what makes results independent of the discretisation, and whether that is
   shown.
5. **Verification against exact references** (Hertz, wave solutions, tension), with numbers.
6. **Convergence:** resolutions used (in particle spacings across the radius), the quantities shown to converge, and
   which do not (especially edge quantities: plastic strain, temperature, surface stretch, contact pressure at the
   contact edge).
7. **Validation against experiment:** what data, and the agreement in numbers.
8. **Impact conditions reached:** material, size, velocity range, and whether fine-resolution runs finish at
   800–1100 m/s.
9. **3D or axisymmetric; single or multi-particle; cost.**
10. **Stated limits.**

**Then a comparison table** across the papers, with the columns of items 1–9 in short form, and our own SPH route as
the last row (from sph-route-review-2026-11.md). No ranking and no recommendation: the cloud session and Peter do
that.

**Commit** only `docs/research/data/bonding_methods_reading.md`, on a new branch `coldspray/bonding-methods-reading`
from `claude/exciting-fermi-qy077p`. Push and stop. **Do not merge;** the modeller leak-scans and merges.
