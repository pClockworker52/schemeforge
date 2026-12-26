#!/usr/bin/env python3
"""Class rule of the sphere check, with planted tests.

Spec: docs/research/sphere-check-2026-12-24.md, section 5. Input: outward surface displacement u [R] in bins of
0.05 R, shape (bins,), of the 3D sphere at spring strength alpha 5 on R/8, R/16 and R/32; of the sphere at alpha 1.25
on R/16 (spring guard); of the axisymmetric 2D mesh on R/256 (reference). R/64 does not fit the machine, so the line
through R/16 and R/32, continued to spacing zero, u_line = 2 u32 - u16, stands in for it.
"""

import numpy as np
from slice_heat_rule import rows
from slice_rate_rule import GAP, SHRINK, STEP, TINY, eps

FALL = 0.8  # the gap must fall to this share or less at each refinement


def measures(u: dict[int, np.ndarray], weak16: np.ndarray, ref: np.ndarray) -> dict[str, float]:
    """Steps, gaps, gap of the line, spring guard."""
    return {"e1": eps(u[8], u[16]), "e2": eps(u[16], u[32]), **{f"g{n}": eps(u[n], ref) for n in (8, 16, 32)},
            "line": eps(2 * u[32] - u[16], ref), "guard": eps(weak16, u[16])}


def classify(u: dict[int, np.ndarray], weak16: np.ndarray, ref: np.ndarray, valid: bool = True) -> str:
    """Class; first that applies."""
    if not valid:
        return "invalid"
    m = measures(u, weak16, ref)
    if m["guard"] > STEP:
        return "spring open"
    shrinks = m["e2"] <= SHRINK * m["e1"] or max(m["e1"], m["e2"]) <= TINY
    if shrinks and m["e2"] <= STEP and m["g32"] <= GAP and m["g32"] <= max(m["g16"], STEP):
        return "right answer"
    if m["g16"] <= FALL * m["g8"] and m["g32"] <= FALL * m["g16"] and m["line"] <= GAP:
        return "on course"
    return "wrong answer" if shrinks else "does not settle"


PLANTED = {  # relative error on R/8, R/16, R/32 at alpha 5, and on R/16 at alpha 1.25
    "right answer": (0.14, 0.07, 0.035, 0.09),
    "on course": (0.70, 0.35, 0.17, 0.38),
    "spring open": (0.70, 0.35, 0.17, 0.60),
    "wrong answer": (0.70, 0.50, 0.40, 0.53),
    "does not settle": (-0.10, 0.05, 0.25, 0.07),
}


def self_test(scatter: float = 0.0, trials: int = 1, seed: int = 1) -> dict[str, float]:
    """Share of trials that give the planted class; scatter = relative noise per bin (1 sigma)."""
    rng = np.random.default_rng(seed)
    ref = 0.076 * np.sin(np.pi * np.minimum((np.arange(17) + 0.5) * 0.05 / 1.35, 1.0))
    hits = {}
    for name, err in PLANTED.items():
        n = 0
        for _ in range(trials):
            a = [ref * (1 + e + scatter * rng.standard_normal(17)) for e in err]
            n += classify(dict(zip((8, 16, 32), a[:3], strict=True)), a[3], ref) == name
        hits[name] = n / trials
    return hits


if __name__ == "__main__":
    print("no scatter ", self_test())
    for x in (0.01, 0.03):
        print(f"{x:.0%} scatter", self_test(x, 2000))
    print("Does the line work? Thin slice, line through R/16 and R/32 against the 2D mesh")
    s, q = rows("slice_rate_u.csv"), rows("rate_speed_u.csv")
    k, h, r, t = (rows(f) for f in ("slice_heat_u.csv", "heat_check_u.csv", "slice_heat_ref.csv", "thin_slice_u.csv"))
    cases = {"600 m/s, no heat": (s["L16-5-600"], s["L32-5-600"], s["L64-5-600"], q["L256-600"], 19),
             "800 m/s, no heat": (s["L16-5-800"], s["L32-5-800"], s["L64-5-800"], q["L256-800"], 21),
             "600 m/s, heat": (k["H16-5-600"], k["H32-5-600"], k["H64-5-600"], h["H1-256-600"], 20),
             "800 m/s, heat": (k["H16-5-800"], k["H32-5-800"], k["H64-5-800"], r["H1-256-800-t90"], 22),
             "200 m/s, today's law": (t["S16-5off-v200"], t["S32-5off-v200"], None, t["Q128-200"], 19)}
    for name, (a, b, c, ref, n) in cases.items():
        fine = "none " if c is None else f"{eps(c[:n], ref[:n]):.3f}"
        print(f"  {name:21s} gap R/16 {eps(a[:n], ref[:n]):.3f}, R/32 {eps(b[:n], ref[:n]):.3f}, R/64 {fine}, "
              f"line {eps(2 * b[:n] - a[:n], ref[:n]):.3f}")
