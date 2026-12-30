# Particle layout trials on the slice (2026-12-30, running)

Modeller's scratch build, no committed rows, `kind = trial`: nothing here is judged. Asked for by Peter ("Try finer particles", "Yes, test finer depth on the slice"). Slice, 600 m/s, assumed strength law, heat H1, spring α 5, strength growing from 5 to 15 % stretch, state at 32 ns.

![layouts](opencourant/particle_layout_trials.png)

## 1. Finer particles only near the contact

Tensor grading: fine to 1.2 R sideways and 0.6 R deep, then in steps of 2^(1/3) to twice the size. Kernel size from the cell (geometric mean). Five layers instead of three.

- **R/16 at the contact: bond map 0.007 from the uniform slice** (7160 instead of 15435 particles). The uniform slice rebuilt by the new builder gives the old map (0.000).
- **R/32 at the contact: bond map 0.021 from the uniform slice**, total strength +2.1 % (nearly every place slightly higher, so a small bias, not scatter). For comparison: the step R/16 to R/32 is 0.29, R/32 to R/64 0.106. The stretch against the 2D mesh is the same (0.157 against 0.154).
- **Paper estimate for the sphere:** R/64 at the contact and four times coarser far away: 1.0 million particles, 11 to 16 GB, about 12 h to 30 ns. Four times coarser is not tested. R/128 at the contact does not fit (80 GB or more).

## 2. Layers that follow the cylinder's surface ("shells"), finer depth, block's surface weights

So far the cylinder is a square net whose outer particles are pushed onto the circle. New: the outer 0.125 R (two layers on R/16) as rings, a square net inside. "Finer depth": layers half as thick over 0.125 R in both bodies, then growing. "Correction": the weights 0.71 / 0.89 of the block's top two layers (F2).

| R/16 | Bond map against R/64 (§90) | against R/32 (§90) | Total strength / R/64 | Cylinder's stretch against the 2D mesh |
|---|---|---|---|---|
| square net (as before) | 0.295 | 0.277 | 0.77 | 0.34 |
| **1 shells** | **0.141** | **0.143** | 0.93 | **0.16** |
| 2 shells, correction off | 0.233 | 0.244 | 1.14 | 0.24 |
| 3 shells, finer depth, correction off | 0.249 | 0.277 | 1.20 | 0.27 |
| 4 square net, correction off | 0.268 | 0.247 | 0.88 | 0.35 |
| for comparison: square net on R/32 | 0.106 | | 0.96 | 0.15 |
| square net on R/64, no bond | | | | 0.067 |

Stretch: per 0.05 R of the cylinder's own original distance to 0.85 R, sum of differences over sum; 2D mesh R/256 without a bond (§83's outlines), at about 31 ns. **The R/16 and R/32 slices have a bond, the 2D mesh has none;** runs without a bond are under way.

- **The shells halve the error.** With them R/16 follows the 2D mesh as well as the square net does on R/32. The dip of the stretch at 0.5 to 0.7 R, which made the bond end at 0.55 R on R/16, disappears. So that dip came from the uneven net under the curved surface.
- **Finer depth does not help** (0.249 against 0.233 with the same block). Likely reason: the round kernel does not fit flat particles.
- **The block's correction is useful.** The modeller's paper argument that it might harm (it was made for a contact that pushed on one layer only) is refuted by variants 2 and 4.
- **Left over with shells:** too much stretch in the middle (0.15 against 0.12) and too little beyond 0.75 R.
- **Weak points:** one mesh; the best of four variants was picked after seeing them; R/64 is itself not settled. R/32 with shells decides, with the 2D mesh as judge.
- The idea to let the grading follow the body is Peter's. Body-fitted particle layers are a known technique, not a new one.
