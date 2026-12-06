# Fork inventory: ~/sph-hvi-contact (2026-12-06, WSL A)

Read-only inventory from git and the file system. Nothing in the fork was changed, built, run or pushed. The only
network calls were `git ls-remote origin` and `gh repo view` (read). Short SHAs are 9 characters as in the fork.

**Headline.** The fork is **already connected**. `origin` is the private GitHub repo
`pClockworker52/sph-hvi-contact` (created 2026-11-08, AGPL-3.0 detected, 213 MB on GitHub). All six work branches
are pushed, and their remote heads equal the local heads as of today (`git ls-remote`). What the modeller lacks is
read access to that repo, not a repo.

## 1. Remotes and pushes

| remote | URL |
|---|---|
| origin | https://github.com/pClockworker52/sph-hvi-contact.git (private; `gh repo view`: `isPrivate: true`, `pushedAt` 2026-12-06T12:16:50Z) |
| upstream | https://github.com/OpenCourant/OpenCourant.git (fetch only in practice; no push in any reflog) |

Push history from `.git/logs/refs/remotes/origin/*` (every entry is "update by push"):

| branch | first push | last push | pushes |
|---|---|---|---|
| main | 2026-11-08 | 2026-11-12 | 9 |
| tlsph | 2026-11-12 | 2026-11-17 | 25 |
| cs12 | 2026-11-17 | 2026-12-05 | 127 |
| quadtemp | 2026-11-21 | 2026-11-21 | 1 |
| energy-out | 2026-11-28 | 2026-11-28 | 1 |
| cs13-facet | 2026-12-06 | 2026-12-06 | 1 |

Credentials: WSL git uses `gh auth git-credential` (fork `.git/config`), so pushes from this machine work in the fork.
Author identity in fork commits: `pClockworker52 <peter.scholz@prallwerk.de>` (all 412 commits on cs13-facet since the
base).

## 2. Branches

Base for all work: upstream OpenCourant `d791761d9` (2026-11-05, "Fix pressure dimension for the JWL unreacted bulk
modulus (#76)"), also built as `~/oc_runs/ocroot_base_d791761`.

| branch | head | date | pushed | named in schemeforge records |
|---|---|---|---|---|
| cs13-facet | 43b18b635 | 2026-12-06 | yes, = origin | **yes** (named); head in opencourant-verification.md §56. Contains f3d4feb90 (engine), 38639859c, 27e53d5f0 |
| cs12 | ff1c81c7f | 2026-12-05 | yes, = origin (no upstream tracking set locally) | **yes** (named); head in verification and facet_coupon_preflight.md. Contains 38639859c, 27e53d5f0 |
| energy-out | f01cf5b79 | 2026-11-28 | yes, = origin | **yes** (named); head in STATUS, dissipation-sweep-2026-11-29.md, verification, dissipation_sweep_d.csv. Contains 27e53d5f0. Checked out in worktree `~/oc_runs/wt_energy_out` |
| quadtemp | 3c51097d9 | 2026-11-21 | yes, = origin | head in verification. Contains 27e53d5f0 |
| tlsph | f226cd46e | 2026-11-17 | yes, = origin | head in verification |
| main | e9432e6e8 | 2026-11-12 | yes, = origin | head in verification, length-scale note, wsl-a.md, status-archive |
| tlsph-cal3-var | 6b2608821 | 2026-11-14 | **no** | head in results/tl_cal3_defcheck.csv. Its one commit is patch-equivalent to the pushed 18ffc51c1 (`git cherry`) |
| backup-tlsph-pre-filter | 823f81906 | 2026-11-15 | **no** | **no record of the head.** 3 commits not on origin: 183d73ba4 and 823f81906 are patch-equivalent to pushed 929a73969 and ba29ad826; 4e091cfcc equals pushed 4df982a1e plus six `hvi/results/tl_cal3_peakref_trace_{10..60}.npy` (1.4 to 262 MB, 390 MB total). It is the pre-filter backup of tlsph; the pushed history has those traces removed |
| upstream (local branch) | b86362f3e | 2026-11-19 | n/a | upstream OpenCourant main, not ours |

Named SHAs: 27e53d5f0 (2026-11-18, engine cs12 A1) on cs12, cs13-facet, energy-out, quadtemp; 38639859c (2026-11-22,
bond.stick cap shrink) on cs12, cs13-facet; f3d4feb90 (2026-12-06, facet-overlap interface) on cs13-facet only. All
on origin.

**Branch heads with no record in schemeforge:** backup-tlsph-pre-filter `823f81906` only (and the local `upstream`
branch, which is not ours).

Detached worktrees: `~/oc_runs/base_d791761` (d791761d9, clean), `~/oc_runs/wt_cal3` (18ffc51c1, clean). Both
commits are recorded in schemeforge.

## 3. Working-tree state

- `~/sph-hvi-contact` (cs13-facet): clean except one untracked file, `hvi/scripts/fc_plots.py`. No stashes.
- `~/oc_runs/wt_energy_out`: clean except untracked `extlib`, a symlink to `~/sph-hvi-contact/extlib`.
- Other fork worktrees: clean.
- Ignored and untracked by design: `exec/`, `extlib/`, `engine/cbuild_*`, `starter/cbuild_*`, `__pycache__`,
  `hvi/results/.align_runs.lock`.

**Binaries and results from an uncommitted tree.** Runs use frozen copies in `~/oc_runs/ocroot_<name>/` (exec,
extlib, hm_cfg_files). 29 such roots exist (`~/oc_runs` is 218 GB in total).
- **Named for a commit**, engine sha256 recorded where cited: e.g. `ocroot_f3d4feb90` 882494e9…,
  `ocroot_38639859c` 4e1419ce…, `ocroot_f01cf5b79` 03244912….
- **Not named for a commit (dev builds):** `ocroot_a33`, `a33g`, `a34`, `dbg`, `gapdiag` (Nov 9–10), `tl_dev`
  (Nov 12), `cal5dev` (Nov 15). The schemeforge records already mark the runs from these: 34 rows in
  `results/hvi_c.csv` (5), `hvi_d.csv` (6), `hvi_diag.csv` (22) and `hvi_e.csv` (1) carry "binary uncommitted", all
  diagnostic or regression rows (B-1/B-2/B-3 diag, C-1..3, D-1/2, E-1). `tl_dev` and `cal5dev` are cited nowhere.
  `cal5dev` is byte-identical to `ocroot_b5f5b94e1` (sha256 05e6e68b…). `ocroot_wt_6b2608821` (unpushed head above)
  is also cited nowhere.
- **f3d4feb90 build:** the engine binary (12:40:34) is older than the commit (12:41:36). The four changed sources
  were last written 12:38–12:39 and the tree is clean now, so it was built from the committed content unless an edit
  was made and reverted. sha256 882494e9 equals the one in §56.
- **f01cf5b79 build (energy-out):** the worktree binary (15:10:22) is older than the last write of the three changed
  sources (`hvi_mod.F90`, `tl_mod.F90`, `resol.F`, all 15:11:27) and older than the commit (15:11:43). Git cannot show
  that this binary was built from f01cf5b79. `ocroot_f01cf5b79` holds the same binary (03244912). Runs cited against
  "f01cf5b79" (dissipation sweep, verification §§ using `ocroot_f01cf5b79`) carry this caveat. A rebuild from
  f01cf5b79 and a hash or result comparison would settle it. Not done here: run nothing.

## 4. The fork's own documents (`hvi/`, on cs13-facet; cs12 identical for these)

"Reaches schemeforge" means its content is in a schemeforge file. Most fork documents are **referenced** by name in
schemeforge but **not copied**. Fork docs stop on 2026-11-26. Later work is recorded only in schemeforge (verification
§§ and results/).

| file | size | last change | what it holds | in schemeforge? |
|---|---|---|---|---|
| PLAN.md | 16 kB | 11-08 | milestone-1 plan | **yes, identical**: docs/research/sph-hvi-contact-plan.md |
| README.md | 7 kB | 11-25 | layout of hvi/, how to build and run | fork only (mentioned in the plan) |
| SPEC.md | 47 kB | 11-12 | SPH–SPH contact/bond interface spec, milestone 1 | fork only; cited in 2 files |
| SPEC-TL.md | 45 kB | 11-12 | Total Lagrangian SPH design proposal | fork only; cited in 22 files |
| SPEC-TL-b.md | 306 kB | 11-26 | TL-b calibration and design input for CS-18b (numbered sections 1–20+, results per section) | fork only; cited by § in 13 files, results rows reach results/tl_*.csv |
| CS12-DESIGN.md | 7 kB | 11-18 | bay activation `bond.model = cs12` | fork only; cited in 4 files |
| VCI-DESIGN.md | 18 kB | 11-16 | VCI for TLSPH with penalty contact | fork only; cited in 4 files |
| CODEMAP.md | 36 kB | 11-12 | SPH neighbour loops in OpenCourant, routine map | fork only; cited in 3 files |
| CODEMAP-TL.md | 18 kB | 11-12 | where TL plugs into the engine | fork only; named in wsl-a.md, status-archive |
| CHANGELOG.md | 136 kB | 11-16 | every fix made for stability, accuracy or speed | fork only; cited in 6 files (verification §~A3 says rows replace it from A3.2) |
| VERIFY-RESULTS.md | 41 kB | 11-17 | milestone-1 rung results | **partly**: runs after A3.2 are rows in results/*.csv (verification line ~1131); earlier prose fork only |
| STATUS.md | 10 kB | 11-26 | fork state as of 11-26 | fork only, stale since 11-26 |
| ANALYSIS-2026-11-12.md | 17 kB | 11-25 | milestone-1 lessons and outlook | fork only; cited in 5 files |
| PROPOSAL-2026-11-25-hotspot.md | 11 kB | 11-25 | task proposal draft | fork only; cited once |
| PROPOSAL-2026-11-26-contact-edge.md | 12 kB | 11-26 | task proposal draft | fork only; cited once |
| PROPOSAL-2026-11-26-hotspot-r1.md | 14 kB | 11-26 | revision of the above | fork only; cited once |
| PROPOSAL-2026-11-26-section-linearization.md | 25 kB | 11-26 | task proposal B rev. 2 | adopted in wsl-a.md task text; file fork only |
| NOTE-2026-11-26-partner-aware-contact.md | 8 kB | 11-26 | idea and three toy probes | fork only; cited once |
| hvi/results/ (272 files: 226 csv, 15 npz, figures) | 9 MB excl. media | — | run rows, traces, figures | **219 file names also exist** in docs/research/opencourant/results. 204 are identical apart from line endings. About 10 same-name files differ in content (`sph_s0.csv`, `sph_s0p.csv`, `sph_twopart.csv`, `sph_s1.csv`, `align_preflight.md`; several exist in more than one fork folder). **53 fork-only**, e.g. `cs12_a0/d3/illustration/ring_check/survival/tune.csv`, `cs22_a0.csv`, `energy_a0.csv`, `edge_energy_*`, `f0w0_*`, `s1_*`, `tl_cond.csv`, the 14 `slip_check_torn_*.npz` and `tl_cal3_peakref_traces.npz` |
| hvi/scripts (106), hvi/decks (26), hvi/illustration (41) | | | deck generators, readers, analysis, animations | scripts fork only. Schemeforge has its own `docs/research/opencourant/scripts` set, which is not the same files |
| engine/source (14 files: 7 new F90, 7 changed) | 0.2 MB | 12-06 | the solver changes (hvi_*.F90, tl_mod.F90, resol.F, …) | **fork only**: the modeller sees none of the code |

## 5. Size

- Local `.git` 470 MB (pack 207 MB; includes upstream branches). GitHub reports 213 MB for origin. Working tree
  without `.git` 935 MB (mostly ignored build dirs and extlib).
- Tracked: 11 036 files. Upstream's largest are QA reference files (`qa-tests/miniqa/.../TRITUBV4_0001.abf` 26 MB,
  others 6–9 MB).
- Our files (cs13-facet vs base): 479 files, 30 MB. Media 21.6 MB (9 mp4 10.2 MB, 44 png 9.7 MB, 5 gif 1.7 MB); the
  largest are `hvi/illustration/v2/he_h2_3d_side_by_side.mp4` 3.4 MB and `hvi/results/count_area_f_deck_diff.txt`
  2.5 MB.
- **Build outputs are not tracked** (`exec/`, `cbuild_*`, `extlib/` ignored). **Run results are tracked** by design
  (`hvi/results`: csv, npz, one log, figures). Raw run directories (`*.rad`, animation, restart) stay in `~/oc_runs`
  and are not tracked.
- The unpushed `backup-tlsph-pre-filter` carries 390 MB of `.npy` traces, including a 262 MB file over GitHub's
  100 MB limit.

## 6. Licences and what must not go to a hosted repo

As stated in the repo:
- **Solver source:** AGPL-3.0-or-later (`LICENSE.md`, `COPYRIGHT.md`). Siemens/Altair original, OpenCourant
  modifications under the same terms. Base: final OpenRadioss commit `1a0d691b8`, tag `openradioss-final`.
- **`hm_cfg_files/` (2 495 tracked files):** *not AGPL*. Header "CFG Files and Library, Copyright 2026 Siemens":
  limited permission to use and modify *solely in connection with OpenRadioss software*, and modifications must be
  provided back to SISW. We have **not modified** any CFG file (0 changed vs upstream). They are tracked in the fork
  and already sit in the private origin, as they sit in public OpenCourant.
- **`qa-tests/` decks (937 tracked files):** headers say "Model is licensed by Holder under CC BY-NC 4.0". Unchanged
  upstream files. None of our 166 hvi decks carry that header.
- **`extlib/`** (hm_reader, h3d, … with their own licences in `extlib/license/`): ignored, never tracked or pushed.
  Earlier rule (Peter, 2026-11-03): never redistribute the package or the closed libraries.
- **Binaries:** none tracked. Conveying binaries would trigger AGPL source obligations; nothing like that is pushed.

Credentials: none found in our tracked files. A scan for `ghp_`, `github_pat`, `password`, `api_key` and private keys
found nothing; the one hit on "token" is a code comment.

Personal data:
- the work e-mail in the author field of every fork commit;
- `/home/peter/...` paths in 31 files under `hvi/results` (run paths in CSV rows);
- `/mnt/c/Users/peter/schemeforge` in `hvi/STATUS.md`.

These are the same kind as in schemeforge. They are already in the private origin.

## 7. Recommendation

1. **Use the existing private repo `pClockworker52/sph-hvi-contact`.** Do not create a new one. It already holds
   main, tlsph, quadtemp, cs12, energy-out and cs13-facet with the recorded SHAs. Give the modeller's cloud
   environment read access to it, the same way it reads schemeforge. Keep pushing as now: push only, fast-forward
   only, no history rewrite. The pushed history already went through one filter (the `.npy` traces); do not rewrite
   again, since schemeforge records cite these SHAs.
2. **Do not push:**
   - `backup-tlsph-pre-filter` (390 MB of `.npy`, one file over the limit; its other content is already pushed);
   - `tlsph-cal3-var` (patch-equivalent to the pushed 18ffc51c1);
   - the local `upstream` branch;
   - `exec/`, `extlib/`, build dirs and `~/oc_runs`.
   `hvi/scripts/fc_plots.py` is uncommitted. Commit it on cs13-facet if §56's figures use it, otherwise leave it.
3. **Make it findable from schemeforge:** add a short pointer (repo URL, branch → SHA table from §2 above) to
   `docs/research/opencourant-verification.md` or STATUS. It is a record change, so the modeller should do it.
4. **Alternative if Peter does not want the upstream tree, with its CFG and CC BY-NC files, readable by a cloud
   session:** an export repo holding only `hvi/` and the 14 changed `engine/source` files (≈30 MB), updated per
   branch head. This costs a second copy to keep in step, and SHAs differ from the records. I would not do it,
   because the private origin already holds the full tree.

**Risks:**
- The CFG licence restricts use to "in connection with OpenRadioss". A private research mirror read by our own
  sessions fits that reading. A public repo would not change much, since upstream is public, but it is Peter's call.
- The cloud session gets the work e-mail and local paths, as it already does in schemeforge.
- Access is read-only for the modeller. Any write by a cloud session to the fork would bypass the WSL A build-and-hash
  routine.
- The energy-out binary caveat (§3) holds whatever is decided here.
