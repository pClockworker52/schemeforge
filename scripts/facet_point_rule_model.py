"""Facet bond-rule check (docs/research/facet-bond-rule-check-2026-12-10.md), model check M2p: static rho_A of the
material-point bond rule on rigid, flat, fully closed coupon faces.

Lower skin: the amendment-1 skin of the 6 x 6 um face (facet-coupon check): vertex lines at the particle centres
-3 + s/2 + k s, the outermost moved out to +-3 um; each quad split into two triangles. Each lower triangle is
subdivided m times by edge midpoints (4^m congruent sub-triangles); one bond point at each sub-triangle centroid,
weight = sub-triangle reference area [um^2]. A point bonds if it lies inside the upper face (the represented square,
shifted by (fx, fy) s or rotated by theta about the face centre). rho_A = sum of bonded weights / A_cap, with A_cap
the exact overlap (scripts/facet_coupon_area.py). Writes docs/research/data/facet_point_rule_model.csv.
"""

import csv
import math
from pathlib import Path

import numpy as np

L = 6.0
OUT = Path(__file__).resolve().parents[1] / "docs" / "research" / "data" / "facet_point_rule_model.csv"


def lines(s: float) -> np.ndarray:
    n = round(L / s)
    v = -L / 2 + s / 2 + s * np.arange(n)
    v[0], v[-1] = -L / 2, L / 2
    return v


def points(s: float, m: int) -> tuple[np.ndarray, np.ndarray]:
    v = lines(s)
    tris = []
    for i in range(len(v) - 1):
        for j in range(len(v) - 1):
            a, b = (v[i], v[j]), (v[i + 1], v[j])
            c, d = (v[i + 1], v[j + 1]), (v[i], v[j + 1])
            tris += [(a, b, c), (a, c, d)]
    t = np.array(tris)  # (n, 3, 2)
    for _ in range(m):
        p0, p1, p2 = t[:, 0], t[:, 1], t[:, 2]
        m01, m12, m20 = (p0 + p1) / 2, (p1 + p2) / 2, (p2 + p0) / 2
        t = np.concatenate([np.stack(x, 1) for x in
                            ((p0, m01, m20), (m01, p1, m12), (m20, m12, p2), (m01, m12, m20))])
    c = t.mean(1)
    e1, e2 = t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]
    w = 0.5 * np.abs(e1[:, 0] * e2[:, 1] - e1[:, 1] * e2[:, 0])
    return c, w


def inside(c: np.ndarray, sx: float, sy: float, th: float) -> np.ndarray:
    x, y = c[:, 0] - sx, c[:, 1] - sy
    co, si = math.cos(-th), math.sin(-th)
    xr, yr = co * x - si * y, si * x + co * y
    return (np.abs(xr) < L / 2) & (np.abs(yr) < L / 2)


def a_cap(item: str, s: float, fx: float, fy: float, th: float) -> float:
    if item == "C1":
        return (L - abs(fx) * s) * (L - abs(fy) * s)
    return 33.445363164 if th else 36.0  # data/facet_coupon_area.csv (exact clipping)


def main() -> None:
    cases = [("C1", "A", 0, 0, 0.0), ("C1", "O", 0.5, 0.5, 0.0), ("C1", "R2", 0.175, 0.271, 0.0),
             ("C2", "rot", 0, 0, 9.6), ("C2", "control", 0, 0, 0.0)]
    rows = []
    for item, reg, fx, fy, th in cases:
        for s in (1.0, 0.5, 0.25):
            for m in (0, 1, 2, 3):
                c, w = points(s, m)
                ac = a_cap(item, s, fx, fy, th)
                rho = float(w[inside(c, fx * s, fy * s, math.radians(th))].sum()) / ac
                rows.append([item, reg, s, th, m, len(w), round(float(w.sum()), 9), ac, f"{rho:.6f}"])
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="") as f:
        wr = csv.writer(f)
        wr.writerow(["item", "registration", "s_um", "theta_deg", "m", "points", "sum_w_um2", "A_cap_um2", "rho_A"])
        wr.writerows(rows)
    for r in rows:
        print(*r)


if __name__ == "__main__":
    main()
