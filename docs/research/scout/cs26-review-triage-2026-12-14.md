# CS-26 outside review: modeller's triage (2026-12-14; Gemini filed, Astra pending)

Reviews:
- [gemini-2026-12-14.md](gemini-2026-12-14.md) (verbatim);
- Astra: pending.

Nothing is adopted until both are in and Peter decides. CS-26 stays registered and not frozen.

## Blind check and references (Gemini)

**Held-out scan.** Every name and DOI in the answer was checked against all split files in `docs/research/data/`
(`ring_split*`, `switch_split`, `calibration_split`, `param_split`, `ring_radii_heldout`). There are no held-out
hits.
- Manap 2019 is in `ring_split_2026-12-02.csv` as **calibration**; Gemini cites Manap 2011 and 2014, not 2019.
- Hassani-Gangaraj 2018 (HG2018a) and Profizi 2016 are already in `sources.csv` as read.

**Crossref** (api.crossref.org, 2026-12-14):

| Reference | DOI | Verified |
|---|---|---|
| Manap, Okabe, Ogawa 2011, Procedia Eng. | 10.1016/j.proeng.2011.04.190 | yes (title and authors match) |
| Yildirim, Fukanuma, Ando, Gouldstone, Müftü, J. Tribol. | 10.1115/1.4028471 | yes (issued 2014-10-03) |
| Camacho & Ortiz 1996, IJSS | 10.1016/0020-7683(95)00255-3 | yes |
| Profizi, Combescure, Ogawa 2016, C. R. Mécanique | 10.1016/j.crme.2016.02.001 | already in sources.csv |
| Hassani-Gangaraj et al. 2018, Acta Mater. 158 | 10.1016/j.actamat.2018.07.065 | already in sources.csv (HG2018a) |
| Manap 2014; Ortiz & Pandolfi 1999; Rahmati & Jodoin 2020; Hirmand et al. 2024 | not given | not checked |

**Closest relative, from our own reading** (`data/profizi2016_reading.md` §3–§4). Profizi 2016's adhesion has three
parts:
- the same Lagrange multiplier that stops penetration then resists **opening along the contact normal**;
- a pair breaks when the work over Δgap reaches G_c S_adh;
- the contact is frictionless.

That is essentially an opening-only law with no tangential bond traction. **CS-26's label should be "variant of
Profizi 2016 (normal-gap adhesion, frictionless), on a facet host"**, plus the Camacho–Ortiz β = 0 limit. The referee
confirms.

## Gemini's points, checked against our records

| Point | Check | Assessment |
|---|---|---|
| "Findings 2 and 3 contradict" | §61.14: at the rim, R/32 has *less* slip offset than R/16 (bins 16–18: 0.10–0.24 against 0.58–0.78 µm) and more at mid-radius. The larger substrate outflow at R/32 changes the *shape* of the slip profile. | **No contradiction.** Fewer rim failures at R/32 fit the smaller rim offset. The brief compressed this; §61 rows resolve it. |
| Counting slip under compression as damage was unphysical | DECISIONS 2026-11-22 said the same; CS-23 tested stick | **Agree.** This part of CS-26 fixes a known artefact. |
| (a): ASI is local, absent at the centre; ASI as a prerequisite is contested (HG2018a) | HG2018a is already in our labels (jetting without thermal softening) | **Agree, but it bears on activation more than failure.** CS-26 keeps the t_on gate, which bonds the centre by fiat (a known gap). |
| τ = 0 "double-counts" softening; σ_B = σ_flow(T) makes hot rim bonds weak | solver-facts row 102: σ_B falls with T, frozen at T_m | **Valid.** The constant-σ_B control is worth adopting. |
| Adiabatic is invalid: √(αt) ≈ 1 µm at 10 ns, and a band of width s cools in about 1 ns | CS-13c (heat conduction as a regulariser) was **refuted at reachable resolution** on 2D quads, as a rediscovery; the thermal question is closed in OpenCourant (DECISIONS 2026-11-05) | **Variant of a tried idea.** The numbers are right, and CS-13c's refutation concerned regularising the edge on quads, not the facet host. The isothermal toggle (T* = 0) is a cheap, untried diagnostic on this host. Adding conduction would reopen CS-13 and is Peter's call. |
| (b) misapplied: G_IIc > G_Ic does not imply τ = 0; "greased bowl" | — | **Valid and the strongest argument against CS-26.** For a normal, axisymmetric impact the consequence is bounded, but it makes CS-26 a solver-feasibility test, not physics. |
| The judge flatters: censoring to [0, 1] with relative ε; the 5–95 % window is too wide | — | **Agree.** Use absolute error, a narrower window (20–80 %), and ε over partially damaged bins as a companion. |
| Passive tracer: q may only mirror unbonded lift-off | — | **Agree; important.** Adopt a feedback floor: the bond must change e or the normal impulse by a pre-set margin. Also run the same metric on the unbonded runs (zero compute). |
| Selection slack: no fallback rule | — | **Agree.** Fix the fallback order. |
| Bin coordinate unstated | §59 and §61 bin on the substrate **reference** radius | **Partly answered** (reference r, stated in §59). Adopt reporting a second binning by current radius at bonding. |
| Two meshes cannot prove convergence | known; R/64 unaffordable | Accepted as a limitation and stated in the label. |
| 8 % e drift → 16.6 % rebound energy, against a 5 % gate | §57.4: e 0.077 / 0.064 / 0.069; W_hg/KE₀ 0.086 / 0.062 / 0.041 | **Valid concern.** The judged threshold should be set relative to the unbonded floor of the same metric. Note that our hourglass work moves by 2–4 % of KE₀ between meshes, larger than the whole rebound energy (about 0.5 % of KE₀). §41 already named numerical dissipation the largest mesh drift. |
| Penalty chatter in κ = max g⁺ | k_p = 3 × 76 GPa / s: penetration at 4.6 GPa ≈ 13 nm (R/16) and 6 nm (R/32), against δ_c(3×) = 94 nm | **Plausible at 3×.** Adopt the coupon "compress, slide, release, pull" check, and report κ at the end and at a plateau. |
| Split slip into pre- and post-unloading on the unbonded runs, from existing arrays | §61's stored ray casts are per frame | **Agree; zero compute; the best idea in the review.** If post-unloading (rebound) slip converges, a decompression-gated mixed-mode law (Camacho–Ortiz, β sweep) becomes judgeable and is a better test than fixing β = 0. |
| Substrate drift causes; diagnostics (isothermal, u_r(z) profiles, hourglass gain, master/slave flip, penalty k) | §41 (surface-layer ε_p spike, no band narrowing); solver-facts row 57 (F2 layers) | Useful, ranked. A host diagnosis would be a separate check (option 1 of 2026-12-14). |

## Provisional reading (before Astra)

Gemini's verdict, "do not freeze as written", holds for the judge, not for the idea:
- the judge as drafted can pass trivially (censoring, passive tracer);
- the 5 % gate is tighter than the unbonded drift it rides on;
- there is a zero-compute check that should come first: the pre/post-unloading slip split, plus the same metric on
  the unbonded runs.

**Provisional proposal for Peter, after Astra:**
1. A zero-compute post-processing step on the §61 arrays:
   - slip split before and after local unloading, judged for convergence;
   - the unbonded floor of the opening metric.
2. Then either:
   - **CS-26 amended before the freeze**, with: absolute error, the 20–80 % window, a fixed fallback, a feedback
     floor, a threshold relative to the unbonded floor, constant-σ_B control runs, and the extra coupon checks; or
   - if rebound slip converges, a **β sweep** (Camacho–Ortiz decompression-gated law, β ∈ {0, 0.25, 1}) in place of
     the fixed β = 0. That would be a re-registration, so CS-26 would be retired and a new hunch drafted.
3. The isothermal toggle as a host diagnostic. The conduction question stays with Peter, since CS-13c refuted it on
   quads.
