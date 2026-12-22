"""Numbers behind docs/research/bond-proof-question-2026-12-22.md (linear reasoning aid, no solver run).

Linear stability of homogeneous simple shear for the LAW4 Johnson-Cook card P-HG-Al, coefficients frozen on the
adiabat of `formalism_check.py`. Perturbations gamma', theta ~ exp(lambda t + i k y):

    momentum   rho lambda^2 gamma' = -k^2 tau'
    stress     tau' = a gamma' + eta lambda gamma' + b theta
    heat       rho c lambda theta = tau0 lambda gamma' + gdot0 tau' - K k^2 theta

which gives (rho L^2/k^2 + a + eta L)(rho c L + K k^2) + b (tau0 L - gdot0 rho L^2/k^2) = 0, cubic in L = lambda.
Shear quantities from the J2 equivalents: tau = sigma/sqrt(3), gamma = sqrt(3) eps. Elasticity, pressure and the
evolution of the base state are left out, so the result gives length scales, not a prediction of the impact.

Units: SI. Run: `uv run python scripts/bond_scale_check.py`.
"""

from __future__ import annotations

import math

import numpy as np
from formalism_check import CP, RATE0, RHO, T_M, T_R, A, B, C, M, N, adiabat

K_AL = 237.0  # W/(m K), opencourant-verification.md section 11.1
R = 10e-6  # m, particle radius
T_CONTACT = 23e-9  # s, rebound onset at 600 m/s (section 61)


def coefficients(eps: float, temp: float, rate: float, c: float) -> tuple[float, float, float, float, float]:
    """Return a [Pa], eta [Pa s], b [Pa/K], tau0 [Pa], gdot0 [1/s] at a point of the adiabat."""
    ts = (temp - T_R) / (T_M - T_R)
    rf = 1.0 + c * math.log(rate / RATE0)
    s0 = A + B * eps**N
    ct = 1.0 - ts**M
    a = B * N * eps ** (N - 1.0) * rf * ct / 3.0
    eta = s0 * ct * c / rate / 3.0
    b = -s0 * rf * M * ts ** (M - 1.0) / (T_M - T_R) / math.sqrt(3.0)
    return a, eta, b, s0 * rf * ct / math.sqrt(3.0), math.sqrt(3.0) * rate


def growth(k: float, co: tuple[float, float, float, float, float], cond: float) -> float:
    """Largest real part of lambda [1/s] at wavenumber k [1/m]."""
    a, eta, b, tau0, gd = co
    p, q, h = RHO / k**2, RHO * CP, cond * k**2
    poly = [p * q, p * h + eta * q - b * gd * p, a * q + eta * h + b * tau0, a * h]
    return float(np.roots(poly).real.max())


def softening_off(eps: float, rate: float) -> tuple[float, float, float, float, float]:
    """Return what `coefficients` returns, without thermal softening (section 48: T_m = 1e20, so CT = 1, b = 0)."""
    rf, s0 = 1.0 + C * math.log(rate / RATE0), A + B * eps**N
    a, eta = B * N * eps ** (N - 1.0) * rf / 3.0, s0 * C / rate / 3.0
    return a, eta, 0.0, s0 * rf / math.sqrt(3.0), math.sqrt(3.0) * rate


def growth_elastic(k: float, co: tuple[float, float, float, float, float], cond: float, shear: float) -> float:
    """As growth(), with elastic shear modulus `shear` [Pa]: strain = plastic strain + stress / shear."""
    a, eta, b, tau0, gd = co
    p = RHO / k**2
    d = np.array([RHO * CP, cond * k**2])
    num = np.polyadd(np.polymul([eta, a], d), [b * tau0, 0.0])
    den = np.polysub(d, [b * gd])
    poly = np.polyadd(np.polymul([p, 0.0, 0.0], np.polyadd(shear * den, num)), shear * num)
    return float(np.roots(poly).real.max())


def elasticity_table(lam: np.ndarray, rate: float = 6e7) -> None:
    """Print the largest growth without and with elasticity (G = 26 GPa, P-HG-Al)."""
    states = {e: t for e, t, _, _ in adiabat(rate)}
    print("\nelasticity (G 26 GPa), no conduction: max growth per ns without / with; softening off with")
    for eps in (0.5, 1.0, 2.0):
        co = coefficients(eps, states[eps], rate, C)
        off = (co[0], co[1], 0.0, co[3], co[4])
        ks = 2 * math.pi / lam
        g = [
            max(growth(k, co, 0.0) for k in ks),
            max(growth_elastic(k, co, 0.0, 26e9) for k in ks),
            max(growth_elastic(k, off, 0.0, 26e9) for k in ks),
        ]
        print(f"  strain {eps}: {g[0] * 1e-9:.2f} / {g[1] * 1e-9:.2f}; {g[2] * 1e-9:.1e}")


def viscosity_table(lam: np.ndarray, rate: float = 6e7) -> None:
    """Print growth when a linear shear viscosity [Pa s] is added to Johnson-Cook (softening on, no conduction)."""
    states = {e: t for e, t, _, _ in adiabat(rate)}
    print(f"\nadded linear viscosity, rate {rate:.0e} 1/s, softening on, no conduction")
    for visc in (0.016, 0.16, 0.5, 1.0, 2.0):
        g = []
        for eps in (0.5, 1.0, 2.0):
            a, _, b, tau0, gd = coefficients(eps, states[eps], rate, C)
            g.append(max(growth(2 * math.pi / x, (a, visc, b, tau0 + visc * gd, gd), 0.0) for x in lam) * 1e-9)
        print(f"  {visc:5.3f} Pa s: extra von Mises stress {3.0 * visc * rate * 1e-6:4.0f} MPa, visc/(rho V)"
              f" {visc / RHO / 600.0 * 1e6:.2f} um, sqrt(visc t/rho) {math.sqrt(visc * T_CONTACT / RHO) * 1e6:.1f} um,"
              f" max growth {g[0]:.2f} / {g[1]:.2f} / {g[2]:.2f} per ns")


def main() -> None:
    lam = np.logspace(-9.5, -4.5, 501)  # m, wavelengths
    print(f"spacings: R/16 {R / 16 * 1e6:.3f} um, R/32 {R / 32 * 1e6:.4f} um, R/64 {R / 64 * 1e6:.4f} um")
    print(f"sqrt(D t) at t_rb: {math.sqrt(K_AL / RHO / CP * T_CONTACT) * 1e6:.2f} um")
    for rate in (6e7, 1e9):
        states = {e: t for e, t, _, _ in adiabat(rate)}
        for eps in (0.5, 1.0, 2.0):
            print(f"\nrate {rate:.0e} 1/s, eps_p {eps}, T {states[eps]:.0f} K")
            for name, c, cond in (("no rate, no conduction", 0.0, 0.0), ("rate, no conduction", C, 0.0),
                                  ("no rate, conduction", 0.0, K_AL), ("rate and conduction", C, K_AL)):
                co = coefficients(eps, states[eps], rate, c)
                g = np.array([growth(2 * math.pi / x, co, cond) for x in lam])
                i = int(g.argmax())
                half = lam[g >= 0.5 * g[i]]
                g32 = growth(math.pi / (R / 32), co, cond)
                print(f"  {name:24s} max growth {g[i] * 1e-9:9.2f}/ns at wavelength {lam[i] * 1e6:8.4f} um"
                      f" (>= half max: {half[0] * 1e6:.4f}-{half[-1] * 1e6:.3f} um);"
                      f" at 2 s, R/32: {g32 * 1e-9:.2f}/ns")
    worst = max(growth(2 * math.pi / x, softening_off(eps, rate), 0.0)
                for x in lam for eps in (0.5, 1.0, 2.0) for rate in (6e7, 1e9))
    print(f"\nsoftening off, no conduction: largest growth over all states and wavelengths {worst * 1e-9:.1e}/ns")
    viscosity_table(lam)
    elasticity_table(lam)


if __name__ == "__main__":
    main()
