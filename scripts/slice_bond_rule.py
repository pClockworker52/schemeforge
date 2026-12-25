#!/usr/bin/env python3
"""Rule of the slice bond check (docs/research/slice-bond-check-2026-12-25.md, section 5), with planted tests.

Per run two arrays over the 0.05 R bins, shape (bins,): `form` = share of the bin that ever bonded, `left` = share of
its bond strength left at the end, form * (1 - largest opening / delta_c), 0 where torn. Runs: tough, weak and near
bond on R/16, R/32, R/64 at spring alpha 5; tough bond at alpha 1.25 on R/32.
"""

import numpy as np

BIN = 0.05  # R
STEP, FALL, SMALL = 0.10, 0.8, 0.04
HOLD, TORN = 0.5, 0.1  # shares of the formed bond left at the end

Run = dict[str, np.ndarray]


def diff(a: np.ndarray, b: np.ndarray) -> float:
    """Sum of the bin-by-bin differences as a share of b's sum."""
    s = float(b.sum())
    return float(np.abs(a - b).sum() / s) if s > 0 else float("inf")


def shrinks(e1: float, e2: float) -> bool:
    return e2 <= STEP and (e2 <= FALL * e1 or max(e1, e2) <= SMALL)


def outcome(r: Run) -> str:
    share = float(r["left"].sum() / r["form"].sum())
    return "holds" if share >= HOLD else "torn" if share <= TORN else "partly"


def settles(t: dict[int, Run], key: str) -> bool:
    return shrinks(diff(t[16][key], t[32][key]), diff(t[32][key], t[64][key]))


def classify(tough: dict[int, Run], weak: dict[int, Run], soft: Run, valid: bool = True) -> str:
    if not valid:
        return "invalid"
    if max(diff(soft[k], tough[32][k]) for k in ("form", "left")) > STEP:
        return "spring open"
    if not settles(tough, "form"):
        return "does not form alike"
    same = all(outcome(r[32]) == outcome(r[64]) for r in (tough, weak))
    if not (same and settles(tough, "left")):
        return "forms, tearing open"
    split = outcome(tough[64]) == "holds" and outcome(weak[64]) == "torn"
    return "settles" if split else "settles, one-sided"


def near_label(near: dict[int, Run]) -> str:
    """Second reading, only used when the class is 'settles': the bond near its limit."""
    return "also near the limit" if settles(near, "left") else "not near the limit"


def _run(edge: float, used: float, scatter: float, rng: np.random.Generator, torn: bool = False) -> Run:
    """Planted run: patch edge [R]; opening / delta_c = used in the middle zone, more at the centre and the rim."""
    x = (np.arange(24) + 0.5) * BIN
    form = np.clip((edge - (x - BIN / 2)) / BIN, 0, 1)
    k = used * (1 + 5 * np.exp(-((x / 0.08) ** 2)) + 5 * np.exp(-(((edge - x) / 0.08) ** 2)))
    k = np.clip(k * (1 + scatter * rng.standard_normal(24)), 0, 1)
    return {"form": form, "left": 0 * form if torn else form * (1 - k)}


# edges on R/16, 32, 64 | used share on R/16, 32, 64 | alpha 1.25 on R/32: edge, used | weak bond torn
PLANTED = {
    "settles": ((0.97, 0.94, 0.93), (0.09, 0.13, 0.145), (0.94, 0.11), True),
    "settles, one-sided": ((0.97, 0.94, 0.93), (0.09, 0.13, 0.145), (0.94, 0.11), False),
    "forms, tearing open": ((0.97, 0.94, 0.93), (0.05, 0.13, 0.24), (0.94, 0.11), True),
    "does not form alike": ((0.97, 0.85, 0.70), (0.09, 0.10, 0.10), (0.85, 0.09), True),
    "spring open": ((0.97, 0.94, 0.93), (0.09, 0.13, 0.145), (0.94, 0.25), True),
}


def self_test(scatter: float = 0.0, trials: int = 1, seed: int = 1) -> dict[str, float]:
    """Share of trials that give the planted class; scatter = relative noise of the opening per bin (1 sigma)."""
    rng = np.random.default_rng(seed)
    out = {}
    for name, (edges, used, soft, torn) in PLANTED.items():
        hit = 0
        for _ in range(trials):
            tough = {n: _run(e, u, scatter, rng) for n, e, u in zip((16, 32, 64), edges, used, strict=True)}
            weak = {n: _run(e, u, scatter, rng, torn) for n, e, u in zip((16, 32, 64), edges, used, strict=True)}
            hit += classify(tough, weak, _run(*soft, scatter, rng)) == name
        out[name] = hit / trials
    return out


if __name__ == "__main__":
    print("no scatter ", self_test())
    print("10% scatter", self_test(0.10, 2000))
    rng = np.random.default_rng(0)
    for used in PLANTED["settles"][1], PLANTED["forms, tearing open"][1]:
        t = {n: _run(e, u, 0, rng) for n, e, u in zip((16, 32, 64), (0.97, 0.94, 0.93), used, strict=True)}
        print("steps of `left`:", [round(diff(t[a]["left"], t[b]["left"]), 3) for a, b in ((16, 32), (32, 64))])
