"""Calibration / held-out split of the unopened v_cr sources (DECISIONS 2026-12-01, Peter: "hold out a test set").

Usage: python scripts/calibration_split.py  (writes docs/research/data/calibration_split_2026-12-01.csv)

Inputs, metadata only: blind-list-2 candidates with N_v in {yes, half} (data/blind_list2_candidates.csv). Blind list 1
is spent (B06 scored 2026-11-17; B07, B16 report no v_cr), so it holds no unopened source.
Rule, fixed before any of them is opened: rank by sha256 of the lower-cased DOI; the first ceil(n/3) by rank are
HELD OUT (test), the rest CALIBRATION.
No parameter, no seed to choose: the rank depends on the DOIs only.
"""

import csv
import hashlib
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "docs" / "research" / "data"

def main() -> None:
    items = []
    with open(ROOT / "blind_list2_candidates.csv", newline="") as f:
        for r in csv.DictReader(f):
            if r["N_v"] in ("yes", "half"):
                items.append(("L2", r["first_author"], int(r["year"]), r["doi"], r["N_v"]))
    ranked = sorted(items, key=lambda it: hashlib.sha256(it[3].lower().encode()).hexdigest())
    n_test = math.ceil(len(ranked) / 3)
    with open(ROOT / "calibration_split_2026-12-01.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["rank", "role", "source", "first_author", "year", "doi", "N_v_from_title", "sha256_doi"])
        for i, (src, a, y, d, nv) in enumerate(ranked):
            role = "held_out" if i < n_test else "calibration"
            w.writerow([i + 1, role, src, a, y, d, nv, hashlib.sha256(d.lower().encode()).hexdigest()])
    print(f"{len(ranked)} sources: {n_test} held out, {len(ranked) - n_test} calibration")


if __name__ == "__main__":
    main()
