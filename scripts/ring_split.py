"""Calibration / held-out split of the ring-radius candidates (DECISIONS 2026-12-01 "Held-out split"; task b15 part B).

Usage: python scripts/ring_split.py  (writes docs/research/data/ring_split_2026-12-02.csv)

Input, metadata only: data/ring_candidates.csv, rows with r_in_likely in {yes, half}. Rule, fixed before any is opened,
as calibration_split.py but stratified by r_in_likely (4 yes, 32 half): within each stratum, rank by sha256 of the
lower-cased DOI; the first ceil(n/3) by rank are HELD OUT (test), the rest CALIBRATION. No seed to choose.
"""

import csv
import hashlib
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "docs" / "research" / "data"


def h(doi: str) -> str:
    return hashlib.sha256(doi.lower().encode()).hexdigest()


def main() -> None:
    with open(ROOT / "ring_candidates.csv", newline="") as f:
        rows = [r for r in csv.DictReader(f) if r["r_in_likely"] in ("yes", "half")]
    out = []
    for stratum in ("yes", "half"):
        ranked = sorted((r for r in rows if r["r_in_likely"] == stratum), key=lambda r: h(r["doi"]))
        n_test = math.ceil(len(ranked) / 3)
        for i, r in enumerate(ranked):
            role = "held_out" if i < n_test else "calibration"
            out.append([stratum, i + 1, role, r["first_author"], r["year"], r["doi"], h(r["doi"])])
    with open(ROOT / "ring_split_2026-12-02.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["stratum", "rank", "role", "first_author", "year", "doi", "sha256_doi"])
        w.writerows(out)
    n_held = sum(1 for o in out if o[2] == "held_out")
    print(f"{len(out)} candidates: {n_held} held out, {len(out) - n_held} calibration")


if __name__ == "__main__":
    main()
