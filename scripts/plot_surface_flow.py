#!/usr/bin/env python3
"""Figure for Peter: substrate surface flow of the thin slice against the 2D quad mesh (section 78).

200 m/s, softening off, at rebound.

Reads thin_slice_u.csv and thin_slice_depth.csv; writes the PNG given on the command line.
Lengths in micrometres (R = 10).
The depth profile of the quads was never read, so only their surface value is drawn in the depth panel.
"""

import csv
import pathlib
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Rectangle

RES = pathlib.Path(__file__).parents[1] / "docs/research/opencourant/results"
R = 10.0
OURS, REF, INK, INK2, GRID = "#2a78d6", "#eb6834", "#0b0b0b", "#52514e", "#e1e0d9"
LAYERS = (1, 2, 3, 4, 6, 8, 12, 16)
SCALE = 4.0


def rows(name: str) -> dict[str, dict[str, str]]:
    with open(RES / name) as fh:
        return {r["case"]: r for r in csv.DictReader(fh)}


def main(out: str) -> None:
    u, dep = rows("thin_slice_u.csv"), rows("thin_slice_depth.csv")
    x = (np.arange(19) + 0.5) * 0.05 * R

    def surf(case: str) -> np.ndarray:
        return R * np.array([float(u[case][f"bin{i}"]) for i in range(19)])

    ours, weak, ref = surf("S32-5off-v200"), surf("S32-1.25off-v200"), surf("Q128-200")
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 10,
            "text.color": INK,
            "axes.labelcolor": INK2,
            "xtick.color": INK2,
            "ytick.color": INK2,
            "axes.edgecolor": "#c3c2b7",
        }
    )
    fig = plt.figure(figsize=(11, 10), facecolor="#fcfcfb")
    grid = fig.add_gridspec(
        2, 2, height_ratios=[0.78, 1.0], hspace=0.3, wspace=0.24, left=0.07, right=0.97, top=0.875, bottom=0.125
    )
    fig.text(0.07, 0.965, "Die Oberfläche fließt in unserer Rechnung zu weit nach außen", fontsize=16, weight="bold")
    fig.text(
        0.07,
        0.94,
        "Zylinder trifft Block mit 200 m/s, Zustand beim Rückprall. Erwartung = unabhängiges 2D-Netz.",
        color=INK2,
    )

    a = fig.add_subplot(grid[0, :])
    a.set_facecolor("#fcfcfb")
    a.add_patch(Rectangle((-11, -2.6), 22, 2.6, fc="#efeee8", ec="none"))
    a.add_patch(Rectangle((-11, -1.25), 11, 1.25, fc=OURS, alpha=0.16, ec="none"))
    a.add_patch(Circle((0, R + 0.5), R, fc="#f6f5f0", ec="#a9a89f", lw=1.2))
    a.plot([-11, 11], [0, 0], color="#a9a89f", lw=1.2)
    a.plot([0, 0], [-2.6, 3.4], color="#a9a89f", lw=1, ls=(0, (4, 3)))
    head = {"arrowstyle": "-|>,head_width=0.28,head_length=0.55", "lw": 3.5, "shrinkA": 0, "shrinkB": 0}
    for start in (1.0, 3.0, 5.0, 7.0, 9.0):
        for sign, curve, col in ((-1, ours, OURS), (1, ref, REF)):
            val = float(np.interp(start, x, curve))
            a.annotate("", (sign * (start + SCALE * val), -0.5), (sign * start, -0.5), arrowprops=head | {"color": col})
            a.plot(sign * start, -0.5, "o", ms=6, color=col)
            a.text(
                sign * (start + SCALE * val / 2),
                -1.12,
                f"{val:.2f}".replace(".", ","),
                ha="center",
                va="center",
                fontsize=9,
            )
    a.text(-10.9, 0.5, "Unsere Rechnung", weight="bold", fontsize=12)
    a.text(10.9, 0.5, "Erwartung (2D-Netz)", weight="bold", fontsize=12, ha="right")
    a.text(0, 2.3, "Zylinder", ha="center", color=INK2, bbox={"fc": "#f6f5f0", "ec": "none", "pad": 2})
    a.text(-10.8, -1.75, "blau hinterlegt: die obersten 4 Partikellagen (1,25 µm)", color=INK2, fontsize=9)
    a.text(10.8, -2.35, "Block", ha="right", color=INK2)
    a.set(xlim=(-11, 11), ylim=(-2.6, 3.4), aspect="equal", xticks=[], yticks=[])
    a.set_title("1  Wohin das Material an der Oberfläche fließt", loc="left", fontsize=11, weight="bold", pad=22)
    a.text(
        0,
        1.02,
        "Zahlen: Verschiebung in µm. Pfeile 4-fach verlängert, Form schematisch.",
        transform=a.transAxes,
        color=INK2,
        fontsize=9,
    )
    for side in a.spines.values():
        side.set_visible(False)

    b = fig.add_subplot(grid[1, 0])
    b.fill_between(x, ref, ours, color=OURS, alpha=0.12, lw=0)
    b.plot(x, weak, color=OURS, lw=2, ls=(0, (4, 2)))
    b.plot(x, ours, color=OURS, lw=2)
    b.plot(x, ref, color=REF, lw=2)
    b.text(6.45, 0.47, "unsere Rechnung,\nFeder auf ein Viertel", fontsize=9)
    b.annotate(
        "unsere Rechnung,\nnormale Feder",
        (6.0, 0.387),
        (7.35, 0.345),
        fontsize=9,
        va="center",
        arrowprops={"arrowstyle": "-", "color": "#a9a89f"},
    )
    b.text(4.6, 0.165, "Erwartung (2D-Netz)", fontsize=9)
    b.text(4.5, 0.325, "zu viel", color=INK2, ha="center", fontsize=9)
    b.set(
        xlim=(0, 10),
        ylim=(0, 0.62),
        xlabel="Abstand von der Mitte vor dem Aufprall (µm)",
        ylabel="Verschiebung nach außen (µm)",
    )
    b.set_title("2  Wie weit die Oberfläche fließt", loc="left", fontsize=11, weight="bold")

    c = fig.add_subplot(grid[1, 1])
    at5 = lambda v: float(np.interp(5.0, x, v))  # noqa: E731
    for case, n, kw in (
        ("S16-5off-v200", 16, {"mfc": "#fcfcfb", "ls": (0, (4, 2))}),
        ("S32-5off-v200", 32, {"mfc": OURS, "ls": "-"}),
    ):
        v = R * np.array([float(dep[case][f"x0.5_L{k}"]) for k in LAYERS])
        c.plot(v, (np.array(LAYERS) - 0.5) * R / n, "o", ms=7, color=OURS, lw=2, mec=OURS, mew=1.5, **kw)
    c.plot(at5(ref), 0, "D", ms=10, color=REF, clip_on=False, zorder=5)
    c.axhspan(0, 1.25, color=OURS, alpha=0.08, lw=0)
    c.annotate(
        "Erwartung an der\nOberfläche (2D-Netz)",
        (at5(ref), 0.12),
        (0.165, 0.85),
        fontsize=9,
        va="center",
        arrowprops={"arrowstyle": "-", "color": "#a9a89f"},
    )
    c.text(0.36, 1.62, "grobe Partikel (0,63 µm)", fontsize=9, va="center")
    c.text(0.257, 2.35, "feine Partikel\n(0,31 µm)", fontsize=9, va="center", ha="right")
    c.text(0.31, 3.7, "Tiefer im Block liegen\nbeide Netze fast gleich.", fontsize=9, color=INK2, va="center")
    c.set(
        xlim=(0.15, 0.5), ylim=(5.2, 0), xlabel="Verschiebung nach außen (µm)", ylabel="Tiefe unter der Oberfläche (µm)"
    )
    c.set_title("3  In welcher Tiefe, 5 µm neben der Mitte", loc="left", fontsize=11, weight="bold")
    for ax in (b, c):
        ax.set_facecolor("#fcfcfb")
        ax.grid(color=GRID, lw=0.8)
        ax.set_axisbelow(True)
        ax.xaxis.set_major_formatter(lambda v, _: f"{v:g}".replace(".", ","))
        ax.yaxis.set_major_formatter(lambda v, _: f"{v:g}".replace(".", ","))
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
    fig.text(
        0.07,
        0.03,
        "Daten: §78, thin_slice_u.csv und thin_slice_depth.csv. Ohne Entfestigung und ohne Bindung. "
        "Partikelnetz R/32 (Bild 3 auch R/16), 2D-Netz R/128.\n"
        "Die Erwartung ist eine zweite Rechnung, kein Experiment. "
        "Wie sie in der Tiefe aussieht, ist noch nicht ausgelesen.",
        fontsize=8.5,
        color=INK2,
    )
    fig.savefig(out, dpi=200, facecolor=fig.get_facecolor())
    print("excess at 5 um:", at5(ours), at5(weak), at5(ref), "eps", np.abs(ours - ref).sum() / ref.sum())


if __name__ == "__main__":
    main(sys.argv[1])
