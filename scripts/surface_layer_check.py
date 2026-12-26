#!/usr/bin/env python3
"""Post-hoc checks for section 78 (thin slice), modeller 2026-12-23.

  depth     per-layer slip near the substrate surface, 0.5 R from the axis, from thin_slice_depth.csv
  operator  static response of the TLSPH operator (corrected gradient, hourglass spring, cubic net, s = 1, E = 1) for
            a slab with a free surface, displacement u_x(z) only, unit shear traction on layer 1.
            Exact slip per layer: 1.
  fixed     u_x at fixed physical depths (mean over 0.5, 0.7, 0.9 R): change per refinement and with the spring,
            600 m/s. Relative to the finer mesh, or to alpha 1.25; signed value in brackets.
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


def fixed() -> None:
    with open(ROWS) as fh:
        rows = {r["case"]: r for r in csv.DictReader(fh)}

    def u(case: str, n: int, d: float) -> np.ndarray:
        """(3,) displacement in R at depth d (in R)."""
        out = []
        for x in ("0.5", "0.7", "0.9"):
            k = [m for m in (1, 2, 3, 4, 6, 8, 12, 16, 24, 32) if rows[case].get(f"x{x}_L{m}")]
            out.append(np.interp(d, [(m - 0.5) / n for m in k], [float(rows[case][f"x{x}_L{m}"]) for m in k]))
        return np.array(out)

    def eps(a: np.ndarray, b: np.ndarray) -> str:
        return f"{np.abs(a - b).sum() / np.abs(b).sum():.3f} ({(a - b).sum() / np.abs(b).sum():+.3f})"

    for soft, tag in (("off", "off"), ("on", "")):
        for d in (0.032, 0.1, 0.15, 0.2, 0.3, 0.4):
            f = {(n, a): u(f"S{n}-{a}{tag}", n, d) for n in (16, 32, 64) for a in ("5", "2.5", "1.25")}
            mesh = "  ".join(f"a{a} {eps(f[32, a], f[64, a])}" for a in ("5", "2.5", "1.25"))
            print(f"softening {soft:3} depth {d:5.3f} R | R/32 against R/64: {mesh} | "
                  f"alpha 5 against 1.25: R/32 {eps(f[32, '5'], f[32, '1.25'])} R/64 {eps(f[64, '5'], f[64, '1.25'])}")


if __name__ == "__main__":
    {"depth": depth, "operator": operator, "fixed": fixed}[sys.argv[1]]()
