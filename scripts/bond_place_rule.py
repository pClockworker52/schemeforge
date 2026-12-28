#!/usr/bin/env python3
"""Rule of the bond place check (docs/research/bond-place-check-2026-12-28.md, section 5), with planted tests.

One call judges one bonding rule (stretch or sliding) at one threshold. Maps over the 0.05 R bins, shape (bins,):
`touch` = share of the bin that ever touched, `form` = share that ever bonded, `left` = share of strength left at the
end. Runs on R/16, R/32, R/64 at spring alpha 5, and on R/32 at alpha 1.25.
"""

import numpy as np
from bond_limit_rule import diff, map_settles

STEP = 0.10
PART = (0.2, 0.8)  # the bonded share of the contact must stay inside, else the test says nothing about "where"
HOLD = 0.5

Run = dict[str, np.ndarray]


def part(r: Run) -> float:
    """Bonded share of the contact length."""
    return float(r["form"].sum() / r["touch"].sum())


def shape(r: Run) -> str:
    """Bonded share of the inner against the outer half of the contact: 'middle', 'ring' or 'mixed'."""
    half = np.cumsum(r["touch"]) <= 0.5 * r["touch"].sum()
    inner, outer = (float(r["form"][m].sum() / r["touch"][m].sum()) for m in (half, ~half))
    return "middle" if inner > 2 * outer else "ring" if outer > 2 * inner else "mixed"


def classify(r: dict[int, Run], soft: Run, valid: bool = True) -> str:
    if not valid:
        return "invalid"
    if diff(soft["form"], r[32]["form"]) > STEP:
        return "spring open"
    if not all(PART[0] <= part(v) <= PART[1] for v in r.values()):
        return "no part patch"
    return "place settles" if map_settles(r, "form") else "place open"


def hold_label(r: dict[int, Run]) -> str:
    """Second reading of 'place settles': does the patch also hold (or tear) alike?"""
    share = {n: float(v["left"].sum() / v["form"].sum()) for n, v in r.items()}
    if share[32] < 0.1 and share[64] < 0.1:
        return "tears alike"
    if min(share[32], share[64]) >= HOLD and map_settles(r, "left"):
        return "holds alike"
    return "outcome open"


def _run(lo: float, hi: float, used: float, scatter: float, rng: np.random.Generator) -> Run:
    """Planted patch from lo to hi [R] in a contact of 0.95 R; scatter moves both edges [R]."""
    x = np.arange(24) * 0.05

    def fill(a: float, b: float) -> np.ndarray:
        return np.clip((np.minimum(b, x + 0.05) - np.maximum(a, x)) / 0.05, 0, 1)

    lo_, hi_ = (e + scatter * rng.standard_normal() if 0 < e < 0.95 else e for e in (lo, hi))
    form = fill(lo_, hi_)
    return {"touch": fill(0, 0.95), "form": form, "left": form * (1 - used)}


# inner and outer edge of the patch [R] on R/16, 32, 64 and on R/32 at alpha 1.25 | expected class, shape on R/64
PLANTED = {
    "place settles, middle": ([(0, 0.56), (0, 0.49), (0, 0.47), (0, 0.48)], "place settles", "middle"),
    "place settles, ring": ([(0.36, 0.95), (0.45, 0.95), (0.47, 0.95), (0.46, 0.95)], "place settles", "ring"),
    "place open": ([(0.35, 0.95), (0.45, 0.95), (0.55, 0.95), (0.46, 0.95)], "place open", "ring"),
    "no part patch": ([(0, 0.60), (0, 0.49), (0, 0.05), (0, 0.48)], "no part patch", "middle"),
    "spring open": ([(0.36, 0.95), (0.45, 0.95), (0.47, 0.95), (0.60, 0.95)], "spring open", "ring"),
}


def self_test(scatter: float = 0.0, trials: int = 1, seed: int = 1) -> dict[str, float]:
    """Share of trials with the planted class and shape."""
    rng = np.random.default_rng(seed)
    out = {}
    for name, (edges, want, form) in PLANTED.items():
        hit = 0
        for _ in range(trials):
            runs = [_run(*e, 0.1, scatter, rng) for e in edges]
            r = dict(zip((16, 32, 64), runs[:3], strict=True))
            hit += classify(r, runs[3]) == want and shape(r[64]) == form
        out[name] = hit / trials
    return out


if __name__ == "__main__":
    print("no scatter      ", self_test())
    print("edges +- 0.005 R", self_test(0.005, 2000))
    gen = np.random.default_rng(1)
    for u in ((0.2, 0.1, 0.05), (1.0, 1.0, 1.0), (1.0, 0.6, 0.1)):
        planted = {n: _run(0.45, 0.95, v, 0, gen) for n, v in zip((16, 32, 64), u, strict=True)}
        print("strength used", u, "->", hold_label(planted))
