"""Censored fit of CS-20's ring constant k on the calibration ring radii (rule: ring-k-rule-2026-12-02.md).

Usage:
    python scripts/ring_k_fit.py            # fit data/ring_radii_calibration.csv, print and write data/ring_k_fit.csv
    python scripts/ring_k_fit.py --selftest # synthetic check of the censored fit (no project data read)

Per side of a section (columns side_{a,b}_um, side_{a,b}_status, side_{a,b}_hi_um, rim_{a,b}_um, ratio_{a,b}):
    status observed | ge (at least) | le (at most) | interval (side_um .. side_hi_um) | not_visible | n/a.
k for one side: k = (r / R) / sin(beta_c), sin(beta_c) = V / sqrt(V^2 + c^2), c = sqrt(E / (3 (1 - 2 nu)) / rho) of the
particle by rule P1 (data/properties.csv, rows P-H20-*). Units: r, R in um; V, c in m/s; k dimensionless.
Contact fraction for one side: f = r / rim (rim = contact half-width on that side), or the printed ratio.
Model: ln k ~ Normal(mu, sigma), maximum likelihood with censoring (Tobit); each usable side of a particle carries
weight 1 / (number of usable sides of that particle), so every particle weighs 1.
"""

from __future__ import annotations

import csv
import math
import sys
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from scipy import optimize, stats

DATA = Path(__file__).resolve().parents[1] / "docs" / "research" / "data"
SIGMA_CLUSTER = 0.25  # rule §3
MIN_PARTICLES = 5  # rule §3
USABLE = ("observed", "ge", "le", "interval")


@dataclass
class Obs:
    """One side in log units: kind in USABLE; lo, hi in ln units (hi only for interval)."""

    row: str
    kind: str
    lo: float
    hi: float
    w: float
    method: str
    one_sided: bool


def sound_speeds() -> dict[str, float]:
    """Bulk sound speed c (m/s) per material from the P-H20 rows (rule P1)."""
    out = {}
    with open(DATA / "properties.csv", newline="") as f:
        for r in csv.DictReader(f):
            if not r["id"].startswith("P-H20-"):
                continue
            try:
                e, nu, rho = float(r["E_GPa"]) * 1e9, float(r["nu"]), float(r["rho_kg_m3"])
            except ValueError:
                continue
            out.setdefault(r["material"].split()[0], math.sqrt(e / (3 * (1 - 2 * nu)) / rho))
    return out


def material(name: str) -> str:
    return name.split()[0].split("(")[0].strip().rstrip(",")


def num(x: str) -> float | None:
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def side_obs(row: dict, side: str, scale, use_ratio: bool) -> tuple[str, float, float] | None:
    """(kind, lo, hi) in ln units for one side, or None. scale(r_um) -> quantity, or None if not computable."""
    kind = (row.get(f"side_{side}_status") or "").strip()
    if kind not in USABLE:
        return None
    if use_ratio and num(row.get(f"ratio_{side}")) is not None and num(row.get(f"side_{side}_um")) is None:
        lo, hi = num(row[f"ratio_{side}"]), None
        q_lo, q_hi = lo, hi
    else:
        lo, hi = num(row.get(f"side_{side}_um")), num(row.get(f"side_{side}_hi_um"))
        if lo is None:
            return None
        q_lo = scale(lo, side)
        q_hi = scale(hi, side) if hi is not None else None
    if q_lo is None or q_lo <= 0 or (kind == "interval" and (q_hi is None or q_hi <= q_lo)):
        return None
    return kind, math.log(q_lo), (math.log(q_hi) if q_hi else math.nan)


def collect(rows: list[dict], quantity: str, c: dict[str, float], c_of: str = "particle",
            drop_one_sided: bool = False) -> list[Obs]:
    """Observations of ln k (quantity 'k') or ln f (quantity 'f')."""
    out = []
    for r in rows:
        one = "one-sided" in (r.get("notes") or "")
        if drop_one_sided and one:
            continue
        if quantity == "k":
            mat = material(r["particle"] if c_of == "particle" else r["substrate"])
            R, V = num(r.get("R_um")), num(r.get("V_mps"))
            if R is None or V is None or mat not in c:
                continue
            s = V / math.hypot(V, c[mat])

            def scale(x, side, R=R, s=s):
                return (x / R) / s
        else:
            def scale(x, side, r=r):
                rim = num(r.get(f"rim_{side}_um"))
                return x / rim if rim else None
        sides = [o for o in (side_obs(r, sd, scale, quantity == "f") for sd in ("a", "b")) if o]
        for kind, lo, hi in sides:
            out.append(Obs(r["id"], kind, lo, hi, 1 / len(sides), r.get("method", ""), one))
    return out


def fit(obs: list[Obs]) -> dict:
    """Weighted censored ML of (mu, sigma) of a normal in ln units."""
    particles = {o.row for o in obs}
    anchored = {o.row for o in obs if o.kind in ("observed", "interval")}
    res = {"n_particles": len(particles), "n_sides": len(obs), "n_anchored": len(anchored)}
    if len(anchored) < 2:
        return res | {"mu": math.nan, "sigma": math.nan, "median": math.nan}

    def nll(p):
        mu, sig = p[0], math.exp(p[1])
        t = 0.0
        for o in obs:
            z = (o.lo - mu) / sig
            if o.kind == "observed":
                t += o.w * (stats.norm.logpdf(z) - math.log(sig))
            elif o.kind == "ge":
                t += o.w * stats.norm.logsf(z)
            elif o.kind == "le":
                t += o.w * stats.norm.logcdf(z)
            else:
                t += o.w * math.log(max(stats.norm.cdf((o.hi - mu) / sig) - stats.norm.cdf(z), 1e-300))
        return -t

    start = [float(np.mean([o.lo for o in obs])), math.log(0.3)]
    sol = optimize.minimize(nll, start, method="Nelder-Mead", options={"xatol": 1e-8, "fatol": 1e-10, "maxiter": 4000})
    mu, sig = sol.x[0], math.exp(sol.x[1])
    return res | {"mu": mu, "sigma": sig, "median": math.exp(mu), "converged": bool(sol.success)}


def verdict(r: dict) -> str:
    if r["n_anchored"] < MIN_PARTICLES or not math.isfinite(r["sigma"]):
        return "not determinable"
    return "clusters" if r["sigma"] <= SIGMA_CLUSTER else "scatters"


def main() -> None:
    with open(DATA / "ring_radii_calibration.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    c = sound_speeds()
    lines = [("judged: k, particle c, all rows", fit(collect(rows, "k", c)))]
    judged = verdict(lines[0][1])
    lines += [
        ("reported: k, without one-sided rows", fit(collect(rows, "k", c, drop_one_sided=True))),
        ("reported: k, substrate c", fit(collect(rows, "k", c, c_of="substrate"))),
        ("reported: contact fraction f = r / rim", fit(collect(rows, "f", c))),
    ]
    obs_k = collect(rows, "k", c)
    for m in sorted({o.method.split("(")[0].strip()[:40] for o in obs_k}):
        lines.append((f"reported: k, method = {m}", fit([o for o in obs_k if o.method.startswith(m)])))
    with open(DATA / "ring_k_fit.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["analysis", "n_particles", "n_anchored", "n_sides", "median", "sigma_ln", "class"])
        for name, r in lines:
            cls = verdict(r) if name.startswith("judged") else ""
            w.writerow([name, r["n_particles"], r["n_anchored"], r["n_sides"], f"{r['median']:.4g}",
                        f"{r['sigma']:.4g}", cls])
            print(f"{name}: particles {r['n_particles']} (anchored {r['n_anchored']}), sides {r['n_sides']}, "
                  f"median {r['median']:.3g}, sigma {r['sigma']:.3g} {cls}")
    print(f"VERDICT (rule §3): {judged}")


def selftest() -> None:
    """Draw ln k ~ N(1.1, 0.2), right-censor at an independent rim, check the fit recovers mu and sigma."""
    rng = np.random.default_rng(20261202)
    obs = []
    for i in range(400):
        for _ in range(2):
            y, rim = rng.normal(1.1, 0.2), rng.normal(1.3, 0.2)  # rim independent of y (right-censoring)
            if y > rim:
                obs.append(Obs(str(i), "ge", rim, math.nan, 0.5, "", False))
            else:
                obs.append(Obs(str(i), "observed", y, math.nan, 0.5, "", False))
    r = fit(obs)
    assert abs(r["mu"] - 1.1) < 0.04 and abs(r["sigma"] - 0.2) < 0.03, r
    print(f"selftest ok: mu {r['mu']:.3f} (1.1), sigma {r['sigma']:.3f} (0.2)")


if __name__ == "__main__":
    selftest() if "--selftest" in sys.argv else main()
