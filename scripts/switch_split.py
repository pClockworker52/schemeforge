"""Calibration / held-out split of the b23 switch-evidence list (scout round 2, synthesis 2026-12-06 §4 item 2).

Usage: python scripts/switch_split.py  (writes docs/research/data/switch_split_2026-12-06.csv)

Input, metadata only: data/switch_candidates.csv, rows with likely in {yes, half}. Rule fixed before any candidate is
opened (pattern param_split.py): strata = `target`. Conference/journal versions of one study are one unit (GROUPS,
from WSL B's b23 notes and identical titles), so they land on the same side. Units whose data are already in the repo
(EXPOSED, from the modeller's leak scan) are not drawn and go to calibration. Within each stratum the remaining units
are ranked by sha256 of the lower-cased smallest DOI in the unit; the first ceil(n/3) by rank are HELD OUT, the rest
CALIBRATION. No seed. Prints counts only, no titles.
"""

import csv
import hashlib
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "docs" / "research" / "data"
TARGETS = ("T-ever", "T-switch", "T-flat")
GROUPS = [  # one study, two versions (b23 notes; identical titles)
    {"10.1007/s11666-009-9426-y", "10.31399/asm.cp.itsc2009p0273"},  # Fukumoto 2009 journal / conference
    {"10.1007/s11666-007-9069-9", "10.31399/asm.cp.itsc2005p0343"},  # Barradas 2007 / 2005
    {"10.1007/s11666-012-9849-8", "10.31399/asm.cp.itsc2012p0277"},  # Yu 2012 / Li 2012, same title
    {"10.1299/jsmemm.2021.os0505", "10.1115/imece2021-71166"},  # Komine 2021 pair
]
# Leak scan 2026-12-06: Li 2010 (Appl. Surf. Sci.) is the same group, material, size (56.2 um) and gas temperature
# (265 C) as the Li2010 rows already in data/vcr_process_oxide_cu.csv (via HG2019b Table 1); treated as exposed.
EXPOSED = {"10.1016/j.apsusc.2010.03.008"}


def h(doi: str) -> str:
    return hashlib.sha256(doi.lower().encode()).hexdigest()


def main() -> None:
    with open(ROOT / "switch_candidates.csv", newline="") as f:
        rows = [r for r in csv.DictReader(f) if r["likely"] in ("yes", "half")]
    unit_of = {}
    for g in GROUPS:
        for d in g:
            unit_of[d] = min(g)
    out = []
    for t in TARGETS:
        st = [r for r in rows if r["target"] == t]
        units: dict[str, list[dict]] = {}
        for r in st:
            units.setdefault(unit_of.get(r["doi"].lower(), r["doi"].lower()), []).append(r)
        drawn = sorted((u for u in units if not any(r["doi"].lower() in EXPOSED for r in units[u])), key=h)
        n_test = math.ceil(len(drawn) / 3)
        for i, u in enumerate(drawn):
            for r in units[u]:
                out.append([t, r["likely"], i + 1, "held_out" if i < n_test else "calibration", u, r["first_author"],
                            r["year"], r["doi"], h(u)])
        for u in units:
            if u not in drawn:
                for r in units[u]:
                    out.append([t, r["likely"], "", "calibration_exposed", u, r["first_author"], r["year"], r["doi"],
                                h(u)])
    with open(ROOT / "switch_split_2026-12-06.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["target", "likely", "rank", "role", "unit", "first_author", "year", "doi", "sha256_unit"])
        w.writerows(out)
    for t in TARGETS:
        n = [o for o in out if o[0] == t]
        print(t, len(n), "rows,", len({o[4] for o in n}), "units, held out rows", sum(o[3] == "held_out" for o in n))
    print(f"{len(out)} rows: {sum(o[3] == 'held_out' for o in out)} held out")


if __name__ == "__main__":
    main()
