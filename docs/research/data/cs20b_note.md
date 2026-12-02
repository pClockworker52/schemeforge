# CS-20b test data: method screen and extraction of the 13 held-out ring candidates (task b17)

WSL B task 2026-12-02-b17, 2026-12-02. CS-20b is registered and frozen ([../coldspray-hunch-cs20b.md](../coldspray-hunch-cs20b.md)),
so the 13 `held_out` rows of [ring_split_2026-12-02.csv](ring_split_2026-12-02.csv) may be opened, in two steps.
Role: extraction only; no q computed, nothing judged.

**Status: partial.** 1 of 13 obtained (open arXiv copy); 12 closed, asked Peter. Step 1 rows committed before step 2
(commit 35744b3, `cs20b_screen.csv`). No rows in `ring_radii_heldout.csv` yet.

## Still closed (hard rules)
The 5 held-out v_cr sources, `coldspray-papers/HELDOUT_*` and the zip that may hold Reddy 2022 were not opened.

## Logged
- Reiser 2024, Fig. 3 caption: quotes a single-particle Au critical velocity for 16 µm particles from its ref. 5. That
  value is already in the project (row P19-Au, from HG2019b, read earlier) and is not from a held-out source. No
  radius, ratio or bonded fraction reached me during the screen.

## Per source

| Rank (stratum) | Source | Access | C1 | C2 | C3 | C4 | Rows |
|---|---|---|---|---|---|---|---|
| 9 (half) | Reiser & Schuh 2024, Acta Mater., doi:10.1016/j.actamat.2024.120301 | arXiv 2404.05601, sha256 `97fc8480dacf594e0c9c51f24c9bc1e62a7808ede5a8bb3a42951b958cf544bb` | no | yes | yes | yes | none |
| other 12 | see cs20b_screen.csv | not obtained; asked Peter | – | – | – | – | – |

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
