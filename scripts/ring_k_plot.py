"""Figure for the ring-k result (ring-k-rule-2026-12-02.md): docs/research/figures/ring-k-scatter-2026-12-02.png."""

import csv
import math
import sys

sys.path.insert(0, "scripts")
import matplotlib
import ring_k_fit as m

matplotlib.use("Agg")
import matplotlib.pyplot as plt

rows = list(csv.DictReader(open("docs/research/data/ring_radii_calibration.csv")))
c = m.sound_speeds()
SRC = {
    "Panova": ("Panova 2024 · Cu/Cu · 3D FIB-SEM map", "#257de0", "o"),
    "Tang": ("Tang 2025 · Al/Al · FIB-SEM sections", "#f47230", "s"),
    "Tiamiyu": ("Tiamiyu 2021 · Cu/Cu · FIB lamella SEM", "#00b894", "D"),
    "Wu": ("Wu 2026 · Al/Al · TEM (range only)", "#6a4ce2", "v"),
    "Ito": ("Ito 2016 · Al on Ni/Cu/Ti · 1 mm balls, SEM", "#ec4647", "^"),
}
pts = []
for r in rows:
    R, V = m.num(r["R_um"]), m.num(r["V_mps"])
    mat = m.material(r["particle"])
    if R is None or V is None or mat not in c:
        continue
    s = V / math.hypot(V, c[mat])
    key = [k for k in SRC if k in r["id"]]
    if not key:
        continue
    for sd in "ab":
        st = r[f"side_{sd}_status"]
        v = m.num(r[f"side_{sd}_um"])
        hi = m.num(r[f"side_{sd}_hi_um"])
        if st in ("observed", "ge", "interval") and v is not None:
            pts.append((key[0], r["id"], st, s, v / R, (hi / R) if hi else None, "one-sided" in r["notes"]))

INK, INK2, GRID = "#191919", "#666666", "#e7e7e7"
plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "axes.edgecolor": INK2,
        "axes.labelcolor": INK2,
        "xtick.color": INK2,
        "ytick.color": INK2,
    }
)
fig, (ax, bx) = plt.subplots(1, 2, figsize=(12.5, 6.6), gridspec_kw={"width_ratios": [1.35, 1]})
fig.patch.set_facecolor("white")

# Left: what CS-20 predicts (all points on one line through 0) vs data
xs = [0, 0.27]
med, sig = 3.77, 0.25
ax.fill_between(
    xs,
    [x * med * math.exp(-sig) for x in xs],
    [x * med * math.exp(sig) for x in xs],
    color="#cce3fd",
    alpha=0.7,
    lw=0,
    label='band "clusters" would need (k = 3.8 ± 28 %)',
)
ax.plot(xs, [x * med for x in xs], color="#1b64be", lw=2, label="fitted typical k = 3.8")
ax.plot(xs, [x * 2.15 for x in xs], color=INK2, lw=1.5, ls=":", label="simulation × stretch, k = 2.15")
ax.plot(xs, [x * 1.13 for x in xs], color=INK2, lw=1.5, ls="--", label="simulated switch radius, k = 1.13")
seen = set()
for key, _rid, st, s, y, yhi, one in pts:
    name, col, mk = SRC[key]
    lab = name if key not in seen else None
    seen.add(key)
    if st == "interval":
        ax.plot([s, s], [y, yhi], color=col, lw=2.5, solid_capstyle="round", label=lab)
        continue
    face = "white" if one else col
    ax.scatter(s, y, s=70, marker=mk, facecolor=face, edgecolor=col, linewidth=2, zorder=3, label=lab)
    if st == "ge":
        ax.annotate("", xy=(s, y + 0.25), xytext=(s, y + 0.03), arrowprops=dict(arrowstyle="->", color=col, lw=1.8))
ax.set_xlim(0, 0.27)
ax.set_ylim(0, 1.6)
ax.set_xlabel("sin β_c  (rigid switch radius / R; rises with impact speed)")
ax.set_ylabel("measured r_in / R  (unbonded centre / particle radius)")
ax.set_title("If one k held, every point would sit on one line through 0", color=INK, fontsize=11.5, loc="left")
ax.grid(color=GRID, lw=0.8)
ax.set_axisbelow(True)
for sp in ("top", "right"):
    ax.spines[sp].set_visible(False)
ax.text(
    0.004,
    1.58,
    'open marker = one-sided bonding;  ↑ = "at least" (unbonded to the rim)',
    color=INK2,
    fontsize=8.5,
    va="top",
)
handles, labels = ax.get_legend_handles_labels()
fig.legend(handles, labels, loc="lower center", ncol=3, fontsize=8.5, frameon=False, bbox_to_anchor=(0.5, 0.0))

# Right: k per side, log scale, with the clustering band
order = ["Panova", "Tang", "Wu", "Tiamiyu", "Ito"]
for i, key in enumerate(order):
    name, col, mk = SRC[key]
    for _, _rid, st, s, y, yhi, one in [p for p in pts if p[0] == key]:
        k = y / s
        if st == "interval":
            bx.plot([i, i], [k, yhi / s], color=col, lw=2.5, solid_capstyle="round")
            continue
        face = "white" if one else col
        bx.scatter(i, k, s=70, marker=mk, facecolor=face, edgecolor=col, linewidth=2, zorder=3)
        if st == "ge":
            bx.annotate("", xy=(i, k * 1.35), xytext=(i, k * 1.04), arrowprops=dict(arrowstyle="->", color=col, lw=1.8))
bx.set_yscale("log")
bx.axhspan(med * math.exp(-sig), med * math.exp(sig), color="#cce3fd", alpha=0.7, lw=0)
bx.axhline(med, color="#1b64be", lw=2)
bx.axhline(1.13, color=INK2, lw=1.5, ls="--")
bx.axhline(2.15, color=INK2, lw=1.5, ls=":")
bx.set_xticks(range(len(order)), [o for o in order])
bx.set_xlim(-0.6, len(order) - 0.4)
bx.set_ylim(1, 16)
bx.set_yticks([1, 1.13, 2, 2.15, 3.8, 5, 10], ["1", "1.13", "2", "2.15", "3.8", "5", "10"])
bx.set_ylabel("k per side  (log scale)")
bx.set_title("k spreads over ×9; clustering needs ±28 %", color=INK, fontsize=11.5, loc="left")
bx.grid(axis="y", color=GRID, lw=0.8)
bx.set_axisbelow(True)
for sp in ("top", "right"):
    bx.spines[sp].set_visible(False)
bx.text(4.25, 11.97 * 0.93, "Ito Al/Cu, one side", color=INK2, fontsize=8, ha="right", va="top")
bx.text(3.75, 1.42, "Ito Al/Ti", color=INK2, fontsize=8, ha="right", va="center")

fig.suptitle(
    "Measured ring radii vs CS-20: σ of ln k = 0.60, bar 0.25 → scatters   (calibration data, 10 particles, 16 sides)",
    color=INK,
    fontsize=12.5,
    x=0.01,
    ha="left",
)
fig.tight_layout(rect=(0, 0.14, 1, 0.95))
fig.savefig("docs/research/figures/ring-k-scatter-2026-12-02.png", dpi=160)
print(len(pts), "sides plotted")
