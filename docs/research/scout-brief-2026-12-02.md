# Scout brief: new approaches to the single-impact bonding problem (2026-12-02)

For Peter. Two prompts to paste into fresh sessions of other models (Gemini, ChatGPT, a fresh Fable session; see the
chat of 2026-12-02). The content is copied **verbatim** from problem-condensed-2026-12-02.md and
problem-formalism.md at commit c5d8634; only the order, the instructions and a glossary were added. Pass 1 leaves out
what was tried (condensed §4), our own candidates (§6), our conclusion (§7), the "could be fixed by" column of the
free-parameter table, and formalism eq. 20 and §5(j)–(k), so the answers are not anchored on them. Pass 2 hands them over.

**How to use**
1. Paste PASS 1 into a fresh conversation. Wait for the answer.
2. Paste PASS 2 into the same conversation.
3. Save both answers as text, e.g. `docs/research/scout/<model>-2026-12-02.md` (or paste them to the modeller).
   The modeller logs any quoted measured value from a named paper as a B4 exposure before an idea is used, merges
   the ideas against the tried list and brings a short list to Peter.

**Blind check of this brief:** it contains no held-out paper name, DOI or value, and **no author names of
literature sources** (replaced by descriptions, so that no model is prompted to recall a held-out paper by the same
authors). Checked by searching for the held-out lists' first authors and DOIs before committing.

## PASS 1 — paste everything between the two lines below

---

You are asked for **new approaches** to a hard modelling problem. Read the problem description and the equations
below, then propose ideas. We are a small research project (one modeller, simulations on a workstation, published
literature as data; no laboratory of our own).

**Goal.** A model of a single cold-spray particle impact in which *bond or rebound* comes out of the model, so that
the critical velocity v_cr and the ring-shaped bonded zone are outputs, and the result does not depend on the mesh.

**What we want from you: 5–10 ideas**, each in this format:
1. **Idea** (one sentence).
2. **Mechanism** (why it should work, in a few sentences).
3. **Which free parameter or missing piece it fixes** (from section 4 below, or a missing piece you name).
4. **Observable:** what quantity, measured or simulated, decides it; if from the literature, **what kind of paper
   reports it** (method, typical set-up), not specific values.
5. **Kill criterion:** what result would show the idea is wrong.
6. **Your odds** that it works (a probability), and the main risk.

**Constraints:**
- Ideas that need **converged point values at the contact edge** (local pressure, strain, temperature, stretch at
  the edge) are out: section 3 shows those do not converge. Quantities that converge (kinematic, whole-body) are in.
- It must be testable on data that can be obtained: published measurements, or simulations of the kind described.
- **Do not quote measured values (v_cr, bonded radii, rebound coefficients, strengths) from specific named papers.**
  Name kinds of measurements and kinds of papers instead. We keep some papers blind as a test set.
- Do not call an idea "novel"; if you know a published relative, name it.
- Prefer ideas that fix **one** parameter with **one** observable over ideas that add parameters.

**Glossary (our internal labels; the referenced documents are not attached):**
- §n: section n of our solver verification log. CS-nn: our registered hypotheses. Z6: the sound-speed law
  v_cr = α √(B/ρ), α ≈ 0.15 (Hassani-Gangaraj et al. 2018). LIPIT: laser-induced projectile impact test (single
  particles, measured V and rebound).
- Hosts: "quads" = 2D axisymmetric Lagrangian finite elements (OpenCourant); TLSPH = Total Lagrangian SPH (our fork).
  R/8, R/16, R/32 … = particle spacing as a fraction of the particle radius R. t_p = penetration time; D/V = diameter
  over impact speed. P-HG-Al = the aluminium material card (Johnson–Cook + Grüneisen).
- a(t) = contact radius; a_c = radius where the contact edge speed drops to the sound speed (switch radius);
  r_in = radius of the unbonded centre; e = rebound coefficient (rebound speed / impact speed); v_cr = critical
  velocity for bonding; Y = surface stretch (area ratio); p_n = contact pressure.

# Problem description

## 1. The question in one paragraph

A metal microparticle (R ≈ 5–25 µm) hits a substrate at several hundred m/s up to about 1.5 km/s. Above a critical velocity v_cr it stays
bonded; below it rebounds. Bonding starts in a **ring**: the centre of the interface keeps its oxide and stays
unbonded, the ring outside it bonds (published cross-sections, 3D interface maps and bond-strength profiles; synthesis §1). We want a model in
which **bond or rebound comes out of the simulation**, so that v_cr and the ring are outputs, not inputs, and both
converge under mesh refinement. Two levels:
- **R1, closed form:** v_cr from material properties (Z6 and the CS hunches).
- **R2, in the solver:** a contact that bonds where the physics allows and then holds or breaks.

## 2. The model as it stands

| Part | What it is | Status |
|---|---|---|
| Bodies | Lagrangian continuum, Johnson–Cook plasticity (LAW4), Mie–Grüneisen EOS, adiabatic heating (formalism eq. 1–8) | verified against the source (§35) |
| Hosts | 2D axisymmetric quads (Isolid 17) to R/256; TLSPH (fork `sph-hvi-contact`) to R/32, 3D quarter model | quads fail at the jet root at about 0.034 t_p (§25); TLSPH runs to 2 D/V (§30) |
| Contact | penalty, repulsive only, **frictionless**, B = ρ₀C₀² (eq. 10–11) | verified (§35) |
| Bond law | cs12: bonds where g < 0, Y > Y′, p_n > p_E; cohesive, one damage variable, δ_c (G_c); option `bond.stick` (eq. 12) | **Y′, p_E, δ_c are placeholders** |
| Closed form v_cr | Z6: v_cr = α √(B/ρ), α = 0.15 | holds for pure metals (S1 0.171 vs 0.418 baseline; synthesis §1) |
| Closed form ring | CS-20c: r_in = k R sin β_c, sin β_c = V/√(V² + c²), k = 2.72 | registered, ex-ex-post, **untested** |
| Kinematics | contact radius a(t) and its switch radius a_c (edge speed = C₀) | **the only converged interface quantities** (switch-check; §45 Q1 shows a late a(t) drifts 2.9 % R/16→R/32) |

**The chain we are trying to close** (stretch-check spec, "Where this sits"): (1) a run without bonding gives the
kinematics; (2) a rule gives where bonding is allowed (the ring); (3) a run with bonding bonds only there and then
holds or breaks, so v_cr follows. Step 1 works for a(t) only. Step 2 has a candidate (CS-20c) with a fitted k.
Step 3 has a working mechanism (cs12) whose three thresholds are not fixed by anything.

## 3. What converges and what does not

| Quantity | Host | Converges? | Where |
|---|---|---|---|
| Hertz, elastic rebound, plateau stresses | quads, TLSPH | yes (≈1 %) | §3–§6, §22 |
| a(t) during penetration; switch radius a_c (fitted) | quads | yes (a_c 2.35 % / 2.88 %, thin margins) | switch-check |
| Raw edge speed da/dt | quads | no (0/7, 0/6) | driver-check §6.1 |
| Edge pressure, stretch Y − 1, plastic strain, temperature at the edge | quads | no; mesh fails earlier when refined | §8, §25, §32–§33 |
| Outer drivers (annulus plastic work, slip history, ring-averaged stretch) | quads | no | §27 |
| Paired differences of those drivers | quads | no (0–0.33 usable) | §28 (CS-21) |
| Rebound e(off) | TLSPH | no (0.094 / 0.065 / 0.057) | §30 |
| Rebound difference dR from bonding | TLSPH | no at any δ_c with sticking bonds | §39 (CS-23) |
| Interface-layer energies | TLSPH | no (substrate ΔE(2.5 µm) 4.9 / 7.6 / 10.1·10⁻⁸ J) | §45 |
| Surface stretch at a_c (particle side) | TLSPH | no (λ 1.317 / 1.475 / 1.662) | §49 |
| Surface stretch at a_c (substrate side) | TLSPH | borderline (meets the rule at 3 a_c, not at 4 a_c) | §49, reported only |

**Pattern:** whole-body and early kinematic quantities converge; anything evaluated **at or near the contact edge, or
near the particle's pole late in the impact**, does not. Formalism §2 gives the reasons: no length scale below R
(a), adiabatic softening from ε_p ≈ 0.37 (b), a crack-tip-like field at a bond boundary (c), integrals converge where
points do not (d).

## 4. Free parameters

| Parameter | In | Fixed by now |
|---|---|---|
| α | Z6 | fitted (0.15) on matched LIPIT pairs |
| k | CS-20c | fitted on 6 particles |
| Y′, p_E | cs12 activation | placeholders |
| δ_c or G_c | cs12 damage | placeholder; dR does not converge |
| ℓ | not in the model | — |
| β, γ | CS-10 | fitted on B10 |

**Counting argument (formalism §2(e)):** one v_cr per material cannot fix three or four bond parameters. Each
parameter needs its own kind of observation.

# Equations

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
| 10 | Contact on Γ_c(t): g ≥ 0, t_n ≤ 0, g t_n = 0, as a penalty: f_n = max(0, k(−g) − c v_n), g = r − d_c s_ij, k = stfac s_ij B_ij, c = 2ζ√(k m*), ζ 0.05; **B = ρ₀C₀² = 76.0 GPa** (from the EOS card) | **verified** §35 (`hvi_contact.F90:55–95`) |
| 11 | Bond off: t_t = 0 (frictionless) | **verified** §35 |
| 12 | Bond on (cs12). Active where g < 0, t ≥ t_on, Y_ij > Y′, p_n,ij > p_E and σ_flow,ij > 0 (pair minima; Y per particle area-weighted over its skin facets; p_n from the previous pass); f_B = (Y − Y′)/(1 − Y′) running maximum; σ_B = f_B σ_flow(T) refreshed while D = 0, frozen from damage onset, and frozen at its last positive value once σ_flow = 0 (T ≥ T_m). Bilinear, one damage variable: δ = √(g² + \|δ_t\|²), d₀ = σ_B s²/k, G_c = ½ σ_B δ_c per area s² (exact if δ_c > d₀). **Cohesive traction only while g > 0: a bonded pair in compression carries no shear; δ_t accumulates while bonded and counts once it reopens.** A bonded pair leaving the candidate list counts as broken. **Option `bond.stick`** (§37, engine `0153cae04`): while g ≤ 0 a bonded pair carries (1 − D)k δ_t,el capped at τ_B s², τ_B = σ_B/√3; slip beyond the cap is plastic (s_pl, W_s), not opening | **verified** §35, §37 (`hvi_bond.F90:97–206`, `hvi_contact.F90:269–280`) |
| 13 | Outputs: e = v_z,cm(t_end)/V; v_cr = inf{V : the particle stays bonded} | verified (CS-22 definition; vcr_lipit.csv) |
| 14 | Discretisation: M ẍ = f_int(x; s) + f_hg + f_visc + f_c + f_b, with corrected gradients (K⁻¹∇W), F from displacements, L at mid-step; f_hg the penalty hourglass force (α 5, Young's modulus), f_visc the LAMMPS pair viscosity (∝ h, vanishes as s → 0). Consistency as s → 0 is not shown by the source; only linear completeness is checked | **verified** §35 (`tl_mod.F90:264–925`) |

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

**(c) The bond boundary is a crack tip.** Where bonded meets unbonded, the boundary of the bonded patch is the tip
of an interface crack. For a power-law hardening material (σ ∝ ε_pⁿ, N = 1/n) the near-tip fields are HRR-type:
σ ∼ r^(−1/(N+1)), ε ∼ r^(−N/(N+1)) (textbook: Hutchinson 1968; Rice & Rosengren 1968; not re-derived; interface and
dynamic corrections ignored). For n = 0.183: **σ ∼ r^(−0.155), ε ∼ r^(−0.845)**. (Corrected from the chat, where the
strain exponent was given as −n/(n+1).) So point and edge values near the bond boundary grow under refinement even
with a length scale, unless that scale also regularises the tip. A pointwise threshold such as Y > Y′, p_n > p_E
evaluated there is mesh-dependent by construction; an energy quantity (G_c) is the kind that stays finite at a
crack tip. This fits §25–§27 and a published measured bond-strength gradient of about 50 MPa/µm.

**(d) Integrals can converge while points do not.** The energy dissipated in a band per unit area is about
σ_y × slip, independent of its width, so whole-body quantities (e, energy, a(t)) can converge while local ones do
not: a(t) converges, Y − 1 does not (§25, §27). e(off) still drifts 14 % from R/16 to R/32 (§30), so the TLSPH
meshes are not in that regime yet, or the slip itself is unresolved. (Reasoning, not a theorem.)

**(e) Identifiability.** Unknown bond parameters: Y′, p_E and δ_c (or G_c), plus ℓ if added: at least 3–4. Data: one
v_cr per material and condition. With fewer independent observations than parameters a fitted law predicts nothing.
A measured strength-versus-radius profile adds a function of r per impact. (Counting argument.)

**(f) The bond is weakest where it forms.** Eq. 12 sets σ_B ∝ σ_y(T), and eq. 7 sets σ_y → 0 as T → T_m. The 2D edge
exceeds T_m in the §25 window (§33). So the law makes bonds weakest at the hot jetting edge, where the clean, hot
metal is thought to bond. Qualifier (§35): below T_m an existing bond weakens with σ_flow; at T ≥ T_m σ_B is frozen at its last positive value
and no new bond can form there. That is a modelling choice in cs12, not physics, and worth questioning before any
further bond-law work.

**(g) Bonded pairs do not stick under compression** (§35, eq. 12). A bonded pair carries cohesive traction only while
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

**(h) Pole and edge are both singular places.** The particle's pole carries the largest surface stretch (§26,
A/A₀ ≈ 3.6 in Ti-6Al-4V) and the stretch at a_c grows with refinement (§49: 1.317 / 1.475 / 1.662). The substrate
side, which is not compressed into a point, nearly converges. So (a)–(c) apply not only at the moving edge but also
at the particle's pole late in the impact. (Reading, not a theorem.)

**(i) Thermal localisation is not the main driver of the drift** (§48: softening off removes at most about a fifth).
So (b)'s band, and a length ℓ that would set its width, do not explain the non-convergence; the ℓ path is closed
(DECISIONS 2026-12-02). The remaining suspects are the surface-layer deficit (§17, §22) and numerical work (§46).

---

## PASS 2 — paste into the same conversation after its pass-1 answer, everything between the two lines below

---

Thank you. Now here is **what we have already tried** and why it failed, our own candidate correlations, and our
current reading. Please:
1. Mark **each of your pass-1 ideas** as *tried*, *variant of a tried approach* (name which), or *untried*, with one
   line why.
2. For each *untried* idea, say whether anything below changes your odds, and give the revised odds.
3. Comment on our candidates L1–L7: which would you drop, which would you add, and why. Same constraint as before:
   no measured values from specific named papers.
4. If our reading in the last section looks wrong to you, say so.

## 4. What was tried, grouped by why it failed

### A. The edge field has no converged point values (the core obstacle)

| Tried | Result | Where |
|---|---|---|
| 2D quads, refine | jet-root mesh collapse, earlier when refined | §8, §25 |
| Heat conduction as the missing length | refuted: thermal length ≈ 0.7 µm at 5 ns is unresolvable; t_f still falls 22–37 % | CS-13c, §13 |
| Outer, non-local, paired drivers | none converges | §27, §28 |
| Physical length ℓ (nonlocal ε_p) | no zero-code host; band check intermediate | §40–§41 |
| Is the drift dissipation or softening? | damping sweep mixed (§46); R/32 at low damping invalid (§47); softening off: thermal localisation carries at most about a fifth of the drift (§48) → **ℓ path closed** | DECISIONS 2026-12-02 |
| Interface-layer energy as an integral | does not converge | §44–§45 |
| Stretch of surface material at a_c | does not converge on the particle side | §49 |

**Why:** the edge is a moving singular line (formalism §2(a)–(c)). The softening check (§48) says the drift is not
mainly thermal localisation, so a regularising length would not cure it. What drives the drift is not pinned down;
surface-layer error and numerical work are the remaining suspects (§41, §46).

### B. The host (SPH variants) could not be made accurate at the surface

| Tried | Result | Where |
|---|---|---|
| Kernel welding / native contact | weld has no interface; contact never bonds | CS-11, §10 |
| Collocated SPH + contact + cohesive bond; kernel-corrected S′ | Hertz and bonded bar fail; rebound falls with refinement | §14, §15 |
| TLSPH (CS-18), TLSPH + BCT (CS-18b) | refuted at T-S0, T-S1; BCT overloads small patches | §16–§21 |
| VCI and variants; fitted face | momentum gate fails or skin pressure worse | §23–§24 |
| Kernel completion across the contact | both forms fail (face error 0.22–0.31) | §43 |

**Why:** a particle method's outer layer carries a deficit (end layers 0.655 / 0.845 of the stress, §17, §22); fixes
that repair flat faces break on small or changing patches. The working host is TLSPH with BCT off (§20.5, §23.1),
with that deficit as a known limit.

### C. Bond laws produce effects that do not converge or do not give a ring

| Tried | Result | Where |
|---|---|---|
| Bay-type activation (stretch + pressure thresholds) | stretch peaks at the pole → the centre bonds first; **no thresholds give a ring** | §26 (CS-12 retired) |
| Forked bond response, every pair bonds (CS-22) | every bond fails on rebound, dR < 10⁻³ | §30 |
| δ_c ladder (CS-22b) | 30× "supported", but only with free slip under compression | §31 |
| Sticking bonds, same ladder (CS-23) | dR moves toward 0 with refinement at every δ_c | §39 |
| Illustration runs (Ti-6Al-4V) | bonds form in the crater phase; most break in spring-back | §26 |

**Why:** a pointwise threshold at a crack-tip-like boundary is mesh-dependent by construction (formalism §2(c)); the
bond response measured through the rebound inherits e(off)'s drift; and nothing fixes Y′, p_E, δ_c (§2(e)).

### D. Closed-form v_cr laws: one holds, the extensions fail or are untestable

| Hunch / model | Result | Where |
|---|---|---|
| Z6 sound speed | holds for pure metals; misses soft heavy metals (high) and Al alloys (low) | synthesis §1–§2 |
| CS-07 oxide raises v_cr | supported twice, oxide type confounded | B14, B06 |
| CS-08 particle strength; CS-16 substrate hardness | refuted | B10, B02 |
| CS-24 substrate effusivity | refuted (post hoc); heated-substrate shifts 2.6–5× the prediction | DECISIONS 2026-11-28 |
| CS-25 co-exposure by per-face compression | not scorable (judged rows NA); reversal symmetry fails | parked |
| CS-10 (strength + oxide), CS-17 (substrate hardening capacity) | open, no unseen data | hunch index |

**Why:** the missing term is not static strength or hardness (synthesis §3). It points at the interface (jetting,
hardening capacity, extrusion through oxide gaps), which R2 cannot yet resolve.

### E. The ring geometry: a rule with one fitted constant

| Tried | Result | Where |
|---|---|---|
| CS-20 (switch radius sets r_in) | parked: no unseen ring source | DECISIONS 2026-11-24 |
| k from the literature | scatters across sources (σ̂ of ln k 0.60 against 0.25, ring-k-rule; whole-interface methods sit at k ≈ 2–3.4; CS-20c calibration σ 0.22 on 6 particles) | ring-k-rule-2026-12-02.md |
| CS-20b (k 2.60) | not testable, retired | b17 |
| CS-20c (k 2.72, whole interface) | registered; test sets: 7 closed papers + 4 held out from b19 | coldspray-hunch-cs20c.md |
| k from simulation (stretch at a_c) | fail: not converged | §49 |

**Held back from pass 1 (equations, item 20, and readings j and k):**

| # | Equation | Status |
|---|---|---|
| 20 | Rebound energy balance (reasoning, not solver output): ½ m V² (e_off² − e_on²) ≈ W_bond + ΔW_plastic; with ΔW_plastic small, the bond work per bonded area ≈ G_c | reasoning; basis of CS-22's dR; §6 L1 of the condensed note |

**(j) Identifiability, recounted.** Unknown: Y′, p_E, δ_c (G_c) in eq. 12; k in eq. 17. If eq. 17 holds, it replaces
Y′ and p_E by one geometric condition (bond only for r > r_in), leaving δ_c and k. Each needs its own observable: k
from whole-interface ring maps (or a measured stretch), G_c from an energy observable such as eq. 20 measured as a
rebound drop near v_cr. One v_cr per material fixes neither alone.


**(k) Partner-aware forms tried in closed form.** CS-24 (substrate effusivity) refuted post hoc; CS-25 (per-face
compression, μ_i = p/B_i with acoustic pressure p = V Z_p Z_s/(Z_p + Z_s)) is symmetric under swapping particle and
substrate, and the measured pairs are not (0.71, 0.76). Any partner-aware law must break that symmetry.

## 6. Literature peek: untested correlations that could fix a parameter (food for thought, not a plan)

Peter's examples (porosity ↔ radius, deposition efficiency ↔ rebound, cavitation test ↔ bonded face) and the
modeller's additions, each as: observable → parameter → why it might work → main risk.

| # | Correlation | Would fix | Reasoning | Risk |
|---|---|---|---|---|
| L1 | **Rebound coefficient e(V) just below and across v_cr** (LIPIT) | G_c (δ_c) | the drop of e² against the extrapolated no-bond trend is adhesion work per bonded area: ½mV²(e_off² − e²) ≈ G_c A_b | e(V) near v_cr is noisy; A_b needs the ring (CS-20c) |
| L2 | **Splat adhesion strength / bonded-area fraction against V** (LIPIT pull-off, splat shear, bond-strength-profile type) | σ_B / G_c, and a check on k | strength ≈ σ_B × bonded fraction, bonded fraction = 1 − (r_in/a_f)²; two observables, one law | test methods differ; exposed sources |
| L3 | **Flattening ratio (splat diameter / particle diameter) against V** | the stretch λ, so k without fitting | if the unbonded centre stretches with the footprint, r_in / a_f is a constant set by a_c / a_contact at the switch | the stretch is not uniform (§26 pole, §49) |
| L4 | **Fracture surfaces after cavitation erosion or tensile tests of coatings** | k (whole-interface maps) | detached splats expose the whole underside: dimpled rim, smooth centre; a new W1 source type for CS-20c | coatings are multi-particle; V per particle unknown |
| L5 | **Deposition efficiency against mean velocity and the velocity / size distribution** | v_cr spread with size (Z8 exponent) | DE(V̄) is the fraction above v_cr(d); its slope gives the width | gas-dynamics model in between (Z14) |
| L6 | **Porosity against particle size or V** | particle–particle v_cr factor (Z12, 1.3) | porosity tracks the fraction of under-deformed particle contacts | many confounders (powder, nozzle) |
| L7 | **Unbonded centre against oxide thickness** at fixed V | the oxide term, CS-07 / CS-10 | a thicker oxide should widen the centre if cleaning is by jetting | needs a series in one paper |

The modeller would rank **L1, L3, L2** first: each targets one named free parameter with one observable, and L1 and
L3 are routinely reported. A search would follow the blind rules (B1–B6): titles first, split before opening.

## 7. Where this leaves the work

- R2 step 1 (kinematics) works only for a(t). Step 2 (CS-20c) waits for its test. Step 3 has three unfixed
  parameters and no converged response.
- The convergence priority (DECISIONS 2026-11-28) has now closed the ℓ path, the interface energies and the stretch.
  What is left that converges is kinematic and integral.
- So the most promising route is to **fix parameters from observations that are themselves integral or kinematic**
  (§6), not from local edge fields. That is a change of strategy from "make the edge converge" to "calibrate the
  bond law on integral observables and test it on others".
- Decisions for Peter are listed in STATUS / HANDOFF.

---
