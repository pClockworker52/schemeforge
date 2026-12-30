# Inconel 718: what data exist for our model, and what would be assumed (2026-12-30)

Side question from Peter ("while wsl runs fetch data for Inconel 718"). Desk work: no simulation, no change of plan. Same method and same limits as `material-data-w-ta-2026-12-30.md`: cold-spray papers were left out on purpose (blind rules). **M** measured, **F** fitted, **E** extrapolated, **A** assumed.

## In plain words

- **Much more data than for tungsten, and all basic numbers exist.** Strength is measured up to about 5·10³ s⁻¹, and the start of yielding also in shock tests.
- **"Inconel 718" is two metals.** Hardened (aged) it starts to yield at more than twice the stress of the soft (annealed) state. Rapidly cooled powder is normally closer to the soft state (general knowledge, not checked for a powder here); a hardened base plate is the other one. Most published sets are for the hardened state.
- **At impact speed the strength is a guess, as for aluminium.** Nothing found for large strains above some 10⁴ s⁻¹. Tantalum is better there.
- **How much of the work becomes heat is disputed:** 0.2, 0.8 and about 1.0 are all published.
- **The bond:** nothing found on when it forms, how strong or how tough it is.

## 1. Basic numbers

| Input | Value | Status |
|---|---|---|
| Density | 8210 to 8260 kg/m³ | M [1, 2, 3] |
| Young's modulus / Poisson's ratio | 208 GPa / 0.30 | M, supplier's table for the hardened state [1] |
| Melting range | 1533 to 1609 K | M, supplier's data sheet [4], search summary only |
| Specific heat | 435 J/(kg K) at 20 °C, 573 at 700 °C | M, quoted in [5] |
| Shock line U = c + s·u | c = 4.66 km/s, s = 1.4 | M / quoted in [2, 3] |
| Share of plastic work that becomes heat | **0.2** (wrought, [6]); **0.8** (fitted to tension tests, quoted in [7]); **0.99 on average** (slow tension, [7]) | disputed |
| Oxide film on new powder | about 2 nm, rich in Ni (plasma-atomised) | M [8], search summary only |

## 2. Strength

**Johnson-Cook sets** (σ = (A + Bεⁿ)(1 + C·ln(ε̇/ε̇₀))(1 − T*ᵐ), MPa):

| Set | State | A | B | n | C | m | ε̇₀, s⁻¹ |
|---|---|---|---|---|---|---|---|
| Lorentzon, quoted in [9] | hardened | 1241 | 622 | 0.6522 | 0.0134 | 1.3 | 1 |
| machining set, quoted in [5] | not stated | 1290 | 895 | 0.526 | 0.016 | 1.55 | 0.03 |
| the same A, B, n, m, quoted in [10] | not stated | 1290 | 895 | 0.526 | **0.0252** | 1.55 | **10⁻⁵** |
| milling paper [11], search summary only | not stated; A fits the soft state | 450 | 1700 | 0.65 | 0.017 | 1.3 | taken as 1 |

**What they say at 20 % strain, room temperature, without heating (own arithmetic, MPa):**

| Set | 10³ s⁻¹ | 10⁶ (E) | 10⁷ (E) | 10⁸ (E) |
|---|---|---|---|---|
| hardened, Lorentzon | 1590 | 1730 | 1770 | 1820 |
| 1290 / C 0.016 | 1950 | 2140 | 2200 | 2260 |
| 1290 / C 0.0252 | 2450 | 2740 | 2840 | 2940 |
| 450 / 1700 | 1170 | 1290 | 1330 | 1380 |

- **The hardened sets differ by 60 % among themselves.** The last two share four constants and differ only in the rate part.
- **Cross-check:** tests at 1.7 to 4.6·10³ s⁻¹ reach about 2000 MPa at 50 to 80 % strain in both states (DeMange, quoted in [9]). At 65 % strain and 3·10³ s⁻¹ the first set gives 1890 and the last 1970 MPa. So the first and the last are the sensible pair. **At large strain the two states come together,** at small strain they do not.
- For the soft state there is also a physics-based model with drag on dislocations, fitted from 10⁻³ to 10³ s⁻¹ and 20 to 800 °C [12]. Its constants could not be read (the site refuses automatic access).

**Start of yielding in shock tests [2, 3], measured, almost no strain:**

| State | Yield stress, plate 4 mm | 1 mm | 0.2 mm |
|---|---|---|---|
| annealed | 0.52 GPa | 0.66 | **1.00** |
| annealed, then hardened | 1.24 | 1.42 | **1.88** |

- Thinner plate means faster loading. The rate itself is not given for yielding.
- Yield stress = 0.56 × measured elastic limit (own conversion as in [2], with the wave speeds of the rod material).
- **In the soft state the yield stress doubles from 4 to 0.2 mm.** The 450 / 1700 set gives only 0.56 GPa even at 10⁶ s⁻¹. So a Johnson-Cook law is probably too soft at the start of the impact, and a rate part that grows faster, like our aluminium law's, has some support here.
- In the soft state the elastic limit is **higher** at 650 °C than at 20 °C (0.2 mm: 2.6 against 1.8 GPa). The authors name drag on dislocations as the cause. Our heat softening would do the opposite at that moment.

## 3. The bond

| Input | Data | For our model |
|---|---|---|
| Stretch at which it forms | nothing found | **A** |
| Full strength = the metal's own strength | the metal tears in tension at 3.5 to 5.3 GPa (annealed) and 5.1 to 5.5 GPa (hardened) in shock tests [3], well above its strength | **A**, not contradicted (tungsten: contradicted) |
| Toughness | bulk metal, slow tests: above 120 MPa√m (yield below 800 MPa), about 80 (above 900 MPa) [13], so about 60 and 30 kJ/m² | **A.** Upper bounds. Far more than a 10 µm particle can supply, so of no use as a bond toughness |
| Cracking of the metal itself | ductile | can be left out at first |

## 4. What would change at 600 m/s (own arithmetic)

| | Aluminium | Inconel 718 |
|---|---|---|
| Inertia ρV², GPa | 0.97 | 3.0 |
| ρV² over the strength at 10⁷ s⁻¹ | 1.4 (assumed law) | 1.7 (hardened) to 2.2 (soft), extrapolated |
| First contact pressure, share of the bulk modulus | 7 % | 8 % |
| Heat needed to reach melting (impact brings 180 kJ/kg) | 574 | about 540 to 680 |

With these guesses it would flatten **somewhat more than aluminium at the same speed**; the same flattening would come at roughly 470 to 550 m/s. If the strength at 10⁷ s⁻¹ is really 2 to 3 GPa, the difference vanishes or reverses.

## 5. Judgement

| | Tantalum | Inconel 718 | Tungsten |
|---|---|---|---|
| Basic numbers | complete | complete | complete |
| Strength at 10⁷ s⁻¹ | **measured** | extrapolated | extrapolated |
| Extra difficulty | few | state of the metal; share of heat | brittle |
| Odds that the inputs are good enough for a sensible unbonded comparison (modeller's judgement) | 0.6 | 0.4 | 0.2 |

**If a second metal is wanted for testing the model: tantalum. If it is wanted for its use: Inconel 718,** then with the soft set for the particle, the set of the real base plate below it, and three runs for the share of heat (0.2, 0.8, 1.0). It does not solve today's problem, the stretch at the surface. Not proposed as a next step.

**Not done:** DeMange's paper, the soft-state model [12] and the US transport department's test reports (strength and heat share) were not opened; the state of real powder not checked; hardness data not collected.

## Sources

[1] Zuanetti et al., OSTI 1485115, table 1 ·
[2] Metals 12, 967 (2022), doi 10.3390/met12060967 ·
[3] Metals 12, 1098 (2022), doi 10.3390/met12071098, tables 2 to 5 ·
[4] Special Metals data sheet (search summary only) ·
[5] Materials 12, 3121 (2019), doi 10.3390/ma12193121, tables 1 and 2 (read by a helper; the table pairs should be checked) ·
[6] An investigation of the plastic work to heat conversion of wrought and laser powder bed fusion manufactured Inconel 718, doi 10.1016/j.addma.2021.102179 (search summary only) ·
[7] Materials 14, 2163 (2021), doi 10.3390/ma14092163 ·
[8] Effect of powder recycling in electron beam melting on the surface chemistry of Alloy 718 powder, doi 10.1007/s11661-019-05333-7 (abstract and search summary) ·
[9] J. Manuf. Mater. Process. 5, 8 (2021), doi 10.3390/jmmp5010008 ·
[10] arXiv 2403.18441 ·
[11] doi 10.2991/iccasp-16.2017.34 (search summary only) ·
[12] Physics-based flow stress model for Alloy 718, doi 10.1007/s11661-022-06819-7 (abstract) ·
[13] OSTI 6518529 (abstract)
