#!/usr/bin/env python3
"""Rule of the slice bond check (docs/research/slice-bond-check-2026-12-25.md, section 5), with planted tests.

Per run: `form` = share of each 0.05 R bin that ever bonded, `kappa` = median over the bin of the largest opening of its
bond points [um], both shape (bins,), reference coordinates; `holds` = no judged bin has lost more than half its bond at
the end. Runs: weak and tough bond on R/16, R/32, R/64 at spring alpha 5; tough bond at alpha 1.25 on R/32.
"""

import numpy as np

BIN = 0.05  # R
STEP, FALL, SMALL = 0.10, 0.8, 0.04


def patch_diff(a: np.ndarray, b: np.ndarray) -> float:
    """Area on which two patches differ, as a share of patch b."""
    return float(np.abs(a - b).sum() / b.sum())


def open_diff(ka: np.ndarray, fa: np.ndarray, kb: np.ndarray, fb: np.ndarray) -> float:
    """Mean relative difference of the largest opening, on bins at least half bonded in both runs."""
    m = (fa >= 0.5) & (fb >= 0.5)
    return float(np.abs(ka[m] - kb[m]).sum() / kb[m].sum()) if m.any() else float("inf")


def shrinks(e1: float, e2: float) -> bool:
    return e2 <= STEP and (e2 <= FALL * e1 or max(e1, e2) <= SMALL)


def measures(tough: dict[int, dict], soft: dict) -> dict[str, float]:
    """Steps of the patch (f1, f2) and of the opening (k1, k2) from the tough runs; spring guard on R/32."""
    t = tough
    m = {f"f{i}": patch_diff(t[a]["form"], t[b]["form"]) for i, a, b in ((1, 16, 32), (2, 32, 64))}
    for i, a, b in ((1, 16, 32), (2, 32, 64)):
        m[f"k{i}"] = open_diff(t[a]["kappa"], t[a]["form"], t[b]["kappa"], t[b]["form"])
    return m | {
        "guard_f": patch_diff(soft["form"], t[32]["form"]),
        "guard_k": open_diff(soft["kappa"], soft["form"], t[32]["kappa"], t[32]["form"]),
    }


def classify(weak: dict[int, bool], tough: dict[int, dict], soft: dict, valid: bool = True) -> str:
    """weak = {mesh: holds}; tough = {mesh: {"form", "kappa", "holds"}}; soft = the same for alpha 1.25 on R/32."""
    if not valid:
        return "invalid"
    m = measures(tough, soft)
    if max(m["guard_f"], m["guard_k"]) > STEP or soft["holds"] != tough[32]["holds"]:
        return "spring open"
    if not shrinks(m["f1"], m["f2"]):
        return "does not form alike"
    same = tough[32]["holds"] == tough[64]["holds"] and weak[32] == weak[64]
    if not (same and shrinks(m["k1"], m["k2"])):
        return "forms, tearing open"
    return "settles" if tough[64]["holds"] and not weak[64] else "settles, one-sided"


def _case(errs: tuple[float, ...], weak: tuple[bool, ...], scatter: float, rng: np.random.Generator) -> str:
    """Planted runs: patch edge 0.85 R shifted by errs[0:3] [R], opening times 1 + errs[3:6]; spring errs[6:8]."""
    x = (np.arange(24) + 0.5) * BIN

    def run(shift: float, scale: float) -> dict:
        form = np.clip((0.85 + shift - (x - BIN / 2)) / BIN, 0, 1)
        k = 0.12 * (1 + 0.3 * x**2) * (1 + scale) * (1 + scatter * rng.standard_normal(24))
        return {"form": form, "kappa": k, "holds": True}

    t = {n: run(errs[i], errs[3 + i]) for i, n in enumerate((16, 32, 64))}
    soft = run(errs[1] + errs[6], (1 + errs[4]) * (1 + errs[7]) - 1)
    return classify(dict(zip((16, 32, 64), weak, strict=True)), t, soft)


TEAR = (False, False, False)
PLANTED = {
    "settles": ((0.06, 0.03, 0.01, 0.30, 0.12, 0.05, 0.01, 0.03), TEAR),
    "settles, one-sided": ((0.06, 0.03, 0.01, 0.30, 0.12, 0.05, 0.01, 0.03), (True, True, True)),
    "forms, tearing open": ((0.06, 0.03, 0.01, 0.60, 0.35, 0.10, 0.01, 0.03), TEAR),
    "does not form alike": ((0.25, 0.15, 0.00, 0.30, 0.12, 0.05, 0.01, 0.03), TEAR),
    "spring open": ((0.06, 0.03, 0.01, 0.30, 0.12, 0.05, 0.01, 0.25), TEAR),
}


def self_test(scatter: float = 0.0, trials: int = 1, seed: int = 1) -> dict[str, float]:
    """Share of trials that give the planted class; scatter = relative noise of the opening per bin (1 sigma)."""
    rng = np.random.default_rng(seed)
    return {c: sum(_case(e, w, scatter, rng) == c for _ in range(trials)) / trials for c, (e, w) in PLANTED.items()}


if __name__ == "__main__":
    print("no scatter ", self_test())
    print("3% scatter ", self_test(0.03, 2000))
