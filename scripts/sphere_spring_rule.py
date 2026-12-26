#!/usr/bin/env python3
"""Second judgement of the sphere check after "spring open", with planted tests.

Spec: docs/research/sphere-check-2026-12-24.md, amendment 1. Input: outward surface displacement u [R] in bins of
0.05 R, shape (bins,), at spring strength alpha 5 on R/8, R/16, R/32 and at alpha 1.25 on R/16, R/32; reference: 2D
mesh on R/256. Each reading of the moment (interpolated, nearest frame) gives one set; both must pass.
"""

import numpy as np
from slice_heat_rule import rows
from slice_rate_rule import GAP, STEP, eps
from sphere_rule import FALL

HALVE = 0.5  # the spring's effect on R/32 must be at most this share of its effect on R/16


def measures(hard: dict[int, np.ndarray], soft: dict[int, np.ndarray], ref: np.ndarray) -> dict[str, float]:
    """Gaps, gaps of the lines through R/16 and R/32, spring effect on both meshes."""
    m = {f"g{n}": eps(hard[n], ref) for n in (8, 16, 32)} | {f"s{n}": eps(soft[n], ref) for n in (16, 32)}
    m |= {"line": eps(2 * hard[32] - hard[16], ref), "soft_line": eps(2 * soft[32] - soft[16], ref)}
    return m | {f"guard{n}": eps(soft[n], hard[n]) for n in (16, 32)}


def passes(hard: dict[int, np.ndarray], soft: dict[int, np.ndarray], ref: np.ndarray) -> bool:
    """One reading of the moment: both springs head for the reference and the spring's effect dies out."""
    m = measures(hard, soft, ref)
    falls = m["g16"] <= FALL * m["g8"] and m["g32"] <= FALL * m["g16"] and m["s32"] <= FALL * m["s16"]
    fades = m["guard32"] <= min(STEP, HALVE * m["guard16"])
    return falls and fades and m["line"] <= GAP and m["soft_line"] <= GAP


def classify(readings: list[tuple], valid: bool = True) -> str:
    """Class from all readings of the moment, each (hard, soft, ref)."""
    if not valid:
        return "invalid"
    return "on course" if all(passes(*r) for r in readings) else "spring decides"


PLANTED = {  # relative error at alpha 5 on R/8, R/16, R/32; at alpha 1.25 on R/16, R/32
    "on course": (0.53, 0.35, 0.15, 0.41, 0.165),
    "spring decides": (0.53, 0.35, 0.15, 0.41, 0.21),
}


def self_test(scatter: float = 0.0, trials: int = 1, seed: int = 1) -> dict[str, float]:
    """Share of trials that give the planted class; scatter = relative noise per bin (1 sigma)."""
    rng = np.random.default_rng(seed)
    ref = 0.073 * np.sin(np.pi * np.minimum((np.arange(20) + 0.5) * 0.05 / 1.35, 1.0))
    hits = {}
    for name, err in PLANTED.items():
        n = 0
        for _ in range(trials):
            a = [ref * (1 + e + scatter * rng.standard_normal(20)) for e in err]
            n += classify([({8: a[0], 16: a[1], 32: a[2]}, {16: a[3], 32: a[4]}, ref)]) == name
        hits[name] = n / trials
    return hits


if __name__ == "__main__":
    print("no scatter ", self_test())
    print("1% scatter ", self_test(0.01, 2000))
    s = rows("slice_rate_u.csv")
    for v, n in ((600, 19), (800, 21)):
        g = [eps(s[f"L{m}-1.25-{v}"][:n], s[f"L{m}-5-{v}"][:n]) for m in (16, 32, 64)]
        print(f"slice without heat, {v} m/s, spring effect on R/16, R/32, R/64:", " ".join(f"{x:.4f}" for x in g))
    print("today's law (section 78, 600 m/s, softening off), the same:", end=" ")
    t = rows("thin_slice_u.csv")
    print(" ".join(f"{eps(t[f'S{m}-1.25off'][:19], t[f'S{m}-5off'][:19]):.4f}" for m in (16, 32, 64)))
