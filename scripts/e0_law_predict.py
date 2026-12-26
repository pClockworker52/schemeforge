"""Rebound-law check, step 2: Thornton (1997) restitution predictions, committed before any measured e is extracted.

Spec: docs/research/e0-law-check-2026-12-05.md (frozen; Peter 2026-12-05: "use Thornton", so Thornton is judged).
Law (Thornton 1997, J. Appl. Mech. 64:383, elastic-perfectly-plastic sphere), for V > V_y:
    e = sqrt(6*sqrt(3)/5) * sqrt(1 - (1/6) (V_y/V)^2)
        * [ (V_y/V) / ( (V_y/V) + 2 sqrt(6/5 - (1/5) (V_y/V)^2) ) ]^(1/4),     e = 1 for V <= V_y,
    V_y = (pi / (2 E*))^2 * (2 / (5 rho*))^(1/2) * p_y^(5/2)   (yield velocity),
sphere on a half-space (LIPIT target): R* = R, m* = m, rho* = rho; matched pair E* = E / (2 (1 - nu^2)).
p_y (limiting contact pressure) = 1.61 Y (Hertz peak pressure at first yield, Johnson 1985), fixed before any data.
V_y does not depend on R, so e depends on V/V_y only. V_y is cross-checked against Hertz directly (check below).
Inputs: properties.csv P-H20 rows (E, nu, rho; Hassani2020 Table S1). Judged Y = Yd_macro; reported Y = JC A (P-HG
rows) and Yd_micro (circular: fitted to rebound). Output: data/e0_law_predictions_2026-12-05.csv, 100-1000 m/s.
"""

import csv
import math
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "docs" / "research" / "data"


def v_yield(py: float, estar: float, rho: float) -> float:
    return (math.pi / (2 * estar)) ** 2 * math.sqrt(2 / (5 * rho)) * py**2.5


def v_yield_hertz(py: float, estar: float, rho: float, r: float = 5e-6) -> float:
    """Independent check: V at which the Hertz peak pressure of a sphere on a half-space reaches p_y."""
    m = rho * 4 / 3 * math.pi * r**3
    # Hertz: delta_max = (15 m V^2 / (16 E* sqrt(R)))^(2/5); a = sqrt(R delta); p0 = 2 E* a / (pi R)
    a_needed = py * math.pi * r / (2 * estar)
    delta = a_needed**2 / r
    return math.sqrt(delta**2.5 * 16 * estar * math.sqrt(r) / (15 * m))


def thornton(v: float, vy: float) -> float:
    if v <= vy:
        return 1.0
    x = vy / v
    return (math.sqrt(6 * math.sqrt(3) / 5) * math.sqrt(1 - x**2 / 6)
            * (x / (x + 2 * math.sqrt(6 / 5 - x**2 / 5))) ** 0.25)


def main() -> None:
    props = {r["id"]: r for r in csv.DictReader(open(DATA / "properties.csv"))}
    out = []
    for mat in ("Al", "Cu", "Ni"):
        h20, hg = props[f"P-H20-{mat}"], props[f"P-HG-{mat}"]
        e_mod, nu, rho = float(h20["E_GPa"]) * 1e9, float(h20["nu"]), float(h20["rho_kg_m3"])
        estar = e_mod / (2 * (1 - nu**2))
        for label, y in (("Yd_macro (judged)", h20["Yd_macro_MPa"]), ("JC_A (reported)", hg["JC_A_MPa"]),
                         ("Yd_micro (reported, circular)", h20["Yd_micro_MPa"])):
            y = float(y) * 1e6
            py = 1.61 * y
            vy = v_yield(py, estar, rho)
            vy_h = v_yield_hertz(py, estar, rho)
            assert abs(vy / vy_h - 1) < 1e-12, (mat, vy, vy_h)
            for v in range(100, 1001, 50):
                e = round(thornton(v, vy), 5)
                out.append([mat, label, y / 1e6, round(estar / 1e9, 3), rho, round(vy, 4), v, e])
    with open(DATA / "e0_law_predictions_2026-12-05.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["material", "Y_input", "Y_MPa", "Estar_GPa", "rho", "V_y_mps", "V_mps", "e_pred"])
        w.writerows(out)
    for r in out:
        if r[1].startswith("Yd_macro") and r[6] in (100, 300, 500, 700, 1000):
            print(r)


if __name__ == "__main__":
    main()
