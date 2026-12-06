# Synthesis of scout round 2 (2026-12-06)

Answers: [gemini-2026-12-06.md](gemini-2026-12-06.md), [chatgpt-2026-12-06.md](chatgpt-2026-12-06.md), to
[../scout-brief-2026-12-06.md](../scout-brief-2026-12-06.md). Fable skipped for cost. Neither answer quotes a cold-spray
value from a named paper; every cited work was checked against the held-out lists (no match).

## 1. Agreement (2 of 2)

| Point | Gemini | ChatGPT |
|---|---|---|
| Interface: integrate contact and bond tractions over **surface facets** (overlap of two skins, mortar-type), keep the TLSPH bulk | A1 skin 0.85, A2 mortar 0.90 | A1 facet overlap 0.85 |
| Pair-area sharing cannot fix test 2 (under-count) | implied | explicit |
| Registration dependence of pair contact is published | "widely documented", no paper named | one precedent: Campbell et al., SPHERIC 2017, TLSPH sliding block (**not verified**; host outside the session network) |
| Speed threshold: **interface switch** (film or oxide disruption makes metal bondable) ranks first | 0.45 | 0.55 |
| Geometric onset (a_f overtakes r_in) ranks low | 0.25 | 0.20 |
| Grading: in-solver calibration absorbs a mesh artefact **confirmed**; simple reduced-order model **refuted**; patch test **confirmed** | yes | yes |
| Surprise: the under-count under rotation | yes | yes |

## 2. What each adds

- **ChatGPT:**
  - **Test design.** Score every interface option against the clipped geometric overlap A_∩. Run the rotated case
    under a **prescribed** normal approach, which avoids the settling failure of pre-check F.
  - **A_ever(V).** The area that ever joined during a shot, including on rebounded particles (paired particle and
    crater maps, torn metallic ligaments). It separates formation from survival.
  - **Ni as discriminator.** Recoil slope Ni 0.57 against Al 1.24 and Cu 1.33.
  - **Bond history.** Store it on material patches created at activation, with the same interpolation for gap and
    force so that work agrees.
- **Gemini:**
  - **Kill criteria** for the facet skin: area or work off by more than 2 %, or the rotated force off by more than 5 %.
  - **Main risk named:** facet distortion at the jet.
  - **Deciding observable:** the triple a_f, r_in and bonded fraction across V on single splats. It overlaps the sealed
    CS-20c test set.

## 3. Where the modeller disagrees or qualifies

- Gemini: "replace pair contact before any further impact runs". Test 4 bounds registration at 20–40 % of the rebound
  drift. A facet interface is necessary for bonding but **not sufficient** for converged impacts. The coupon check
  decides only the interface representation.
- Both scouts' odds (0.85) are for flat coupons and a working build. The modeller's odds include implementation risk
  in an explicit penalty port (the patch results quoted are for multiplier formulations): see the spec.
- B1 (interface switch) is a relative of the oxide-jet closed-form law in multi-particle-tried.md. What is new is the
  **observable** (A_ever, oxide state across V on single impacts), not the mechanism.

## 4. Shortlist (for Peter; both drafted 2026-12-06)

1. **Facet-coupon check** (WSL A, build plus coupons): [../facet-coupon-check-2026-12-06.md](../facet-coupon-check-2026-12-06.md).
   This unparks the facet interface for flat coupons only.
2. **b23 title-only search** for A_ever and interface-switch evidence (WSL B), split before opening: task 2026-12-06-b23
   in [../tasks/wsl-b.md](../tasks/wsl-b.md).

Not taken up: surface reconstruction, point projection, MPM markers or grid (0.35–0.65 by the scouts' own odds),
Γ(V), ΔD and release-wave energy (≤ 0.35), the Ni discriminator as a separate check (it follows from the preflight and
needs area data first).
