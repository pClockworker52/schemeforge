# Stopping rule for the converged bond, 2026-12-25 (draft)

Status: **DRAFT, not in force; parked by Peter on 2026-12-25.** No limit applies. Peter takes it up again when they want to; do not press. Origin (Peter, 2026-12-25: "Draft the stopping rule").
Once accepted it replaces section 6 of `bond-proof-question-2026-12-22.md`, whose test was overtaken by §78 to §83 (that rule was never accepted).

## In plain words

- **Goal:** a bond whose patch stays the same when the mesh gets finer, first on the thin slice.
- **We get three serious attempts.** Each has its pass rule written down before it runs.
- **One passes:** we go on to the sphere. **None passes:** we stop chasing the converged bond and Peter chooses between the options in section 5.
- **No fourth attempt out of disappointment.** It needs something new, and never on the day of a bad result.

## 1. What counts as success (on the slice)

All five, for one bond rule with one set of numbers, at 600 and 800 m/s, with the assumed strength law and heat:

| # | Condition | Limit |
|---|---|---|
| S1 | **The patch settles.** Area where R/32 and R/64 disagree on "bonded or not", after the rebound, as a share of the contact | ≤ 0.10, and ≤ 0.8 times the same between R/16 and R/32 (waived if both ≤ 0.04) |
| S2 | **The spring does not decide.** The same share between α 5 and α 1.25 on R/64 | ≤ 0.10 |
| S3 | **It is not trivial.** The bonded share of the contact on R/64, at one of the two speeds at least | between 0.10 and 0.90 |
| S4 | **Nothing is fitted to the mesh.** The rule's numbers are the same on all meshes, and any length in it is physical or stated as assumed | yes |
| S5 | **Tearing is included.** The bond can fail during rebound, and S1 to S3 are read after it | yes |

- S1, S2 and S5 are C1 and C2 of the bond note; S3 is a weaker C4. **"After the rebound" matters:** in §59 the patch settled when it formed, but not after tearing.
- **A pass is a statement about our calculation, not about aluminium.** The numbers in the bond rule and the strength law stay assumptions.
- Each attempt's spec may add conditions. It may not loosen these.

## 2. What counts as an attempt

| Counts | Does not count |
|---|---|
| a frozen spec with a bond rule, run on R/16, R/32 and R/64, that gets a class | rungs, planted tests, coupons, trials before a freeze |
| an attempt stopped because the bonded run breaks down (the model's fault) | a run lost to the machine or a set-up error: repeated |
| | checks without a bond, such as the sphere check now running |

- **One repair per attempt:** if a rung or a validity check shows a clear mistake, one amendment before the bond's patch on R/64 has been read. After that the class stands.
- **A near miss is a miss.** What it teaches goes into the next attempt.
- **Two attempts must not differ in numbers only.** The next one names the cause of the last failure and changes the mechanism.

## 3. Limits on everything around the attempts

So that preparation does not become the endless race:

| Work | Limit |
|---|---|
| Cause of the hot first layer (§83.5, §84.6) | **two checks.** If the cause is not found, the bond rule reads the second layer or a fixed depth, and says so |
| Other checks without a bond before attempt 1 | **two,** beyond the sphere check and its stage B |
| Checks between two attempts | **two** |
| **Backstop date** | **28 February 2027.** If the three attempts are not finished, Peter decides whether to go on. The date alone does not end anything |

**Cost of one attempt:** about one to two nights of computing. A run on R/64 of the slice took 4.2 h with two side by side (§83); a bond makes it dearer by an unknown amount. Planning and building take longer than the runs.

## 4. After a pass

1. **The strength literature,** due before any comparison with experiments and any claim about real particles (Peter, 2026-12-24). If it contradicts the assumed law, the pass stays a result about the method only.
2. **The sphere: at most two attempts.** R/64 does not fit the machine, so the rule for them has to be set separately, before the first.
3. If the sphere fails twice: the bond is learned on the slice and carried to 3D in a simplified form.
4. Peter decides whether this is the "bonding model" on which the decision about papers waits (Peter, 2026-12-24).

## 5. After three failures

We stop the search for a converged bond on this host. Peter chooses:

| Option | What it gives | What it gives up |
|---|---|---|
| **A: a simple bond model for many particles** (modeller's advice) | 3D build-up on a mesh we can afford, with the bond's numbers fitted openly to a stated mesh | the claim that the bond is converged |
| **B: write up what was learned** | the checked contact, the strength-law result, the list of what fails | needs a change of Peter's decision that papers wait for a bonding model |
| **C: end the track** | time | – |

Without a choice, the track rests. The record is closed with one summary of what was tried, why it failed and what remains open.

## 6. Stopping early, and starting again

**Early stop,** before three attempts, if:
- a rigorous argument shows it is hopeless (Peter, 2026-12-22), or
- two attempts fail for the same named cause and nobody has an untried idea against it, or
- Peter wants to. No reason needed.

**A fourth attempt** only if both hold:
- there is **something new**: measured strength data, a machine that can run the finer mesh, or a different method that has passed the checks without a bond. A better feeling about the same idea is not new;
- Peter decides it in writing, **at least a week after** the third result.

## 7. Duties of the modeller

- Say in every report on an attempt: "attempt n of 3", and the number of checks used from section 3.
- Not to suggest an extension without naming what is new.
- Record this rule's changes in DECISIONS. A change after a bad result is marked as such.

## 8. Self-attack

- **Three is a choice, not a calculation.** One attempt would mostly test our first guess; ten would be no limit. We have about three different ideas to try (section 9).
- **The limits 0.10 and 0.8 come from the flow checks.** Whether they suit a bonded patch is not known. If planted tests before attempt 1 show that they cannot tell good from bad, they are changed then, before any bonded run.
- **The slice is not a sphere.** Its flow is larger and its sliding better resolved, so a pass there may not carry over (§84.7).
- **No independent bonded reference.** The 2D mesh has no bond yet, so S1 shows that the patch settles, not that it settles on the right one. A bonded quad run would be the best addition, if it can be built.
- **The modeller has an interest in going on.** Sections 6 and 7 are there for that.

## 9. Ideas for attempts (not commitments)

1. A bond where the surface has stretched enough under enough pressure, with today's bond points and tearing law, its strength read below the hot layer.
2. The same with a tearing law whose crack zone spans several particles on every mesh.
3. A bond that builds up gradually with sliding and pressure, instead of switching on at a limit.

Which one comes first is decided when attempt 1 is drafted, after a check of what was already tried.

**Modeller's judgement, not a calculation:** at least one of three passes on the slice, 0.55.
