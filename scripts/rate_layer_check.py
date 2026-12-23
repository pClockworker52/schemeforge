#!/usr/bin/env python3
"""Shear layer with the solver's LAW44 stress update (2D check draft, 2026-12-23): is a strong rate term stable?

Layer 0 <= z <= L, bottom fixed, top driven at V (ramp 1 ns). One shear stress tau [Pa] per cell; flow strength
k0 (1 + rate / D), k0 = 100 MPa (constant), rate = |dv/dz| / sqrt(3) [1/s], low-pass filtered with weight
min(1, dt / t_f).
Update as sigeps44.F: elastic trial, then cut back to the strength. Exact steady state for D finite: linear velocity
profile, tau = k0 (1 + V / (L sqrt(3) D)). Without the rate term every monotone velocity profile is a steady state.
"""

import numpy as np

RHO, G, K0, L, V = 2700.0, 25.9e9, 100e6, 5e-6, 200.0


def run(n: int, rate_ref: float, t_f: float, t_end: float = 30e-9) -> tuple[float, float, float]:
    """n cells. Returns (time mean of tau / exact, its scatter, largest relative error of the velocity profile)."""
    h = L / n
    dt = 0.5 * h / np.sqrt(G / RHO)
    v, tau, rate = np.zeros(n + 1), np.zeros(n), np.zeros(n)
    mean_v, taus, steps = np.zeros(n + 1), [], int(t_end / dt)
    for i in range(steps):
        dv = np.diff(v) / h
        w = 1.0 if t_f == 0 else min(1.0, dt / t_f)
        rate = w * np.abs(dv) / np.sqrt(3) + (1 - w) * rate
        tau = np.clip(tau + G * dt * dv, -K0 * (1 + rate / rate_ref), K0 * (1 + rate / rate_ref))
        v[1:-1] += dt / (RHO * h) * np.diff(tau)
        v[-1] = V * min(1.0, (i + 1) * dt / 1e-9)
        if i > 0.7 * steps:
            mean_v += v
            taus.append(tau.mean())
    exact = K0 * (1 + V / (L * np.sqrt(3) * rate_ref))
    mean_v /= len(taus)
    return np.mean(taus) / exact, np.std(taus) / exact, np.abs(mean_v / V - np.linspace(0, 1, n + 1)).max()


if __name__ == "__main__":
    for rate_ref, t_f in ((1e7, 0.0), (1e7, 1e-11), (1e7, 1e-10), (1e7, 3e-10), (1e8, 0.0), (1e8, 1e-10), (1e30, 0.0)):
        for n in (16, 32, 64, 128):
            a, b, c = run(n, rate_ref, t_f)
            print(f"D {rate_ref:.0e} 1/s  t_f {t_f * 1e9:5.2f} ns  h {L / n * 1e6:5.3f} um  "
                  f"stress/exact {a:5.3f} +- {b:5.3f}  profile error {c:5.3f}")
