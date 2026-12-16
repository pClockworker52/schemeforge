# Viscous hourglass check: deck diff (written by vh_cs18.py decks)

## V16 (against `~/oc_runs/hvi_fi/decks/B16`)

`AL16_hvi.inp`: 0 lines removed, 1 added; bytes 342 -> 363

```
@@ -14,0 +15 @@
+tl.hg_form = viscous
```

## V16v2 (against `~/oc_runs/hvi_fi/decks/B16`)

`AL16_hvi.inp`: 0 lines removed, 2 added; bytes 342 -> 384

```
@@ -14,0 +15,2 @@
+tl.hg_form = viscous
+tl.hg_visc_alpha = 2
```

## V16v10 (against `~/oc_runs/hvi_fi/decks/B16`)

`AL16_hvi.inp`: 0 lines removed, 2 added; bytes 342 -> 385

```
@@ -14,0 +15,2 @@
+tl.hg_form = viscous
+tl.hg_visc_alpha = 10
```

### V16v10 against V16's deck

`AL16_hvi.inp`: 0 lines removed, 1 added; bytes 363 -> 385

```
@@ -15,0 +16 @@
+tl.hg_visc_alpha = 10
```

## V16v20 (against `~/oc_runs/hvi_fi/decks/B16`)

`AL16_hvi.inp`: 0 lines removed, 2 added; bytes 342 -> 385

```
@@ -14,0 +15,2 @@
+tl.hg_form = viscous
+tl.hg_visc_alpha = 20
```

### V16v20 against V16's deck

`AL16_hvi.inp`: 0 lines removed, 1 added; bytes 363 -> 385

```
@@ -15,0 +16 @@
+tl.hg_visc_alpha = 20
```

## VJ16 (against `~/oc_runs/hvi_fi/decks/J16`)

`AL16_hvi.inp`: 0 lines removed, 1 added; bytes 334 -> 355

```
@@ -14,0 +15 @@
+tl.hg_form = viscous
```

## V8 (against `~/oc_runs/hvi_fi/decks/B8`)

`AL08_hvi.inp`: 0 lines removed, 1 added; bytes 342 -> 363

```
@@ -14,0 +15 @@
+tl.hg_form = viscous
```

## V32 (against `~/oc_runs/hvi_fi/decks/B32`)

`AL32_hvi.inp`: 0 lines removed, 1 added; bytes 342 -> 363

```
@@ -14,0 +15 @@
+tl.hg_form = viscous
```

## B0 (against `~/oc_runs/hvi_fi/decks/B16`)

`AL16_0001.rad`: 1 lines removed, 1 added; bytes 240 -> 240

```
@@ -3 +3 @@
-   6.66666666667e-08
+   1.66666666667e-08
```

## B1a (against `~/oc_runs/hvi_fi/decks/I0P/CWFA05tlb`)

byte-identical to the source in all files

## B1b (against `~/oc_runs/hvi_fi/decks/I0P/CWFA05tlb`)

`CWFA05tlb_hvi.inp`: 0 lines removed, 1 added; bytes 392 -> 413

```
@@ -14,0 +15 @@
+tl.hg_form = viscous
```

## B2 (against `~/oc_runs/hvi_fi/decks/I0/CWFA05tlb`)

`CWFA05tlb_0001.rad`: 1 lines removed, 1 added; bytes 151 -> 151

```
@@ -3 +3 @@
-             1.7e-08
+   2.00000000000e-09
```

`CWFA05tlb_hvi.inp`: 0 lines removed, 2 added; bytes 364 -> 410

```
@@ -14,0 +15,2 @@
+tl.hg_form = viscous
+tl.hg_dump = 100 200 300
```

## B3v (against `~/oc_runs/hvi_fi/decks/B16`)

`AL16_0001.rad`: 1 lines removed, 1 added; bytes 240 -> 240

```
@@ -3 +3 @@
-   6.66666666667e-08
+   1.66666666667e-08
```

`AL16_hvi.inp`: 0 lines removed, 2 added; bytes 342 -> 391

```
@@ -14,0 +15,2 @@
+tl.hg_form = viscous
+tl.hg_dump = 6000 6000 6000
```

