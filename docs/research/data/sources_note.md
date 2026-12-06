# Source index (`sources.csv`): how it was built, counts, conflicts (task b18)

WSL B task 2026-12-02-b18, 2026-12-02. Branch `coldspray/sources-index` from `claude/exciting-fermi-qy077p` at 3896024
(b17 merged). **No new reading:** built only from repository files; no PDF was opened. Held-out sources are listed from
repository metadata only; `HELDOUT_*` and the zip were neither hashed nor opened.

## What it is

[sources.csv](sources.csv): one row per source (paper, thesis, report, preprint), 170 rows. It points to data rows; it
does not repeat values. Columns as in the task, plus `aliases` (second keys already in use, e.g. `B03` = `Tiamiyu2021`)
and `open_status_date`. Lists in a cell are separated by `;`, and `rows_derived` groups by table with ` | `.

## Built from

- Register: `docs/research/coldspray-data-and-zoo.md`, "Source register" (58 keys).
- Blind list 1: `coldspray-blind-literature.md` (B01–B16) and `data/blind_inputs.csv` (DOI, access, sha256).
- List 2: `data/blind_list2_candidates.csv` (29), `data/calibration_split_2026-12-01.csv` (13).
- Ring: `data/ring_candidates.csv` (36), `data/ring_split_2026-12-02.csv`, `data/cs20b_screen.csv` (opened vs closed).
- Rows derived: `data/vcr_lipit.csv` (`primary_source`), `data/blind_inputs.csv` (`cond_id`),
  `data/ring_radii_calibration.csv`, `data/ring_radii_heldout.csv` (ids), `data/cs20b_screen.csv` (rank).
- Files, sha256, versions, tasks: the task notes `calibration_set_note.md`, `ring_radii_note.md`, `cs20b_note.md`,
  `b03_b12_provenance.md`, `b03_published_check.md`, `powder_properties_theses.md`, `panova_thesis_screen.md`,
  `panova2024_ch2.md`, `panova2026a_stacks.md`, `bonding_methods_reading.md`, `boundary_integration_reading.md`,
  `ge2026_reading.md`, `profizi2016_reading.md`, `tang2024_reading.md`, `../coldspray-reading-na2025.md`,
  `../coldspray-reading-zhangbay1997.md`, `../coldspray-results-b06.md`, `-b10.md`, `-b02-b14.md`.
- Exposure log entries: `coldspray-blind-literature.md` (B4 table), `calibration_set_note.md`, `ring_radii_note.md`,
  `cs20b_note.md`.
- Folder: the file names in `coldspray-papers/` (listing only).

Scope: sources that hold data, were read in a task or reading note, were candidates or split members, or sit in the
folder. Papers that are only cited inside hunch, review or literature-answer documents are not indexed.

## Counts

By role (a source can have several): methods_reading 59, blind_list2_candidate 29, exposed 25, calibration_ring 24,
blind_list1 16, not_listed 12, calibration_vcr 9, held_out_ring_opened 7 (6 sources + the Drehmann thesis read in
place of one), held_out_ring_closed 7, held_out_vcr 5.

By open status: may_open 146, closed_held_out 13 (5 held-out v_cr sources, 7 never-opened held-out ring candidates, the
zip), opened_as_test 11 (B02, B06, B10, B14; the 6 opened held-out ring candidates; the Drehmann thesis).

Default role: register entries with no other role are `methods_reading`; register entries that supplied v_cr rows or
were read in a task are `exposed`.

## Check

Every `primary_source` value in `vcr_lipit.csv` (21 distinct strings) and every row id in the two ring tables resolves
to a `source_key` or alias. **Unresolved: none.** One resolution is ambiguous (conflict 1 below).

## Conflicts found

1. **`Sun2020` names two papers.** The register's `Sun2020` is Sun et al., J. Appl. Mech. 87 (2020); `vcr_lipit.csv`
   uses `primary_source = Sun2020` for row C-Sun2020-c1, which is Sun et al., Appl. Phys. Lett. 117 (2020) 134105. The
   index keeps `Sun2020` for the register paper and gives the APL paper `Sun2020b` with the alias "Sun2020 (as used in
   vcr_lipit.csv)". Suggest changing that `primary_source` to `Sun2020b`.
2. **Same author-year, different paper** (suffix `b` given): `Tiamiyu2022b` (Nat. Mater., list-2 "no"; `Tiamiyu2022` is
   the held-out Appl. Surf. Sci. paper), `Zhang2025b` (held-out ring candidate; the register's `Zhang2025` is J. Manuf.
   Process.), `Zhang2024b` (calibration ring, Mater. Lett.; the register's `Zhang2024` is Surf. Coat. Technol.),
   `King2010b` (J. Therm. Spray Technol. 19, read in b15; `King2010` is the ITSC TEM paper in the ring split),
   `Tang2024b` (Scripta Mater. 244; `Tang2024` is Nat. Commun.).
3. **Two keys for one paper** (merged, second key in `aliases`): B02 = Lucas2025, B03 = Tiamiyu2021, B06 = Wu2026,
   B10 = Na2025, B11 = Imbriglio2019, B12 = Tiamiyu2020, B14 = Lienhard2020.
4. **The zip's suspected Reddy file is probably B05.** `calibration_set_note.md` (b14) says the zip holds
   `1-s2.0-S0257897222000354-main.pdf` "that may be Reddy 2022". `blind_inputs.csv` records B05 (Chen et al. 2022,
   Surf. Coat. Technol., doi:10.1016/j.surfcoat.2022.128114) as `1-s2.0-S0257897222000354-am.pdf`: the same PII. So that
   file is most likely B05, not the held-out Reddy 2022. Not checked by opening; the zip stays closed until the modeller
   decides.
5. **Truncated sha256** in `blind_inputs.csv` for B05, B08, B09, B10 (only the first 8 hex digits recorded).
6. **Files in the folder that no note records:** published copies of B05 and B12 (only the accepted manuscripts have
   hashes); `s11666-013-9966-z.pdf` (Drehmann 2013 journal paper, added after b17, unread); `3367627.pdf` (matches
   Panova2026a via its OSTI number in the register; unread); and 12 unidentified files listed as `not_listed` by name.
7. **Copies outside `coldspray-papers/`:** Sun2020b (OSTI), Ito2016 (J-STAGE), Imbriglio2018 (McGill), ItoThesis2016
   (Tohoku) and Reiser2024 (arXiv) were read from session scratchpad downloads, which are not kept. Their sha256 values
   are recorded; the files would need to be fetched again (all open).

## Keeping it current

Each future WSL B task adds or updates its rows in `sources.csv` in the same commit as its data: new sources, `local_file`
and `sha256` when a file is read, `read_in_tasks`, `rows_derived`, roles and open status changes (with the DECISIONS
date), and hard-rule log entries in `logged_exposures`. A new table that names sources should be added to the resolution
check above.

## Gaps filled (2026-12-06, modeller; metadata only, nothing opened)

Five of the ten file-only rows of b18 are identified from their file names (Elsevier PII, MDPI number, DOI or author in
the name) and Crossref, and re-keyed with the old `file:` key as alias. The IN718 file has its title from the name. Six
sources that WSL B b21 found in the folder (folder check, no held-out match, not screened) are added. Every identified
DOI and author-year was checked against the four split files (calibration_split, ring_split, ring_split_2,
param_split): no match. Rows: 209 → 215 (6 added).

Still open: `522167_Fulltext.pdf`, `74408912.pdf` and `egstar2005.pdf` (not identifiable from the name), the IN718 file's
authors and venue, the exact local file names of the four b21 files without a recorded name, and every sha256. These
need the first page of each file (a WSL B folder pass).

Per row:
- `Poza2022`: identified 2026-12-06 by the modeller from the file name and Crossref (not opened).
- `Ge2026b`: identified 2026-12-06 by the modeller from the file name and Crossref (not opened).
- `file:522167_Fulltext.pdf`: not identifiable from the file name (2026-12-06); to be read from the first page.
- `file:74408912.pdf`: not identifiable from the file name (2026-12-06); to be read from the first page.
- `file:egstar2005.pdf`: not identifiable from the file name (2026-12-06); to be read from the first page.
- `file:Influence of Surface Condition and Preheating Treatments on the Deposition Characteristics of Cold-Sprayed IN718 Alloy[#1672158]-4755335.pdf`: title from the file name; authors, venue and DOI not found on Crossref 2026-12-06 (to be read from the first page).
- `Singh2021`: identified 2026-12-06 by the modeller from the file name and Crossref (not opened).
- `Bardenhagen2000`: identified 2026-12-06 by the modeller from the file name and Crossref (not opened).
- `KajiharaYonezu2026r`: identified 2026-12-06 by the modeller from the file name and Crossref (not opened); same group as held-out Kajihara2024 (different DOI and topic).
- `Song2025b`: metadata from Crossref 2026-12-06.
- `Zhang2026`: matched by authors (Zhang, Wang, Huang) and topic on Crossref 2026-12-06; DOI to be confirmed from the file.
- `Ochilov2026`: metadata from arXiv listing 2026-12-06.
- `Xie2015`: metadata from Crossref 2026-12-06; co-authors Nélias, Walter-Le Berre, Ogawa, Ichikawa.
- `file:AF-2021011-B2.pdf`: Chuo Univ.; Amada-Foundation-style report per b21; same group as held-out Kajihara2024 (not a match by DOI or title).
- `file:06.pdf`: Chuo Univ.; Amada-Foundation-style report per b21; same group as held-out Kajihara2024 (not a match by DOI or title).
