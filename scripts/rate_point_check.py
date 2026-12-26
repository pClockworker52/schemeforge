#!/usr/bin/env python3
"""Rung K1 of the friction and rate check (amendment 3): exact answer of the rate law under shear, one point.

s = S(p) (1 + p' / D), s' = 3 G (e' - p'), e' = shear rate / sqrt(3), S = A + B p^n. Implicit steps, 400000 per run.
Prints, for shear 0.2 to 0.3, the largest deviation of the exact stress from K1's old formula S(p) (1 + e' / D),
and the smallest plastic / total rate.
"""

import math

G3, A, B, N, D = 3 * 70e9 / (2 * 1.35), 148.4e6, 345.5e6, 0.183, 1e7


def static(p: float) -> float:
    """Static strength [Pa] at plastic strain p."""
    return A + (B * p**N if p > 0 else 0.0)


def point(shear_rate: float, steps: int = 400_000) -> tuple[float, float]:
    """(largest signed deviation from the old formula, smallest plastic / total rate) for shear 0.2 to 0.3."""
    rate, dt = shear_rate / math.sqrt(3), 0.3 / shear_rate / steps
    s = p = dev = 0.0
    ratio = 1.0
    for i in range(steps):
        trial, y = s + G3 * rate * dt, static(p)
        dp = max(0.0, (trial - y) / (G3 + y / (D * dt)))
        p += dp
        s = trial - G3 * dp
        if i >= 2 * steps // 3:
            dev = max(dev, s / (static(p) * (1 + rate / D)) - 1, key=abs)
            ratio = min(ratio, dp / dt / rate)
    return dev, ratio


if __name__ == "__main__":
    for g in (1e6, 1e7, 1e8):
        dev, ratio = point(g)
        print(f"shear rate {g:.0e} 1/s: exact / old formula {100 * dev:+.2f} %, plastic / total rate >= {ratio:.3f}")
