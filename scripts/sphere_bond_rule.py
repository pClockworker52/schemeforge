#!/usr/bin/env python3
"""Rule of the sphere bond check (docs/research/sphere-bond-check-2026-12-29.md, section 5), with planted tests.

Maps over rings of 0.05 R of the block's original radius, shape (rings,): `form` = share of the ring's area that bonded
by the rebound, `left` = share of the bond's strength left at the end. `flat` = the same map as `form`, as the 2D mesh
without a bond predicts it. Radii in R.
"""

import numpy as np

OFF = 0.10  # area bonded in only one of the two maps, over the area the 2D mesh predicts
CLOSE = 0.20
FALL = 0.8
SPRING = 0.10
HOLD, GONE = 0.5, 0.1

EDGE = np.arange(25) * 0.05
AREA = np.pi * np.diff(EDGE**2)

Run = dict[str, np.ndarray]


def radius(form: np.ndarray) -> float:
    """Radius [R] of the full disc with the same bonded area."""
    return float(np.sqrt((form * AREA).sum() / np.pi))


def step(a: np.ndarray, b: np.ndarray) -> float:
    """Area bonded in only one of two maps, over the bonded area of the second."""
    return float((np.abs(a - b) * AREA).sum() / (b * AREA).sum())


def place(r: dict[int, Run], soft: Run, flat: np.ndarray, valid: bool = True) -> str:
    """Class. r: meshes 16 and 32; soft: R/16 at spring alpha 1.25."""
    if not valid:
        return "invalid"
    if step(soft["form"], r[16]["form"]) > SPRING:
        return "spring open"
    e16, e32 = (step(r[n]["form"], flat) for n in (16, 32))
    if e32 <= OFF and e32 <= FALL * e16:
        return "place agrees"
    return "place close" if e32 <= CLOSE else "place off"


def share(r: Run) -> float:
    """Share of the bond's strength left, over the bonded area."""
    return float((r["left"] * AREA).sum() / (r["form"] * AREA).sum())


def hold(r: Run) -> str:
    s = share(r)
    return "holds" if s >= HOLD else "tears" if s < GONE else "partly"


def _run(edge: float, scatter: float, rng: np.random.Generator, left: float = 0.8) -> Run:
    """Planted disc of radius `edge` [R]; scatter moves the edge [R]."""
    e = edge + scatter * rng.standard_normal()
    form = np.clip((np.minimum(e, EDGE[1:]) ** 2 - EDGE[:-1] ** 2) * np.pi / AREA, 0, 1)
    return {"form": form, "left": left * form}


# patch radius [R] on R/16, on R/32 and on R/16 with the soft spring | expected class; the 2D mesh predicts 0.797
PLANTED = {
    "place agrees": ((0.740, 0.775, 0.745), "place agrees"),
    "place close": ((0.740, 0.735, 0.745), "place close"),
    "place off": ((0.740, 0.600, 0.745), "place off"),
    "spring open": ((0.740, 0.775, 0.680), "spring open"),
}


def self_test(scatter: float = 0.0, trials: int = 1, seed: int = 1) -> dict[str, float]:
    """Share of trials with the planted class."""
    rng, out = np.random.default_rng(seed), {}
    flat = _run(0.797, 0, rng)["form"]
    for name, (e, want) in PLANTED.items():
        runs = [[_run(x, scatter, rng) for x in e] for _ in range(trials)]
        out[name] = sum(place({16: a, 32: b}, s, flat) == want for a, b, s in runs) / trials
    return out


# trial on R/16, Y' 0.100 (modeller's scratch build): form per ring; used only to test the window
TRIAL16 = [1.0] * 9 + [0.993, 0.770, 0.739, 0.899, 0.693, 0.978, 0.833, 0.198] + [0.0] * 7


def window(flat: float = 0.797) -> tuple[float, float]:
    """Radii [R] of a full disc on R/32 that give 'place agrees' if R/16 repeats the trial."""
    rng = np.random.default_rng(1)
    a, f = {"form": np.array(TRIAL16)}, _run(flat, 0, rng)["form"]
    ok = [x for x in np.arange(0.5, 1.1, 0.001) if place({16: a, 32: _run(x, 0, rng)}, a, f) == "place agrees"]
    return round(float(min(ok)), 3), round(float(max(ok)), 3)


if __name__ == "__main__":
    print("no scatter      ", self_test())
    print("edge +- 0.005 R ", self_test(0.005, 2000))
    print("window for a full disc on R/32:", window())
    g = np.random.default_rng(1)
    print("hold labels:", [hold(_run(0.8, 0, g, x)) for x in (0.8, 0.3, 0.0)])
