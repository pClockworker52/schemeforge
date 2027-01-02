# How strong is aluminium at 10⁶ to 10⁹ per second? (literature, 2 January 2027, modeller)

Asked by Peter: look fundamentally at how metals appear to behave at these rates, and check our assumed strength law.
Our law: S = 0.857 (148.4 + 345.5 ε^0.183) (1 + ε̇/10⁷) (1 − T*^0.895) MPa (law L with heat H1).

## 1. Answer

- **Up to about 10⁶ /s our law fits the measurements.** At 2.5·10⁵ and 1.2·10⁶ /s it gives 374 and 408 MPa; measured about 350 and 400.
- **Above about 10⁷ /s it is too strong,** by about 2 to 5 times at 3·10⁷ to 10⁸ /s. The metal keeps getting stronger, but far more slowly than in proportion to the rate.
- **Our heat softening is too strong as well.** At 866 K pure aluminium sheared at 10⁵–10⁶ /s keeps about half of its room-temperature strength; our law leaves 9 %.
  The two errors work against each other in hot, fast metal. How much they cancel in our impact was not computed.
- **Consequence:** the steep part of the law is what made the edge flow settle (§80). That evidence now rests on a law the literature does not support there.

![Strength against rate](opencourant/strength_high_rates.png)

## 2. Why metals behave this way

Metals deform by moving dislocations (line defects).

1. **Slow (below about 10³–10⁵ /s):** dislocations wait at obstacles until heat helps them over. Strength hardly depends on the rate; heat softens.
2. **Fast:** dislocations move so quickly that the vibrating lattice brakes them (phonon drag). The braking stress is B ε̇ / (ρ_m b²), with ρ_m the density of moving dislocations. Hot lattices
   vibrate more, so this part grows with heat.
3. **The catch:** the braking is proportional to the rate only while the number of moving dislocations stays the same. Strained metal makes many more of them; each then moves more slowly and the
   braking shrinks. What remains is mostly the resistance of dislocations to each other, which hardly depends on the rate.

So metal that has not been strained yet can be very rate-stiff, and heavily strained metal much less. Our law uses the first kind of behaviour for both.

**Size (INFERENCE, own arithmetic; B 2·10⁻⁵ Pa·s, b 0.286 nm, Taylor factor 3.06, α 0.3, G 26 GPa):**

- Our slope corresponds to a fixed density of moving dislocations of about 6·10¹³ /m². Strained aluminium has more: about 10¹⁴ from crystallographic maps under impact craters, up to
  3·10¹⁶ in atomic simulations.
- At 10⁸ /s the drag part is about 2.3 GPa at 10¹⁴ /m², 0.23 GPa at 10¹⁵ and 0.02 GPa at 10¹⁶.
- Drag falls and mutual resistance rises with density. Their smallest sum grows with the cube root of the rate: 0.19 GPa at 10⁷ and 0.42 GPa at 10⁸ /s. Strength cannot be lower in this picture.

## 3. Evidence for aluminium

| Source | Rate, 1/s | What | Strength (von Mises) | Our law, 30 % strain, 293 K |
|---|---|---|---|---|
| [Zuanetti et al. 2020](https://www.osti.gov/servlets/purl/1735907), pressure–shear, 99.999 % | 2.5·10⁵ | measured, sheared up to 35 %, flat after 10 % | about 350 MPa | 374 |
| [Grunschel](https://www.osti.gov/servlets/purl/972425) (triage section 10) | 1.2·10⁶ | measured, pressure–shear | about 400 MPa | 408 |
| [Cai et al. 2022](https://arxiv.org/abs/2210.14976), silica balls on single crystals | 7·10⁶ to 3.3·10⁷ (nominal) | crater hardness 0.8–1.7 GPa, flat above 360 m/s | 270–570 MPa (hardness / 3) | 620–1570 |
| [Zepeda-Ruiz et al. 2020](https://www.osti.gov/servlets/purl/1769150), atomic simulation, 300 K | 5·10⁷ | seven crystal directions, strain 1 to 2, levels off | 500–1200 MPa; 300–450 at first yield | 2190 (2540 at strain 1) |
| [Fan et al. 2021](https://arxiv.org/abs/2003.09560), atomic simulation | 2.5·10⁸ | shear stress 200–600 MPa, lowest near 10¹⁶ /m² | 600–1800 MPa (times 3.06) | 9480, outside use |
| [Smith et al. 2011](https://www.osti.gov/servlets/purl/1183529), ramp and shock waves | 10³ to 10⁹ | **first** yielding of undeformed metal, σ_E = 1.12·10⁻³ ε̇^0.43 GPa | 530 MPa at 10⁷, 1420 at 10⁸ (ν 0.35) | – |

Values from figures are read by eye. Conversions (hardness / 3, factor 3.06, wave stress to von Mises) are mine.

- From measured 350 MPa at 2.5·10⁵ to simulated 500–1200 MPa at 5·10⁷: strength grows as the rate to the power 0.07 to 0.23, not 1.
- Nickel craters over eleven decades give the same picture: power about 0.02 below 10⁴ and about 0.13 above 10⁵ /s ([Borasi and Schuh 2025](https://doi.org/10.1038/s41467-025-61445-2)). Their paper also fits a straight
  line (drag) to the upper part.
- **Upper limit:** a perfect aluminium crystal fails in shear at 8–9 % of its shear modulus ([Krenn, OSTI 767573](https://www.osti.gov/biblio/767573)), about 3.6–4.1 GPa von Mises. Our law reaches that near 10⁸ /s.

**Heat** (Zuanetti et al., figure 3, shear stress about 205 / 150 / 145 / 108 MPa; the hottest shot was also the fastest, up to 7·10⁵ /s):

| Temperature | Share of room-temperature strength, measured | Our law (H1) |
|---|---|---|
| 497 K | about 0.73 | 0.64 |
| 593 K | about 0.71 | 0.49 |
| 866 K | about 0.53 | 0.09 |

- At the start of yielding the sign turns round: pure aluminium gets **stronger** when hotter ([Chen et al. 2017](https://www.osti.gov/servlets/purl/1426067), [Austin 2018](https://www.osti.gov/servlets/purl/1438656)).
  Copper, gold and titanium do so in craters at 10⁶–10⁷ /s ([Dowding and Schuh 2024](https://www.osti.gov/servlets/purl/2471941)); alloys and impure metals still soften ([2025](https://arxiv.org/abs/2503.02000)).
- Zuanetti et al. conclude the same split: drag governs first yielding, ordinary heat-assisted motion governs at larger strain.

## 4. How sure

- **Law too strong above 3·10⁷ /s in strained aluminium: 0.85.** Three kinds of evidence agree. None is a direct test of strained aluminium at 10⁸ /s; I found none.
- **Against:** the simulations use perfect single crystals at constant 300 K in tension. Crater rates are averages, the metal under the ball is hot, and it starts soft. Pressure of several GPa raises
  strength by some tens of per cent (shear modulus; estimate) and is not in the comparison. In the first nanoseconds the metal is little strained and may be stiffer than the blue points.
- **Real powder** is not pure: impurities and oxide make a metal less rate-sensitive, which points further away from our law.
- **Not read (blocked):** Kanel et al. on flow stress of aluminium to 10⁷ /s; Clifton 1985 (abstract says thin aluminium saturates between 10⁶ and 10⁷ /s); Rosenberg et al. 2019 (disputes a sharp rise at 10³–10⁴ /s);
  a 2024 paper on dislocation density and dynamic strength of aluminium. Papers on metal particles bonding in cold spray were left closed (blind rules).

## 5. What it means for us

1. **"Settles" is open again at 600 m/s and above.** The linear law settles. The law held flat above 3·10⁷ /s did not at 600 m/s and broke at 800 m/s (§80), and that flat law (1460 MPa) is itself
   stronger than most of the evidence. Nothing between flat and linear was ever run.
2. **Runs already done stay valid for the law they used.** They compare meshes and methods; they do not describe aluminium at the edge.
3. **Particles against finite elements:** the case for finite elements leaned on small strains (0.54 at most in the ball), which come from this law. A weaker law means more flow and more distorted
   elements. The choice should wait for the law; so should the small 3D finite element ball.

## 6. Proposal (Peter decides; nothing built or run)

A test on the existing 2D finite element mesh, no bond, 600 m/s, R/32, R/64, R/128, with two laws that enclose the evidence:

| Law | Strength at 5·10⁷ and 10⁸ /s, strained, cold | Basis |
|---|---|---|
| lower | about 0.8 and 0.9 GPa | measurements to 10⁶ /s, then through the atomic simulations |
| upper | about 1.1 and 1.4 GPa | wave tests, power 0.43 |

Both with the softer heat effect of section 3. Runs take minutes to about an hour. The engine's stable strength update covers only the linear law, so a small change to my scratch build comes first, and a
written plan for Peter to freeze.

- **Both settle:** use a law between them, then the small 3D finite element ball.
- **Only the upper settles:** the answer hangs on better strength data.
- **Neither settles:** the rate effect is not what stops the edge flow, and we need another mechanism before any 3D run.

Prediction (modeller): both 0.25, only the upper 0.30, neither 0.45.
