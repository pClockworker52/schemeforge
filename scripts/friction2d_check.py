#!/usr/bin/env python3
"""Friction branch of the solver's 2D contact (i3for2.F l. 232-275, fork cs14-bondpt), emulated for one node.

The node slides at constant normal force over a straight row of segments of length 1. "source": the stored position is
the one within the segment, (-1, 1), and is compared across segments. "repaired": slip is measured from the last contact
point, and the stored force and point are updated during sliding too. Prints the mean friction / Coulomb limit after
the first crossing (exact: 1) and the share of steps in which friction pushes the wrong way (exact: 0).
"""


def run(repaired: bool, k: float = 0.1, limit: float = 0.006, travel: float = 6.0, n: int = 6000) -> list[float]:
    """Friction force / limit at every step after the first segment crossing (x > 1)."""
    seg, last, force, out = 0, 0.0, 0.0, []
    for i in range(n + 1):
        x = 0.5 + travel * i / n
        now = int(x) + 1
        s = x if repaired else 2 * (x - (now - 1)) - 1
        if seg == 0:
            seg, last = now, s
            continue
        f = force + (s - last) * k * (1.0 if repaired else 0.5)
        slides = abs(f) > limit
        f = max(-limit, min(limit, f))
        if repaired or not slides:
            force, seg, last = f, now, s
        if x > 1:
            out.append(f / limit)
    return out


if __name__ == "__main__":
    for repaired in (False, True):
        f = run(repaired)
        wrong = sum(x < 0 for x in f) / len(f)
        print(f"{'repaired' if repaired else 'source':8}  mean {sum(f) / len(f):+.2f}  wrong way {wrong:.2f}")
