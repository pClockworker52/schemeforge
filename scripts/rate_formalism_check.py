#!/usr/bin/env python3
"""Numbers behind problem-formalism-archive.md section 7: linear stability of simple shear with a growing rate term.

Laws, S0 = k (A + B p^n), CT = 1 - T*^m, r = plastic rate / D:
  L  S0 (1 + r)        H1  S0 CT (1 + r)        H2  S0 (CT + r)
Adiabat at constant rate (rho c dT = sigma dp), then the cubic of scripts/bond_scale_check.py (no conduction), at a
wavelength of 10 nm, against the closed form lambda = -(a + b tau0 / (rho c)) / eta. The cubic also has a root at
0, so it
prints 0 where the closed form is negative (decay). No melting cut: H2 above 933 K is not valid. Rigid plastic, linear,
homogeneous base state: a reasoning aid, not a prediction of the impact. Units SI.
"""

import math

from bond_scale_check import growth
from formalism_check import CP, RHO, T_M, T_R, A, B, M, N

D, KF, V, R = 1e7, 0.857, 600.0, 10e-6


def state(law: str, rate: float, strain: float, steps: int = 20_000) -> tuple[float, tuple[float, ...]]:
    """(temperature [K], (a [Pa], eta [Pa s], b [Pa/K], tau0 [Pa], shear rate [1/s])) at plastic strain `strain`."""
    r, dp, temp = rate / D, strain / steps, T_R
    for i in range(steps + 1):
        p = max(i * dp, 1e-9)
        s0, h0 = KF * (A + B * p**N), KF * B * N * p ** (N - 1)
        ts = min(1.0, (temp - T_R) / (T_M - T_R))
        ct = 1.0 if law == "L" else 1 - ts**M
        dct = 0.0 if law == "L" or ts == 0 else -M * ts ** (M - 1) / (T_M - T_R)
        f = ct + r if law == "H2" else ct * (1 + r)
        if i < steps:
            temp += s0 * f * dp / (RHO * CP)
    a, eta = h0 * f / 3, s0 * (1.0 if law == "H2" else ct) / (3 * D)
    b = s0 * dct * (1.0 if law == "H2" else 1 + r) / math.sqrt(3)
    return temp, (a, eta, b, s0 * f / math.sqrt(3), math.sqrt(3) * rate)


if __name__ == "__main__":
    s0 = KF * (A + B * 0.3**N)
    eta = s0 / (3 * D)
    print(f"S0(0.3) = {s0 / 1e6:.0f} MPa, shear viscosity S0 / (3 D) = {eta:.1f} Pa s")
    print(f"V / D = {V / D * 1e6:.0f} um, eta / (rho V) = {eta / (RHO * V) * 1e6:.1f} um, V / (D R) = {V / D / R:.0f}")
    for law in ("L", "H1", "H2"):
        for rate in (3e7, 1e8):
            for strain in (0.1, 0.3, 0.5):
                temp, co = state(law, rate, strain)
                closed = -(co[0] + co[2] * co[3] / (RHO * CP)) / co[1]
                num = growth(2 * math.pi / 1e-8, co, 0.0)
                res = f"closed {closed * 1e-9:7.3f}, cubic {num * 1e-9:7.3f}"
                print(f"{law:2} rate {rate:.0e} strain {strain}: T {temp:5.0f} K, growth per ns {res}")
