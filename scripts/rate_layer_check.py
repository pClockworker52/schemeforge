#!/usr/bin/env python3
"""Shear layer with a strong linear rate term: which stress update is stable? (2D check, amendment 2, 2026-12-23)

Layer 0 <= z <= L, bottom fixed, top driven at V (ramp 1 ns). One shear stress tau [Pa] per cell. Strength (von Mises)
ks (1 + rate / D), ks constant. Exact steady state: linear velocity profile, tau = ks / sqrt(3) (1 + V / (L sqrt(3) D)).
  filter     as sigeps44.F: rate = total rate |dv/dz| / sqrt(3), low-pass filtered with time t_f; elastic trial
             cut to the strength
  implicit   rate = plastic rate of the step, solved with the stress: dp = (trial - ks) / (3 G + ks / (D dt)); no filter
Prints mean stress / exact and its scatter in time, for several time steps (dt c_s / h).
The first version (1005a6a) tested ks = 173 MPa only, about half the real strength, and missed the instability.
"""

import numpy as np

RHO, G, L, V = 2700.0, 25.9e9, 5e-6, 200.0


def run(n: int, ks: float, rate_ref: float, t_f: float | None, cfl: float, t_end: float = 12e-9) -> tuple[float, float]:
    """n cells; t_f None = implicit. Returns (time mean of tau / exact, its scatter / mean) over the last 30 %."""
    h = L / n
    dt = cfl * h / np.sqrt(G / RHO)
    v, tau, rate = np.zeros(n + 1), np.zeros(n), np.zeros(n)
    out, steps = [], int(t_end / dt)
    for i in range(steps):
        dv = np.diff(v) / h
        trial = tau + G * dt * dv
        if t_f is None:
            size = np.sqrt(3) * np.abs(trial)
            dp = np.maximum(0.0, size - ks) / (3 * G + ks / (rate_ref * dt))
            tau = trial * (1 - 3 * G * dp / np.maximum(size, 1.0))
        else:
            w = min(1.0, dt / t_f)
            rate = w * np.abs(dv) / np.sqrt(3) + (1 - w) * rate
            limit = ks / np.sqrt(3) * (1 + rate / rate_ref)
            tau = np.clip(trial, -limit, limit)
        v[1:-1] += dt / (RHO * h) * np.diff(tau)
        v[-1] = V * min(1.0, (i + 1) * dt / 1e-9)
        if i > 0.7 * steps:
            out.append(tau.mean())
    exact = ks / np.sqrt(3) * (1 + V / (L * np.sqrt(3) * rate_ref))
    return float(np.mean(out) / exact), float(np.std(out) / np.mean(out))


if __name__ == "__main__":
    for rate_ref in (1e7, 1e8):
        for ks in (173e6, 300e6, 360e6, 430e6):
            for t_f in (0.5e-10, 1e-10, 2e-10, 4e-10, None):
                name = "implicit      " if t_f is None else f"filter {t_f * 1e9:4.2f} ns"
                ratio = "" if t_f is None else f"ks / (3 D t_f G) {ks / (3 * rate_ref * t_f * G):4.1f}"
                cells = [(n, c) for n, c in ((64, 0.12), (64, 0.43), (128, 0.12), (128, 0.43))]
                res = "  ".join("{:5.2f} +- {:4.2f}".format(*run(n, ks, rate_ref, t_f, c)) for n, c in cells)
                print(f"D {rate_ref:.0e}  ks {ks / 1e6:3.0f} MPa  {name}  {ratio:22}  {res}")
