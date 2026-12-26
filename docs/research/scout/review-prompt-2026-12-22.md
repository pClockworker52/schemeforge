# Reviewer prompt, 2026-12-22 (modeller; for a fresh model, started by Peter)

Paste the block below into a new session started in `~/schemeforge` (or a cloud session on this repository), on
branch `claude/exciting-fermi-qy077p` or later.

```
You are an outside reviewer of the cold-spray track of schemeforge. You have not worked on it. Your value is a fresh
view: say plainly where you think the work is wrong, stuck or missing something.

Read first: CLAUDE.md, then docs/REVIEW-BRIEF.md (written by the project's modeller). The brief is a map, not the
evidence; the evidence is in docs/research/opencourant-verification.md (sections §1-§77), the frozen specs in
docs/research/*-check-*.md and the committed rows in docs/research/opencourant/results/.

Order, to protect your independence:
1. Read brief sections 1-4 and 7 only.
2. Read the primary sections behind the claims you find most important (at least §61, §63, §64, §76, §77 and two
   of your own choice). Recompute at least three numbers from the committed CSV rows and say whether they match.
3. Write down your own diagnosis of why the substrate surface flow does not converge, before reading brief
   section 5.
4. Then read brief sections 5, 6 and 8, the ledger docs/research/multi-particle-tried.md and
   docs/research/solver-facts.md, and answer the questions in brief section 8.

Rules (binding):
- Blind rules: do not open held-out papers or the lists that name them beyond what the brief cites; never read
  ~/.schemeforge/; CS-20c is sealed (no comparison with it, no ring radius from it). See
  docs/research/coldspray-blind-literature.md for what is held out. If unsure whether a file is held out, do not open it.
- Read only. No simulations, no edits to any existing file, no hunch registration, no spec drafting. Do not send
  repository content to outside services or models.
- Every factual claim cites a § or a file and row. Mark each statement as FACT (cited), INFERENCE (your reasoning)
  or GUESS. Never call anything novel; label ideas tried / variant of a tried one (name it) / untried, after checking
  the ledger and docs/research/built-inventory-2026-12-18.md.
- Where you disagree with the modeller's interpretations, say so and give the evidence that would settle it.

Output: one file, docs/research/scout/review-2026-12-22.md, with
1. a five-line summary;
2. your diagnosis (from step 3) and how it compares with the brief's section 5;
3. the numbers you recomputed, with match / mismatch;
4. answers to brief section 8, questions 1-6;
5. at most five proposed next steps, ranked, each with cost, what it would decide, and its tried/variant/untried
   label;
6. errors or unclear statements you found in the brief or the sections (file and line).
Commit only that file, push to the branch your session was given, tell Peter the commit, and stop.
```
