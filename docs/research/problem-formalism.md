# The single-impact problem as equations (working note)

Status: **working note for reasoning, not a spec.** Written 2026-11-22 from the chat of 2026-11-21 (Peter: keep it
only if every equation is checked). Each equation carries a status:
- **verified**: checked against the named source;
- **source, WSL A**: the form is read from the solver as used here, but the exact expression still has to be
  confirmed against the fork source (WSL A task 2026-11-22-a);
- **textbook**: standard result written from the modeller's knowledge, reference named, not re-derived.

**Updated 2026-12-23** (section 6): the table now describes the facet contact, the bond points and the spring as they run today;
readings (d), (h) and (i) are corrected. Older wording is struck through or marked.
**Section 7, same day: the rate laws of the 2D checks (§79, §80, heat check),** with heat and what they change.
**Section 8, 2026-12-28: the bond as it runs today (§85, §86)** and the two candidate rules for which places bond. It replaces eq. 12 and 12a for the slice runs.
**Updated 2026-12-30:** section 0 (which equations hold today), eq. 39 to 41 (strength that grows with the stretch, zero point of sliding), readings (r), (t), (u), and section 9
(all assumptions in one table and one picture). In sections 1 to 7 "today's law" means the law of their date, eq. 7, not the one that runs now.

Checks run in the cloud: `scripts/formalism_check.py` (sympy and scipy; output quoted in §3).

## 0. What runs today (2026-12-30)

Everything else below is history or reasoning. Checked against WSL A's source (5777fa897) and the input files of the running trials.

| Part | In force | Replaced |
|---|---|---|
| Motion, mass, momentum, start | 1 to 4, 9; plane strain slice 21 | |
| Pressure | **p = K μ,** K = E/(3(1 − 2ν)) = 77.8 GPa, μ = ρ/ρ₀ − 1, straight line, no heating by compression (`sigeps44.F`) | 5 |
| Strength | 6 with **24** (rate) and **29, H1** (heat 28); update 30 | 7, 8, 25, 31 |
| Contact | **10a** with B = K = 77.8 GPa, factor 3; no friction (11) | 10 |
| Bond | forms and grows by **39,** pulls and slides by **34** with the zero point of **41;** ends growing by **40;** energy 35 | 12, 12a (the points and their areas stay), 19, 32, 33 with constant φ, 37, 38 |
| Discretisation | 14, spring α 5 | |

**The straight pressure line costs little:** against eq. 5 (without its heat term) it is within 2 % up to 6 GPa (μ 0.08); the plane impact pressure at 600 m/s is about 4.3 GPa.

## 1. Governing equations

Two bodies, particle Ω_p and substrate Ω_s, Lagrangian (reference coordinates X), SI units.

| # | Equation | Status |
|---|---|---|
| 1 | x = φ(X, t), F = ∂x/∂X, J = det F, L = Ḟ F⁻¹, d = sym L | textbook (continuum mechanics) |
| 2 | Mass: ρ J = ρ₀ | textbook |
| 3 | Momentum: ρ₀ ẍ = ∇_X · P, P = J σ F⁻ᵀ (TLSPH discretises this form; collocated SPH the spatial form ρ ẍ = ∇·σ) | **verified** §35: TLSPH force sum f_i = Σ_j V⁰_i V⁰_j (Q_i + Q_j)∇W_ij, Q = P K⁻¹, work-conjugate to its F operator (`tl_mod.F90:896`) |
| 4 | σ = −p I + s | textbook |
| 5 | Mie–Grüneisen, two branches. Compression (μ > 0): p = ρ₀C₀²μ[1 + (1 − γ₀/2)μ − (a/2)μ²]/[1 − (S − 1)μ]² + (γ₀ + aμ)E = p_H(μ) + Γρ(e − e_H(μ)); expansion (μ ≤ 0): p = ρ₀C₀²μ + (γ₀ + aμ)E. E = ρ₀e per reference volume; for this card a = 0 is replaced by a = γ₀, so **Γ = γ₀ exactly**; no tension cut-off (PMIN −10³⁰). P-HG-Al: C₀ 5305.5 m/s, S 1.339, γ₀ 2.17 | **verified** §35 (`gruneisen.F:81, 140–149`; `hm_read_eos_gruneisen.F:100`) |
| 6 | J2 plasticity: f = σ_vm − σ_y ≤ 0, ε̇_p ≥ 0, ε̇_p f = 0; ṡ = 2G(d′ − (3/2) ε̇_p s/σ_vm) in the **Jaumann** rate; one-step radial return with linearised hardening | **verified** §35 (`srota3.F:80–91`, `m4law.F:105–110, 201–214`) |
| 7 | Johnson–Cook (LAW4): σ_y = (A + B ε_pⁿ) · CE · CT, CE = 1 + C ln(ε̇/ε̇₀) for ε̇ > ε̇₀ (else 1), **ε̇ = max \|d_ij\| of the total strain rate in global axes** (not ε̇_p, not frame-invariant, no cap); CT = 1 − T*ᵐ, T* = max(0, (T − T_r)/(T_m − T_r)); σ_y = 0 and s = 0 for T ≥ T_m. P-HG-Al: A 148.4 MPa, B 345.5 MPa, n 0.183, C 0.001, m 0.895, ε̇₀ 1 s⁻¹, T_r 293 K, T_m 933 K | **verified**: parameters §8.3; form §35 (`m4law.F:114–152`), §33/§34. At 10⁸ s⁻¹ CE = 1.018, so §2(b) is not materially affected |
| 8 | Temperature without `/HEAT/MAT`: ρ c_p Ṫ = σ_y ε̇_p (β = 1) + compression heating (Grüneisen, while μ > 0) [+ bulk-viscosity work on quads only] | **verified**: §2.1 (plastic part to 0.4 %), §32–§34 (quads include q; TLSPH does not) |
| 9 | Initial conditions: particle velocity −V e_z, T = T_r everywhere, substrate at rest; quarter symmetry | verified (§25, §26 decks) |
| 10 | **Pair contact (until §55; since §56 the host uses eq. 10a).** Contact on Γ_c(t): g ≥ 0, t_n ≤ 0, g t_n = 0, as a penalty: f_n = max(0, k(−g) − c v_n), g = r − d_c s_ij, k = stfac s_ij B_ij, c = 2ζ√(k m*), ζ 0.05; **B = ρ₀C₀² = 76.0 GPa** (from the EOS card) | **verified** §35 (`hvi_contact.F90:55–95`) |
| 10a | **Facet contact (current, `contact.mode = facet`).** Skin vertices x_v = Σ_k w_k x_k (affine, on the physical surface). For each pair of facing facets (n_a·n_b < −0.5) the exact overlap polygon is integrated: traction p = k_p⟨−g⟩ along n_a, g the projected distance, k_p = stfac B_ab / s_ab [Pa/m], B_ab the harmonic mean of ρ₀C₀², s_ab the mean spacing. **No damping, no friction.** As s → 0 the penalty stiffens like 1/s | **read in source 2026-12-23** (`hvi_facet.F90` at e78eb43c1, l. 213–216, 291–316); coupons §56 |
| 11 | Bond off: t_t = 0 (frictionless) | **verified** §35 |
| 12 | Bond on (cs12). Active where g < 0, t ≥ t_on, Y_ij > Y′, p_n,ij > p_E and σ_flow,ij > 0 (pair minima; Y per particle area-weighted over its skin facets; p_n from the previous pass); f_B = (Y − Y′)/(1 − Y′) running maximum; σ_B = f_B σ_flow(T) refreshed while D = 0, frozen from damage onset, and frozen at its last positive value once σ_flow = 0 (T ≥ T_m). Bilinear, one damage variable: δ = √(g² + \|δ_t\|²), d₀ = σ_B s²/k, G_c = ½ σ_B δ_c per area s² (exact if δ_c > d₀). **Cohesive traction only while g > 0: a bonded pair in compression carries no shear; δ_t accumulates while bonded and counts once it reopens.** A bonded pair leaving the candidate list counts as broken. **Option `bond.stick`** (§37, engine `0153cae04`): while g ≤ 0 a bonded pair carries (1 − D)k δ_t,el capped at τ_B s², τ_B = σ_B/√3; slip beyond the cap is plastic (s_pl, W_s), not opening | **verified** §35, §37 (`hvi_bond.F90:97–206`, `hvi_contact.F90:269–280`) |
| 12a | **Bond points (current, `bond.rule = point`).** 4^m fixed points per substrate facet (m = 2: 16), each with reference area A_f0/4^m. A point bonds once, when it lies inside the overlap polygon, g < 0 and the conditions of eq. 12 hold; then eq. 12's bilinear law **per area** (K₀ = k_p, d₀ = σ_B/k_p). A failed point never re-bonds | **verified** §58 (coupons); source as eq. 10a |
| 13 | Outputs: e = v_z,cm(t_end)/V; v_cr = inf{V : the particle stays bonded} | verified (CS-22 definition; vcr_lipit.csv) |
| 14 | Discretisation: M ẍ = f_int(x; s) + f_hg + f_visc + f_c + f_b, with corrected gradients (K⁻¹∇W), F from displacements, L at mid-step; **f_hg ("the spring")**, force on i from j: −½ α V⁰_i V⁰_j (W_ij/X_ij²)(E δ_i + E δ_j) r̂ with r̂ from i to j, δ_i = (F_i X_ij − x_ij)·r̂; it is zero for any uniform F, so also for a rigid rotation; E stays Young's modulus in plastic flow (α 5). **f_visc**: LAMMPS pair viscosity, linear term q1 0.1 (q2 0), relative speed capped at 0.01 c₀, ∝ h. Consistency as s → 0 is not shown by the source; only linear completeness is checked | **verified** §35 (`tl_mod.F90:264–925`); spring and viscosity written out from source 2026-12-23 (e78eb43c1, l. 991–1012) |

## 2. What the equations show

**(a) No length below R.** Parameters and units (from `formalism_check.py`): R, s [m]; V, C₀ [m/s]; ρ₀ [kg/m³];
G, K, A, B [Pa]; S, γ₀, n, m, C [–]; ε̇₀ [1/s]; T_r, T_m [K]; c_p [J/(kg K)]; and κ [m²/s] only with conduction.
The only lengths are R and s (V/ε̇₀ = 600 m is no small-scale length); with conduction also √(κ t). So a local edge
field has the form q(r/R, tV/R; s/R, Π_material). A band that localises can only take its width from s.
**Verified** by the parameter list.

**(b) Thermal softening makes the band, and early.** Along an adiabat (eq. 8, plastic part only),
h_eff = ∂σ_y/∂ε_p + (∂σ_y/∂T)(σ_y/ρc_p), with ∂σ_y/∂T = −σ₀ m T*^(m−1)/(T_m − T_r). (Corrected from the chat:
the thermal term carries σ₀, not σ_y, in its first factor.) Evaluated for P-HG-Al at ε̇ = 10⁸ s⁻¹ (`formalism_check.py`):

| ε_p | 0.1 | 0.2 | 0.3 | 0.5 | 1.0 | 2.0 |
|---|---|---|---|---|---|---|
| T [K] | 307 | 323 | 339 | 371 | 449 | 582 |
| σ_y [MPa] | 370 | 387 | 393 | 391 | 361 | 281 |
| h_eff [MPa] | 287 | 97 | 26 | −34 | −75 | −78 |

**h_eff ≤ 0 from ε_p ≈ 0.37** (at 10⁶ s⁻¹ as well), after a temperature rise of only about 50 K. Because m < 1 the
thermal slope is steep even near T_r. Beyond that the adiabatic stress–strain curve falls and the rate problem loses
ellipticity (the "elliptic problem" of Ge 2026). The compression heating of eq. 8 adds heat, so in the solver the
onset can only come earlier. The §32 rows reach ε_p ≈ 0.3 at 0.75 a by t/t_p ≈ 0.011, so the §25 window is past the
onset for most of its length. JC's rate term (C = 0.001) gives far too little viscous regularisation to set a width.
With a length ℓ in eq. 7 (ε̄ − ℓ²∇²ε̄ = ε_p), the band width becomes about ℓ and fields read
q(…; ℓ/R, s/ℓ): convergent as s/ℓ → 0 but dependent on ℓ/R.

**(c) The bond boundary is a crack tip.** *(With today's bond numbers the tearing zone is as large as the particle, section 8(s).)* Where bonded meets unbonded, the boundary of the bonded patch is the tip
of an interface crack. For a power-law hardening material (σ ∝ ε_pⁿ, N = 1/n) the near-tip fields are HRR-type:
σ ∼ r^(−1/(N+1)), ε ∼ r^(−N/(N+1)) (textbook: Hutchinson 1968; Rice & Rosengren 1968; not re-derived; interface and
dynamic corrections ignored). For n = 0.183: **σ ∼ r^(−0.155), ε ∼ r^(−0.845)**. (Corrected from the chat, where the
strain exponent was given as −n/(n+1).) So point and edge values near the bond boundary grow under refinement even
with a length scale, unless that scale also regularises the tip. A pointwise threshold such as Y > Y′, p_n > p_E
evaluated there is mesh-dependent by construction; an energy quantity (G_c) is the kind that stays finite at a
crack tip. This fits §25–§27 and Tang's measured gradient of about 50 MPa/µm (data/tang2024_reading.md).

**(d) Integrals can converge while points do not.** The energy dissipated in a band per unit area is about
σ_y × slip, independent of its width, so whole-body quantities (e, energy, a(t)) can converge while local ones do
not: a(t) converges, Y − 1 does not (§25, §27). [Pair contact, superseded by section 6(m):] e(off) still drifts 14 % from R/16 to R/32 (§30), so the TLSPH
meshes are not in that regime yet, or the slip itself is unresolved. (Reasoning, not a theorem.)

**(e) Identifiability.** Unknown bond parameters: Y′, p_E and δ_c (or G_c), plus ℓ if added: at least 3–4. Data: one
v_cr per material and condition. With fewer independent observations than parameters a fitted law predicts nothing.
Tang's strength-versus-radius profile adds a function of r per impact. (Counting argument.)

**(f) The bond is weakest where it forms.** *(Section 8: the strength is no longer frozen, and nothing melts at 600 and 800 m/s with today's law, §83.)* Eq. 12 sets σ_B ∝ σ_y(T), and eq. 7 sets σ_y → 0 as T → T_m. The 2D edge
exceeds T_m in the §25 window (§33). So the law makes bonds weakest at the hot jetting edge, where the clean, hot
metal is thought to bond. Qualifier (§35): below T_m an existing bond weakens with σ_flow; at T ≥ T_m σ_B is frozen at its last positive value
and no new bond can form there. That is a modelling choice in cs12, not physics, and worth questioning before any
further bond-law work.

**(g) Bonded pairs do not stick under compression** (§35, eq. 12). *(No longer so: eq. 34.)* A bonded pair carries cohesive traction only while
it is open (g > 0). Under contact pressure it transmits no shear, and its tangential opening δ_t keeps accumulating.
When it reopens, δ = √(g² + |δ_t|²) includes the whole slip. During jetting the interface slides by up to microns
while compressed, so a bond formed in compression may reopen with δ ≫ δ_c and fail at once, for any δ_c below the
slip. **Modeller's reading, not tested:** this may explain §30's "every bond fails on rebound" better than the
brittle placeholder alone, and it may cap CS-22b's larger δ_c values. **Evidence (§36, slip check, mixed):**
pure opening is rare at tearing (3 %); slip ≥ δ_c before tearing for 57 % of torn particles (82 % at 3×); at 30× R/16
bonds tear at slip ≈ δ_c and held bonds slide less (per-particle proxy, includes pre-activation slip). **Energy side (§37):** under the old law a
reopening pair books its full G_c·A without work input, because the free slip enters δ; with `bond.stick` the
balance closes. A real bonded interface sticks; this is a second
modelling choice in cs12 to question, next to (f).

*Not the same as adiabatic shear instability* (added 2026-11-22 after Peter's question; modeller's reading):
- **ASI** is localisation **inside the material**: the displacement stays continuous, and plastic shear concentrates
  in a thin band next to the interface, driven by thermal softening (§2(b), h_eff < 0).
- **Interface slip** is a **jump** in tangential displacement across the contact surface: the two bodies slide past
  each other. In the model it is possible because the contact is frictionless and a bonded pair carries no shear
  while compressed.
- Physically, at GPa contact pressure with friction and adhesion, the tangential motion near the interface is thought
  to be carried largely by ASI in the material. In the model, part of it can go into slip instead. Then slip
  accumulates in δ_t and can break bonds on reopening, and shear that would load the material band is relieved at the
  surface, so the model may under-represent or misplace the ASI. How the tangential motion splits between slip and
  band shear is not measured.

**Correction to (c), 2026-12-22:** a pointwise threshold is *not* mesh-dependent by construction. If the driver converges
in the mean and does not sit at the threshold over a finite area, the bonded area converges, even with an integrable
singular edge (lemma and proof: [bond-proof-question-2026-12-22.md](bond-proof-question-2026-12-22.md) section 2).

**Addition to (b), 2026-12-22:** linear stability of simple shear (`scripts/bond_scale_check.py`): JC's rate term bounds the
growth but leaves it strong down to tens of nm; conduction (k = 237 W/(m K)) cuts it to about 0.06 per ns; with softening
off nothing grows at any wavelength. This is about the equations: section 5(i) stands, localisation is not the main driver
of our drift.

## 3. Check output (`uv run python scripts/formalism_check.py`, 2026-11-22)

- h_eff symbolic form as in (b); adiabat table as above; onset ε_p 0.367 (10⁶ s⁻¹), 0.365 (10⁸ s⁻¹).
- Parameter list as in (a).
- HRR: N = 5.464, σ ∼ r^−0.155, ε ∼ r^−0.845.
- Kinematics (added 2026-12-02): u(r) − V√(R² − r²)/r = 0 and a_c − RV/√(V² + c²) = 0 (sympy).

## 4. Source check (WSL A task 2026-11-22-a): done, §35 (2026-11-22)

All "source, WSL A" statuses are now set from §35. Corrections taken over: eq. 5 (two branches, Γ = γ₀ exactly, no
tension cut-off), eq. 7 (ε̇ = max |d_ij|), eq. 12 (activation conditions, melt freeze, no traction while g ≤ 0),
eq. 14 (hourglass and viscosity terms).

## 5. Update 2026-12-02: kinematics, the ring rule, and what §36–§49 add

Added at Peter's request (chat 2026-12-02, with [problem-condensed-2026-12-02.md](problem-condensed-2026-12-02.md)).
Same status labels; "hunch" marks an equation that is a registered hypothesis, not physics.

| # | Equation | Status |
|---|---|---|
| 15 | Rigid contact kinematics: a(t) = √(2RVt − V²t²); edge speed at contact radius r: u(r) = V √(R² − r²) / r | textbook (geometry); u(r) **checked** symbolically (`formalism_check.py`, `kinematics()`); a(t) converges on quads and TLSPH during penetration (switch-check; §45 Q1 drifts late) |
| 16 | Switch radius (u = c): a_c,rigid = R V / √(V² + c²) = R sin β_c. Fitted a(t) = A t′^p on quads gives a_c = 1.14 a_c,rigid (Al, 600 m/s, R/256: 1.285 µm) | rigid form: textbook, **checked** symbolically (`kinematics()`); fitted value **verified** (switch-check, converged, margins 2.35 % / 2.88 %) |
| 17 | Ring rule (CS-20c): r_in = k R sin β_c, k = 2.72 (6 particles, 3 laboratories; ex-ex-post) | **hunch**, untested |
| 18 | Stretch of surface material: r_f = φ_r(r₀) at a late time; λ = φ_r(a_c)/a_c, so k = (a_c / a_c,rigid) λ if the unbonded centre is the material inside a_c | definition (stretch check); **λ does not converge** on the particle side (§49) |
| 19 | Sticking bond (`bond.stick`): while g ≤ 0, (1 − D) k δ_t,el capped at τ_B s², τ_B = σ_B/√3; plastic slip beyond | **verified** §37 (already in eq. 12) |
| 20 | Rebound energy balance (reasoning, not solver output): ½ m V² (e_off² − e_on²) ≈ W_bond + ΔW_plastic; with ΔW_plastic small, the bond work per bonded area ≈ G_c | reasoning; basis of CS-22's dR; §6 L1 of the condensed note |

**(h) Pole and edge are both singular places.** The particle's pole carries the largest surface stretch (§26,
A/A₀ ≈ 3.6 in Ti-6Al-4V) and the stretch at a_c grows with refinement (§49: 1.317 / 1.475 / 1.662). ~~The substrate
side, which is not compressed into a point, nearly converges.~~ **Wrong for the outward displacement (section 6(m)):** there the
substrate surface is the side that drifts. So (a)–(c) apply not only at the moving edge but also
at the particle's pole late in the impact. (Reading, not a theorem.)

**(i) Thermal localisation is not the main driver of the drift** (§48: softening off removes at most about a fifth).
So (b)'s band, and a length ℓ that would set its width, do not explain the non-convergence; the ℓ path is closed
(DECISIONS 2026-12-02). ~~The remaining suspects are the surface-layer deficit (§17, §22) and numerical work (§46).~~ Both were
followed up; see section 6(n).

**(j) Identifiability, recounted.** Unknown: Y′, p_E, δ_c (G_c) in eq. 12; k in eq. 17. If eq. 17 holds, it replaces
Y′ and p_E by one geometric condition (bond only for r > r_in), leaving δ_c and k. Each needs its own observable: k
from whole-interface ring maps (or a measured stretch), G_c from an energy observable such as eq. 20 measured as a
rebound drop near v_cr. One v_cr per material fixes neither alone.

**(k) Partner-aware forms tried in closed form.** CS-24 (substrate effusivity) refuted post hoc; CS-25 (per-face
compression, μ_i = p/B_i with acoustic pressure p = V Z_p Z_s/(Z_p + Z_s)) is symmetric under swapping particle and
substrate, and the measured pairs are not (0.71, 0.76). Any partner-aware law must break that symmetry.

## 6. Update 2026-12-23: what §50–§78 change

Added at Peter's request ("see if it's still up to date"). Checked against the source at e78eb43c1 and the committed rows. The
engine of §78 (6661b34ac) has more weight slots; its source is not in this checkout, so that statement rests on WSL A's report.

| # | Equation | Status |
|---|---|---|
| 21 | Thin slice (§78): plane strain, u_y = 0; cylinder on a block, symmetry plane x = 0; eq. 1–8 and 10a otherwise unchanged. Rigid kinematics eq. 15 hold for the cylinder too | set-up: thin-slice-check spec; geometry textbook |
| 22 | Surface-flow measure: u(b) = area mean of u_x (slice) or u_r (sphere) of the substrate surface per bin of the reference coordinate, at t_rb; ε(a, b) = Σ\|u_a − u_b\| / Σ\|u_b\|, b the finer mesh or the quads | definition (thin-slice-check spec, T4) |
| 23 | **Missing in eq. 7:** resistance that rises steeply above about 10⁴–10⁵ s⁻¹ (dislocation drag). Form in the literature: σ_d = B_d ε̇/(ρ_m b²), B_d drag coefficient, ρ_m mobile dislocation density. Not in our card, no value for our case | form: Dowding & Schuh, arXiv 2503.02000, eq. 3 (preprint); *implemented later the same day as a linear rate term on the 2D quads only, section 7* |

**(l) The rate term is the weakest part of the material model.** C = 0.001 gives +1.8 % at 6·10⁷ s⁻¹; measured hardness of pure aluminium
rises several-fold from quasi-static to 10⁷ s⁻¹ (scout/bond-triage-2026-12-22.md section 10). The strength *level* is plausible all the same.
Eq. 8 has no conduction either.

**(m) Which quantities settle, today's host.**
- e(off) with the facet contact is 0.0766 / 0.0639 / 0.0692 (R/8 / R/16 / R/32, §57): not converged, and no longer monotone.
- The particle side of the surface moves by at most 0.03 R per refinement, the **substrate side by about 0.1 R** (§61).
- On the slice at 600 m/s the spring acts on the surface layer only. α 5 against 1.25 on R/64, softening off: 9.7 % at 0.032 R depth, 2.2 % at
  0.15 R, 1–2 % below (`scripts/surface_layer_check.py fixed`).
- The change from R/32 to R/64 is 6–9 % near the surface (outwards) and 2–7 % at 0.15–0.4 R (mostly inwards); with softening on 8–12 % and
  1–10 %. The change passes through zero
  near 0.15–0.2 R, so a small value there is **not** proof of convergence.

**(n) Suspects since section 5(i).**

| Suspect | Outcome |
|---|---|
| surface-layer treatment | three variants only shift the flow (§68, §71, §76) |
| artificial viscosity | about a tenth of the spring's effect (§70) |
| the spring | sets the flow at R/8–R/32 (u follows α·s, §64, §77), **but** not at R/32–R/64 (C 0.47 / 0.67), and weakening it moves away from the quads at 200 m/s (§78) |
| the problem itself (eq. 11, frictionless edge; eq. 7, no rate resistance) | **open.** The spring-free quads also stop converging between 200 and 300 m/s (0.038, 0.110) and R/128 collapses at 400 (§78). *Update §79:* eq. 11's frictionless edge is not it (sticking does not settle either); a linear rate term removes the mesh dependence at 300 and 400 m/s but also most of the flow |

**(o) Dimensional reading (a) with the numerics.** The full list also contains α, q1, stfac and the slice's layer count. Eq. 14 suggests α·s/R as
the leading group; §78 shows that s/R acts on its own as well.

## 7. Rate resistance (2026-12-23): the laws, and what they change

Added at Peter's request ("if it prevails it will be important"). **Status: a hypothesis about the metal.** It is built on the 2D quads (LAW44, fork
`cs24-fric2d`) and, since §82, runs on particles (fork `cs30-law44sph`). Numbers: `scripts/rate_formalism_check.py`.

**In plain words:** the faster a spot deforms, the stronger it gets. That acts like a very thick fluid inside the metal and forces the motion to spread. With today's law nothing does.

Notation: S₀ = k (A + B ε_pⁿ), k = 0.857; ε̇_p von Mises plastic rate; D = 10⁷ s⁻¹; ε̇_c = 3·10⁷ s⁻¹; T* and T_m as eq. 7.

| # | Equation | Status |
|---|---|---|
| 24 | **Law L, growing** (replaces eq. 7 there): σ_y = S₀ (1 + ε̇_p/D) | **verified** in the solver: one element −0.14 % at most, column −0.24 % (§79.15) |
| 25 | **Law C, capped:** σ_y = S₀ (1 + min(ε̇_p, ε̇_c)/D) | **verified** in the solver (§80.3) |
| 26 | Eq. 24 as a viscosity: σ_y = S₀ + 3η ε̇_p, η = S₀/(3D), in shear τ = S₀/√3 + η γ̇_p. At ε_p = 0.3: S₀ 365 MPa, **η = 12 Pa s** | derived from eq. 24 |
| 27 | Relation to eq. 23: the same linear form, with S₀/D in the place of B_d/(ρ_m b²). In eq. 24 the drag grows with S₀, in eq. 23 it falls with the dislocation density | comparison of forms; B_d and ρ_m not evaluated |
| 28 | **Heat:** ρ c_p Ṫ = σ_y ε̇_p (no compression heating, unlike eq. 8); CT = 1 − T*ᵐ; σ_y = 0 for T ≥ T_m | **verified** in the solver: temperature rise within 0.11 % on one element, 0.05 % in the column (§81.3) |
| 29 | **H1:** σ_y = S₀ CT (1 + ε̇_p/D). **H2:** σ_y = S₀ (CT + ε̇_p/D) | **verified** in the solver: stress within 0.10 % on one element, 0.35 % in the column (§81.3) |
| 30 | Stress update, implicit: σ_tr − 3G Δε_p = (S + H Δε_p)(1 + Δε_p/(D Δt)), S and its slope H at the start of the step, positive root. C: if Δε_p > ε̇_c Δt, solve again with the constant factor 1 + ε̇_c/D | **read in source** (`sigeps44.F`, e3cc7d106, 883c8943a) |
| 31 | The smoothed version (rate low-pass filtered with time t_f) is unstable for S/(3 D t_f G) above about 2, whatever the time step. **Do not use** | 1D test and solver (K6, §79.15) |

**(p) Reading (a) changes: the problem now has a length of its own.** D brings in a time, 1/D = 0.1 µs, and with it V/D = 60 µm and η/(ρV) = 7.5 µm at 600 m/s. New groups: **V/(D R) = 6** and
η/(ρ V R) = 0.75. Both lengths are of the order of the particle, so L smooths everything; that is why its pass is weak evidence (§80.9). A consequence for later: with L the result no
longer scales with the particle size alone (V/(D R) contains R).

**(q) Why L settles and C does not.** For a small disturbance of short wavelength in simple shear, without conduction (limit k → ∞ of the cubic in `bond_scale_check.py`):

λ = −(a + b τ₀/(ρ c_p))/η, with a = ∂τ/∂γ_p (hardening), b = ∂τ/∂T ≤ 0, η = ∂τ/∂γ̇_p.

- **The sign** is that of hardening against heat softening (h_eff of reading (b)). **The speed** is set by η.
- L without heat: a > 0, b = 0: every disturbance decays. Above the cap of C, η = 0: nothing damps steep differences, as in today's model without softening.
- The growth does not depend on the wavelength. So **without conduction there is no smallest width:** if λ > 0, a disturbance grows in the thinnest layer the mesh offers, only more slowly.

| Growth λ per ns at ε_p 0.1 / 0.3 / 0.5 | 3·10⁷ s⁻¹ | 10⁸ s⁻¹ |
|---|---|---|
| H1, heat weakens everything | −0.005 / +0.024 / +0.030 | **+0.15 / +0.23 / +0.26** |
| H2, heat spares the rate part | −0.034 / −0.006 / −0.0002 | −0.10 / −0.02 / (above T_m) |
| today's law (eq. 7) at 6·10⁷ s⁻¹, ε_p 0.5 / 1 / 2 | 5.2 / 12.7 / 17.1 (bond note, section 4) | |

- **H1 slows the instability by a factor of 20 or more but does not remove it;** H2 removes it up to melting. The impact spends only a few ns at high rates, so H1 is not decided by this. The impact runs decided it: H1 settles at 600 and 800 m/s (§81).
- **Limits:** linear, simple shear, homogeneous start, no elasticity, no contact edge. The closed form agrees with the cubic at 10 nm wavelength to three digits where λ > 0.

**(r) What is known and what is not.**

| Question | State |
|---|---|
| Does the edge flow settle with L? | yes on quads at 600 and 800 m/s, no heat, confirmed on R/256 (§80) |
| With C? | no: ε₂ 0.021 without decrease at 600, breaks at 800 m/s (§80) |
| Is L true up to 1.4·10⁸ s⁻¹, the largest rate it produces? | **open**; data end near 3·10⁷ s⁻¹ (section 10 of the triage) |
| Does it survive heat? | yes on quads at 600 and 800 m/s, H1 and H2, confirmed on R/256; largest temperature 733 K, nothing melts (§81). Not shown at speeds where metal melts |
| In the particle code? | yes on the thin slice with L, no heat: settles at 600 and 800 m/s within 1.7 % of the quads on R/64, three meshes (§82). With heat (H1): yes, within 2.3 % (§83); the outermost particle layer gets too hot. Sphere: **open**; §84 at 600 m/s "spring open" by 0.0004, gap falls to 0.15 on R/32, then "spring decides" (§84.12); spring effect on R/32 0.011, u 14–15 % off, not shown to arrive. A bond on the slice under this law (whatever touches bonds): forms and holds alike on R/32 and R/64 (steps 0.000 and 0.025, §85); the strength at which it lets go settles (opening-only damage: 0.791 / 0.585 / 0.538 of the flow stress, last step 0.085, §86); **the course of tearing does not** (11 ns between R/32 and R/64); the rule for the place: see (t) and (v) |
| Which places bond? | **open,** see (t) and (v) |
| For a sphere, with a bond? | built. Sharp limit of 10 %: "spring open" on R/16, the spring moves the patch by 0.505 (§89); R/32 not run. Gradual strength on the sphere: not run in a check |

## 8. The bond today (2026-12-28): law, and which places bond

Added at Peter's request ("Is our formalism markdown up to date?"). It was not: the results were entered, the bond equations were not.

**In plain words:** a spot on the block's surface bonds to the spot of the particle it touches. Pulling it apart uses the bond up; sliding shears the metal but does not harm the bond.

Per bond point (eq. 12a) and per area. n = normal of the **particle's** facet the point has met (corrected 2026-12-30, the note said the block's; body 1 is the particle in all decks, the points sit on the block), d = vector between the two bonded spots, g = d·n, d_t = tangential part, k = k_p of eq. 10a, δ_c = opening at which the bond is gone.

| # | Equation | Status |
|---|---|---|
| 32 | **Forms** once, when g ≤ 0.2 s. In §85 and §86 no other condition ("whatever touches, bonds"); Y′ and p_E of eq. 12 are switched off | set-up of §85, §86 (`bond.gap_tol`) |
| 33 | **Strength:** σ_B = φ × current flow stress (eq. 29, smaller of the two sides), followed all the time, 0 < φ ≤ 1 | **read in source** (`hvi_facet.F90` at 970e6adce, `patches_cs32`); coupon C3 |
| 34 | **Opening:** g_n = g − g_b, g_b = smallest max(0, g) since bonding; κ = largest g_n so far; d₀ = σ_B/k. **Share left** S = 1 for κ ≤ d₀, else (δ_c − κ)/(δ_c − d₀). **Pull** along n: k g_n for κ ≤ d₀, else S σ_B g_n/κ. **Shear,** pressed or open: elastic with k up to **S σ_B/√3,** then it slides at that stress. Shear never changes κ. κ ≥ δ_c: torn for good | **read in source** (as eq. 33); coupons C2, C4 (within 0.4 %) |
| 35 | **Work to tear:** G_c = ½ σ_B δ_c per area at constant strength; the sliding work is booked apart | area under eq. 34; coupons C2 to C4 (0.9997) |
| 36 | **Limit:** φ* = the φ at which half of the strength is left at the end (share Σ`left`/Σ`form` = 0.5) | definition (bond-limit-check spec, section 2) |
| 37 | **Candidate S, stretch:** a point bonds once Y = 1 − A₀/A exceeds Y′ on **both** surfaces, then with full strength (not with f_B of eq. 12) | read by WSL A's rungs D2, D4, D5; **settles at Y′ 0.091** (§87), fragile, see (t) |
| 38 | **Candidate W, sliding:** a point bonds once w = ∫ \|v_t\| dt, taken while g ≤ 0.2 s, exceeds w′ | rung D3; **open at w′ 0.72 µm** (§87) |

§85 differs from eq. 34: the opening counted from the gap at bonding, and sliding while open used the bond up as well.

**(s) Fracture energy: included, but strength matters more.** Eq. 35 is the fracture energy. Whether energy or strength decides depends on the length of the zone in which the bond gives way (textbook form: Hillerborg, Dugdale-Barenblatt; not re-derived):

ℓ_z ≈ E′ G_c/σ_B² = E′ δ_c/(2 σ_B).

With E′ about 77 GPa, δ_c 63 nm: **9 µm** at 285 MPa (φ = 1) and **16 µm** at 153 MPa (φ* on R/64). The particle's radius is 10 µm. So the zone is as large as the bond, and the methods for a sharp crack (J-integral, energy release rate at the tip) do not apply.
- It fits §86: with four times the energy (δ_c 250 nm) the limit falls to 0.44–0.85 of its value, not to 0.25.
- It also means that the zone is well resolved (50 to 100 spacings on R/64). The singular fields of (c) are cut off at ℓ_z.
- With a much smaller δ_c or a much larger σ_B this changes.

**Energy as the trigger for bonding** (a moving edge as a crack tip) is a different idea. Its input, the energy that reaches the interface layer, did not settle in the block (§45, old strength law).

**(t) What decides the place.** In the trials on R/16:
- Eq. 37 bonds the **middle,** where the stretch is largest. Same as §26.
- Eq. 38 bonds a **ring:** by symmetry w = 0 on the axis, so for any w′ > 0 the middle stays free.
- **Both inputs settle better than before, but less well than u.** Unbonded slice, H1, 600 m/s, step R/32 to R/64: stretch 0.082, slip 0.069 (§83.6). With the old law neither settled (§27, §49, §61). That slip is a displacement at the end of the impact, not the path w.
- **Added the same day: eq. 38 needs an unknown.** w depends on the resistance to sliding before bonding, which is zero here. With half or all of the metal's shear strength as resistance, w falls with every finer mesh (bond place check, section 8). Eq. 37 has no such input and is the main case of that check.
- **Judged (§87, 2026-12-28):** eq. 37 at Y′ 0.091 "place settles" (last step 0.064, holds alike), eq. 38 at w′ 0.72 µm "place open" (0.1035).
- **Why a sharp limit is fragile here.** The edge x_e solves Y(x_e) = Y′, so δx_e ≈ δY/|dY/dx|. Beside the edge dY/dx is almost zero, so a settled Y does not give a settled x_e. The stretch settles (last step 0.079), the edge only for some Y′. A strength that rises gradually with Y has no such division; estimated from the same runs, not run.
- **Other limits (§88, 2026-12-29):** the place stays at Y′ 0.100 (0.075, not shrinking) and moves at 0.085 (0.129), because Y is flat at 0.084 to 0.091 beside the edge on R/64. A sharp limit is usable only clear of such zones.
- **Then tested:** a strength that grows gradually with Y, see (v). **Still open:** what Y′, Y_f and w′ are, and whether any of these rules is right for real aluminium.

**(u) Identifiability, recounted.** Assumed today: the strength law (k, D), the ramp Y′ to Y_f, full strength = flow stress, δ_c, and the sideways rule of eq. 34. None is measured for our case. Until then, results are statements about the calculation.

### Added 2026-12-30: strength that grows with the stretch

**In plain words:** no border any more. A spot starts to bond at 5 % stretch and has full strength at 15 %.

| # | Equation | Status |
|---|---|---|
| 39 | **Share of full strength:** φ(Y) = (Y − Y′)/(Y_f − Y′), kept within 0 and 1; Y′ = 0.05, Y_f = 0.15; Y = 1 − A₀/A, the smaller of the two surfaces. A point forms once at g ≤ 0.2 s with Y > Y′; its φ is raised to φ(Y) in every step in which it is closed (g_n ≤ σ_B/k) and never falls. σ_B = φ × current flow stress | **read in source** (5777fa897, `phi_y`, `patches_cs32`); rung G3 within 0.0004 (§90) |
| 40 | **Last moment:** after t_off (slice 31.17 ns, sphere 21.08 ns) no point forms and no φ grows | **read in source;** rung G3 |
| 41 | **Zero point of sliding** (left open by eq. 34): the tangential part is d_t = d − g n − t₀, t₀ = c₁ e₁ + c₂ e₂ with e₁, e₂ two edges of the particle's facet. So t₀ turns and stretches with the surface. When the limit S σ_B/√3 is passed, t₀ moves on and c₁, c₂ are set anew | **read in source** (`edge_coef`) |

**(v) What came out.**
- **Place on the slice (§90):** last step 0.106 against a limit of 0.10, the step before 0.280; weak spring on R/64 0.067. "Strength open", by 0.006.
- **Why it is not better than the sharp limit:** δφ = δY/(Y_f − Y′) everywhere, so an error of 0.01 in the stretch costs 0.1 in φ on the whole contact instead of only at an edge. With Y uncertain by δY, no rule on Y can be surer than δY allows.
- **So the stretch itself has to improve.** Much of its error comes from particles in straight rows under a curved surface. Trials with layers that follow the surface: step R/16 to R/32 0.126 instead of 0.280; R/64 running ([particle layout trials](particle-layout-trials-2026-12-30.md)).
- **On the sphere** the particle's own surface is the less stretched one up to 0.9 R (computed from §84), so its layout decides the place there too.
- **Hold: open.** On R/32 20 % of the strength is left at 100 ns (§90), one mesh. The modeller's scratch engine gave 67 to 69 %; it departs from eq. 34 (sideways stiffness fell with the damage) and from eq. 41 (t₀ fixed in space). Mending the first alone gives 63 % at 62 ns against 44 % in WSL A's engine; the second is being tested.
- **Lesson for the note:** eq. 34 stood here since 2026-12-28. A new build is to be compared with section 0 line by line before its first run.

## 9. The assumptions at a glance (2026-12-30)

Added at Peter's request ("list our current necessary model assumptions … and draw them"). None of the physical values is measured for our case.

![The twelve assumptions of the model in three groups: metal, bond, calculation](opencourant/model_assumptions.png)

| # | Assumption | Value today | Where from | State |
|---|---|---|---|---|
| 1 | Base strength | 148.4 + 345.5 ε^0.183 MPa, times 0.857 | aluminium card; the factor matches the rebound time of the old law (§79) | assumed |
| 2 | Rate resistance | × (1 + rate/10⁷ s⁻¹) | assumed; eq. 24 | without it, or with a cap, the edge flow does not settle (§79, §80) |
| 3 | Softening by heat | H1, none left at 933 K; all plastic work becomes heat, no conduction | assumed; eq. 28, 29 | H1 and H2 both settle on the 2D mesh (§81) |
| 4 | Friction before bonding | none | Peter, 2026-12-28 | decided |
| 5 | Where it bonds | from 5 % stretch of the less stretched surface, full at 15 %; only while closed, not after the rebound | assumed | place on the slice almost settled (last step 0.106, limit 0.10, §90) |
| 6 | Bond strength (pull) | share from 5 × the metal's current flow stress | assumed; eq. 33 | upper value about 285 MPa after the impact |
| 7 | Sideways force | limit = strength/√3 × share left; full stiffness also when damaged; sliding never damages | assumed; eq. 34 | **not checked, and the hold depends on it** (trials note, 2026-12-30) |
| 8 | Opening at which it is torn | 63 nm slice, 500 nm sphere | assumed | two values because the sphere's bond tears at 63 nm on R/8 (trial) |
| 9 | Spring between particles | α 5, test 1.25 | numerical | slice R/64 0.067 (§90); **sphere open** (§89) |
| 10 | Contact stiffness | factor 3 | numerical | not varied with a bond |
| 11 | Artificial damping | 0.1 | numerical | about a tenth of the spring's effect (§70, old law) |
| 12 | Particle size and layout | rows; shells in test | numerical | **being tested** (particle layout trials) |
| 13 | Pressure (not in the picture) | straight line, K 77.8 GPa | elastic values of the card | within 2 % of eq. 5 at our pressures, section 0 |

Left out altogether: oxide skin, roughness, other speeds than 600 m/s with this bond. The surface stretch of 5 stands in for the broken oxide.
