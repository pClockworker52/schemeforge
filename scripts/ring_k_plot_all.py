"""Ring radii from every paper (calibration + held-out b17 rows) against CS-20 / CS-20b.

Writes docs/research/figures/ring-k-all-2026-12-02.png. Data: data/ring_radii_calibration.csv and
data/ring_radii_heldout.csv (per-side columns). k = (r / R) / sin(beta_c), c of the particle by rule P1.
"""

import csv
import math

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

D = "docs/research/data/"
C = {"Al": 5367, "Cu": 3858, "Ti": 4882, "Ni": 4438}
SRC = {  # key in id -> label, colour, marker, group
    "Panova": ("Panova 2024 · Cu/Cu · 3D FIB-SEM (C1–C3)", "#257de0", "o"),
    "Tang": ("Tang 2025 · Al/Al · 2 FIB-SEM sections (C1–C3)", "#f47230", "s"),
    "Tiamiyu": ("Tiamiyu 2021 · Cu/Cu · 1 FIB section", "#00b894", "D"),
    "Wu": ("Wu 2026 · Al/Al · TEM (range)", "#6a4ce2", "v"),
    "Ito": ("Ito 2016 · Al on Ni/Cu/Ti · 1 mm balls", "#ec4647", "^"),
    "Vidaller": ("Vidaller 2015 · Ti64/Ti · lift-off (held out)", "#008a17", "P"),
    "Evans": ("Evans 2019 · Al6061 · 1 section (held out, ≤)", "#f2a600", "X"),
    "Kim2010": ("Kim 2010 · Ti/steel · 1 lamella (held out, ≤)", "#ee7fac", "h"),
}
INK, INK2, GRID = "#191919", "#666666", "#e7e7e7"


def mat(name):
    for k in C:
        if name.strip().startswith(k):
            return k
    return None


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


pts = []
for fn in ("ring_radii_calibration.csv", "ring_radii_heldout.csv"):
    for r in csv.DictReader(open(D + fn)):
        key = next((k for k in SRC if k in r["id"]), None)
        R, V, m = num(r["R_um"]), num(r["V_mps"]), mat(r["particle"])
        if key is None or R is None or V is None or m is None:
            continue
        s = V / math.hypot(V, C[m])
        for sd in "ab":
            st, v, hi = r[f"side_{sd}_status"], num(r[f"side_{sd}_um"]), num(r[f"side_{sd}_hi_um"])
            if st in ("observed", "ge", "le", "interval") and v is not None:
                pts.append((key, st, s, v / R, hi / R if hi else None, "one-sided" in r["notes"]))

plt.rcParams.update({"font.size": 10, "axes.edgecolor": INK2, "axes.labelcolor": INK2,
                     "xtick.color": INK2, "ytick.color": INK2})
fig, (ax, bx) = plt.subplots(1, 2, figsize=(13, 7.2), gridspec_kw={"width_ratios": [1.35, 1]})
xs = [0, 0.27]
kb = 2.60
ax.fill_between(xs, [x * kb * 0.70 for x in xs], [x * kb * 1.43 for x in xs], color="#cce3fd", alpha=0.7, lw=0,
                label="CS-20b not refuted: q in 0.70–1.43")
ax.plot(xs, [x * kb for x in xs], color="#1b64be", lw=2, label="CS-20b, k = 2.60 (Panova + Tang)")
ax.plot(xs, [x * 3.77 for x in xs], color="#1b64be", lw=1.2, ls="-.", label="earlier all-calibration median, k = 3.77")
ax.plot(xs, [x * 2.15 for x in xs], color=INK2, lw=1.5, ls=":", label="simulation × stretch, k = 2.15")
ax.plot(xs, [x * 1.13 for x in xs], color=INK2, lw=1.5, ls="--", label="simulated switch radius, k = 1.13")
seen = set()
for key, st, s, y, yhi, one in pts:
    lab, col, mk = SRC[key]
    lab = lab if key not in seen else None
    seen.add(key)
    if st == "interval":
        ax.plot([s, s], [y, yhi], color=col, lw=2.5, solid_capstyle="round", label=lab)
        continue
    ax.scatter(s, y, s=75, marker=mk, facecolor="white" if one else col, edgecolor=col, linewidth=2, zorder=3,
               label=lab)
    if st in ("ge", "le"):
        dy = 0.22 if st == "ge" else -0.22
        ax.annotate("", xy=(s, y + dy), xytext=(s, y + 0.03 * (1 if dy > 0 else -1)),
                    arrowprops=dict(arrowstyle="->", color=col, lw=1.8))
ax.set_xlim(0, 0.27)
ax.set_ylim(0, 1.6)
ax.set_xlabel("sin β_c  (rigid switch radius / R; rises with impact speed)")
ax.set_ylabel("measured r_in / R  (unbonded centre / particle radius)")
ax.set_title("All papers: one k would put every point on one line through 0", color=INK, fontsize=11.5, loc="left")
ax.grid(color=GRID, lw=0.8)
ax.set_axisbelow(True)
for sp in ("top", "right"):
    ax.spines[sp].set_visible(False)
ax.text(0.004, 1.58, 'open = one-sided;  ↑ "at least";  ↓ "at most";  bar = range', color=INK2, fontsize=8.5,
        va="top")

order = list(SRC)
for i, key in enumerate(order):
    _, col, mk = SRC[key]
    for k2, st, s, y, yhi, one in pts:
        if k2 != key:
            continue
        k = y / s
        if st == "interval":
            bx.plot([i, i], [k, yhi / s], color=col, lw=2.5, solid_capstyle="round")
            continue
        bx.scatter(i, k, s=75, marker=mk, facecolor="white" if one else col, edgecolor=col, linewidth=2, zorder=3)
        if st in ("ge", "le"):
            f = 1.35 if st == "ge" else 0.74
            bx.annotate("", xy=(i, k * f), xytext=(i, k * (1.04 if f > 1 else 0.96)),
                        arrowprops=dict(arrowstyle="->", color=col, lw=1.8))
bx.set_yscale("log")
bx.axhspan(kb * 0.70, kb * 1.43, color="#cce3fd", alpha=0.7, lw=0)
bx.axhline(kb, color="#1b64be", lw=2)
bx.axhline(3.77, color="#1b64be", lw=1.2, ls="-.")
bx.axhline(2.15, color=INK2, lw=1.5, ls=":")
bx.axhline(1.13, color=INK2, lw=1.5, ls="--")
bx.axvline(1.5, color=INK2, lw=0.8)
bx.axvline(4.5, color=INK2, lw=0.8)
bx.text(0.5, 14.5, "C1–C3", ha="center", color=INK2, fontsize=8.5)
bx.text(3.0, 14.5, "calibration, failing C1–C3", ha="center", color=INK2, fontsize=8.5)
bx.text(6.0, 14.5, "held out (b17), failing C1–C3", ha="center", color=INK2, fontsize=8.5)
bx.set_xticks(range(len(order)), ["Panova", "Tang", "Tiamiyu", "Wu", "Ito", "Vidaller", "Evans", "Kim"],
              rotation=30)
bx.set_xlim(-0.6, len(order) - 0.4)
bx.set_ylim(1, 17)
bx.set_yticks([1, 1.13, 2, 2.15, 2.6, 3.77, 5, 10], ["1", "1.13", "2", "2.15", "2.6", "3.77", "5", "10"])
bx.set_ylabel("k per side  (log scale)")
bx.set_title("k per paper", color=INK, fontsize=11.5, loc="left")
bx.grid(axis="y", color=GRID, lw=0.8)
bx.set_axisbelow(True)
for sp in ("top", "right"):
    bx.spines[sp].set_visible(False)

handles, labels = ax.get_legend_handles_labels()
fig.legend(handles, labels, loc="lower center", ncol=3, fontsize=8.3, frameon=False, bbox_to_anchor=(0.5, 0.0))
fig.suptitle("Ring radii from every paper read so far (calibration + held-out b17 rows) vs CS-20 / CS-20b",
             color=INK, fontsize=12.5, x=0.01, ha="left")
fig.tight_layout(rect=(0, 0.17, 1, 0.95))
fig.savefig("docs/research/figures/ring-k-all-2026-12-02.png", dpi=160)
print(len(pts), "sides plotted")
