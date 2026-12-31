# Tungsten and tantalum: what data exist for our model, and what would be assumed (2026-12-30)

Side question from Peter. Desk work: no simulation, no change of plan. Cold-spray papers were left out on purpose (blind rules); only general material data were read. Status of each entry: **M** measured, **F** fitted to measurements, **E** extrapolated outside the measured range, **A** assumed.

## In plain words

- **Tantalum is a good candidate.** Strength is measured from slow tests up to about 10⁷ s⁻¹, the last at almost no pressure, close to what an impact does. It is better covered there than our aluminium law.
- **Tungsten is well known only up to a few thousand s⁻¹.** Above that, strength is an extrapolation. Worse: cold tungsten is brittle. Our particle cannot crack, so the model leaves out what may matter most.
- **For the bond itself nothing usable was found for either metal:** at what stretch it forms, how strong and how tough it is. As for aluminium, these are assumptions.

## 1. What the model needs

| Input | Aluminium today | Tantalum | Tungsten |
|---|---|---|---|
| Density, kg/m³ | 2700 | 16 680 (M) [1] | 19 250 (M) [2] |
| Young's modulus, GPa / Poisson's ratio | 70 / 0.35 | 186 / 0.34 (M) [1] | 411 / 0.28 (M) [2] |
| Melting point, K | 933 | 3290 (M) [1] | 3695 (M) [2] |
| Specific heat at 20 °C, J/(kg K) | 897 | 140 (M) [1]; rises with temperature, formula in [3] | 132 (M) [2] |
| Share of plastic work that becomes heat | 1 (A) | 1 (A); fits use 1 [3], atomistic runs tend to 1 at large strain [4] | 1 (A), nothing found |
| Strength up to about 5·10³ s⁻¹ | fitted | **F**, several sets [3, 5, 6] | **F**, two useful sets [6] |
| Strength at 10⁷ s⁻¹ | A | **M: 1200 to 1400 MPa** (mean, near zero pressure) [7] | **E** |
| Strength at 10⁸ s⁻¹ | A | **E** | **E** |
| Pressure dependence of the strength | none | exists and is measured [7, 8]; would be left out at first | same model form, constants partly borrowed from tantalum [9] |
| Cracking of the metal itself | none | not needed at first (tears only above about 5 GPa, [10]) | **needed**, not in the model |

## 2. Strength sets

Zerilli-Armstrong (Z-A): σ = C₁·exp(−C₂T + C₃T·ln ε̇) + C₄ + C₅εⁿ (MPa, K, s⁻¹).

| Set | C₁ | C₂ | C₃ | C₄ | C₅ | n | Tested |
|---|---|---|---|---|---|---|---|
| Ta, Chen and Gray [5] | 1750 | 0.00975 | 0.000675 | 140 | 650 | 0.65 | to some 10³ s⁻¹ |
| Ta, Zerilli and Armstrong, quoted in [5] | 1125 | 0.00535 | 0.000327 | 30 | 310 | 0.44 | older data |
| W, Chen and Gray, quoted in [6] | 3000 | 0.002 | 0.0001 | 0 | 800 | 0.6 | 0.001 to 4000 s⁻¹, to 1000 °C, rolled plate |
| W, Lennon and Ramesh, quoted in [6] | 2749 | 0.00225 | 0.0000905 | 49.9 | 194.5 | 0.0505 | 0.001 to 7000 s⁻¹, 27 to 800 °C, extruded rod |

Johnson-Cook for Ta [5]: A 340, B 750 MPa, n 0.7, C 0.0575, m 0.40, T_m 3250 K; a refit to other data [11] gives A 180, n 0.42, C 0.021. A third form (PTW) is fitted for Ta up to 3200 s⁻¹ and checked at about 10⁵ s⁻¹ [3].

**What they say at 20 % strain and room temperature (own arithmetic, MPa; beyond some 10³ s⁻¹ extrapolated, no heating):**

| Set | 10³ s⁻¹ | 10⁶ | 10⁷ | 10⁸ |
|---|---|---|---|---|
| Ta, Z-A Chen and Gray | 750 | 1910 | 2820 | 4260 |
| Ta, Z-A older set | 630 | 1060 | 1280 | 1560 |
| Ta, Johnson-Cook [5] | 810 | 1050 | 1120 | 1200 |
| W, Z-A Chen and Gray | 2340 | 2800 | 2980 | 3170 |
| W, Z-A Lennon and Ramesh | 1920 | 2270 | 2400 | 2540 |
| Al, our assumed law | 350 | 380 | 700 | 3830 |

- **Tantalum:** the two Z-A sets differ widely. The older one, carried up to 10⁷ s⁻¹, falls into the measured 1200 to 1400 MPa; so does nearly Johnson-Cook. Chen and Gray's overshoots strongly. This is a rough comparison: strain and temperature in the experiment are not the same.
- **Our aluminium law must not simply be scaled.** Its rate part grows in proportion to the rate and gives a factor of 11 at 10⁸ s⁻¹. Both metals here rise less in every published fit (at most by a factor of 6 from 10³ to 10⁸ s⁻¹). At those rates another mechanism (drag on dislocations) may take over; no measurement found for either.
- The 2011 set of [6], fitted to very hot wires at 500 to 1500 s⁻¹, must not be used cold and fast: it gives over 10 GPa at 10⁶ s⁻¹.
- **Engine:** OpenRadioss has Z-A as an option of its law 2. Not checked in the particle code.

## 3. The bond

| Input | Aluminium today | Tantalum | Tungsten |
|---|---|---|---|
| Stretch at which it forms | 5 to 15 % or 10 % (A) | **A** | **A** |
| Oxide film | not in the model | 2 to 4 nm (M) [12, 13] | not found for clean metal |
| Full strength | the metal's own strength (A) | **A**, plausible: the metal tears in tension only at 5.1 GPa (M, plate impact) [10], well above its strength of 1.2 to 1.4 GPa | **A and doubtful**: tears at 0.9 ± 0.1 GPa in one evaluation, single shots 0.4 to 0.7 (M) [9], below its strength (2.2 GPa at the elastic limit under shock [9]). A bond as strong as the metal's flow strength would be stronger than the metal |
| Toughness | 63 nm and 500 nm opening (A) | **A**, no number found; very ductile | about 8 MPa√m in slow tests at room temperature [14], so about 140 J/m². With a pull of 1 to 2.5 GPa that is an opening of 0.1 to 0.3 µm (triangular law, own arithmetic). Bulk metal, not a bond |

## 4. What would change in the calculation (own arithmetic)

| At 600 m/s | Aluminium | Tantalum | Tungsten |
|---|---|---|---|
| Inertia ρV², GPa | 0.97 | 6.0 | 6.9 |
| ρV² over the strength at 10⁷ s⁻¹ | 1.4 (assumed law) | about 4.6 (measured 1.3 GPa) | about 2.3 to 2.9 (extrapolated 2.4 to 3.0 GPa) |
| First contact pressure, share of the bulk modulus | 7 % | 11 % | 10 % |
| Heat needed to reach melting, kJ/kg (constant specific heat; impact brings 180) | 574 | 420 | 449 |

- **Tantalum would flatten more than aluminium at the same speed.** A test at the same flattening would need roughly 330 m/s (from ρV²/strength; a rough guide).
- The compression is higher than for aluminium, where our model uses a constant bulk modulus. An equation of state would be a sensible addition.

## 5. Judgement

| | Tantalum | Tungsten |
|---|---|---|
| Unbonded impact | **possible with published numbers**, one real choice (which strength set) and one extrapolation (above 10⁷ s⁻¹) | possible, but strength above 10⁴ s⁻¹ is a guess and cracking is missing |
| Bond | as open as for aluminium | more open than for aluminium |
| Odds that the inputs are good enough for a sensible unbonded comparison (modeller's judgement) | 0.6 | 0.2 |

**If a second metal is ever wanted: tantalum.** It does not solve today's problem: where the bond forms depends on the stretch at the surface, whatever the metal. Not proposed as a next step.

**Not done:** original papers of Lennon and Ramesh, Preston-Tonks-Wallace (2003) and the W toughness studies were not opened (quoted through others or summaries); oxide cracking strains not found; shock data for an equation of state not collected.

## Sources

[1], [2] Wikipedia, Tantalum and Tungsten, property tables (check against a handbook before use) ·
[3] Sjue and Prime, PTW recommendation for Starck Ta, OSTI 1345178 ·
[4] Stimac et al., arXiv 2205.04653 (search summary only) ·
[5] Chen and Gray, Metall. Mater. Trans. A 27, 2994 (1996), tables II and III, Zenodo 1232556 ·
[6] Škoro et al., arXiv 1105.5514, tables 1 to 3 ·
[7] Prime et al., Phys. Rev. E 100, 053002 (2019), abstract ·
[8] Flicker et al., SAND2017-7141C, OSTI 1733292 ·
[9] Steinberg, UCRL-100168, OSTI 6036032 ·
[10] Effect of peak stress and tensile strain rate on spall in tantalum, OSTI 1465907, abstract ·
[11] Jorgensen, LLNL-TR-684604, OSTI 1241949, table 2 ·
[12] Chemical profiles of the oxides on tantalum, arXiv 2301.04567 (search summary only) ·
[13] magnesium-capped tantalum, 3.9 nm, arXiv 2309.12603 or OSTI 2316006 (search summary only) ·
[14] fracture toughness of pure tungsten, small compact tension specimens, doi 10.3390/ma13010244 (value from a search summary, paper not opened)
