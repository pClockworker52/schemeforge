# ruff: noqa
# Record of the modeller's script for law-check-2027-01-02.md (cloud scratch paths; not a tool for other machines).
"""Power-law strength decks: case W-<n>-<V> (lower) / U-<n>-<V> (upper), R1-<W|U>-<rate>, R2-<W|U>."""

import os
import sys

args = sys.argv[1:]
sys.argv = ["x", "none"]
exec(open("/tmp/claude-0/s/175807835954/scratchpad/hs.py").read())
env["OMP_NUM_THREADS"] = "1"
import ht_cs29 as ht
from scipy.optimize import brentq

LAW = dict(W=dict(D=1e8, q=0.5, opt=1), U=dict(D=1.7e7, q=0.6, opt=2))
DEP, TX = 0.5, 0.54


def deck(w, c):
    a = c.split("-")
    k = a[1] if a[0][0] == "R" else a[0]
    L = LAW[k]
    h = "H%d" % L["opt"]
    b = "-".join([x if x != k else h for x in a])
    x = w + "/_w_" + c
    os.makedirs(x, exist_ok=True)
    d, n = ht.build(x, b)
    e = w + "/" + c
    os.rename(d, e)
    os.rmdir(x)
    d = e
    q = d + f"/{n}_0000.rad"
    s = open(q).read().split("\n")
    i = s.index("/MAT/LAW44/1")
    assert s[i + 5][:40] == f_(1e7) + f_(1.0), repr(s[i + 5])
    s[i + 5] = f_(L["D"]) + f_(1 / L["q"]) + s[i + 5][40:]
    assert s[i + 7][20:40] == f_(0.0) and s[i + 7].endswith(f_(0.895)), repr(s[i + 7])
    s[i + 7] = s[i + 7][:20] + f_(DEP) + s[i + 7][40:-20] + f_(TX)
    open(q, "w").write("\n".join(s))
    return d, n


def go(c, w=None):
    w = w or S + "/lruns"
    d, n = deck(w, c)
    O2 = O + "/exec/"
    q = subprocess.run([O2 + "starter_law", "-i", n + "_0000.rad", "-np", "1"], cwd=d, env=env, capture_output=True, text=True)
    t = time.time()
    q = subprocess.run([O2 + "engine_law", "-i", n + "_0001.rad"], cwd=d, env=env, capture_output=True, text=True)
    print(c, "engine", q.returncode, "NORMAL" in q.stdout, round(time.time() - t), "s", flush=True)
    return d, n


A, B, N, K, G = 148.4e6, 345.5e6, 0.183, 0.857, 70e9 / 2.7


def S0(p):
    return K * (A + (B * p**N if p > 0 else 0))


def point(k, g, steps=100000):
    """shear to 0.3 at shear rate g; backward Euler, static strength solved within the step. (stress, eps_p, T)"""
    L = LAW[k]
    r, dt = g / 3**0.5, 0.3 / g / steps
    s = p = 0.0
    T = 293.0
    for _ in range(steps):
        t = s + 3 * G * r * dt
        ct = 1 - DEP * ((T - 293) / 640) ** TX if T > 293 else 1.0
        f = lambda d: t - 3 * G * d - S0(p + d) * (ct + (ct if L["opt"] == 1 else 1) * (d / dt / L["D"]) ** L["q"])
        if t > S0(p) * ct:
            d = brentq(f, 0, t / 3 / G, xtol=1e-16)
            p += d
            s = t - 3 * G * d
            T += s * d / (2700 * 896.9)
        else:
            s = t
    return s / 1e6, p, T


if __name__ == "__main__":
    for c in args:
        d, n = go(c)
        if c[:2] == "R1":
            f, v = list(frames(d, n))[-1]
            x = {k: float(z.mean()) for k, z in v["s"].items() if "ID" not in k}
            print("  t", v["time"], x)
            print("  exact", point(c.split("-")[1], float(c.split("-")[2]), 20000))
