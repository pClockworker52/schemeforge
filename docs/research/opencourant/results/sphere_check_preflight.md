# Sphere check in 3D: preflight (task 2026-12-24-c)

Spec: `docs/research/sphere-check-2026-12-24.md`. Written and committed before any run. Decks: `hvi/decks/sp_cs32.py`, runs and evaluation:
`hvi/scripts/sp_run.py` (scripts fork, branch cs14-bondpt), rule: `scripts/sphere_rule.py`, unchanged. Engine: cs31-usr1sph a40ff90bf for sphere and quads.
No set-up point failed. No question open.

## Checked

| Point | Result |
|---|---|
| Sphere decks | the I1 decks B8, B16, B32, hashes as in section 57.4. Changed: the four LAW4 + Grueneisen blocks (now section 83's LAW44 card with heat H1), end 30 ns, frames every 2/3 ns, `USR1` output; alpha 1.25, the speed 800 and the halved time step (factor 0.15 for 0.3) where the run asks for it. Nothing else, checked by diff |
| LAW44 with heat in all four parts | starter: 0 errors on R/8, R/16, R/32; heat capacity 896.9, melting temperature 933 and the heating option are echoed four times. Warning 1881 once per card, as on the slice |
| Softening | through the card's melting temperature, as in section 83 |
| `contact.facet_offset` | on in the slice decks, absent in the I1 decks. It moves the slice's skins to its two side planes; the sphere has none. Left as in I1. All other sidecar lines are those of the slice |
| Quad decks | section 81's H1 decks with N2D3D = 1 (starter echo: 1), block radius 3.95 R and end 30 ns. Starter 0 errors |
| Quads' rebound | no mass-weighted record is trusted: read from the time history and from the radius-weighted axial speed in the frames; both must agree within one frame (1/3 ns), otherwise the run is invalid (reading C) |
| u averaged over direction | 50 radii x 90 directions per bin on the skin's triangles (reading A). Applied to the kept B8 run of section 61 it gives that section's u per bin to within 0.0004 R in bins 2 to 19 (0.0042 R in bin 0, where section 61 had few contact points, 0.0002 R in bin 1) |
| S3's old run | section 61's B8 (engine a9d2b18b4, 8 threads) is complete; S3 uses 8 threads too |
| S6 | all five planted classes come out right without scatter |

## S5: the first planted field was wrong

The first field was f(r) (1 + 0.2 cos 4t + 0.1 cos 2t) down to r = 0. It failed: 0.0147 R on R/8 (bin 1), 0.0062 R on R/16 and 0.0024 R on R/32 (bin 0); limits 0.003 and 0.001 R.
A displacement cannot depend on direction like cos 4t at the axis itself and stay smooth. The parts run separately show it: the purely radial part and the cos 2t part pass on
all meshes, only the cos 4t part fails, and only next to the axis. The dependence now fades towards the axis (0.4 x^2/(1 + x^2) cos 4t, x = r/R; 0.2 at r = R). Result: 0.0014 R,
0.0004 R, 0.0001 R. The evaluation code was not changed between the two. The field was changed after a failure, so this is stated here; no run existed.

## Memory, disk, time

| Item | Plan |
|---|---|
| R/32 | 1.24 million particles; section 57.4 measured 13.3 GB. Runs alone on 24 threads; 22 GB free now. Address-space cap 64 GB, as in section 57.4 |
| Evaluation of R/32 | one frame at a time, 0.4 GB and 4 s per frame; cap 16 GB; never beside another evaluation of the same run |
| Disk | R/32: 46 frames of about 80 MB, about 4 GB; everything about 6 GB per speed. C: has 132 GB free; disk gate before each stage |
| Time | rungs about 1.5 h (quads side by side); R/16 twice side by side about 1 h; R/32 about 9 to 10 h |

Two extra quad runs with a 3.5 R block (R/256, both speeds) run beside the reference for the reported comparison of section 7. S8-5-600 is a run of stage A that S4 needs; it is read early, as the spec allows.

## Decks (sha256, first 16)

| Case | starter deck | engine deck |
|---|---|---|
| S8-5-600 | bef7abea58500810 | 15999a37ad956dd2 |
| S16-5-600 | a951c84ddbfbfecf | 6ea27c5ccec591d3 |
| S16-1.25-600 | a951c84ddbfbfecf | 6ea27c5ccec591d3 |
| S32-5-600 | e4070b22e5af9adb | 4f4f6364086d1c24 |
| A64-600 | 7cb5864717cb06fc | c64a3793d3a18f8c |
| A128-600 | a2b1558fbd3c5969 | 315a9bec58048063 |
| A256-600 | 73176cc28e46fa84 | 94b3b9c63b74b9ac |
