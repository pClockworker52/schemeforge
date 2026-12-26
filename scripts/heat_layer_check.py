#!/usr/bin/env python3
"""Shear layer with a growing rate term and heat softening: does the strain field still settle? (heat check, draft)

Layer 0 <= z <= L, bottom fixed, top driven at V (ramp 1 ns), one shear stress per cell, card of P-HG-Al (k = 0.857).
Static strength S = k (A + B p^n) CT, CT = 1 - T*^m; heat rho c dT = sigma dp (all plastic work), T at start of step.
  H1  sigma = S (1 + rate / D)                 heat softens everything
  H2  sigma = S + k (A + B p^n) rate / D       heat softens the static part only
  L   CT = 1 (no heat softening)
At T >= Tm the strength is zero in H1 and H2, as in LAW4.
Optional conduction (237 W/(m K), insulated ends). dp implicit, as in the solver: linear equation at fixed S.
Part 1, one point in shear (reference for rung R1): stress, plastic strain, temperature at shear 0.3.
Part 2, the layer: max plastic strain over the mean, share of the motion in the last cell, max temperature, mean stress.
"""

import math

import numpy as np

G, A, B, N, D, KF = 70e9 / (2 * 1.35), 148.4e6, 345.5e6, 0.183, 1e7, 0.857
RHO, L, CP, T0, TM, M, COND = 2700.0, 5e-6, 896.9, 293.0, 933.0, 0.895, 237.0


def strength(kind: str, p, temp):
    """(static strength S, rate part at rate D) [Pa] at plastic strain p and temperature temp [K]."""
    cold = KF * (A + B * np.where(p > 0, np.maximum(p, 1e-30) ** N, 0.0))
    ct = 1.0 if kind == "L" else 1 - np.clip((temp - T0) / (TM - T0), 0, 1) ** M
    return cold * ct, cold * (ct if kind != "H2" else np.where(temp < TM, 1.0, 0.0))


def point(kind: str, shear_rate: float, steps: int = 200_000) -> tuple[float, float, float]:
    """(stress [Pa], plastic strain, temperature [K]) at shear 0.3."""
    rate, dt = shear_rate / math.sqrt(3), 0.3 / shear_rate / steps
    sig = p = 0.0
    temp = T0
    for _ in range(steps):
        trial = sig + 3 * G * rate * dt
        s, drag = strength(kind, p, temp)
        dp = max(0.0, float((trial - s) / (3 * G + drag / (D * dt))))
        sig = trial - 3 * G * dp
        p += dp
        temp += sig * dp / (RHO * CP)
    return sig, p, temp


def layer(kind: str, n: int, v_top: float, cond: float, strains: tuple[float, ...]) -> list[tuple[float, ...]]:
    """Per mean strain: (max p / mean p, share of top speed in the last cell, max T [K], mean stress [MPa])."""
    h = L / n
    dt = 0.3 * h / math.sqrt(G / RHO)
    if cond:
        dt = min(dt, 0.3 * h * h * RHO * CP / cond)
    v, tau, p, temp = np.zeros(n + 1), np.zeros(n), np.zeros(n), np.full(n, T0)
    out, i, want = [], 0, list(strains)
    while want:
        s, drag = strength(kind, p, temp)
        trial = tau + G * dt * np.diff(v) / h
        size = np.sqrt(3) * np.abs(trial)
        dp = np.maximum(0.0, (size - s) / (3 * G + drag / (D * dt)))
        new = size - 3 * G * dp
        tau = trial * new / np.maximum(size, 1.0)
        p += dp
        temp += new * dp / (RHO * CP)
        if cond:
            q = np.zeros(n + 1)
            q[1:-1] = cond * np.diff(temp) / h
            temp += dt * np.diff(q) / h / (RHO * CP)
        v[1:-1] += dt / (RHO * h) * np.diff(tau)
        i += 1
        v[-1] = v_top * min(1.0, i * dt / 1e-9)
        if p.mean() >= want[0]:
            want.pop(0)
            out.append((float(p.max() / p.mean()), float(1 - v[-2] / v_top), float(temp.max()),
                        float(np.sqrt(3) * tau.mean() / 1e6)))
    return out


if __name__ == "__main__":
    for kind in ("L", "H1", "H2"):
        for g in (1e7, 1e8):
            s_, p_, t_ = point(kind, g)
            print(f"point {kind} {g:.0e} 1/s: stress {s_ / 1e6:7.1f} MPa, eps_p {p_:.4f}, T {t_:.1f} K")
    strains = (0.3, 0.6)
    print("columns: mean plastic strain 0.3 | 0.6; each max / mean strain, share in last cell, max T [K], stress [MPa]")
    for v_top in (200.0, 400.0, 800.0):
        print(f"mean rate {v_top / L / math.sqrt(3):.1e} 1/s")
        for kind, cond in (("L", 0.0), ("H1", 0.0), ("H2", 0.0), ("H1", COND), ("H2", COND)):
            for n in (32, 64, 128):
                r = layer(kind, n, v_top, cond, strains)
                res = " | ".join(f"{a:5.2f} {b:5.3f} {t:5.0f} {q:5.0f}" for a, b, t, q in r)
                print(f"  {kind} {'cond' if cond else 'adia'} {n:3d}: {res}")
