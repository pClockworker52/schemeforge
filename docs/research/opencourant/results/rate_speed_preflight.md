# Rate resistance at high speed: preflight (task 2026-12-23-b, before any run)

Spec: `rate-speed-check-2026-12-23.md`, frozen as drafted in 3c066da, amendment 1 (b736948). Scripts: fork `cs14-bondpt` 1c595b0c9 (`rs_cs28.py`,
`rs_run.py`). Engine and starter: fork `cs24-fric2d` 883c8943a, from e3cc7d106 (§79's build). **So far only starters were run, no engine.**

**All set-up points hold. One number in the spec needs a reading (section 5).**

## 1. How the cap gets in

- **Field:** `Fscale`, the last field of the LAW44 card. Without a yield function the reader used to set it to zero, so it had no meaning in our decks. No change of the
  card format is needed.
- **Acts only** with the unsmoothed linear rate term (exponent 1, Fsmooth 0, Fcut 0, no yield function). **Zero is off.**
- **Echo:** "CAP OF THE PLASTIC RATE (RATE TERM)" in the starter listing, only if set. C: 3·10⁷; L and R3: no line.
- **Unit:** the number is read as 1/s. This holds for decks in kg, m, s, as all of ours.

## 2. The change

```diff
diff --git a/engine/source/materials/mat/mat044/sigeps44.F b/engine/source/materials/mat/mat044/sigeps44.F
index 0f61d9168..ab86ca2b7 100644
--- a/engine/source/materials/mat/mat044/sigeps44.F
+++ b/engine/source/materials/mat/mat044/sigeps44.F
@@ -146,3 +146,3 @@ C-----------------------------------------------
      .        CA,CB,CN,CC,CP,DPLA,YSCALE,DPDT,
-     .        QA,QB,QC
+     .        QA,QB,QC,RCAP,DPCAP,RQCAP
       LOGICAL LIMPL
@@ -175,2 +175,5 @@ C     the stress (plastic rate of the step), see the radial return
      .        VFLAG /= 1 .AND. MFUNC == 0 .AND. ICC == 1
+C     cs24: cap of the plastic rate in that rate term (0 = no cap)
+      RCAP = ZERO
+      IF (LIMPL .AND. NUPARAM >= 25) RCAP = UPARAM(25)
 C-----------------------------------------------
@@ -356,2 +359,8 @@ C       VM - 3G dp = (YLD + H dp) (1 + dp CC / dt), positive root dp
           DPLA = TWO*QC / (QB + SQRT(QB*QB + FOUR*QA*QC))
+C         above the cap: constant factor 1 + RCAP CC, dp >= RCAP dt
+          DPCAP = RCAP*TIMESTEP
+          IF (RCAP > ZERO .AND. DPLA > DPCAP) THEN
+            RQCAP = ONE + RCAP*CC
+            DPLA  = MAX(DPCAP, (VM - YLD(I)*RQCAP)/(G3 + H(I)*RQCAP))
+          ENDIF
           YLD(I) = VM - G3*DPLA
diff --git a/starter/source/materials/mat/mat044/hm_read_mat44.F b/starter/source/materials/mat/mat044/hm_read_mat44.F
index 9e46de1b0..5ebd09dd3 100644
--- a/starter/source/materials/mat/mat044/hm_read_mat44.F
+++ b/starter/source/materials/mat/mat044/hm_read_mat44.F
@@ -91,3 +91,3 @@ C-----------------------------------------------
      .           EPSP_REF,FISOKIN,CP,CC,ASRATE,EPSGM,YLD_SCALE,YLD_SCALE_UNIT,
-     .           CB0,RM,AG,CN0
+     .           CB0,RM,AG,CN0,RCAP
 C=======================================================================
@@ -229,2 +229,8 @@ c
       ENDIF
+C     cs24: without a yield function the field YLD_SCALE is unused; for the
+C     unsmoothed linear rate term it is the cap of the plastic rate (0 = off)
+      RCAP = ZERO
+      IF (IFUNC(1) == 0 .AND. CC > ZERO .AND. CP == ONE .AND.
+     .    ISRAT == 0 .AND. Ivflag /= 1 .AND. ICC == 1)
+     .  RCAP = MAX(ZERO,YLD_SCALE)
       IF (IFUNC(1) == 0) THEN 
@@ -250,3 +256,3 @@ c-----------------
 c-----------------
-      NUPARAM = 24
+      NUPARAM = 25
       IF (IFUNC(1) > 0) THEN 
@@ -284,2 +290,3 @@ c-----------------
       UPARAM(24) = YLD_SCALE
+      UPARAM(25) = RCAP
 c-----------------
@@ -338,2 +345,3 @@ c-----------------
         ENDIF
+        IF (RCAP > ZERO) WRITE(IOUT,1400) RCAP
       ENDIF     
@@ -395,2 +403,4 @@ c-----------------------------------------------------------------------
      & 5X,'YIELD FUNCTION SCALE FACTOR  . . . . . =',1PG20.13/)
+ 1400 FORMAT(
+     & 5X,'CAP OF THE PLASTIC RATE (RATE TERM). . =',1PG20.13/)
 c-----------------------------------------------------------------------
```

## 3. Decks and starters

One starter run per deck type (L64-600, C64-600, C64-600 with factor 0.45, C256-800, R1, R2 at 200 and 400 m/s, R3): **0 errors**, one warning each (1881, no rate
filter; intended, as §79). Byte diff against §79's decks:

| Deck | Differs from §79's in |
|---|---|
| R3 | nothing |
| L | speed |
| C | speed and the cap field (k after the fit) |
| R1, R2 | cap field; R2 at 400 m/s also the driven speed |

## 4. §79's D runs: how much work is done above the cap?

The frames are still there. Share of plastic work at rates above 3·10⁷ s⁻¹, up to rebound, from ε_p between frames (1/3 ns; in brackets with 2/3 ns):

| | R/32 | R/64 | R/128 |
|---|---|---|---|
| D 300 m/s | 2.9 % (2.4) | 3.4 % (3.0) | 3.7 % (3.3) |
| D 400 m/s | 9.5 % (9.1) | 9.9 % (9.5) | 10.1 % (9.7) |

- **The cap is touched well above 1 %** already at 400 m/s, so C and L are different tests.
- The sum of this work agrees with the solver's own plastic work within 0.6 %. Averages over a frame miss shorter peaks.
- Largest rate: 6·10⁷ s⁻¹ at 400 m/s, in the first ns near the axis.
- Seen in passing: at 400 m/s the bottom row of the block already reaches ε_p 0.04 (0.05 in the outer bottom corner). The block size is therefore a real point at 800 m/s (reported item).

## 5. Judged bins, and the rule on §79's rows (R5)

- u is stored on bins 0–39 (up to 2 R). The last judged bin comes from the contact forces of the R/64 run at every frame up to rebound, written before any ε.
- **R5 passes:** N 200 "too small" and passes the ε rule; N 300 "does not settle"; D 400 "too small". Four planted cases are right too.
- **My reading of the size limit:** the spec says "0.119 R, the largest u of N at 300 m/s on R/64". That value is 0.11891 R. Taken literally, 0.119 would make N at 300 m/s itself "too small" and R5
  would fail. I use the unrounded value. It matters only for a case between 0.1189 and 0.1190 R; I would say so.

All readings (Q1 to Q8) stand at the top of `rs_run.py`.

## 6. Cost and disk

- R/32 to R/128: about 1, 3 and 13–45 min per run. R/256: 2–5 h and about 3 GB each. All runs together below 25 GB at most.
- WSL uses 238 GB of the 390 GB gate. C: has 24 GB free; I stop starting runs if it falls below 10 GB.
