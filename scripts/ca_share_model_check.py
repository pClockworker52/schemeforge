"""Modeller's independent geometry model of the count-area-once shares on the check decks (no engine).

Reproduces WSL A's preflight §6 (task 2026-12-03-c) and adds the one-sided variant and the rotation arm.
Static rigid press of the upper n x n face onto the lower until the nearest cross pair has g = -0.01 µm; both faces
stretched by 1.3; a cross pair activates if r < s; kernel cubic spline with h = 2^(1/6) s. "staged" activates pairs in
descending order of the smaller partner count of the pair (p_E acts on min p_n, p_n ~ number of contacting partners).
Output per registration and mesh: pairs, bonded lower / upper particles, sum(alpha) / n^2 for the symmetric design
(spec D2-D3) and the one-sided design (shares and budget on the lower body only).
"""

import numpy as np

LAM, DP = 1.3, 0.01  # stretch, press depth [µm]


def kernel(r: np.ndarray, h: float) -> np.ndarray:
    q = r / h
    return np.where(q < 1, 1 - 1.5 * q**2 + 0.75 * q**3, np.where(q < 2, 0.25 * (2 - q) ** 3, 0.0))


def faces(n: int, s: float, fx: float, fy: float, rot_deg: float = 0.0) -> tuple[np.ndarray, np.ndarray]:
    grid = np.array([(i, j) for i in range(n) for j in range(n)], float)
    low = grid * s * LAM
    up = (grid + [fx, fy]) * s * LAM
    if rot_deg:
        c, th = up.mean(0), np.radians(rot_deg)
        rot = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])
        up = (up - c) @ rot.T + c
    return low, up


def run(n: int, s: float, fx: float, fy: float, one_sided: bool, staged: bool, rot_deg: float = 0.0):
    low, up = faces(n, s, fx, fy, rot_deg)
    lat = np.linalg.norm(low[:, None, :] - up[None, :, :], axis=2)
    d = np.sqrt((s - DP) ** 2 - lat.min() ** 2)
    r = np.sqrt(d**2 + lat**2)
    pairs = np.argwhere(r < s)
    phi = kernel(r, 2 ** (1 / 6) * s)
    m = n * n
    cnt_l = np.bincount(pairs[:, 0], minlength=m)
    cnt_u = np.bincount(pairs[:, 1], minlength=m)
    stage = np.minimum(cnt_l[pairs[:, 0]], cnt_u[pairs[:, 1]]) if staged else np.zeros(len(pairs))
    b_l, b_u = np.ones(m), np.ones(m)
    alpha = np.zeros(len(pairs))
    active = np.zeros(len(pairs), bool)
    for st in sorted(set(stage), reverse=True):
        new = stage == st
        cur = new | active
        w = phi[pairs[cur, 0], pairs[cur, 1]]
        ph_l = np.bincount(pairs[cur, 0], w, m)
        ph_u = np.bincount(pairs[cur, 1], w, m)
        idx = np.where(new)[0]
        i, j = pairs[idx, 0], pairs[idx, 1]
        p = phi[i, j]
        if one_sided:
            q = p / ph_l[i]
            a = q * np.minimum(1, b_l[i] / np.bincount(i, q, m)[i])
        else:
            q = 0.5 * (p / ph_l[i] + p / ph_u[j])
            q_l, q_u = np.bincount(i, q, m), np.bincount(j, q, m)
            a = q * np.minimum(1, np.minimum(b_l[i] / q_l[i], b_u[j] / q_u[j]))
        alpha[idx] = a
        active |= new
        b_l -= np.bincount(i, a, m)
        b_u -= np.bincount(j, a, m)
    return len(pairs), int((cnt_l > 0).sum()), int((cnt_u > 0).sum()), alpha.sum() / m


def main() -> None:
    regs = {"A": (0, 0), "O": (0.5, 0.5), "R1": (0.881, 0.045), "R2": (0.175, 0.271), "R3": (0.086, 0.896),
            "R1m": (-0.119, 0.045), "R3m": (0.086, -0.104)}
    meshes = ((6, 1.0), (12, 0.5), (24, 0.25))
    for name, (fx, fy) in regs.items():
        for n, s in meshes:
            res = [run(n, s, fx, fy, os_, st) for os_ in (False, True) for st in (False, True)]
            npair, nl, nu = res[0][:3]
            ratios = " ".join(f"{x[3]:.4f}" for x in res)
            print(f"{name:4s} s={s:<5} pairs={npair:5d} bonded={nl}/{nu} of {n * n}  sym sim/staged, one-sided sim/staged:"
                  f" {ratios}")
    for n, s in meshes[1:]:
        npair, nl, nu, _ = run(n, s, 0.0, 0.0, True, False, rot_deg=9.6)
        print(f"ROT 9.6 s={s}: pairs={npair}, bonded lower {nl} / upper {nu} of {n * n}")


if __name__ == "__main__":
    main()
