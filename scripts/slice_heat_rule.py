#!/usr/bin/env python3
"""Class rule of the particle-code heat check, with planted tests.

Spec: docs/research/slice-heat-check-2026-12-24.md, section 5. Input: surface displacement u [R] in bins of 0.05 R,
shape (bins,), of the slice at spring strength alpha 5 on R/16, R/32 and R/64; of the slice at alpha 1.25 on R/32
(spring guard); of the 2D mesh with the same law and heat on R/256 (reference). Steps, gaps and limits are those of
slice_rate_rule.py.
"""

import csv
from pathlib import Path

import numpy as np
from slice_rate_rule import STEP, eps, measures

RES = Path(__file__).parents[1] / "docs/research/opencourant/results"


def classify(u: dict[int, np.ndarray], weak32: np.ndarray, ref: np.ndarray, valid: bool = True) -> str:
    """Class from the ladder at alpha 5 and the guard run at alpha 1.25 on R/32; first that applies."""
    if not valid:
        return "invalid"
    m = measures(u, ref)
    if m["settles"] and m["agrees"]:
        return "right answer" if eps(weak32, u[32]) <= STEP else "spring open"
    if m["falls"]:
        return "approaching"
    return "wrong answer" if m["settles"] else "does not settle"


PLANTED = {  # relative error on R/16, R/32, R/64 at alpha 5, and on R/32 at alpha 1.25
    "right answer": (0.14, 0.07, 0.035, 0.09),
    "spring open": (0.14, 0.07, 0.035, 0.20),
    "approaching": (0.50, 0.30, 0.17, 0.33),
    "wrong answer": (0.34, 0.31, 0.30, 0.33),
    "does not settle": (-0.20, 0.00, 0.20, 0.05),
}


def self_test(scatter: float = 0.0, trials: int = 1, seed: int = 1) -> dict[str, float]:
    """Share of trials that give the planted class; scatter = relative noise per bin (1 sigma)."""
    rng = np.random.default_rng(seed)
    ref = 0.18 * np.sin(np.pi * np.minimum((np.arange(20) + 0.5) * 0.05 / 1.4, 1.0))
    hits = {}
    for name, err in PLANTED.items():
        n = 0
        for _ in range(trials):
            a = [ref * (1 + e + scatter * rng.standard_normal(20)) for e in err]
            n += classify(dict(zip((16, 32, 64), a[:3], strict=True)), a[3], ref) == name
        hits[name] = n / trials
    return hits


def rows(name: str) -> dict[str, np.ndarray]:
    """Committed u rows [R] per case, shape (bins,)."""
    with open(RES / name) as f:
        return {r["case"]: np.array([float(v) for k, v in r.items() if k.startswith("bin") and v])
                for r in csv.DictReader(f) if r["item"] == "u"}


if __name__ == "__main__":
    print("no scatter ", self_test())
    print("1 % scatter", self_test(0.01, 2000))
    s, q, h = rows("slice_rate_u.csv"), rows("rate_speed_u.csv"), rows("heat_check_u.csv")
    for v, n in ((600, 19), (800, 21)):
        lad = {m: s[f"L{m}-5-{v}"][:n] for m in (16, 32, 64)}
        weak = s[f"L32-1.25-{v}"][:n]
        found = classify(lad, weak, q[f"L256-{v}"][:n])
        print(f"section 82, {v} m/s, no heat: {found}, guard {eps(weak, lad[32]):.4f}")
    a, b = q["L256-600"][:20], h["H1-256-600"][:20]
    print(f"600 m/s, 2D mesh without heat against with heat: {eps(a, b):.3f}")
    lad = {m: s[f"L{m}-5-600"][:20] for m in (16, 32, 64)}
    found = classify(lad, s["L32-1.25-600"][:20], b)
    print(f"wrong reference (slice without heat, 2D mesh with heat): {found}, gap {eps(lad[64], b):.3f}")
