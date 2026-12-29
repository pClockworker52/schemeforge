#!/usr/bin/env python3
"""Rule of the bond place limits check (docs/research/bond-place-limits-check-2026-12-29.md), with planted tests.

The stretch rule at a limit below and one above the judged 0.091. Runs as in bond_place_rule.py: maps `touch` and `form`
over the 0.05 R bins, shape (bins,), on R/16, R/32, R/64 at spring alpha 5 and on R/32 at alpha 1.25.
"""

import numpy as np
from bond_limit_rule import diff
from bond_place_rule import PART, STEP, Run, _run, part


def side(r: dict[int, Run], soft: Run, valid: bool = True) -> str:
    """One limit: 'invalid', 'spring open', 'no part patch', 'place stays' or 'place moves' (R/32 to R/64)."""
    if not valid:
        return "invalid"
    if diff(soft["form"], r[32]["form"]) > STEP:
        return "spring open"
    if not all(PART[0] <= part(v) <= PART[1] for v in (r[32], r[64])):
        return "no part patch"
    return "place stays" if diff(r[32]["form"], r[64]["form"]) <= STEP else "place moves"


def classify(low: str, high: str) -> str:
    """Class of the check from the two sides (limit 0.085, limit 0.100)."""
    if "invalid" in (low, high):
        return "invalid"
    if "spring open" in (low, high):
        return "spring open"
    below, above = low == "place stays", high == "place stays"
    if below and above:
        return "firm"
    return "firm below only" if below else "firm above only" if above else "fragile"


# outer edge of the patch [R] on R/16, 32, 64 and on R/32 at alpha 1.25, for the low and the high limit
PLANTED = {
    "firm": ((0.42, 0.485, 0.46, 0.49), (0.42, 0.454, 0.43, 0.46)),
    "firm above only": ((0.42, 0.485, 0.66, 0.49), (0.42, 0.454, 0.43, 0.46)),
    "firm below only": ((0.42, 0.485, 0.46, 0.49), (0.42, 0.454, 0.36, 0.46)),
    "fragile": ((0.42, 0.485, 0.66, 0.49), (0.42, 0.454, 0.36, 0.46)),
    "spring open": ((0.42, 0.485, 0.46, 0.60), (0.42, 0.454, 0.43, 0.46)),
}


def self_test(scatter: float = 0.0, trials: int = 1, seed: int = 1) -> dict[str, float]:
    """Share of trials with the planted class; scatter moves every edge [R]."""
    rng = np.random.default_rng(seed)
    out = {}
    for want, sides in PLANTED.items():
        hit = 0
        for _ in range(trials):
            got = []
            for edges in sides:
                runs = [_run(0, e, 0.1, scatter, rng) for e in edges]
                got.append(side(dict(zip((16, 32, 64), runs[:3], strict=True)), runs[3]))
            hit += classify(*got) == want
        out[want] = hit / trials
    whole = _run(0, 0.90, 0.1, 0, rng)  # almost the whole contact bonds on R/64
    half = _run(0, 0.485, 0.1, 0, rng)
    out["no part patch"] = float(side({16: half, 32: half, 64: whole}, half) == "no part patch")
    return out


if __name__ == "__main__":
    print("no scatter      ", self_test())
    print("edges +- 0.005 R", self_test(0.005, 2000))
