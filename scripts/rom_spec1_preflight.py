"""Reduced-order model spec 1 (docs/research/rom-spec-2026-12-06.md, frozen): preflight on calibration data only.

For each calibration row (HG2018b 14 µm Al and Cu, 10 µm Ni) fit e0(V) = exp(a) V^n on the b22 bonded = 0 points with
V <= 0.7 v_cr,lo, then print Γ_needed(V) = (2/3) ρ R e0(V)^2 V^2 / (α_f^2 - (k s)^2) [J/m^2], α_f = 1, k = 2.72,
s = V / sqrt(V^2 + C0^2). The capture rule bonds when Γ >= Γ_needed(V). No test row is read.
"""

import csv
import math
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "docs" / "research" / "data"
CAL = {"Al": ("14", 797.0, 810.5, 5305.5, 2700.0), "Cu": ("14", 539.0, 553.5, 3952.8, 8960.0),
       "Ni": ("10", 650.0, 655.0, 4495.2, 8908.0)}  # size µm, v_cr,lo, v_cr,mid (P18 rows), C0 m/s, rho kg/m^3


def fit(points: list[tuple[float, float]]) -> tuple[float, float]:
    xs = [math.log(v) for v, _ in points]
    ys = [math.log(e) for _, e in points]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    n = sum((x - mx) * (y - my) for x, y in zip(xs, ys, strict=True)) / sum((x - mx) ** 2 for x in xs)
    return my - n * mx, n


def main() -> None:
    obs = [r for r in csv.DictReader(open(DATA / "e0_law_observed_2026-12-05.csv")) if r["bonded"] == "0"]
    for mat, (size, vlo, vmid, c0, rho) in CAL.items():
        pts = [(float(r["V_mps"]), float(r["e"])) for r in obs
               if r["particle"] == mat and r["particle_size_um"].split()[0] == size and float(r["V_mps"]) <= 0.7 * vlo]
        a, n = fit(pts)
        radius = float(size) / 2e6
        print(f"{mat} {size} um: {len(pts)} points, n = {n:.3f}")
        for v in (300.0, 500.0, vmid, 1000.0, 1300.0):
            s = v / math.hypot(v, c0)
            area = 1 - (2.72 * s) ** 2
            e0 = math.exp(a + n * math.log(v))
            gamma = 2 / 3 * rho * radius * e0**2 * v**2 / area
            print(f"  V {v:7.1f}  e0 {e0:.3f}  A_el/(pi R^2) {area:.3f}  Gamma_needed {gamma:8.2f}")


if __name__ == "__main__":
    main()
