# Retrospective law check: preflight (task 2026-12-14-a; spec retrospective-law-check-2026-12-14.md, frozen a5f399d, amendment 1 1a2308a)

Committed before any new quantity is computed. The only reads were directory listings, frame counts and times from
the §60/§61 frame caches, T01 rebound onsets (as in §61) and the deck part table of B16.

## Runs and frames (all 51 frames, last at 66.67–66.68 ns)

| Run | Set | Directory | t_on frame (t) | t_rb (ns) | §61 cast |
|---|---|---|---|---|---|
| B8 | N, reported | ~/oc_runs/hvi_fi/runs/I1/B8 | 10 (12.004 ns) | 23.001 | yes |
| B16 | N | ~/oc_runs/hvi_fi/runs/I1/B16 | 10 (12.001) | 23.334 | yes |
| J16 | N | ~/oc_runs/hvi_fi/runs/I1/J16 | 10 (12.001) | 23.668 | yes |
| B32 | N | ~/oc_runs/hvi_fi/runs/I1/B32_a2 | 10 (12.000) | 24.000 | yes |
| J32 | N | ~/oc_runs/hvi_fi/runs/I1/J32_a3 | 10 (12.000) | 24.000 | yes |
| C8 | C, reported | ~/oc_runs/hvi_bi/runs/C8 | 10 (12.004) | 23.005 | to compute |
| C16 | C | ~/oc_runs/hvi_bi/runs/C16 | 10 (12.001) | 23.668 | yes |
| CJ16 | C | ~/oc_runs/hvi_bi/runs/CJ16 | 10 (12.001) | 23.667 | to compute |
| C32 | C | ~/oc_runs/hvi_bi/runs/C32 | 10 (12.000) | 24.001 | yes |
| CJ32 | C | ~/oc_runs/hvi_bi/runs/CJ32 | 10 (12.000) | 24.001 | to compute |

- Skin frames: the §61 caches `~/oc_runs/hvi_ik/frames_<N run>.npz` and the §60 caches
  `~/oc_runs/hvi_bf/parta/frames_<C run>.npz` (float32 coordinates from the binary frames).
- Material points: N runs from their §61 pairing (B8←C8, B16←C16, J16←CJ16, B32←C32, J32←CJ32); C runs from their own
  §59 `.last`.
- Frame-0 checks: done in §60 (all five C runs, `bonded_failure_checks.csv`) and §61 (N runs,
  `interface_kinematics_checks.csv`); all pass. Not repeated.
- Casts for CJ16, CJ32 and C8: `ik_check_a1.py cast` (d5befe966), unchanged, post-processing only. C32 stays held: no
  engine run of any kind.

## Item D input

Item D needs every substrate particle at the t_rb frame, which the skin caches do not hold. It is read from the run's
own `A0nn` file at the t_rb frame with the §60 reader (`bf_parta.read_frame`: float32 block located by the VTK text).
Deck parts (B16): part 1 particle (4269); parts 2, 3 and 4 substrate (144 256 + 3136 + 3136; parts 3 and 4 are the
top two particle layers, z = −s/2 and −1.554 s). Substrate particles = parts 2–4, identified per deck as all
/SPHCEL parts other than the particle part (the part with z > 0).

## Item E

Dropped (amendment 1): `~/oc_runs/hvi_softoff` was deleted on 2026-12-02 (task 2026-12-02-a, §48 housekeeping note).

## σ_B per point (G_c, reported)

The §60 extended records `~/oc_runs/hvi_bf/runs/{C16,CJ16}/hvi_points.bin.last` (version 2, engine 2bcd9546b), read
with `bf_readings.read_last_v2` (668b59ff9): field 1 σ_B at damage onset (−1 = none). Matched to the points by
(facet, q). C16 and CJ16 only.

## Adopted readings (amendment 1: R1–R9 as proposed)

R1 fixed-partner gap and slip; R2 nearest frame, t_on → frame 10, windows (start, end]; R3 in contact at t_on =
inside the contact interval; R4 activation at the first interval frame at or after t_on, none if the interval ends
before, same on N; R5 L-gate from item A's g⁺ and item B's s_post, shear term zero before t_ul, frames with g > 0;
R6 failed-fraction base = points with a t₁, determinability over all C16 bins; R7 judged bins per comparison,
"defined" per quantity; R8 G_c from σ_B at onset; R9 item D profile conventions. Item D collapse test: amendment 1
option (a).
