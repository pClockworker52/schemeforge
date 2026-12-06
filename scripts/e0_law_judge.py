"""Rebound-law check, step 4: judge Thornton (1997) against the b22 rebound points.

Spec docs/research/e0-law-check-2026-12-05.md (frozen) + amendment 1. Law and inputs from scripts/e0_law_predict.py
(e_pred evaluated at each measured V, judged Y = Yd_macro). Points: data/e0_law_observed_2026-12-05.csv, bonded = 0
only. Judged window V <= 0.7 v_cr,lo per dataset, v_cr,lo from data/vcr_lipit.csv: P18-Al (Al 14 um), P18-Al30
(Al 30 um; the paper prints only a point value, 770 m/s, used as v_cr,lo; reading stated before judging), P18-Cu,
P18-Ni. Per material (Al pooled over both sizes; per size reported): r = median(e_pred / e_obs); pass if
0.8 <= r <= 1.25 with >= 4 judged points. Reported: slope of ln e_obs vs ln V over the judged points, the JC A and
Yd_micro inputs, Zn (no Yd_macro, Yd_micro only), points above the window.
"""

import csv
import math
import statistics as st
from pathlib import Path

from e0_law_predict import thornton, v_yield

DATA = Path(__file__).resolve().parents[1] / "docs" / "research" / "data"
VCR_ROW = {("Al", "14"): "P18-Al", ("Al", "30"): "P18-Al30", ("Cu", "14"): "P18-Cu", ("Ni", "10"): "P18-Ni",
           ("Zn", "11"): "P18-Zn"}


def slope(pts):
    xs = [math.log(v) for v, _ in pts]
    ys = [math.log(e) for _, e in pts]
    mx, my = st.mean(xs), st.mean(ys)
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys, strict=True)) / sum((x - mx) ** 2 for x in xs)


def main() -> None:
    props = {r["id"]: r for r in csv.DictReader(open(DATA / "properties.csv"))}
    vcr = {}
    for r in csv.DictReader(open(DATA / "vcr_lipit.csv")):
        if r["id"].startswith("P18"):
            vcr[r["id"]] = float(r["vcr_low_mps"] or r["vcr_mid_mps"])
    obs = [r for r in csv.DictReader(open(DATA / "e0_law_observed_2026-12-05.csv")) if r["bonded"] == "0"]
    rows = []
    for mat in ("Al", "Cu", "Ni", "Zn"):
        h20, hg = props[f"P-H20-{mat}"], props[f"P-HG-{mat}"] if f"P-HG-{mat}" in props else None
        e_mod, nu, rho = float(h20["E_GPa"]) * 1e9, float(h20["nu"]), float(h20["rho_kg_m3"])
        estar = e_mod / (2 * (1 - nu**2))
        inputs = {"Yd_macro": h20["Yd_macro_MPa"], "JC_A": hg["JC_A_MPa"] if hg else "",
                  "Yd_micro": h20["Yd_micro_MPa"]}
        pts = [r for r in obs if r["particle"] == mat]
        judged, above = [], []
        for r in pts:
            size = r["particle_size_um"].split()[0]
            lim = 0.7 * vcr[VCR_ROW[(mat, size)]]
            (judged if float(r["V_mps"]) <= lim else above).append((float(r["V_mps"]), float(r["e"]), size))
        for label, y in inputs.items():
            if not y:
                continue
            vy = v_yield(1.61 * float(y) * 1e6, estar, rho)
            for subset, sel in (("all sizes", None), *(((f"{s} um"), s) for s in sorted({p[2] for p in judged}))):
                jp = [(v, e) for v, e, s in judged if sel is None or s == sel]
                if not jp:
                    continue
                ratios = [thornton(v, vy) / e for v, e in jp]
                r_med = st.median(ratios)
                ok = 0.8 <= r_med <= 1.25 and len(jp) >= 4
                rows.append([mat, label, subset, len(jp), len(above), round(r_med, 4), round(min(ratios), 4),
                             round(max(ratios), 4), round(slope(jp), 4) if len(jp) > 2 else "",
                             "pass" if ok else ("fail" if len(jp) >= 4 else "not determinable")])
    with open(DATA / "e0_law_judged_2026-12-06.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["material", "Y_input", "subset", "n_judged", "n_above_window", "r_median", "r_min", "r_max",
                    "slope_ln_e_ln_V", "result"])
        w.writerows(rows)
    for r in rows:
        print(r)


if __name__ == "__main__":
    main()
