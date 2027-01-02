# Law check, amendment 1: hand-over to WSL A (draft, not in force until Peter approves)

Written 2027-01-02 by the modeller, **after** reading part A (mesh, up to R/256; the result is at the end of the spec) and **before** any particle result with the new laws.
Basis: [law-check-2027-01-02.md](law-check-2027-01-02.md), frozen. Reason: Peter's decision to keep modeller and WSL A apart, for short runs too.
On approval its text becomes a dated section at the end of the frozen spec.

## What changes

1. **Who computes.** Part B moves from the cloud machine to WSL A. Cases, readings and limits of part B stay word for word.
2. **New part 0: independent repeat of a few mesh runs.** WSL A writes the two laws into its own engine from the formulas in section 1, without opening `law_check.patch` or the cloud scripts.
3. **New part C: which of the two differences decides?** U is confirmed on R/256, so it runs. It is the follow-up named in section 6 for "only U passes".

## Part 0: repeat (WSL A's own build)

| Check | Limit |
|---|---|
| Rungs of section 2: one element, sheared column | 1 % and 2 % (stress; largest over mean strain: 5 %) |
| Old law H1, R/32, 600 m/s | u as §81, 10⁻⁵ |
| U, 600 m/s, R/32 and R/64; W, 400 m/s, R/32 and R/64 | against the committed rows: u within 0.005, surface stretch within 0.01 (same ε) |
| W, 600 m/s, R/64 | also stops early |

If one fails: stop, no part B or C. Then one of the two builds is wrong, and part A's verdicts are open again.

## Part B: particles, as frozen

- B1: W and U on R/16 and R/32. B2: W on R/64, because W broke on the mesh at 600 m/s. U on R/64 is not needed.
- **Rung before B1:** WSL A builds the slice with body-following layers from `particle-layout-trials-2026-12-30.md` section 2 (outer 0.125 R of the cylinder as rings, square net inside, block as before, no bond) and runs the
  old law on R/16 and R/32. Gap to the mesh to 0.85 R: 0.100 and 0.056, each within 0.015. Two builders will not place every particle alike, hence the wider limit. If it fails: stop and ask.

## Part C: heat swapped (mesh, 600 m/s, R/32, R/64, R/128)

| Case | Strength | Differs from |
|---|---|---|
| **Ux** | S₀ · CT · (1 + (rate/1.7·10⁷)^0.6): U's rate effect, heat weakens everything | U by heat only |
| **Wx** | S₀ · (CT + (rate/10⁸)^0.5): W's rate effect, heat spares the rate part | W by heat only |

Rule and verdicts of section 3, without R/256. Reported as well: the plastic strain along the surface, which with U still changes by 7 % on the finest step.

| Result | Reading |
|---|---|
| Ux settles, Wx does not | the **rate effect** decides: better data above 3·10⁷ 1/s are needed |
| Wx settles, Ux does not | **heat** decides: how hot metal reacts to fast loading must be found out |
| both settle | either one is enough; W is an extreme corner |
| neither | both are needed; U is an extreme corner |

## Prediction (modeller)

- Repeat agrees: 0.85.
- Particles follow U's mesh: 0.75, unchanged. W on the particles settles by itself (R/32 to R/64 at most 0.10 and falling): 0.40. It would not prove that the flow settles (section 4, caution).
- Ux settles 0.60, Wx settles 0.45. Both 0.35, only Ux 0.25, only Wx 0.10, neither 0.30.

What was read for this: part A to R/256, and the paper layer with Ux and Wx. At a mean rate of 4.6·10⁷ 1/s both spread the motion evenly (W does not); at 6.9·10⁷ both collect it in one cell (U less so). The layer has been too pessimistic before.

## Cost

Part 0 and C about 2 h, part B about 5 h or less on WSL A (estimate from the cloud times; WSL A has more cores).
