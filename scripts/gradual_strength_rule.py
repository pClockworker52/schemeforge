#!/usr/bin/env python3
"""Rule of the gradual strength check (docs/research/gradual-strength-check-2026-12-30.md), with planted tests.

Maps per 0.05 R bin of the block's original coordinate, shape (bins,): `touch` = share that ever touched, `form` =
largest share of full bond strength reached (0 where nothing bonded), `left` = share of full strength left at the end.
Slice: R/16, R/32, R/64 at spring alpha 5, R/64 at alpha 1.25 (R/32 at alpha 1.25 is reported only).
Sphere: rings instead of bins, weighted with their area; the spring is judged on R/32, its finest mesh.
"""

import numpy as np
from bond_limit_rule import FALL, diff
from bond_place_rule import STEP, Run, classify, hold_label
from sphere_bond_rule import AREA, CLOSE, OFF, step

CONTRAST = 0.2  # mean strength of the inner minus the outer half of the contact; 0 = "whatever touches bonds"


def contrast(r: Run) -> float:
    half = np.cumsum(r["touch"]) <= 0.5 * r["touch"].sum()
    inner, outer = (float(r["form"][m].sum() / r["touch"][m].sum()) for m in (half, ~half))
    return inner - outer


def slice_class(r: dict[int, Run], soft: Run, valid: bool = True) -> str:
    """soft: R/64 at alpha 1.25. 'invalid', 'spring open', 'no pattern', 'strength settles' or 'strength open'."""
    if not valid:
        return "invalid"
    if diff(soft["form"], r[64]["form"]) > STEP:
        return "spring open"
    c = classify(r, r[32])  # its own spring test sits on R/32 and is switched off here
    if c == "no part patch" or min(contrast(r[32]), contrast(r[64])) < CONTRAST:
        return "no pattern"
    return "strength settles" if c == "place settles" else "strength open"


def sphere_class(r: dict[int, Run], soft: Run, flat: np.ndarray, valid: bool = True) -> str:
    """r: R/16 and R/32 at alpha 5; soft: R/32 at alpha 1.25; flat: strength map of the 2D mesh without a bond."""
    if not valid:
        return "invalid"
    if step(soft["form"], r[32]["form"]) > STEP:
        return "spring open"
    e16, e32 = (step(r[n]["form"], flat) for n in (16, 32))
    if e32 <= OFF and e32 <= FALL * e16:
        return "place agrees"
    return "place close" if e32 <= CLOSE else "place off"


X = np.arange(24) * 0.05 + 0.025


def planted(zone: float, top: float = 0.155, lo: float = 0.05, hi: float = 0.15, used: float = 0.0) -> Run:
    """Stretch falling from `top` in the middle to 0.10 at 0.45 R, a flat zone from 0.50 to 0.78 R, 0 at 0.90 R."""
    y = np.interp(X, [0, 0.45, 0.50, 0.78, 0.90], [top, 0.10, zone, zone, 0.0])
    touch = (X < 0.95) * 1.0
    form = np.clip((y - lo) / (hi - lo), 0, 1) * touch
    return {"touch": touch, "form": form, "left": form * (1 - used)}


# height of the flat zone on R/16, 32, 64 and on R/64 at alpha 1.25 | class
PLANTED = [
    ((0.050, 0.081, 0.086, 0.084), "strength settles"),
    ((0.050, 0.081, 0.105, 0.103), "strength open"),
    ((0.070, 0.080, 0.090, 0.088), "strength open"),
    ((0.050, 0.081, 0.086, 0.070), "spring open"),
]


def self_test(scatter: float = 0.0, trials: int = 1, seed: int = 1) -> list[tuple[str, float]]:
    """Share of trials with the planted class; scatter is added to every zone height [stretch]."""
    rng, out = np.random.default_rng(seed), []
    for zones, want in PLANTED:
        hit = 0
        for _ in range(trials):
            a, b, c, s = (planted(z + scatter * rng.standard_normal()) for z in zones)
            hit += slice_class({16: a, 32: b, 64: c}, s) == want
        out.append((want, hit / trials))
    flat = {"touch": planted(0.08)["touch"], "form": 0.5 * planted(0.08)["touch"]}
    out.append(("no pattern", float(slice_class({16: flat, 32: flat, 64: flat}, flat) == "no pattern")))
    a, b = planted(0.095), planted(0.104)
    for soft, ref, want in ((0.101, 0.108, "place agrees"), (0.085, 0.108, "spring open"), (0.101, 0.140, "place off")):
        out.append((want, float(sphere_class({16: a, 32: b}, planted(soft), planted(ref)["form"]) == want)))
    return out


def window(z16: float = 0.050, z32: float = 0.081) -> tuple[float, float]:
    """Zone heights on R/64 that give 'strength settles' if R/16 and R/32 repeat the trials."""
    r = {16: planted(z16), 32: planted(z32)}
    zones = {z: planted(z) for z in np.arange(0.05, 0.14, 0.0005)}
    ok = [z for z, p in zones.items() if slice_class({**r, 64: p}, p) == "strength settles"]
    return round(float(min(ok)), 4), round(float(max(ok)), 4)


if __name__ == "__main__":
    print("no scatter          ", self_test())
    print("zone +- 0.001       ", self_test(0.001, 2000))
    print("zone window on R/64 ", window())
    r = {16: planted(0.05, used=0.4), 32: planted(0.081, used=0.1), 64: planted(0.086, used=0.08)}
    steps = [round(diff(r[a]["form"], r[b]["form"]), 3) for a, b in ((16, 32), (32, 64))]
    print("hold                ", hold_label(r), "| planted steps", steps, "| ring area", AREA[:2].round(4))
