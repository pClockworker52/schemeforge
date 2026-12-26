# S32-1.25-600 against S32-5-600 (task 2026-12-25-a): full deck difference

```
diff -r decks/S32-5-600/AL32_hvi.inp decks/S32-1.25-600/AL32_hvi.inp
14c14
< tl.hg_alpha = 5
---
> tl.hg_alpha = 1.25
diff -r decks/S32-5-600/ts_meta.json decks/S32-1.25-600/ts_meta.json
2c2
<  "case": "S32-5-600",
---
>  "case": "S32-1.25-600",
29c29
<  "alpha": "5",
---
>  "alpha": "1.25",
```

All other files of the two decks are identical. Starter deck sha256 (first 16): e4070b22e5af9adb.
