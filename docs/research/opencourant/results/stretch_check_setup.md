# Stretch check, set-up note (WSL A task 2026-12-02-b, spec stretch-check-2026-12-02.md frozen f348ec8 / 4aa9ef9)

Written before any record after frame 0 is read (record times only, from the tl_energy.bin record headers).

## Files (section 45 runs, ~/oc_runs/hvi_energy/runs/off/AL{08,16,32})

| Run | tl_energy.bin (bytes) | records | deck hash (b1_column.deck_hash, as section 45 / edge_energy_runs.csv) |
|---|---|---|---|
| AL08off | 124772276 | 50 | c5bd7cc37b7d19ac |
| AL16off | 1017948612 | 51 | c4c59690bad5a129 |
| AL32off | 8144136228 | 51 | 87515797ccf616f8 |

## Impact axis and origin (from the deck, AL08_0000.rad; identical construction on all meshes)

- /SPHBCS/SLIDE/1 on /FRAME/FIX/101: origin (0, 0, 0), axis vectors (0, 0, 1) and (0, -1, 0), local X = their cross
  product = (1, 0, 0): symmetry plane x = 0. /SPHBCS/SLIDE/2 on /FRAME/FIX/102: origin (0, 0, 0), (0, 0, -1) and
  (-1, 0, 0), local X = (0, 1, 0): plane y = 0 (lines 40746-40759; written by sphdeck.py SymPlane, al_cs22.build
  planes ((0,0,0),(1,0,0)) and ((0,0,0),(0,1,0))).
- /INIVEL/TRA/1 (line 19971): the particle moves with (0, 0, -600) m/s.
- So the impact axis is the z-axis through x = y = 0, and r = sqrt(x^2 + y^2) in the deck's frame (quarter model,
  x > 0, y > 0).

## Particle skin S_p (outermost layer of the frame-0 lattice)

- Lattice builder: sph_interface.sphere_body (scripts/sph_interface.py:67-77) calls sph_rung1.sphere(n_r, "quarter",
  conform=True) (scripts/sph_rung1.py:37-78). With conform=True every particle whose centre lies within s of the
  surface (dist > R - s, :62) is moved radially onto the sphere of radius R - s/2 about the lattice centre (:63);
  surface pairs closer than s/2 are merged onto the same sphere (:64-76). sphere_body then shifts the lowest centre
  to z_low = s/2 (al_cs22.build; sph_interface.py:75).
- Criterion: particle-body particles (body 1) with depth d = R - |X0 - X_c| = s/2 within 1e-3 s, X_c the fitted sphere
  centre (edge_energy.depth / sphere_centre, as r2), on the hemisphere facing the substrate: Z0 < z_c.
- Substrate skin (reported only): body 2 with d = -Z0 = s/2 within 1e-3 s (the top F2 layer, solver-facts section 3;
  edge_energy_f2_layers.csv layer 0).

## Record times (ns)

    R/8 (50 records, ns): 0.0000 1.3522 2.6697 4.0026 5.3365 6.6786 8.0038 9.3490 10.6762 12.0096 13.3402 14.6774 16.0104 17.3456 18.6779 20.0102 21.3433 22.6762 24.0116 25.3472 26.6682 28.0029 29.3366 30.6710 32.0063 33.3426 34.6790 36.0009 37.3369 38.6731 40.0092 41.3453 42.6670 44.0033 45.3397 46.6756 48.0118 49.3335 50.6694 52.0053 53.3415 54.6782 56.0002 57.3358 58.6714 60.0077 61.3443 62.6667 64.0033 65.3395
    R/16 (51 records, ns): 0.0000 1.3364 2.6703 4.0028 5.3370 6.6736 8.0029 9.3400 10.6735 12.0038 13.3378 14.6728 16.0022 17.3392 18.6687 20.0010 21.3355 22.6680 24.0041 25.3338 26.6723 28.0030 29.3366 30.6693 32.0046 33.3376 34.6697 36.0055 37.3394 38.6683 40.0060 41.3334 42.6721 44.0024 45.3381 46.6718 48.0020 49.3393 50.6671 52.0054 53.3346 54.6707 56.0002 57.3360 58.6681 60.0017 61.3336 62.6696 64.0052 65.3346 66.6712
    R/32 (51 records, ns): 0.0000 1.3334 2.6687 4.0017 5.3356 6.6673 8.0002 9.3354 10.6678 12.0011 13.3340 14.6673 16.0006 17.3336 18.6690 20.0009 21.3354 22.6689 24.0019 25.3348 26.6685 28.0000 29.3342 30.6683 32.0017 33.3345 34.6682 36.0018 37.3347 38.6681 40.0014 41.3337 42.6674 44.0002 45.3346 46.6686 48.0008 49.3354 50.6678 52.0018 53.3352 54.6689 56.0020 57.3356 58.6684 60.0004 61.3341 62.6674 64.0010 65.3334 66.6669

- **A019 = record index 18:** 24.0116 / 24.0041 / 24.0019 ns at R/8 / R/16 / R/32, i.e. 24.0 ns on all three (spread
  10 ps).
- **t_L:** the spec defines it as "the last record whose time is common to all three runs (within 1 ps; t_L about
  66.7 ns)". R/8 has 50 records and ends at 65.3395 ns, so no 66.7 ns record exists on R/8, and no record time agrees
  across the three meshes to 1 ps (records fall on the first cycle past each animation time; the closest triple, at
  65.34 ns, spreads 7 ps). **Open question to the modeller; WSL A's reading until answered:** t_L = record index 49
  (A050): 65.3395 / 65.3346 / 65.3334 ns. t_L is a reported item only; the judged record A019 is unaffected.
