"""Facet-coupon check (docs/research/facet-coupon-check-2026-12-06.md): reference overlap A_∩ of the two faces.

Faces are the represented squares of the §50/§51 blocks, 6 µm × 6 µm in reference (unstretched) coordinates, each
particle representing s × s. A_∩ [µm²] is the exact area of the intersection of the lower square with the upper
square, the upper one shifted by (fx, fy)·s (C1) or rotated by θ about the common face centre (C2). Exact convex
polygon clipping (Sutherland–Hodgman), no sampling. Writes docs/research/data/facet_coupon_area.csv.
"""

import csv
import math
from pathlib import Path

L = 6.0
OUT = Path(__file__).resolve().parents[1] / "docs" / "research" / "data" / "facet_coupon_area.csv"


def square(cx: float, cy: float, th: float = 0.0) -> list[tuple[float, float]]:
    c, s = math.cos(th), math.sin(th)
    pts = [(-L / 2, -L / 2), (L / 2, -L / 2), (L / 2, L / 2), (-L / 2, L / 2)]
    return [(cx + c * x - s * y, cy + s * x + c * y) for x, y in pts]


def side(a: tuple[float, float], b: tuple[float, float], p: tuple[float, float]) -> float:
    return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])


def clip(subject: list[tuple[float, float]], clipper: list[tuple[float, float]]) -> list[tuple[float, float]]:
    out = subject
    for i in range(len(clipper)):
        a, b = clipper[i], clipper[(i + 1) % len(clipper)]
        inp, out = out, []
        for j in range(len(inp)):
            p, q = inp[j], inp[(j + 1) % len(inp)]
            dp, dq = side(a, b, p), side(a, b, q)
            if dq >= 0:
                if dp < 0:
                    t = dp / (dp - dq)
                    out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
                out.append(q)
            elif dp >= 0:
                t = dp / (dp - dq)
                out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out


def area(poly: list[tuple[float, float]]) -> float:
    return 0.5 * abs(sum(poly[i][0] * poly[(i + 1) % len(poly)][1] - poly[(i + 1) % len(poly)][0] * poly[i][1]
                         for i in range(len(poly))))


def main() -> None:
    rows = []
    for reg, (fx, fy) in {"A": (0.0, 0.0), "O": (0.5, 0.5), "R2": (0.175, 0.271)}.items():
        for s in (1.0, 0.5, 0.25):
            a = area(clip(square(fx * s, fy * s), square(0.0, 0.0)))
            rows.append(["C1", reg, s, 0.0, round(a, 9)])
    for s in (0.5, 0.25):
        for th in (0.0, 9.6):
            a = area(clip(square(0.0, 0.0, math.radians(th)), square(0.0, 0.0)))
            rows.append(["C2", "rot" if th else "control", s, th, round(a, 9)])
    with open(OUT, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["item", "case", "s_um", "theta_deg", "A_cap_um2"])
        w.writerows(rows)
    for r in rows:
        print(r)


if __name__ == "__main__":
    main()
