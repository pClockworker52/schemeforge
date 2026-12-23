# Heat check: preflight (task 2026-12-23-c, before any run)

Spec: `heat-check-2026-12-23.md`, frozen as drafted in 90d8960, amendment 1 (9b4847a). Scripts: fork `cs14-bondpt` ea8592b6c (`ht_cs29.py`, `ht_run.py`). Engine, starter and
card definition: fork `cs24-fric2d` 53ce98fd6, from 883c8943a (§80's build). **So far only starters were run, no engine.**

**All set-up points hold.**

## 1. Temperature that §80's L runs would have reached (no heat in those runs)

T = 293 K + Σ σ Δε_p / (ρ c_p) per element, up to rebound.

| Run | Largest T | where (x, z before impact) | Largest T in the top row of the block | Largest T in the first 2 ns | Elements at or above 933 K |
|---|---|---|---|---|---|
| L64-600 | **543 K** | 0.51, 0.32 R, in the cylinder | 416 K | 379 K | none |
| L64-800 | **710 K** | 0.55, 0.36 R, in the cylinder | 535 K | 443 K | none |
| L128-600 | 542 K | same place | 413 K | 386 K | none |
| L128-800 | 711 K | same place | 527 K | 453 K | none |

- **Without feedback nothing would melt,** at either speed. The hottest spot lies inside the cylinder, not at the contact edge.
- With heat the soft spots deform more, so the real runs can get hotter. This changes no run.

## 2. The build

- **Temperature:** per integration point, in LAW44's free user variable. CT is taken at the start of the step. At and above T_m the strength is zero, rate part included.
- **Option 1 = H1** (CT on both parts), **option 2 = H2** (CT on the static part only). Acts only in the implicit branch (rate term with exponent 1, no filter, no yield function).
- **Card fields,** in free columns of two existing lines: heat capacity and option on the EPS_MAX line, T0, T_m and exponent on the function line. **Blank = off.** All values are echoed. If only some
  are given, the listing says "HEAT IS OFF".
- **The card definition file had to be extended** for this (radioss2026 format only). It is a separate copy inside the new build's folder; older builds do not see it.
- **Output:** `USR1` = mean and `USR2` = largest temperature over the four integration points of a quad. The writer gave nothing for LAW44 before.
- A rate cap together with heat is coded but neither used nor tested.

```diff
diff --git a/engine/source/materials/mat/mat044/sigeps44.F b/engine/source/materials/mat/mat044/sigeps44.F
index ab86ca2b7..61496b61c 100644
--- a/engine/source/materials/mat/mat044/sigeps44.F
+++ b/engine/source/materials/mat/mat044/sigeps44.F
@@ -146,3 +146,5 @@ C-----------------------------------------------
      .        CA,CB,CN,CC,CP,DPLA,YSCALE,DPDT,
-     .        QA,QB,QC,RCAP,DPCAP,RQCAP
+     .        QA,QB,QC,RCAP,DPCAP,RQCAP,
+     .        TREF,TMEL,TEXP,RHOCP,TS,CT,YLDD,HD
+      INTEGER IHEAT
       LOGICAL LIMPL
@@ -178,2 +180,16 @@ C     cs24: cap of the plastic rate in that rate term (0 = no cap)
       IF (LIMPL .AND. NUPARAM >= 25) RCAP = UPARAM(25)
+C     cs24: adiabatic heating in that rate term (0 = off). UVAR(I,1) is
+C     the temperature. 1: CT on static strength and rate part,
+C     2: CT on the static strength only; no strength at all from TMEL on
+      IHEAT = 0
+      IF (LIMPL .AND. NUPARAM >= 30) IHEAT = NINT(UPARAM(26))
+      IF (IHEAT > 0) THEN
+        TREF  = UPARAM(27)
+        TMEL  = UPARAM(28)
+        TEXP  = UPARAM(29)
+        RHOCP = UPARAM(30)
+        DO I=1,NEL
+          IF (UVAR(I,1) == ZERO) UVAR(I,1) = TREF
+        ENDDO
+      ENDIF
 C-----------------------------------------------
@@ -352,2 +368,17 @@ C       VM - 3G dp = (YLD + H dp) (1 + dp CC / dt), positive root dp
         IF (PLA(I) >= EPMAX) H(I) = ZERO
+        YLDD = YLD(I)
+        HD   = H(I)
+        IF (IHEAT > 0) THEN
+C         temperature of the start of the step
+          TS = MIN(ONE,MAX(ZERO,(UVAR(I,1)-TREF)/(TMEL-TREF)))
+          CT = ONE - TS**TEXP
+          IF (TS >= ONE) CT = ZERO
+          YLD(I) = YLD(I)*CT
+          H(I)   = H(I)*CT
+          IF (IHEAT == 1 .OR. TS >= ONE) THEN
+            YLDD = YLDD*CT
+            HD   = HD*CT
+          ENDIF
+          SIGY(I) = YLD(I)
+        ENDIF
         DPLA = ZERO
@@ -355,4 +386,4 @@ C       VM - 3G dp = (YLD + H dp) (1 + dp CC / dt), positive root dp
           DPDT = CC / MAX(EM20,TIMESTEP)
-          QA   = H(I)*DPDT
-          QB   = G3 + H(I) + YLD(I)*DPDT
+          QA   = HD*DPDT
+          QB   = G3 + H(I) + YLDD*DPDT
           QC   = VM - YLD(I)
@@ -364,4 +395,10 @@ C         above the cap: constant factor 1 + RCAP CC, dp >= RCAP dt
             DPLA  = MAX(DPCAP, (VM - YLD(I)*RQCAP)/(G3 + H(I)*RQCAP))
+            IF (IHEAT > 0) DPLA = MAX(DPCAP,(VM-YLD(I)-YLDD*RCAP*CC)
+     .                                /(G3+H(I)+HD*RCAP*CC))
           ENDIF
           YLD(I) = VM - G3*DPLA
+          IF (IHEAT > 0) THEN
+            YLD(I)    = MAX(ZERO,YLD(I))
+            UVAR(I,1) = UVAR(I,1) + YLD(I)*DPLA/RHOCP
+          ENDIF
           R    = YLD(I) / MAX(VM,EM20)
diff --git a/engine/source/output/anim/generate/dfuncc.F b/engine/source/output/anim/generate/dfuncc.F
index 7f128c67d..b1ad66def 100644
--- a/engine/source/output/anim/generate/dfuncc.F
+++ b/engine/source/output/anim/generate/dfuncc.F
@@ -356,2 +356,19 @@ c----         USER VARIABLES from 1 to 5
               ENDDO
+            ELSEIF((IFUNC == 20.OR.IFUNC == 21).AND.MLW == 44)THEN
+C             cs24: LAW44 temperature, USR1 mean, USR2 largest value
+C             over the integration points
+              DO I=LFT,LLT
+                VALUE = ZERO
+                DO IR=1,NPTR
+                  DO IS=1,NPTS
+                    UVAR => ELBUF_TAB(NG)%BUFLY(1)%MAT(IR,IS,1)%VAR
+                    IF (IFUNC == 20) THEN
+                      VALUE = VALUE + UVAR(I)/(NPTR*NPTS)
+                    ELSE
+                      VALUE = MAX(VALUE,UVAR(I))
+                    ENDIF
+                  ENDDO
+                ENDDO
+                FUNC(EL2FA(NN3+NFT+I)) = VALUE
+              ENDDO
             ELSEIF(IFUNC == 25)THEN
diff --git a/hm_cfg_files/config/CFG/radioss2026/MAT/matl44_cowper.cfg b/hm_cfg_files/config/CFG/radioss2026/MAT/matl44_cowper.cfg
index fde25a404..4b59bfee2 100644
--- a/hm_cfg_files/config/CFG/radioss2026/MAT/matl44_cowper.cfg
+++ b/hm_cfg_files/config/CFG/radioss2026/MAT/matl44_cowper.cfg
@@ -50,2 +50,8 @@ ATTRIBUTES(COMMON) {
     YLD_SCALE                       = VALUE(FLOAT, "Yield function scale factor");    
+    // cs24: plastic heating
+    MAT_HCP                         = VALUE(FLOAT, "Heat capacity per mass");
+    MAT_IHEAT                       = VALUE(INT,   "Heat softening option");
+    MAT_HT0                         = VALUE(FLOAT, "Start temperature");
+    MAT_HTM                         = VALUE(FLOAT, "Melting temperature");
+    MAT_HTEXP                       = VALUE(FLOAT, "Softening exponent");
 
@@ -101,2 +107,7 @@ SKEYWORDS_IDENTIFIER(COMMON)
     YLD_SCALE                       = 5117; 
+    MAT_HCP                         = -1;
+    MAT_IHEAT                       = -1;
+    MAT_HT0                         = -1;
+    MAT_HTM                         = -1;
+    MAT_HTEXP                       = -1;
     MAT_SIG2_yc                     = 6028;
@@ -328,3 +339,3 @@ FORMAT(radioss2026) {
     COMMENT("#            EPS_MAX               EPST1               EPST2");
-    CARD("%20lg%20lg%20lg",MAT_EPS,MAT_ETA1,MAT_ETA2); 
+    CARD("%20lg%20lg%20lg%20lg%10d",MAT_EPS,MAT_ETA1,MAT_ETA2,MAT_HCP,MAT_IHEAT); 
     //
@@ -334,3 +345,3 @@ FORMAT(radioss2026) {
     }
-    FREE_CARD(Optional_card,"%10d%10s%20lg",YLD_FUNC,_BLANK_,YLD_SCALE);
+    FREE_CARD(Optional_card,"%10d%10s%20lg%20lg%20lg%20lg",YLD_FUNC,_BLANK_,YLD_SCALE,MAT_HT0,MAT_HTM,MAT_HTEXP);
 
diff --git a/starter/source/materials/mat/mat044/hm_read_mat44.F b/starter/source/materials/mat/mat044/hm_read_mat44.F
index 5ebd09dd3..e2410bfd0 100644
--- a/starter/source/materials/mat/mat044/hm_read_mat44.F
+++ b/starter/source/materials/mat/mat044/hm_read_mat44.F
@@ -88,6 +88,6 @@ C-----------------------------------------------
       LOGICAL :: IS_AVAILABLE,IS_ENCRYPTED
-      INTEGER :: ILAW,ICC,ISRAT,Ivflag,IFLAG
+      INTEGER :: ILAW,ICC,ISRAT,Ivflag,IFLAG,IHEAT,IHEATI
       my_real :: RHO0,RHOR,E,NU,CA,CB,CN,G,A1,BULK,EPSM,SIGM,EPSR1,EPSR2,
      .           EPSP_REF,FISOKIN,CP,CC,ASRATE,EPSGM,YLD_SCALE,YLD_SCALE_UNIT,
-     .           CB0,RM,AG,CN0,RCAP
+     .           CB0,RM,AG,CN0,RCAP,TREF,TMEL,TEXP,HCP
 C=======================================================================
@@ -134,2 +134,8 @@ c
       CALL HM_GET_FLOATV('YLD_SCALE' ,YLD_SCALE,IS_AVAILABLE, LSUBMODEL, UNITAB)
+C     cs24: heat fields (kg, m, s, K; not converted), all blank = off
+      CALL HM_GET_FLOATV('MAT_HCP'   ,HCP      ,IS_AVAILABLE, LSUBMODEL, UNITAB)
+      CALL HM_GET_INTV  ('MAT_IHEAT' ,IHEATI   ,IS_AVAILABLE, LSUBMODEL)
+      CALL HM_GET_FLOATV('MAT_HT0'   ,TREF     ,IS_AVAILABLE, LSUBMODEL, UNITAB)
+      CALL HM_GET_FLOATV('MAT_HTM'   ,TMEL     ,IS_AVAILABLE, LSUBMODEL, UNITAB)
+      CALL HM_GET_FLOATV('MAT_HTEXP' ,TEXP     ,IS_AVAILABLE, LSUBMODEL, UNITAB)
 c--------------------------------------------------
@@ -235,2 +241,8 @@ C     unsmoothed linear rate term it is the cap of the plastic rate (0 = off)
      .  RCAP = MAX(ZERO,YLD_SCALE)
+      IHEAT = 0
+      IF (IFUNC(1) == 0 .AND. CC > ZERO .AND. CP == ONE .AND.
+     .    ISRAT == 0 .AND. Ivflag /= 1 .AND. ICC == 1 .AND.
+     .    (IHEATI == 1 .OR. IHEATI == 2) .AND. HCP > ZERO .AND.
+     .    TREF > ZERO .AND. TMEL > TREF .AND. TEXP > ZERO)
+     .  IHEAT = IHEATI
       IF (IFUNC(1) == 0) THEN 
@@ -256,3 +268,3 @@ c-----------------
 c-----------------
-      NUPARAM = 25
+      NUPARAM = 30
       IF (IFUNC(1) > 0) THEN 
@@ -291,2 +303,7 @@ c-----------------
       UPARAM(25) = RCAP
+      UPARAM(26) = IHEAT
+      UPARAM(27) = TREF
+      UPARAM(28) = TMEL
+      UPARAM(29) = TEXP
+      UPARAM(30) = RHO0*HCP
 c-----------------
@@ -346,2 +363,8 @@ c-----------------
         IF (RCAP > ZERO) WRITE(IOUT,1400) RCAP
+        IF (IHEAT > 0) THEN
+          WRITE(IOUT,1500) IHEAT,HCP,TREF,TMEL,TEXP
+        ELSEIF (IHEATI /= 0 .OR. HCP /= ZERO .OR. TREF /= ZERO .OR.
+     .          TMEL /= ZERO .OR. TEXP /= ZERO) THEN
+          WRITE(IOUT,1510)
+        ENDIF
       ENDIF     
@@ -405,2 +428,12 @@ c-----------------------------------------------------------------------
      & 5X,'CAP OF THE PLASTIC RATE (RATE TERM). . =',1PG20.13/)
+ 1500 FORMAT(
+     & 5X,'PLASTIC HEATING, SOFTENING OPTION. . . =',I10/
+     & 5X,'     1  STATIC STRENGTH AND RATE PART'/
+     & 5X,'     2  STATIC STRENGTH ONLY'/
+     & 5X,'HEAT CAPACITY PER MASS . . . . . . . . =',1PG20.13/
+     & 5X,'START (REFERENCE) TEMPERATURE. . . . . =',1PG20.13/
+     & 5X,'MELTING TEMPERATURE. . . . . . . . . . =',1PG20.13/
+     & 5X,'SOFTENING EXPONENT . . . . . . . . . . =',1PG20.13/)
+ 1510 FORMAT(
+     & 5X,'** HEAT FIELDS INCOMPLETE OR NOT USABLE: HEAT IS OFF **'/)
 c-----------------------------------------------------------------------
```

## 3. Decks and starters

One starter run per deck type (H1 and H2 on R/64, H1 on R/128, H2 on R/256, factor 0.45, R1, R2, R3, R4): **0 errors**, one warning each (1881, no rate filter; intended). Byte diff:

| Deck | Differs from §80's / §79's in |
|---|---|
| R4 | nothing |
| H1, H2 | the five heat fields and the two output lines |
| R1 to R3 | also A and B times 0.857; R2 and R3 end time 16 ns, R3 number of quads and speed |

## 4. References and the rule

- `scripts/heat_layer_check.py` rerun: all numbers of the spec's rungs are reproduced.
- **R6 passes** on §80's rows: L "settles" at 600 and 800 m/s, C at 600 "does not settle". The rule is §80's code, unchanged.
- All readings (H-a to H-h) stand at the top of `ht_run.py`. The one that matters: above 933 K the strength is zero, so plastic work "above 933 K" is zero by the law. I therefore also report the work done in elements that
  melt at some time.

## 5. Cost and disk

- Stage A about 1 h; R/256 about 1.5 h each, up to four. About 5 GB for A, 3 GB per R/256 run: at most about 20 GB.
- WSL uses 248 GB of the 390 GB gate. C: has 29 GB free.
