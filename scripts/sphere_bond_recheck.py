#!/usr/bin/env python3
"""Modeller's recomputation of the sphere bond check (§89) from the committed rows, written before any bonded map exists.

Reads the 2D map (`sphere_bond_map2d.csv`, A256-600) and the ring maps of the bonded runs (rows `form,<case>` and
`left,<case>` with bin0..bin23, rings of 0.05 R of the original radius) and applies the frozen rule. Beside the class it
prints how close each number is to its limit and two readings that do not decide: the class with the 2D map from the
coarser mesh, and the hold with the limit moved to 0.4 and 0.6.
"""

import csv
import sys
from pathlib import Path

import numpy as np
import sphere_bond_rule as rule

ROWS = Path(__file__).parents[1] / "docs/research/opencourant/results"
CASES = {8: "B8-500", 16: "B16-500", 32: "B32-500"}
SOFT = "B16-500-a1.25"


def rings(path: Path) -> dict[tuple[str, str], np.ndarray]:
    """(item, case) -> values per ring, shape (24,)."""
    with path.open() as f:
        return {(r["item"], r["case"]): np.array([float(r[f"bin{k}"]) for k in range(24)]) for r in csv.DictReader(f)}


def main(maps: Path, valid: bool) -> None:
    flat = rings(ROWS / "sphere_bond_map2d.csv")
    m = rings(maps)
    ref, coarse = flat[("2D map", "A256-600")], flat[("2D map", "A128-600")]
    print(f"2D map: radius {rule.radius(ref):.3f} R (R/256), {rule.radius(coarse):.3f} R (R/128)")
    runs = {n: {"form": m[("form", c)], "left": m[("left", c)]} for n, c in CASES.items() if ("form", c) in m}
    for n, r in runs.items():
        e, inside = rule.step(r["form"], ref), float((np.clip(ref - r["form"], 0, 1) * rule.AREA).sum())
        print(f"R/{n}: radius {rule.radius(r['form']):.3f} R, e {e:.3f} (missing inside the 2D patch: "
              f"{inside / float((ref * rule.AREA).sum()):.3f}), left {rule.share(r):.3f} -> {rule.hold(r)}")
    soft = {"form": m[("form", SOFT)], "left": m[("left", SOFT)]}
    print(f"spring: R/16 patch moves by {rule.step(soft['form'], runs[16]['form']):.3f} (limit {rule.SPRING})")
    if 32 not in runs:
        print("no R/32 yet: no class")
        return
    print("CLASS place:", rule.place(runs, soft, ref, valid), "| hold:", rule.hold(runs[32]))
    s = rule.share(runs[32])
    print("not judged: place with the R/128 map:", rule.place(runs, soft, coarse, valid),
          "| holds at limit 0.4 / 0.6:", s >= 0.4, "/", s >= 0.6)


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else ROWS / "sphere_bond_map.csv", "invalid" not in sys.argv)
