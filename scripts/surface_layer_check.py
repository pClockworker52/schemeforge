#!/usr/bin/env python3
"""Two post-hoc checks for section 78 (thin slice), modeller 2026-12-23.

  depth     per-layer slip near the substrate surface, 0.5 R from the axis, from thin_slice_depth.csv
  operator  static response of the TLSPH operator (corrected gradient, hourglass spring, cubic net, s = 1, E = 1) for
            a slab with a free surface, displacement u_x(z) only, unit shear traction on layer 1.
            Exact slip per layer: 1.
"""

import csv
import itertools
import pathlib
import sys

import numpy as np

ROWS = pathlib.Path(__file__).parents[1] / "docs/research/opencourant/results/thin_slice_depth.csv"
H = 2 ** (1 / 6)
OFFSETS = [
    np.array(o)
    for o in itertools.product(range(-2, 3), repeat=3)
    if 0 < np.linalg.norm(o) < 2 * H
]


def kernel(r: float) -> tuple[float, float]:
    """Cubic spline, support 2h: value and radial derivative."""
    q, c = r / H, 1 / (np.pi * H**3)
    if q < 1:
        return c * (1 - 1.5 * q**2 + 0.75 * q**3), c / H * (-3 * q + 2.25 * q**2)
    return c * 0.25 * (2 - q) ** 3, -c / H * 0.75 * (2 - q) ** 2


def gradient(n: int) -> np.ndarray:
    """(n, n) matrix: du_x/dz at each layer from the layer displacements; layer 0 is the free surface."""
    b = np.zeros((n, n))
    for i in range(n):
        near = [o for o in OFFSETS if 0 <= i + o[2] < n]
        slope = [kernel(np.linalg.norm(o))[1] / np.linalg.norm(o) for o in near]
        ki = np.linalg.inv(sum(np.outer(o, o) * w for o, w in zip(near, slope, strict=True)))
        for o, w in zip(near, slope, strict=True):
            g = (ki @ o)[2] * w
            b[i, i + o[2]] += g
            b[i, i] -= g
    return b


def spring(b: np.ndarray, alpha: float) -> np.ndarray:
    """(n, n) stiffness of the hourglass spring."""
    n, eye = len(b), np.eye(len(b))
    k = np.zeros((n, n))
    for i in range(n):
        for o in OFFSETS:
            j = i + o[2]
            if 0 <= j < n:
                r = np.linalg.norm(o)
                c = 0.25 * alpha * kernel(r)[0] / r**2 * o[0] ** 2 / r**2
                for a in (i, j):
                    d = b[a] * o[2] - (eye[j] - eye[i])
                    k += c * np.outer(d, d)
    return k


def operator() -> None:
    n = 40
    b = gradient(n)
    f = np.zeros(n)
    f[0] = 1.0
    for gt in (0.38, 0.02, 0.005):
        for alpha in (0.0, 1.25, 5.0):
            k = gt * b.T @ b + spring(b, alpha)
            u = np.zeros(n)
            u[: n - 3] = np.linalg.solve(k[: n - 3, : n - 3], f[: n - 3])
            slip = -np.diff(u) * gt
            excess = (slip - 1)[:8].sum()
            print(f"G_t/E {gt:5.3f} alpha {alpha:4.2f} slip/exact {np.round(slip[:6], 2)} L1 excess {excess:+.2f}")


def depth() -> None:
    with open(ROWS) as fh:
        rows = {r["case"]: r for r in csv.DictReader(fh)}
    for suffix in ("-v200", "-v300", ""):
        for m in (16, 32, 64):
            for alpha in ("5", "2.5", "1.25"):
                r = rows.get(f"S{m}-{alpha}off{suffix}")
                if r is None:
                    continue
                lay = [k for k in (1, 2, 3, 4, 6, 8, 12, 16, 24, 32) if r.get(f"x0.5_L{k}")]
                u = np.array([float(r[f"x0.5_L{k}"]) for k in lay])
                at = np.interp([0.03125, 0.11, 0.23, 0.36], (np.array(lay) - 0.5) / m, u)
                slip = np.round(-np.diff(u[:4]), 4)
                print(f"{r['case']:18s} slip 1-2, 2-3, 3-4 (R) {slip} u at 0.03 0.11 0.23 0.36 R {np.round(at, 3)}")


if __name__ == "__main__":
    {"depth": depth, "operator": operator}[sys.argv[1]]()
