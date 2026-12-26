# Softening-off switch check: deck diff (written by so_cs17.py decks)

Each deck against its section 57.4 source (`~/oc_runs/hvi_fi/decks/<mesh>`); the B16 decks also against section 63 V5's deck (`~/oc_runs/hvi_ss/decks/V5`). Files compared byte for byte: `<name>_0000.rad`, `<name>_0001.rad`, `<name>_hvi.inp`, `facets.txt`. `fi_meta.json` is copied unchanged and not read by the engine.

## D0 (B16, key absent, alpha 5) against `~/oc_runs/hvi_fi/decks/B16`

`AL16_0000.rad`: 4 lines removed, 4 added; bytes 15841123 -> 15841123

```
@@ -159090 +159090 @@
-               0.001                   1               0.895                 933                   0
+               0.001                   1               0.895               1e+20                   0
@@ -303801 +303801 @@
-               0.001                   1               0.895                 933                   0
+               0.001                   1               0.895               1e+20                   0
@@ -321387 +321387 @@
-               0.001                   1               0.895                 933                   0
+               0.001                   1               0.895               1e+20                   0
@@ -324861 +324861 @@
-               0.001                   1               0.895                 933                   0
+               0.001                   1               0.895               1e+20                   0
```

### D0 against section 63 V5 `~/oc_runs/hvi_ss/decks/V5`

byte-identical in all files

## G16 (B16, key all, alpha 5) against `~/oc_runs/hvi_fi/decks/B16`

`AL16_0000.rad`: 4 lines removed, 4 added; bytes 15841123 -> 15841123

```
@@ -159090 +159090 @@
-               0.001                   1               0.895                 933                   0
+               0.001                   1               0.895               1e+20                   0
@@ -303801 +303801 @@
-               0.001                   1               0.895                 933                   0
+               0.001                   1               0.895               1e+20                   0
@@ -321387 +321387 @@
-               0.001                   1               0.895                 933                   0
+               0.001                   1               0.895               1e+20                   0
@@ -324861 +324861 @@
-               0.001                   1               0.895                 933                   0
+               0.001                   1               0.895               1e+20                   0
```

`AL16_hvi.inp`: 0 lines removed, 1 added; bytes 342 -> 362

```
@@ -14,0 +15 @@
+tl.hg_plastic = all
```

### G16 against section 63 V5 `~/oc_runs/hvi_ss/decks/V5`

`AL16_hvi.inp`: 0 lines removed, 1 added; bytes 342 -> 362

```
@@ -14,0 +15 @@
+tl.hg_plastic = all
```

## N16a2 (B16, key absent, alpha 2) against `~/oc_runs/hvi_fi/decks/B16`

`AL16_0000.rad`: 4 lines removed, 4 added; bytes 15841123 -> 15841123

```
@@ -159090 +159090 @@
-               0.001                   1               0.895                 933                   0
+               0.001                   1               0.895               1e+20                   0
@@ -303801 +303801 @@
-               0.001                   1               0.895                 933                   0
+               0.001                   1               0.895               1e+20                   0
@@ -321387 +321387 @@
-               0.001                   1               0.895                 933                   0
+               0.001                   1               0.895               1e+20                   0
@@ -324861 +324861 @@
-               0.001                   1               0.895                 933                   0
+               0.001                   1               0.895               1e+20                   0
```

`AL16_hvi.inp`: 1 lines removed, 1 added; bytes 342 -> 342

```
@@ -14 +14 @@
-tl.hg_alpha = 5
+tl.hg_alpha = 2
```

### N16a2 against section 63 V5 `~/oc_runs/hvi_ss/decks/V5`

`AL16_hvi.inp`: 1 lines removed, 1 added; bytes 342 -> 342

```
@@ -14 +14 @@
-tl.hg_alpha = 5
+tl.hg_alpha = 2
```

## N16a10 (B16, key absent, alpha 10) against `~/oc_runs/hvi_fi/decks/B16`

`AL16_0000.rad`: 4 lines removed, 4 added; bytes 15841123 -> 15841123

```
@@ -159090 +159090 @@
-               0.001                   1               0.895                 933                   0
+               0.001                   1               0.895               1e+20                   0
@@ -303801 +303801 @@
-               0.001                   1               0.895                 933                   0
+               0.001                   1               0.895               1e+20                   0
@@ -321387 +321387 @@
-               0.001                   1               0.895                 933                   0
+               0.001                   1               0.895               1e+20                   0
@@ -324861 +324861 @@
-               0.001                   1               0.895                 933                   0
+               0.001                   1               0.895               1e+20                   0
```

`AL16_hvi.inp`: 1 lines removed, 1 added; bytes 342 -> 343

```
@@ -14 +14 @@
-tl.hg_alpha = 5
+tl.hg_alpha = 10
```

### N16a10 against section 63 V5 `~/oc_runs/hvi_ss/decks/V5`

`AL16_hvi.inp`: 1 lines removed, 1 added; bytes 342 -> 343

```
@@ -14 +14 @@
-tl.hg_alpha = 5
+tl.hg_alpha = 10
```

## G16a2 (B16, key all, alpha 2) against `~/oc_runs/hvi_fi/decks/B16`

`AL16_0000.rad`: 4 lines removed, 4 added; bytes 15841123 -> 15841123

```
@@ -159090 +159090 @@
-               0.001                   1               0.895                 933                   0
+               0.001                   1               0.895               1e+20                   0
@@ -303801 +303801 @@
-               0.001                   1               0.895                 933                   0
+               0.001                   1               0.895               1e+20                   0
@@ -321387 +321387 @@
-               0.001                   1               0.895                 933                   0
+               0.001                   1               0.895               1e+20                   0
@@ -324861 +324861 @@
-               0.001                   1               0.895                 933                   0
+               0.001                   1               0.895               1e+20                   0
```

`AL16_hvi.inp`: 1 lines removed, 2 added; bytes 342 -> 362

```
@@ -14 +14,2 @@
-tl.hg_alpha = 5
+tl.hg_alpha = 2
+tl.hg_plastic = all
```

### G16a2 against section 63 V5 `~/oc_runs/hvi_ss/decks/V5`

`AL16_hvi.inp`: 1 lines removed, 2 added; bytes 342 -> 362

```
@@ -14 +14,2 @@
-tl.hg_alpha = 5
+tl.hg_alpha = 2
+tl.hg_plastic = all
```

## G16a10 (B16, key all, alpha 10) against `~/oc_runs/hvi_fi/decks/B16`

`AL16_0000.rad`: 4 lines removed, 4 added; bytes 15841123 -> 15841123

```
@@ -159090 +159090 @@
-               0.001                   1               0.895                 933                   0
+               0.001                   1               0.895               1e+20                   0
@@ -303801 +303801 @@
-               0.001                   1               0.895                 933                   0
+               0.001                   1               0.895               1e+20                   0
@@ -321387 +321387 @@
-               0.001                   1               0.895                 933                   0
+               0.001                   1               0.895               1e+20                   0
@@ -324861 +324861 @@
-               0.001                   1               0.895                 933                   0
+               0.001                   1               0.895               1e+20                   0
```

`AL16_hvi.inp`: 1 lines removed, 2 added; bytes 342 -> 363

```
@@ -14 +14,2 @@
-tl.hg_alpha = 5
+tl.hg_alpha = 10
+tl.hg_plastic = all
```

### G16a10 against section 63 V5 `~/oc_runs/hvi_ss/decks/V5`

`AL16_hvi.inp`: 1 lines removed, 2 added; bytes 342 -> 363

```
@@ -14 +14,2 @@
-tl.hg_alpha = 5
+tl.hg_alpha = 10
+tl.hg_plastic = all
```

## GJ16 (J16, key all, alpha 5) against `~/oc_runs/hvi_fi/decks/J16`

`AL16_0000.rad`: 4 lines removed, 4 added; bytes 15841123 -> 15841123

```
@@ -159090 +159090 @@
-               0.001                   1               0.895                 933                   0
+               0.001                   1               0.895               1e+20                   0
@@ -303801 +303801 @@
-               0.001                   1               0.895                 933                   0
+               0.001                   1               0.895               1e+20                   0
@@ -321387 +321387 @@
-               0.001                   1               0.895                 933                   0
+               0.001                   1               0.895               1e+20                   0
@@ -324861 +324861 @@
-               0.001                   1               0.895                 933                   0
+               0.001                   1               0.895               1e+20                   0
```

`AL16_hvi.inp`: 0 lines removed, 1 added; bytes 334 -> 354

```
@@ -14,0 +15 @@
+tl.hg_plastic = all
```

## G8 (B8, key all, alpha 5) against `~/oc_runs/hvi_fi/decks/B8`

`AL08_0000.rad`: 4 lines removed, 4 added; bytes 1988230 -> 1988230

```
@@ -19908 +19908 @@
-               0.001                   1               0.895                 933                   0
+               0.001                   1               0.895               1e+20                   0
@@ -37238 +37238 @@
-               0.001                   1               0.895                 933                   0
+               0.001                   1               0.895               1e+20                   0
@@ -39771 +39771 @@
-               0.001                   1               0.895                 933                   0
+               0.001                   1               0.895               1e+20                   0
@@ -40658 +40658 @@
-               0.001                   1               0.895                 933                   0
+               0.001                   1               0.895               1e+20                   0
```

`AL08_hvi.inp`: 0 lines removed, 1 added; bytes 342 -> 362

```
@@ -14,0 +15 @@
+tl.hg_plastic = all
```

## G32 (B32, key all, alpha 5) against `~/oc_runs/hvi_fi/decks/B32`

`AL32_0000.rad`: 4 lines removed, 4 added; bytes 126578443 -> 126578443

```
@@ -1272726 +1272726 @@
-               0.001                   1               0.895                 933                   0
+               0.001                   1               0.895               1e+20                   0
@@ -2455314 +2455314 @@
-               0.001                   1               0.895                 933                   0
+               0.001                   1               0.895               1e+20                   0
@@ -2585796 +2585796 @@
-               0.001                   1               0.895                 933                   0
+               0.001                   1               0.895               1e+20                   0
@@ -2599619 +2599619 @@
-               0.001                   1               0.895                 933                   0
+               0.001                   1               0.895               1e+20                   0
```

`AL32_hvi.inp`: 0 lines removed, 1 added; bytes 342 -> 362

```
@@ -14,0 +15 @@
+tl.hg_plastic = all
```

