# Particle layout trials on the slice (2026-12-30, R/64 added 2026-12-31)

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

## 3. The same variants without a bond (fair comparison with the 2D mesh)

Same runs with the bond switched off (no bond strength anywhere, checked). Cylinder's stretch against the 2D mesh R/256, at about 31 ns:

| No bond | to 0.85 R | inside 0.75 R only |
|---|---|---|
| R/16 square net | 0.238 | 0.206 |
| **R/16 shells** | **0.100** | **0.044** |
| R/16 square net, correction off | 0.246 | 0.207 |
| R/16 shells, correction off | 0.116 | 0.053 |
| R/16 shells, finer depth, correction off | 0.157 | 0.103 |
| R/64 square net (section 83's outline) | 0.067 | 0.066 |

- **The gain of the shells is confirmed without a bond.** Inside 0.75 R, R/16 with shells is as close to the 2D mesh as the square net on R/64.
- **Too high in the middle was the bond, not the mesh:** without a bond the shells give 0.126 there against 0.118, with a bond 0.151. So the numbers "with a bond against the 2D mesh" in section 2 contain a real effect of the bond and are not pure errors.
- **More than half of what is left sits at 0.75 to 0.85 R,** where the shells give too little stretch (0.036 and -0.023 against 0.064 and 0.051).
- The split at 0.75 R was chosen after seeing the curves.
- Finer depth is worse than normal depth here too, and the correction again helps a little.

## 4. Shells on R/32

![shells on R/32](opencourant/particle_layout_shells_r32.png)

| | square net | shells |
|---|---|---|
| **Bond map, step R/16 to R/32** | 0.280 (§90) | **0.126** |
| Total strength, R/16 to R/32 | +27 % | +4 % |
| Bond map on R/32 against §90's R/64 (square net) | 0.106 | **0.062** |
| Stretch against the 2D mesh, no bond, to 0.85 R: R/16 | 0.238 | 0.100 |
| the same on R/32 | not run | **0.056** |
| the same on R/64 | 0.067 | not run |

- **The gain holds on R/32.** Without a bond, R/32 with shells is as close to the 2D mesh as the square net on R/64, with a quarter of the particles.
- **The edge improves with the mesh:** the share of the error from 0.75 to 0.85 R falls from 0.059 to 0.016.
- **Inside 0.75 R nothing improves from R/16 to R/32** (0.044, then 0.043): the shells stay about 5 % below the 2D mesh nearly everywhere. The square net on R/64 also lies low (mean -3.4 %). Cause open; a finer mesh alone may not remove it.
- **Not shown:** that the last step falls below 0.10. If the step halves again, R/32 to R/64 would be about 0.06 (modeller's guess, 75 % for below 0.10). R/64 with shells and bond is running.
- Weak spring with shells, a sphere with shells, and the combination with the grading are not tried.

## 5. Shells on R/64 (2026-12-31)

![shells on three meshes](opencourant/particle_layout_shells_r64.png)

| Bond map at 32 ns | square net (§90) | shells |
|---|---|---|
| step R/16 to R/32 | 0.280 | 0.126 |
| **step R/32 to R/64** (limit 0.10) | 0.106 | **0.054** |
| Total strength, mean width at full strength / R, on R/16, R/32, R/64 | 0.362, 0.459, 0.478 | 0.442, 0.461, 0.487 |
| The two layouts against each other on R/64 | | 0.068 |

- **The last step is below the limit of 0.10** (0.054; the modeller had written down "about 0.06, 75 % for below 0.10" before the run). The steps halve: 0.126, then 0.054.
- **Two different layouts give nearly the same map on R/64** (0.068 apart).
- **The total strength is not seen to slow down:** +4.2 %, then +5.7 %. The last step is almost all one-sided, the finer mesh being higher at nearly every place. So the shape settles, but the amount may still rise by some per cent on a finer mesh.
- The stretch of the cylinder (with a bond) at 0.75 to 0.85 R comes closer to the 2D mesh again (its share of the gap 0.067, 0.021, 0.008).
- **Not shown:** the weak spring with shells; the sphere (step A on R/16 missed its limit); R/64 with shells without a bond. Scratch build, no committed rows, so this is a trial and not a passed check.

## 6. Shells on R/64 without a bond: go-ahead and reading, fixed before the run (2026-12-31)

- **Peter: "Go ahead, run the R/64 slice. But create a animation at the end."** Started about 13:25 German time, about 9 h.
- **Question:** do the 5 % too little stretch in the middle go away with finer particles? On the R/32 sphere they show up too (sphere plan, section 10).
- **Case:** section 5's R/64 slice (same particles, same surface), bond off, spring 5, 32 ns. Only the picture frames are closer together (0.444 instead of 1.333 ns).
- **Reading:** stretch gap to the 2D mesh as in section 3 (`cyl.py`), at the frame of 30.67 ns as for the other meshes. Inside 0.75 R so far: 0.044 on R/16, 0.043 on R/32.
  - **0.022 or less** (halved): finer particles remove it, the R/64 sphere is worth proposing.
  - **0.035 or more:** another cause, to be looked for on the slice.
  - **In between:** unclear.
- **Modeller's guess:** 0.035 or more, 60 %; the square net on R/64 also stayed low (0.066, mean -3.4 %).

### 6.1 Result (2026-12-31)

`kind = trial`, scratch build, no committed rows. Normal end after 4.7 h. Frame at 30.67 ns on all meshes.

| Shells, no bond: stretch against the 2D mesh | R/16 | R/32 | R/64 |
|---|---|---|---|
| inside 0.75 R | 0.044 | 0.043 | **0.025** |
| share of the gap at 0.75 to 0.85 R | 0.059 | 0.016 | 0.002 |
| all to 0.85 R | 0.100 | 0.056 | **0.025** |
| mean difference, sign kept | | -5.2 % | -2.5 % |

- **By the reading fixed beforehand: "in between"** (0.022 or less, 0.035 or more), close to the lower mark. The modeller's guess (0.035 or more, 60 %) was wrong.
- **Finer particles do reduce the shortfall in the middle:** the mean halves, from 5.2 to 2.5 %. The edge is right on R/64.
- Read at 31.11 ns the gap inside 0.75 R is 0.029, so the reading moves by about 0.004 with the frame.
- With shells, R/64 is closer to the 2D mesh than the square net on R/64 (0.025 against 0.067).
- **Not shown:** that it goes on to zero; two steps, the first without gain in the middle (0.044, 0.043). On R/16 the middle may have been right partly by luck, as on the sphere.
- In the film a few uneven spots are visible inside the cylinder where the shells meet the square net. Their effect is not measured.
- **Program output:** on R/64 the log's internal energy is almost zero and its energy error -99 %. This is only the printout: summed over the particles (`tl_diag.csv`) the energy stays within 0.5 %, and heat and strain equal R/32. The bonded R/64 run of section 5 shows the same. Cause of the printout not known.

**For the sphere (modeller's judgement):** with a middle that improves, an R/64 sphere would end at about 0.08 to 0.11 instead of the 0.11 to 0.13 in the sphere plan's section 10; about even odds for 0.10 or less. It needs a block that gets four times coarser far away (about 1.0 million particles, about 8 GB, about a day on the modeller's machine). That grading is not tested; the R/16 sphere can test it in under an hour. Peter decides.

Film: `docs/research/opencourant/slice_shells_r64_nobond.mp4` (cross-section coloured by plastic strain, and the surface stretch over time against the 2D mesh at 31 ns).
