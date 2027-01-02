# ruff: noqa
# Record of the modeller's script for law-check-2027-01-02.md (cloud scratch paths; not a tool for other machines).
"""Law check (spec law-check-2027-01-02.md): post-processing with sections 80/81's code unchanged; own run folder and tables.
row <case> | bins W 600 | u <case> | rep <case> | bond W 600 | verdict W 600 | r5 W 600 | heat <case> | fail <case>"""

import os
import sys

S = "/tmp/claude-0/s/175807835954/scratchpad"
A = sys.argv[1:]
os.environ.update(
    SF="/home/user/schemeforge/docs/research/opencourant/scripts",
    OC_ROOT=S + "/oc",
    HVI_TL="all",
    HVI_TL_SET="cs18b",
    HVI_TL_BCT="off",
    OPENCOURANT_PATH=S + "/oc",
    RAD_CFG_PATH=S + "/oc/hm_cfg_files",
    LD_LIBRARY_PATH=S + "/oc/extlib/hm_reader/linux64/",
)
sys.path[:0] = [S + "/cs14b/hvi/decks", S + "/cs14b/hvi/scripts", S, "/home/user/schemeforge/scripts"]
import ht_run as h

s, f, e = h.s, h.f, h.e

import glob
import json

REPO = "/home/user/schemeforge"
RES = REPO + "/docs/research/opencourant/results"
T = os.environ.get("LAWTEST")
W0 = S + ("/lchk" if T else "/lruns")
os.makedirs(W0 + "/w", exist_ok=True)
if not os.path.islink(W0 + "/w/runs"):
    os.symlink(W0, W0 + "/w/runs")
OLD = RES
if T:
    OUT = S + "/lchk/res"
    os.makedirs(OUT, exist_ok=True)
    for x in glob.glob(RES + "/friction_rate_*.csv") + glob.glob(RES + "/rate_speed_*.csv"):
        if not os.path.exists(OUT + "/" + os.path.basename(x)):
            os.symlink(x, OUT + "/" + os.path.basename(x))
    RES = OUT
h.oc.OC_ROOT = S + "/oc"
h.r.t.oc.OC_ROOT = S + "/oc"
h.r.SFREPO = REPO
e.SFRES = RES
h.W = s.W = f.W = W0 + "/w"
P = "law_check_"
s.RUNS, s.UF, s.RUNG, s.VER, s.REP, s.BINS, s.WORKF = (P + q + ".csv" for q in ("runs", "u", "rungs", "verdict", "rep", "bins", "work"))
f.RUNS = s.RUNS
h.TEMP = P + "temp.csv"
e.write = lambda name, rows: s._write(name.replace("friction_rate_", P).replace("rate_speed_", P).replace("heat_check_", P), rows)
if T:
    f.committed = lambda c: s.table(s.RUNS)[c]


def row(case):
    from tl_cal2_survival import listing_dt

    d = W0 + "/" + case
    m = json.load(open(d + "/ts_meta.json"))
    n = m["name"]
    txt = open(f"{d}/{n}_0001.out", errors="replace").read()
    bad = [] if "NORMAL TERMINATION" in txt else ["no normal termination"]
    w = dict(item="run", case=case, engine="law_check.patch 30116b5e1b92", t_end_ns=m["t_end"] * 1e9)
    w["engine_s"] = next((float(l.split("=")[1].split()[0]) for l in txt.split("\n") if "ELAPSED TIME" in l and "=" in l), "")
    head, a = h.oc.read_th(d, n)
    w["t_last_ns"] = a[-1, 0] * 1e9
    en = open(f"{d}/{n}_0001.rad").read().splitlines()
    if a[-1, 0] < m["t_end"] - 1.01 * float(en[en.index("/TFILE/4") + 1]):
        bad.append("t_end not reached")
    dt, stop = listing_dt(d, n)
    w.update(dt_first=float(dt[0, 1]), dt_min=float(dt[:, 1].min()), stop_message=stop)
    tt, z, ms = h.r.th(d, n)
    w["t_rb_ns"] = h.r.t_rb(tt, z) * 1e9
    w["rebound"] = int(w["t_rb_ns"] == w["t_rb_ns"])
    if abs(ms[-1] / ms[0] - 1) > 1e-6:
        bad.append("mass")
    w.update(valid=int(not bad), reason="; ".join(bad) or "valid")
    e.write(s.RUNS, [w])
    print(w)


if __name__ == "__main__":
    c, a = A[0], A[1:]
    dict(row=row, bins=s.bins, u=s.u, verdict=s.verdict, confirm=s.confirm, bond=s.bond, rep=s.rep, r5=h.r5, heat=h.heat, fail=h.fail, state=s.state)[
        c
    ](*a)
