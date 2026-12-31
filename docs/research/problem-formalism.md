# The single-impact problem as equations: what runs today

Status: **current, checked 2026-12-30** against WSL A's source (5777fa897) and the input files of the running trials. A working note, not a spec.
Older laws, the reasoning behind them and all results: [problem-formalism-archive.md](problem-formalism-archive.md) (sections 1 to 8, readings (a) to (v)). Equation numbers are the same in both.

**Two uses:**
1. **Before the first run of a new build** (scratch or WSL A), compare it with section 2 line by line. The modeller's scratch build departed from eq. 34 and 41 because nobody did.
2. **When a law changes,** change it here in the same commit and move the old line to the archive. Results belong in STATUS and opencourant-verification.md; here only a few words in the column "State".

## 1. The assumptions

None of the physical values is measured for our case.

![The twelve assumptions of the model in three groups: metal, bond, calculation](opencourant/model_assumptions.png)

| # | Assumption | Value today | Where from | State |
|---|---|---|---|---|
| 1 | Base strength | 148.4 + 345.5 ε^0.183 MPa, times 0.857 | aluminium card; the factor matches the rebound time of the old law (§79) | assumed |
| 2 | Rate resistance | × (1 + rate/10⁷ s⁻¹) | assumed; eq. 24 | without it, or with a cap, the edge flow does not settle (§79, §80) |
| 3 | Softening by heat | H1, none left at 933 K; all plastic work becomes heat, no conduction | assumed; eq. 28, 29 | H1 and H2 both settle on the 2D mesh (§81) |
| 4 | Friction before bonding | none | Peter, 2026-12-28 | decided |
| 5 | Where it bonds | from 5 % stretch of the less stretched surface, full at 15 %; only while closed, not after the rebound | assumed | place on the slice almost settled (last step 0.106, limit 0.10, §90) |
| 6 | Bond strength (pull) | share from 5 × the metal's current flow stress | assumed; eq. 33 | upper value about 285 MPa after the impact |
| 7 | Sideways force | limit = strength/√3 × share left; full stiffness also when damaged; sliding never damages | assumed; eq. 34 | **not checked, and the hold depends on it**; at 600 m/s the slice's hold is at the edge (1.7 % less strength: 5 % left instead of 44 %; trials note, 2026-12-31) |
| 8 | Opening at which it is torn | 63 nm slice, 500 nm sphere | assumed | two values because the sphere's bond tears at 63 nm on R/8 (trial) |
| 9 | Spring between particles | α 5, test 1.25 | numerical | slice R/64 0.067 (§90); **sphere open** (§89) |
| 10 | Contact stiffness | factor 3 | numerical | not varied with a bond |
| 11 | Artificial damping | 0.1 | numerical | about a tenth of the spring's effect (§70, old law) |
| 12 | Particle size and layout | rows; shells in test | numerical | **being tested** (particle layout trials) |
| 13 | Pressure (not in the picture) | straight line, K 77.8 GPa | elastic values of the card | within 2 % of the full pressure curve (eq. 5, without its heat term) up to 6 GPa; the plane impact pressure at 600 m/s is about 4.3 GPa |

Left out altogether: oxide skin, roughness, other speeds than 600 m/s with this bond. The surface stretch of 5 stands in for the broken oxide.

## 2. The equations

Units SI. Ω_p particle (body 1), Ω_s block (body 2). s = particle spacing, R = 10 µm.

| # | What | Equation | Checked |
|---|---|---|---|
| 1, 2 | Deformation, mass | F = ∂x/∂X, J = det F, ρ J = ρ₀ | textbook |
| 3 | Motion | ρ₀ ẍ = ∇_X · P, P = J σ F⁻ᵀ. On particles: f_i = Σ_j V⁰_i V⁰_j (Q_i + Q_j) ∇W_ij, Q = P K⁻¹ (K here the correction matrix of the kernel) | verified, §35 |
| 4 | Stress | σ = −p I + s | textbook |
| 5a | Pressure | p = K μ, μ = ρ/ρ₀ − 1, K = E/(3(1 − 2ν)) = 77.8 GPa (E 70 GPa, ν 0.35) | read in source, `sigeps44.F` |
| 6 | Yield | σ_vm ≤ σ_y; plastic flow only at σ_vm = σ_y | verified, §35 |
| 24, 29 | Strength | σ_y = k (A + B ε_pⁿ) · (1 + ε̇_p/D) · (1 − T*ᵐ); k 0.857, A 148.4 MPa, B 345.5 MPa, n 0.183, D 10⁷ s⁻¹, m 0.895; T* = (T − 293 K)/(933 K − 293 K) | verified, §79.15, §81.3 |
| 28 | Heat | ρ c_p Ṫ = σ_y ε̇_p, c_p 896.9 J/(kg K); no conduction, no heating by compression | verified, §81.3 |
| 30 | Stress update | σ_tr − 3G Δε_p = (S + H Δε_p)(1 + Δε_p/(D Δt)), S and its slope H at the start of the step, positive root | read in source |
| 9, 21 | Start, slice | particle at 600 m/s, block at rest, 293 K. Sphere: quarter model. Slice: plane strain | verified, decks |
| 10a | Contact | push p_c = k_p ⟨−g⟩ along the normal n of the particle's facet, k_p = 3 K/s (K harmonic mean of both sides); no damping | read in source; coupons §56 |
| 11 | Before bonding | no sideways force | verified, §35 |
| 12a, 39 | Where it bonds | 16 fixed points per block facet. Y = 1 − A₀/A, smaller of the two surfaces. A point forms once, at g ≤ 0.2 s with Y > 0.05. Share of full strength φ = (Y − 0.05)/(0.15 − 0.05), kept within 0 and 1, raised while closed (g_n ≤ σ_B/k_p), never falls | read in source; rung G3, §90 |
| 40 | Last moment | nothing forms or grows after t_off (slice 31.17 ns, sphere 21.08 ns) | read in source; G3 |
| 33 | Bond strength | σ_B = φ σ_y, smaller σ_y of the two sides, followed all the time | read in source; coupon C3 |
| 34 | Pull | g_n = g − g_b, g_b = smallest max(0, g) since bonding; κ = largest g_n so far; d₀ = σ_B/k_p. Share left S = 1 for κ ≤ d₀, else (δ_c − κ)/(δ_c − d₀). Pull = k_p g_n for κ ≤ d₀, else S σ_B g_n/κ. Torn for good at κ ≥ δ_c. δ_c 63 nm (slice), 500 nm (sphere) | read in source; C2, C4 |
| 34, 41 | Sideways | τ = k_p d_t, **full k_p also when damaged,** at most S σ_B/√3, then it slides; sliding never damages. d_t = d − g n − t₀, t₀ = c₁ e₁ + c₂ e₂ on two edges e₁, e₂ of the particle's facet, so it turns and stretches with the surface | read in source; C2 to C4 |
| 35 | Work to tear | G_c = ½ σ_B δ_c per area | area under eq. 34 |
| 14 | Spring | f_ij = −½ α V⁰_i V⁰_j (W_ij/X_ij²)(E δ_i + E δ_j) r̂, δ_i = (F_i X_ij − x_ij) · r̂, α 5; zero for any uniform deformation | verified, §35 |
| 14 | Damping | f_ij = m_i m_j Π_ij W′_ij r̂ with Π_ij = −q₁ (c₀/ρ₀) h ⟦v_n⟧/(r_ij + 0.1 h), q₁ 0.1, ⟦v_n⟧ the approach speed capped at ± 0.01 c₀, h = sum of the two kernel lengths | read in source, `tl_mod.F90` |
| 22 | "Settled?" | e(a, b) = Σ\|a − b\| / Σ\|b\| over the bins of the contact, b the finer mesh; limit 0.10 on the last step | definition |

## 3. What follows from them

Short; the reasoning is in the archive under the letter.

- **(p)** The rate resistance brings its own length, V/D = 60 µm at 600 m/s, six particle radii. It smooths everything, so "it settles" is partly its doing. Results no longer scale with the particle size alone.
- **(q)** Without conduction there is no smallest width for a hot shear band; the rate resistance only slows its growth.
- **(s)** The zone in which a bond gives way is as large as the particle (9 to 16 µm at δ_c 63 nm). Methods for a sharp crack do not apply; strength matters more than energy.
- **(t), (v)** A sharp limit on the stretch is fragile where the stretch is flat. A gradual strength has no such edge, but an error of 0.01 in the stretch costs 0.1 in φ everywhere. So the stretch itself has to be right.
- **(u)** The assumed values cannot be fixed from one critical speed per material: there are more unknowns than data.
