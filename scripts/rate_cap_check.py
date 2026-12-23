#!/usr/bin/env python3
"""Rate law that flattens: factor 1 + min(plastic rate, RC) / D (rate speed check, draft 2026-12-23).

Part 1, one point in shear (as scripts/rate_point_check.py): exact stress of the capped law, the reference for rung R1.
Part 2, shear layer 0 <= z <= L, bottom fixed, top driven at V (as scripts/rate_layer_check.py, implicit update): does
the velocity profile depend on the mesh when the mean rate V / (L sqrt 3) lies below or above the cap? S is constant, so
nothing else spreads the flow.
Capped update: trial - 3 G dp = S (1 + dp / (D dt)); if dp / dt > RC, solve again with the constant 1 + RC / D.
"""

import math

import numpy as np

G, A, B, N, D = 70e9 / (2 * 1.35), 148.4e6, 345.5e6, 0.183, 1e7
RHO, L, KS = 2700.0, 5e-6, 360e6


def step(trial, s, dt: float, cap: float):
    """Plastic strain increment for static strength s [Pa] (hardening slope 0 within the step)."""
    dp = np.maximum(0.0, (trial - s) / (3 * G + s / (D * dt)))
    over = np.maximum(0.0, (trial - s * (1 + cap / D)) / (3 * G))
    return np.where(dp > cap * dt, np.maximum(over, cap * dt), dp)


def point(shear_rate: float, cap: float, steps: int = 200_000) -> tuple[float, float, float]:
    """(stress [Pa], plastic strain, plastic / total rate) at shear 0.3."""
    rate, dt = shear_rate / math.sqrt(3), 0.3 / shear_rate / steps
    s = p = dp = 0.0
    for _ in range(steps):
        trial = s + 3 * G * rate * dt
        dp = float(step(trial, A + (B * p**N if p > 0 else 0.0), dt, cap))
        p += dp
        s = trial - 3 * G * dp
    return s, p, dp / dt / rate


def layer(n: int, v_top: float, cap: float, t_end: float = 12e-9) -> tuple[float, float]:
    """(share of the top speed taken up by the last cell, mean stress / static strength) over the last 30 %."""
    h = L / n
    dt = 0.3 * h / np.sqrt(G / RHO)
    v, tau = np.zeros(n + 1), np.zeros(n)
    share, stress, steps = [], [], int(t_end / dt)
    for i in range(steps):
        trial = tau + G * dt * np.diff(v) / h
        size = np.sqrt(3) * np.abs(trial)
        tau = trial * (1 - 3 * G * step(size, KS, dt, cap) / np.maximum(size, 1.0))
        v[1:-1] += dt / (RHO * h) * np.diff(tau)
        v[-1] = v_top * min(1.0, (i + 1) * dt / 1e-9)
        if i > 0.7 * steps:
            share.append(1 - v[-2] / v_top)
            stress.append(np.sqrt(3) * tau.mean() / KS)
    return float(np.mean(share)), float(np.mean(stress))


if __name__ == "__main__":
    for g in (1e6, 1e7, 1e8):
        for cap in (3e7, 1e99):
            s, p, r = point(g, cap)
            print(f"point {g:.0e} 1/s cap {cap:.0e}: stress {s / 1e6:7.1f} MPa, eps_p {p:.4f}, plastic / total {r:.3f}")
    for cap in (3e7, 1e99):
        for v_top in (200.0, 400.0):
            mean = v_top / L / math.sqrt(3)
            res = "  ".join(f"{n}: {a:.3f} / {b:.2f}" for n in (32, 64, 128) for a, b in (layer(n, v_top, cap),))
            print(f"layer cap {cap:.0e} mean rate {mean:.1e}: share in the last cell / stress factor, cells {res}")
