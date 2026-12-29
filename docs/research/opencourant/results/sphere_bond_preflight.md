# Sphere bond check: preflight (task 2026-12-29-b)

Spec: `docs/research/sphere-bond-check-2026-12-29.md` (frozen as drafted in d6a96ae). Written and committed before any run of this check.
Engine: e693ed270, no new code. Decks: `hvi/decks/bs_cs37.py` (scripts fork, branch cs14-bondpt), built from section 84's decks. Rule: `scripts/sphere_bond_rule.py`, unchanged.
**Three points of the spec cannot be done as written, or can be read in two ways (section A). Nothing is run until Peter has answered.**

## A. Open points

| # | Spec | What is wrong or unclear | Proposal |
|---|---|---|---|
| 1 | Rung F4: `bond.Yp` 9 | The engine stops with "bond.Yp must be < 1" (`hvi_mod.F90:261`). Y = 1 - A0/A never reaches 1 | `bond.Yp` 0.999: a surface would have to grow 1000-fold. Limit and comparison unchanged |
| 2 | Section 1: 2D prediction from "section 84's quads H1-256-600" | H1-256-600 is section 81's plane-strain run: a cylinder, rebound at 31.17 ns. Section 84's quads for the sphere are A256-600 (axisymmetric), rebound at 21.08 ns, the time the spec names | A256-600; for F6 A128-600 and A256-600 |
| 3 | Section 3: "engine misses (points whose partner is not found)", stop above 0.1 % | The engine does not write this number. Its counter says how many checks the OLD inside test would have missed; the present test finds those points. On the slice the counter was 0.06 to 0.49 % (0.11 % on R/16, 0.21 % on R/32), so by that reading a stop is likely although no point is lost | Count the points really lost: at every frame up to 21.08 ns, the points of the block that lie in contact by geometry (inside a facet of the sphere, gap at most 0.2 spacings) and have no first touch in the engine's record. This share is held against 0.1 %. The engine's counter is reported beside it |

First look at point 3, on section 84's finished runs without a bond (geometry only, frames at 10 and 20 ns): of the points well inside the contact, 0 on R/8 and R/16 and 0 and 2 of 18 512 on R/32 have no facet of the sphere opposite.

## B. Decks

Added to section 84's sidecar (the same keys as in section 88):

```
bond.model = cs12          bond.point_m = 2           bond.stick = on
bond.Yp = 0.1              bond.point_body = 2        bond.track = on
bond.pE = 0                out.points = hvi_points.bin   bond.normal = on
bond.skin = skin.txt       out.points_ext = 1         bond.close = on
cohesive.delta_c = 5e-07   bond.gap_tol = 0.2         bond.strength = 1
bond.rule = point          bond.full = on             bond.t_off = 2.108e-08
```

- Engine deck: only the end time changes (30 to 60 ns; rungs 30 or 22 ns). Starter deck: unchanged. Checked by diff for all seven decks built so far.
- `skin.txt` is a new file. The engine demands it for this bond model. With facet contact the bond reads the stretch from `facets.txt`; `skin.txt` feeds only the output per particle. It holds the block's first particle layer; the sphere is left out.
- `contact.facet_offset` stays absent, as in section 84.

| Run | From | Differs in |
|---|---|---|
| B8-500, B16-500, B32-500 | S8-5-600, S16-5-600, S32-5-600 | bond, 60 ns |
| B16-500-a1.25 | S16-1.25-600 | bond, 60 ns |
| B16-250 (reported) | S16-5-600 | bond at 250 nm, 60 ns |
| B8-500-e22, B8-500-d0.5-e22 (F5) | S8-5-600, S8-5-600-d0.5 | bond, 22 ns |
| N8 (F4) | S8-5-600 | bond that cannot form, 30 ns; not built yet (point 1) |

## C. Where the quantities come from

| Quantity | Source |
|---|---|
| `form` | point record: weight of the points ever bonded over the weight of all points, per ring of the original radius. Bonds after 21.08 ns are impossible; checked per run |
| `left` | point history at 60 ns: per point 1 - used share of the opening, 0 if torn; **mean weighted with area**, as the spec says. Sections 85 to 88 took the median per bin; that value is reported beside it |
| Hold, "undecided" | particle's vertical momentum over its mass at 60 ns, time history |
| 2D map | frames of the axisymmetric quads (every 1/3 ns): Y of each top edge of the block and of the sphere's edge at the same current radius, with the stretch around the axis; gap at most 0.3 x R/64 = 47 nm; up to 21.08 ns; area of the original ring |
| Energy balance with the bond, zigzag, speeds, mass, end | as in sections 84 and 87; the zigzag guard is section 84's (three layers, limit 0.05 s), at 60 ns |
| F3 | weights in the point record. R/16 and R/32: a run of a few steps |
| Patch by direction, time of bonding, opening per ring | point record and history |
| Stretch of both surfaces at 21 ns | facets of both skins in the frame nearest 21.08 ns; without a bond: section 84's runs, same frame; quads: the same code as the 2D map |
| Pull over time, particle speed | time history |
| Energy of bond and metal | interface record (E_b, W_b, W_s), energy record of the particle code |

## D. Memory, disk, time

| Item | Plan |
|---|---|
| R/32, 60 ns | section 84: 30 ns took 7.9 h and 13.4 GB on 24 threads, so about 16 h. 394 272 bond points add little memory. 22 GB are free. Alone on the machine |
| Disk | R/32: 91 frames, about 7.6 GB, plus about 2.2 GB of point records; R/16 about 1.3 GB each. Together about 15 GB. 347 GB used in WSL (own ceiling 390), C: has 68 GB free. Disk gate before each stage |
| **Restart** | **not possible:** the engine refuses to continue a run with this contact (`hvi_mod.F90:521`). If R/32 breaks off, it starts again from zero |
| Stage A | R/8 about 0.3 h, three R/16 runs about 3 h side by side |

Decks (sha256, first 16; engine deck, sidecar): B8-500 d745a1eb4a0e093a, 0896b23c67755004. B16-500 187333bc2114feda, 9f3edc04260d15b6. B16-500-a1.25 187333bc2114feda, 31d8263a06f9f2c6.
B16-250 187333bc2114feda, 09677794e4441560. B32-500 76629aa4e21ead22, 8e0316051977e9c0.

## E. Read so far

The spec, the task, the rule script, section 84 and its decks, the engine's source. Of section 84's sphere runs only the geometry count of section A. No patch and no 2D map.

## F. Stop after stage A (2026-12-30)

Rungs F1 to F6 passed. Four runs of stage A, all valid: 0 lost points in each, energy balance with the bond 1.0000 to 1.0019. **Alpha 1.25 moves the patch on R/16 by 0.505 (limit 0.10). Stage B was not started.**
By the rule the place is "spring open" whatever R/32 gives, because that class comes first.

| Run | Radius of the equal disc | e against the 2D map (0.824 R) | Strength left at 60 ns | Bond torn |
|---|---|---|---|---|
| B8-500 | 0.744 R | 0.186 | 0 | all, 46 to 56 ns |
| B16-500 | 0.766 R | 0.135 | 0.33 | none |
| B16-500-a1.25 | 0.541 R | 0.572 | 0 | all, 40 to 42 ns |
| B16-250 (reported) | 0.766 R | 0.135 | 0 | all, 36 to 37 ns |

Cause, seen in the records (median per ring at 21.08 ns, original radius 0.45 to 0.80 R): the sphere's surface is stretched by 0.104 to 0.113 with alpha 5 and by 0.075 to 0.092 with alpha 1.25. The limit 0.100 lies between.
The block's surface is far above the limit in both runs (0.21 to 0.30). This is the flat zone of the spec's section 7: a change of about 0.02 to 0.03 in the sphere's stretch switches the zone from 0.45 to 0.80 R on or off.

On R/8 the bond tears at 500 nm. In the modeller's trial without `bond.t_off` it held with 18 % left. The patch has the same radius here (0.74 R).
Script: `hvi/scripts/bs_diag.py`. Read: stage A only, nothing from R/32.
