"""Calibration / held-out split of the b20 parameter-observable list (plan 2026-12-02 Step 2).

Usage: python scripts/param_split.py  (writes docs/research/data/param_split_2026-12-03.csv)

Input, metadata only: data/param_candidates.csv, rows with likely in {yes, half}. Rule fixed before any candidate is
opened (pattern ring_split_2.py): strata = `target` (yes and half pooled; counts per target are small). Rows whose
paper already has values in the repo (EXPOSED, found by the modeller's leak scan before this split) are not drawn and
go to calibration. Within each stratum, the remaining rows are ranked by sha256 of the lower-cased DOI; the first
ceil(n/3) by rank are HELD OUT, the rest CALIBRATION. No seed. Prints counts only, no titles.
"""

import csv
import hashlib
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "docs" / "research" / "data"
# Leak scan 2026-12-03: Li2010 v_cr vs oxide values already in data/vcr_process_oxide_cu.csv (via HG2019b Table 1).
EXPOSED = {"10.1007/s11666-009-9427-x"}
TARGETS = ("T-L2", "T-Gc", "T-L7", "T-L8", "T-mark", "T-L1")


def h(doi: str) -> str:
    return hashlib.sha256(doi.lower().encode()).hexdigest()


def main() -> None:
    with open(ROOT / "param_candidates.csv", newline="") as f:
        rows = [r for r in csv.DictReader(f) if r["likely"] in ("yes", "half")]
    out = []
    for t in TARGETS:
        st = [r for r in rows if r["target"] == t]
        ranked = sorted((r for r in st if r["doi"].lower() not in EXPOSED), key=lambda r: h(r["doi"]))
        n_test = math.ceil(len(ranked) / 3)
        for i, r in enumerate(ranked):
            role = "held_out" if i < n_test else "calibration"
            out.append([t, r["likely"], i + 1, role, r["first_author"], r["year"], r["doi"], h(r["doi"])])
        for r in st:
            if r["doi"].lower() in EXPOSED:
                out.append([t, r["likely"], "", "calibration_exposed", r["first_author"], r["year"], r["doi"],
                            h(r["doi"])])
    with open(ROOT / "param_split_2026-12-03.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["target", "likely", "rank", "role", "first_author", "year", "doi", "sha256_doi"])
        w.writerows(out)
    for t in TARGETS:
        n = [o for o in out if o[0] == t]
        if n:
            print(t, len(n), "held out", sum(o[3] == "held_out" for o in n))
    n_held = sum(1 for o in out if o[3] == "held_out")
    print(f"{len(out)} candidates: {n_held} held out, {len(out) - n_held} calibration")


if __name__ == "__main__":
    main()
