#!/usr/bin/env python3
"""Rule of the bond limit check (docs/research/bond-limit-check-2026-12-26.md, section 5), with planted tests.

A ladder is {strength factor phi: share of the formed bond left at the end} for one mesh. The limit is where the share
passes 0.5: the geometric middle of the closest torn/holding pair. Maps are arrays over the 0.05 R bins, shape (bins,):
`form` = share of the bin that ever bonded, `left` = share of its strength left, `t` = time of tearing [ns].
"""

from math import log, sqrt

import numpy as np

HOLD = 0.5
STEP, FALL = 0.10, 0.8
STEP_LIMIT = 0.12  # the limit is known to about 0.04 only (brackets), so its step gets that much more room
SMALL_LIMIT, SMALL_MAP = 0.06, 0.04  # both steps below: no fall asked (bracket width; map noise)
WIDTH = 1.07  # largest allowed ratio of the closest holding to the closest torn strength
STEP_T = 1.0  # ns

Run = dict[str, np.ndarray]


def one_way(ladder: dict[float, float]) -> bool:
    """True if no weaker bond holds while a stronger one is torn."""
    hold = [ladder[p] >= HOLD for p in sorted(ladder)]
    return hold == sorted(hold)


def limit(ladder: dict[float, float]) -> tuple[float, float] | None:
    """(limit, bracket ratio), or None if the ladder does not contain the limit."""
    phi = sorted(ladder)
    hold = [ladder[p] >= HOLD for p in phi]
    if not one_way(ladder) or all(hold) or not any(hold):
        return None
    i = hold.index(True)
    return sqrt(phi[i - 1] * phi[i]), phi[i] / phi[i - 1]


def diff(a: np.ndarray, b: np.ndarray) -> float:
    s = float(b.sum())
    return float(np.abs(a - b).sum() / s) if s > 0 else float("inf")


def shrinks(e1: float, e2: float, small: float, step: float = STEP) -> bool:
    return e2 <= step and (e2 <= FALL * e1 or max(e1, e2) <= small)


def map_settles(r: dict[int, Run], key: str) -> bool:
    return shrinks(diff(r[16][key], r[32][key]), diff(r[32][key], r[64][key]), SMALL_MAP)


def classify(ladders: dict[int, dict[float, float]], hold: dict[int, Run], soft: Run, valid: bool = True) -> str:
    """hold = runs at the common strength phi_h on the three meshes; soft = the same on R/32 at spring alpha 1.25."""
    if not valid:
        return "invalid"
    if max(diff(soft[k], hold[32][k]) for k in ("form", "left")) > STEP:
        return "spring open"
    if not map_settles(hold, "form"):
        return "does not form alike"
    lim = {n: limit(ladders[n]) for n in (16, 32, 64)}
    if not all(one_way(v) for v in ladders.values()):
        return "no single limit"
    if any(v is None for v in lim.values()):
        return "limit open"
    steps = [abs(log(lim[a][0] / lim[b][0])) for a, b in ((16, 32), (32, 64))]
    if not shrinks(*steps, SMALL_LIMIT, STEP_LIMIT) or max(v[1] for v in lim.values()) > WIDTH:
        return "limit open"
    return "settles" if map_settles(hold, "left") else "limit settles, map open"


def course_label(torn: dict[int, Run]) -> str:
    """Second reading of 'settles': does the bond also tear in the same order and at the same time?"""

    def dt(a: Run, b: Run) -> float:
        m = (a["form"] >= 0.5) & (b["form"] >= 0.5) & np.isfinite(a["t"]) & np.isfinite(b["t"])
        both = (a["form"] >= 0.5) | (b["form"] >= 0.5)
        return float(np.abs(a["t"] - b["t"])[m].mean()) if m.sum() >= 0.8 * both.sum() else float("inf")

    e1, e2 = dt(torn[16], torn[32]), dt(torn[32], torn[64])
    ok = e2 <= STEP_T and (e2 <= FALL * e1 or max(e1, e2) <= 0.5)
    return "also in its course" if ok else "not in its course"


def _ladder(lim: float, start: tuple[float, ...], ratio: float) -> dict[float, float]:
    """Planted ladder: share 0.8 above the limit, 0 below; bisected until the bracket ratio is reached."""
    lad = {p: 0.8 if p > lim else 0.0 for p in start}
    while (v := limit(lad)) and v[1] > ratio:
        lad[v[0]] = 0.8 if v[0] > lim else 0.0
    return lad


def _run(edge: float, used: float, scatter: float, rng: np.random.Generator) -> Run:
    x = (np.arange(24) + 0.5) * 0.05
    form = np.clip((edge - (x - 0.025)) / 0.05, 0, 1)
    k = used * (1 + 2 * np.exp(-((x / 0.1) ** 2)) + 3 * np.exp(-(((edge - x) / 0.1) ** 2)))
    return {"form": form, "left": form * (1 - np.clip(k * (1 + scatter * rng.standard_normal(24)), 0, 1))}


# limits on R/16, 32, 64 | edges [R] | used share on R/16, 32, 64 | used share at alpha 1.25 on R/32
PLANTED = {
    "settles": ((0.75, 0.58, 0.54), (0.97, 0.98, 0.98), (0.30, 0.18, 0.15), 0.16),
    "limit settles, map open": ((0.75, 0.58, 0.54), (0.97, 0.98, 0.98), (0.30, 0.24, 0.08), 0.23),
    "limit open": ((0.75, 0.55, 0.42), (0.97, 0.98, 0.98), (0.30, 0.18, 0.15), 0.16),
    "no single limit": ((0.75, 0.58, 0.54), (0.97, 0.98, 0.98), (0.30, 0.18, 0.15), 0.16),
    "does not form alike": ((0.75, 0.58, 0.54), (0.97, 0.85, 0.70), (0.30, 0.18, 0.15), 0.16),
    "spring open": ((0.75, 0.58, 0.54), (0.97, 0.98, 0.98), (0.30, 0.18, 0.15), 0.32),
}


def self_test(scatter: float = 0.0, trials: int = 1, seed: int = 1) -> dict[str, float]:
    """Share of trials with the planted class; scatter = relative noise per bin and, for the limits, a tenth of it."""
    rng = np.random.default_rng(seed)
    out = {}
    for name, (lims, edges, used, soft) in PLANTED.items():
        hit = 0
        for _ in range(trials):
            lims_ = [v * (1 + 0.1 * scatter * rng.standard_normal()) for v in lims]
            start = (0.1, 0.25, 0.35, 0.5, 0.7, 1.0)
            lad = {n: _ladder(v, start, 1.025) for n, v in zip((16, 32), lims_, strict=False)}
            mid = limit(lad[32])[0]
            lad[64] = _ladder(lims_[2], (0.8 * mid, mid, 1.25 * mid), 1.06)
            if name == "no single limit":
                lad[64][0.8 * mid] = 0.9
            hold = {n: _run(e, u, scatter, rng) for n, e, u in zip((16, 32, 64), edges, used, strict=True)}
            hit += classify(lad, hold, _run(edges[1], soft, scatter, rng)) == name
        out[name] = hit / trials
    return out


if __name__ == "__main__":
    print("no scatter ", self_test())
    print("10% scatter", self_test(0.10, 2000))
    x = np.arange(24)
    torn = {n: {"form": (x < 19).astype(float), "t": 44 + 0.15 * x + d} for n, d in ((16, 2.0), (32, 0.8), (64, 0.1))}
    print("course:", course_label(torn), "|", course_label(torn | {64: torn[64] | {"t": torn[64]["t"] - 2}}))
