#!/usr/bin/env python3
"""Shear layer and one-point check for the two evidence-based strength laws (law check, draft 2027-01-02).

Same layer as scripts/heat_layer_check.py (0 <= z <= L, bottom fixed, top driven at V, ramp 1 ns, no conduction).
S0 = k (A + B p^n) [Pa], CT = 1 - 0.5 T*^0.54 (zero at melting), all plastic work becomes heat.
  W  lower law   sigma = S0 CT (1 + (rate / 1e8)^0.5)
  U  upper law   sigma = S0 (CT + (rate / 1.7e7)^0.6)
Part 1: strength at given rate, strain and temperature. Part 2, one point in shear to 0.3 (reference for the
one-element rung). Part 3, the layer: largest over mean plastic strain, share of the motion in the last cell, largest T.
"""

import math
from concurrent.futures import ProcessPoolExecutor

import numpy as np

G, A, B, N, KF = 70e9 / (2 * 1.35), 148.4e6, 345.5e6, 0.183, 0.857
RHO, L, CP, T0, TM, DEPTH, M = 2700.0, 5e-6, 896.9, 293.0, 933.0, 0.5, 0.54
LAWS = {"W": (1e8, 0.5), "U": (1.7e7, 0.6)}


def parts(kind: str, p, temp):
    """(static strength, strength that multiplies the rate term) [Pa]; p plastic strain, temp [K], any shape."""
    cold = KF * (A + B * np.where(p > 0, np.maximum(p, 1e-30) ** N, 0.0))
    ts = np.clip((temp - T0) / (TM - T0), 0, 1)
    ct = np.where(ts < 1, 1 - DEPTH * ts**M, 0.0)
    return cold * ct, cold * (ct if kind == "W" else np.where(ts < 1, 1.0, 0.0))


def increment(kind: str, size, p, temp, dt: float):
    """Plastic strain of the step: size - 3 G dp = S + S_D (dp / (D dt))^q, Newton in x = (dp / (D dt))^q from above."""
    d, q = LAWS[kind]
    s, drag = parts(kind, p, temp)
    over, scale = np.maximum(size - s, 0.0), 3 * G * d * dt
    x = np.minimum((over / scale) ** q, over / np.maximum(drag, 1.0))
    for _ in range(12):
        xp = x ** (1 / q)
        slope = scale * xp / np.maximum(x, 1e-30) / q + np.maximum(drag, 1.0)
        x = np.maximum(0.0, x - (scale * xp + drag * x - over) / slope)
    return d * dt * x ** (1 / q)


def point(kind: str, shear_rate: float, steps: int = 20_000) -> tuple[float, float, float]:
    """(stress [Pa], plastic strain, temperature [K]) at shear 0.3."""
    rate, dt = shear_rate / math.sqrt(3), 0.3 / shear_rate / steps
    sig, p, temp = np.zeros(1), np.zeros(1), np.full(1, T0)
    for _ in range(steps):
        trial = sig + 3 * G * rate * dt
        dp = increment(kind, trial, p, temp, dt)
        sig, p = trial - 3 * G * dp, p + dp
        temp = temp + sig * dp / (RHO * CP)
    return float(sig[0]), float(p[0]), float(temp[0])


def layer(job: tuple[str, int, float]) -> str:
    """One layer run to mean plastic strain 0.6; results at 0.3 and 0.6."""
    kind, n, v_top = job
    h = L / n
    dt = 0.3 * h / math.sqrt(G / RHO)
    v, tau, p, temp = np.zeros(n + 1), np.zeros(n), np.zeros(n), np.full(n, T0)
    out, i, want = [], 0, [0.3, 0.6]
    while want:
        trial = tau + G * dt * np.diff(v) / h
        size = np.sqrt(3) * np.abs(trial)
        dp = increment(kind, size, p, temp, dt)
        new = size - 3 * G * dp
        tau = trial * new / np.maximum(size, 1.0)
        p += dp
        temp += new * dp / (RHO * CP)
        v[1:-1] += dt / (RHO * h) * np.diff(tau)
        i += 1
        v[-1] = v_top * min(1.0, i * dt / 1e-9)
        if p.mean() >= want[0]:
            want.pop(0)
            out.append(f"{p.max() / p.mean():5.2f} {1 - v[-2] / v_top:5.3f} {temp.max():5.0f}")
    return f"  {kind} V {v_top:.0f} m/s, mean rate {v_top / L / math.sqrt(3):.1e}, {n:3d} cells: " + " | ".join(out)


if __name__ == "__main__":
    for kind in LAWS:
        for r in (2.5e5, 1.2e6, 1e7, 3e7, 5e7, 1e8):
            d, q = LAWS[kind]
            cases = ("strain 0.3", 0.3, T0), ("strain 1", 1.0, T0), ("strain 0.3 at 500 K", 0.3, 500.0)
            row = [(t, *parts(kind, e, temp)) for t, e, temp in cases]
            text = ", ".join(f"{t} {float(s + g * (r / d) ** q) / 1e6:.0f}" for t, s, g in row)
            print(f"strength {kind} {r:.1e} 1/s [MPa]: {text}")
        for g in (1e7, 1e8):
            s_, p_, t_ = point(kind, g)
            print(f"point {kind} {g:.0e} 1/s: stress {s_ / 1e6:7.1f} MPa, eps_p {p_:.4f}, T {t_:.1f} K")
    print("largest / mean strain, share in last cell, max T [K] at mean strain 0.3 | 0.6")
    jobs = [(k, n, v) for v in (200.0, 400.0, 800.0) for k in LAWS for n in (32, 64, 128)]
    with ProcessPoolExecutor(4) as pool:
        print("\n".join(pool.map(layer, jobs)))
