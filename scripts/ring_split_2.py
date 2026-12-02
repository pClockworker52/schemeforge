"""Calibration / held-out split of the second ring-candidate list (task b19; CS-20c option B).

Usage: python scripts/ring_split_2.py  (writes docs/research/data/ring_split_2_2026-12-02.csv)

Input, metadata only: data/ring_candidates_2.csv, rows with whole_interface_likely in {yes, half}. Rule as
ring_split.py, fixed before any candidate is opened: within each stratum (yes, half), rank by sha256 of the
lower-cased DOI; the first ceil(n/3) by rank are HELD OUT (CS-20c test set (b)), the rest CALIBRATION. No seed.
Prints counts only, no titles.
"""

import csv
import hashlib
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "docs" / "research" / "data"


def h(doi: str) -> str:
    return hashlib.sha256(doi.lower().encode()).hexdigest()


def main() -> None:
    with open(ROOT / "ring_candidates_2.csv", newline="") as f:
        rows = [r for r in csv.DictReader(f) if r["whole_interface_likely"] in ("yes", "half")]
    out = []
    for stratum in ("yes", "half"):
        ranked = sorted((r for r in rows if r["whole_interface_likely"] == stratum), key=lambda r: h(r["doi"]))
        n_test = math.ceil(len(ranked) / 3)
        for i, r in enumerate(ranked):
            role = "held_out" if i < n_test else "calibration"
            out.append([stratum, i + 1, role, r["first_author"], r["year"], r["doi"], h(r["doi"])])
    with open(ROOT / "ring_split_2_2026-12-02.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["stratum", "rank", "role", "first_author", "year", "doi", "sha256_doi"])
        w.writerows(out)
    n_held = sum(1 for o in out if o[2] == "held_out")
    print(f"{len(out)} candidates: {n_held} held out, {len(out) - n_held} calibration")


if __name__ == "__main__":
    main()
