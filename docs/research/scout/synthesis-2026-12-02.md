# Scout synthesis, 2026-12-02 (Gemini and ChatGPT; Fable skipped for cost)

Status: **modeller's synthesis for Peter, not a decision.** Sources: [gemini-2026-12-02.md](gemini-2026-12-02.md),
[chatgpt-2026-12-02.md](chatgpt-2026-12-02.md) (both passes verbatim, with triage); brief
[../scout-brief-2026-12-02.md](../scout-brief-2026-12-02.md). Plan derived from it: docs/plans/2026-12-02-after-scouts.md.
Neither answer quoted a measured value from a named paper (B4: nothing to log).

## 1. Where both scouts agree

| Point | Gemini | ChatGPT | Modeller |
|---|---|---|---|
| Integral calibration fixes identifiability, **not mesh dependence**; δ_c tuned in TLSPH at one mesh calibrates an artefact | §4 critique | "Where I disagree"; e_off² step R/16→R/32 = 23 % of the R/16 rebound energy | accepted; arithmetic checked (22.6 %) |
| **L2 first** (bonded-area map + load on the same splat) | keep, strongest | keep first | agreed |
| **L1** is not a G_c measurement by itself | use only in a reduced-order balance | demote to energy-budget check | agreed |
| **L3 cannot fix k** | demote (stretch not uniform) | geometric counterexample (family φ_q) | agreed; counterexample checked |
| L5, L6 out for calibration; L4 only for morphology | drop | defer / drop / conditional | agreed |
| L7 (oxide series) worth it if a matched series exists | keep | promote, with selection caveat | agreed |

## 2. What only one scout added, and what happens to it

| Addition | From | Disposition |
|---|---|---|
| Two tracks: **reduced-order model** (converged a(t), a_c → CS-20c ring → energy capture rule with an independent G_c), mesh-independent by construction; **R2** stays blocked by the host | Gemini | adopted as the frame (plan Step 4); no in-solver bond calibration until e(off)'s drift is understood |
| L8: crater depth / rebound below v_cr against simulation (host validation) | Gemini | search stratum T-L8 |
| L9: v_cr against impact angle | Gemini | note only |
| **G_c from interfacial crack growth** (compliance method) | ChatGPT (C4) | search stratum T-Gc; the only observable of work per new crack area |
| **Prebonded-patch work test** across spacing, grid offset, list release | ChatGPT (C1) | simulation check, plan Step 1 (extends §26 D-3, one spacing, aligned: 0.9997) |
| Substrate markers to separate formation radius from radial transport | ChatGPT | search stratum T-mark |
| A bilinear law needs a second traction datum besides G_c | ChatGPT | noted for Step 4: L2's mean failure traction is the candidate |
| First-contact wave, two-sided ejection, dynamic hardness | ChatGPT (C2, C3, C6) | parked or dropped (variants; revised odds 0.20 / 0.15 / 0.10) |

## 3. What both scouts rediscovered (useful as a check on the tried list)

Gemini's G2, G3, G6 and ChatGPT's C2, C5, C6 were variants of tried approaches (CS-20, `bond.stick` / CS-23, §27,
eq. 20 / CS-22, CS-08 / CS-16). Neither found an approach for the edge-convergence problem itself that is not on the
tried list.

## 4. Ranked observables after the scouts

1. **L2** single-splat bonded area + load (σ_B and the ring together).
2. **T-Gc** interfacial crack growth (G_c).
3. **L7** matched oxide series with maps and rebounds.
4. **L8** rebound / crater below v_cr (host validation, no bond).
5. **T-mark** registered markers across the interface.
6. **L1** rebound across v_cr (energy-budget check in the reduced-order model).
