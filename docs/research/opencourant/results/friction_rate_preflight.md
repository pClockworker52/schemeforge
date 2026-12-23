# Friction and rate check on the 2D quads: preflight (task 2026-12-23-a, before any run)

Spec: `friction-rate-check-2026-12-23.md`, frozen as drafted in 1005a6a. Scripts: fork `cs14-bondpt` 5517571b7 (`fr_cs27.py`, `fr_run.py`).
Engine: fork branch `cs24-fric2d` 968a85e1a, from 6661b34ac (the build of §78's quads). **So far only starters were run, no engine.**

## 1. Is the modeller's reading of `i3for2.F` right? Yes

Read at 6661b34ac.

| Statement in the spec | Source | Result |
|---|---|---|
| The stored position runs from −1 to 1 within one segment | `SS = H(2) − H(1)`, clamped to ±1 | right |
| It is compared across segments as if they were one | `DS = SS − SS0`; the old segment `LOLD` is only tested for zero | right |
| Force and position are not updated while sliding | the store sits in the innermost ELSE (sticking) only | right |
| TYPE5 in 2D runs through INTVO2 and I3FOR2; Coulomb only | `intfop1.F`, `intvo2.F`; no `Ifric` there | right |
| Emulation: mean −0.09, wrong way in about half of the steps | rerun: −0.09, 0.55; repaired 1.00, 0.00 | reproduced |

**One more fault, not in the spec:** on separation the routine clears `FRIC0(2)` and `FRIC0(3)`, but the friction force it uses is
`FRIC0(1)`. The old force comes back at the next contact. The spec's repair ("reset on separation") covers it.

## 2. A conflict in the spec: which strain rate? (question to the modeller)

**I expect K1 to fail with the card as the spec writes it.**

- The spec asks for strain-rate option 2 ("total rate"). In the source (`mstrain_rate.F`) this is √(ε̇:ε̇). In shear that is γ̇/√2.
- The modeller's stability test (`scripts/rate_layer_check.py`) uses γ̇/√3, the von Mises rate. This is **option 3**.
- Option 2 is larger by √(3/2) = 1.22, and it also counts volume change.

| Shear, rate γ̇ (1/s) | Factor 1 + ε̇/D, option 3 | Option 2 | Difference | K1's limit |
|---|---|---|---|---|
| 10⁶ | 1.058 | 1.071 | +1.2 % | 1 % |
| 10⁷ | 1.577 | 1.707 | +8.2 % | 1 % |
| 10⁸ | 6.774 | 8.071 | +19 % | 1 % |

- K1 depends on what ε̇ means in "the formula"; the spec does not say. **My reading (R1, fixed here): the von Mises rate, as in the modeller's test.**
- The impact decks keep option 2, as frozen. K1 is judged with option 2. The same coupon with option 3 runs beside it, as a diagnostic.
- With option 2 the effective D would be about 0.82·10⁷ s⁻¹.

## 3. A conflict in the order: K2 needs k

K2 compares u of case D, which contains k. But k must be committed before any u of D is read. So the order must be: K1, K3, K4 → N → K5 → k → K2.

## 4. The repair

Slip is measured from the last contact point, held on its own segment in current coordinates, along the present tangent (as `I3FRI3`). Force and
point are stored while sliding too. The stored force is cleared on separation. With μ = 0 the routine leaves before any changed line.

```diff
diff --git a/engine/source/interfaces/inter2d/i3for2.F b/engine/source/interfaces/inter2d/i3for2.F
index d03fe8573..435be8875 100644
--- a/engine/source/interfaces/inter2d/i3for2.F
+++ b/engine/source/interfaces/inter2d/i3for2.F
@@ -78,4 +78,4 @@ C     REAL
      .   H(2), N2, N3, FRIC, GAP, YM1, ZM1, YM2, ZM2, YS, ZS, T2, T3,
-     .   XL, ANS, SS, STIF, FNI, FYI, FZI, SS0, FTI, DS, ANST, FMAX,
-     .   STFRI, AX, FS, FT
+     .   XL, ANS, SS, STIF, FNI, FYI, FZI, SS0, FTI, ANST, FMAX,
+     .   STFRI, AX, FS, FT, YC, ZC, YC0, ZC0
 C-----------------------------------------------
@@ -238,2 +238,3 @@ C
        IRTLO(II)=0
+       FRIC0(1,II)=ZERO
        FRIC0(2,II)=ZERO
@@ -252,4 +253,13 @@ C
       FTI=FRIC0(1,II)
-      DS=SS-SS0
-      ANST=HALF*DS*XL
+C     hvi cs24: slip from the last contact point, held on its own segment LOLD
+C     in current coordinates (as I3FRI3), along the present tangent
+      YC =HALF*((ONE-SS)*YM1+(ONE+SS)*YM2)
+      ZC =HALF*((ONE-SS)*ZM1+(ONE+SS)*ZM2)
+      M  =MSR(IRECT(1,LOLD))
+      YC0=HALF*(ONE-SS0)*X(2,M)
+      ZC0=HALF*(ONE-SS0)*X(3,M)
+      M  =MSR(IRECT(2,LOLD))
+      YC0=YC0+HALF*(ONE+SS0)*X(2,M)
+      ZC0=ZC0+HALF*(ONE+SS0)*X(3,M)
+      ANST=(YC-YC0)*T2+(ZC-ZC0)*T3
       FMAX=-MIN(FRIC*FNI,ZERO)
@@ -263,8 +273,8 @@ C
         FTI=-FMAX
-       ELSE
-        FRIC0(1,II)=FTI
-        IRTLO(II)=L
-        CST(1,II)=SS
        ENDIF
       ENDIF
+C     hvi cs24: force and contact point stored while sliding too
+      FRIC0(1,II)=FTI
+      IRTLO(II)=L
+      CST(1,II)=SS
 C
```

## 5. Decks and starters

One starter run per deck type: **0 errors, 0 warnings in all nine.** N, F, D, FD differ from §78's Q decks only in the material block, the friction
field of the two contacts, the speed and the end time (byte diff).

| Deck | Purpose |
|---|---|
| N32-400, F32-400, D32-400, FD32-400 | the four cases |
| N256-400 | R/256: 268 874 quads, starts |
| K1 at 10⁷ s⁻¹, options 2 and 3 | one element in shear |
| K3a, K3b | sliding blocks: K3a with prescribed motion of every node, K3b elastic |

Card as echoed: A 148.4 MPa, B 345.5 MPa, n 0.183 (times 1.016 in N and F, times k in D and FD); D 10⁷ s⁻¹, exponent 1; filter 1.5915·10⁹ Hz = 0.1 ns
(the engine multiplies by 2π dt); rate option 2; friction coefficient 10.

## 6. The points never used before (spec section 10)

| Point | State |
|---|---|
| Friction in an impact; `Fcut`; LAW44 | read and echoed; engine check by K1, K3 |
| LAW44 with `Isolid = 17` in plane strain | starter accepts it; engine check by K1 and N |
| Plane-strain quads on R/256 | starter accepts them |

## 7. Class code on §78's values

100 and 200 m/s "settles", 300 "does not settle", 400 "breaks": as the spec's section 5 says. Planted cases for "suppressed", for the waived ratio and
for a ratio just missed are right too (rows `friction_rate_rungs.csv`).

## 8. Readings fixed before any run

R1 to R5 at the top of `fr_run.py`. The ones that matter:
- **K3:** forces from the contact impulses. K3a is judged on all parts. K3b is judged on sliding and lift-off; its part below the limit is reported only,
  because the corners of an elastic block may slip locally.
- **K3, extra parts:** both blocks also move together while sticking, and are pressed together again after lift-off.
- **K4:** §78's deck Q64-200 (LAW4), one thread, with the old build run twice as control.

## 9. Cost and disk

- R/32 to R/128: from §78's rows, about 1, 3 and 15 min per run to 45 ns. R/256: about 2 h, 3 GB of frames each.
- Whole task below 40 GB. WSL uses 222 GB of the 390 GB gate; C: has 27 GB free.

## Addendum for amendment 2 (b7f0e0e), before any run on the new build

- **Engine e3cc7d106** (`cs24-fric2d`, from 03dcdeae0; only `sigeps44.F`): σ_trial − 3G Δε_p = (σ_s + H Δε_p)(1 + Δε_p/(D Δt)), positive root, σ_s and H at the start
  of the step. It acts only with a rate term, exponent 1, no smoothing (Fsmooth 0, Fcut 0), Vflag 2 or 3, hardening/rate flag 1 and no yield function. All other
  cards keep the old lines.
- **Scripts:** fork `cs14-bondpt` 38f15e43c. K6, K2 and their readings (R7) are fixed there.
- **Decks:** the implicit D deck differs from the filtered one in k, Fsmooth, Fcut and nothing else; -d0.45 in the time-step factor only; N64-300c equals N64-300b.
- **Starters:** 0 errors. New warning 1881 on every card with a rate term and no filter ("strongly recommended to use Fsmooth"): intended here. The column has no other.
- F's six stage A runs were started on 03dcdeae0 before this build existed (amendment 2, Q3).
