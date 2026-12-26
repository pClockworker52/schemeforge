#!/usr/bin/env python3
"""Class rule of the particle-code rate check, with planted tests.

Spec: docs/research/slice-rate-check-2026-12-24.md, section 5. Input per spring strength alpha: surface displacement
u [R] in bins of 0.05 R, shape (bins,), for the slice on R/16, R/32 and R/64; plus the 2D mesh's u on R/256 as
reference. The tests plant u = reference * (1 + error), so the right class is known.
"""

import numpy as np

STEP, SHRINK, TINY = 0.05, 0.8, 0.02  # settling rule of sections 79 to 81
GAP, GAP_TINY, FALL = 0.10, 0.05, 0.7  # agreement with the 2D mesh; clearly shrinking gap


def eps(a: np.ndarray, b: np.ndarray) -> float:
    """Sum |a - b| / sum |b|, divided by the finer mesh or the reference b."""
    return float(np.abs(a - b).sum() / np.abs(b).sum())


def measures(u: dict[int, np.ndarray], ref: np.ndarray) -> dict:
    """Steps and gaps of one ladder u[16], u[32], u[64]."""
    e1, e2 = eps(u[16], u[32]), eps(u[32], u[64])
    g16, g32, g64 = (eps(u[n], ref) for n in (16, 32, 64))
    settles = e2 <= STEP and (e2 <= SHRINK * e1 or max(e1, e2) <= TINY)
    agrees = g64 <= GAP and (g64 <= g32 or max(g32, g64) <= GAP_TINY)
    falls = g64 <= FALL * g32 and g32 <= g16
    gaps = {"g16": g16, "g32": g32, "g64": g64}
    return {"e1": e1, "e2": e2, **gaps, "settles": settles, "agrees": agrees, "falls": falls}


def classify(ladders: dict[str, dict[int, np.ndarray]], ref: np.ndarray, valid: bool = True) -> str:
    """Class from the ladders at alpha '5' and '1.25'; first that applies."""
    if not valid:
        return "invalid"
    m = {a: measures(u, ref) for a, u in ladders.items()}
    good = [a for a, x in m.items() if x["settles"] and x["agrees"]]
    if len(good) == 2:
        return "right answer"
    if len(good) == 1:
        return "spring decides"
    if all(x["falls"] for x in m.values()):
        return "approaching"
    if m["5"]["settles"]:
        return "wrong answer"
    return "does not settle"


PLANTED = {  # relative error on R/16, R/32, R/64 at alpha 5 and at alpha 1.25
    "right answer": ((0.16, 0.08, 0.04), (0.18, 0.09, 0.045)),
    "spring decides": ((0.16, 0.08, 0.04), (0.50, 0.42, 0.38)),
    "approaching": ((0.60, 0.36, 0.20), (0.80, 0.48, 0.27)),
    "wrong answer": ((0.34, 0.31, 0.30), (0.45, 0.42, 0.41)),
    "does not settle": ((-0.20, 0.00, 0.20), (-0.10, 0.15, 0.40)),
}


def self_test(scatter: float = 0.0, trials: int = 1, seed: int = 1) -> dict[str, float]:
    """Share of trials that give the planted class; scatter = relative noise per bin (1 sigma)."""
    rng = np.random.default_rng(seed)
    x = (np.arange(19) + 0.5) * 0.05
    ref = 0.15 * np.sin(np.pi * np.minimum(x / 1.4, 1.0))
    hits = {}
    for name, errs in PLANTED.items():
        n = 0
        for _ in range(trials):
            lad = {}
            for a, err in zip(("5", "1.25"), errs, strict=True):
                noise = scatter * rng.standard_normal((3, 19))
                lad[a] = {h: ref * (1 + e + z) for h, e, z in zip((16, 32, 64), err, noise, strict=True)}
            n += classify(lad, ref) == name
        hits[name] = n / trials
    return hits


if __name__ == "__main__":
    print("no scatter ", self_test())
    print("1 % scatter", self_test(0.01, 2000))
    print("3 % scatter", self_test(0.03, 2000))
