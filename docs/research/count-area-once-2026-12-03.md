# Count-area-once bond: design and check, 2026-12-03 (frozen)

Status: **frozen 2026-12-03 (Peter: "freeze"), as drafted in 36c702b.** Nothing below had been built, run or
computed at the freeze. `kind = check` (engine change plus its check); no hunch, no budget slot. Basis: cohesive-work check FAIL
(cohesive-work-check-2026-12-02.md verdict, §50–§51; DECISIONS 2026-12-03), outcome rule §5 there.

**Why.** The cs12 law (formalism eq. 12) gives every bonded cross pair the area s²: cap σ_B s², d₀ = σ_B s²/k,
G_c s². A face particle bonds every partner that meets the activation conditions, so the area a particle carries is
s² × (number of its bonded partners). Aligned faces: 1 partner, booked 1.0000 G_c A₀. Half-shifted faces: 4 diagonal
partners, booked 4.0000 G_c A₀ on every mesh, work done 2.81 / 3.48 / 3.75 G_c A₀. In an impact the local registration
of the two lattices varies, so the bond's strength and energy per physical area vary by up to 4×. **Goal:** each face
particle's area is counted once, however many partners it bonds.

## 1. Design (engine change in the `sph-hvi-contact` fork, branch `cs12`)

**D1. Area weight per pair.** Each bonded pair gets a weight α_ij ∈ [0, 1], frozen at activation. The whole pair law
is scaled by it, with the opening scales unchanged:

  stiffness α_ij k, cap α_ij σ_B s² (stick cap α_ij τ_B s²), d₀ = σ_B s²/k and δ_c unchanged, G = α_ij · ½ σ_B δ_c s².

So a pair with α_ij = ¼ is a quarter of a bond with the same traction-separation curve per area. The repulsive contact
penalty is **not** scaled; it stays as now.

**D2. Shares.** For particle i, C_i is its set of cross-body pairs that pass every activation condition this cycle,
plus its intact bonded pairs (D < 1). Shares w_ij = φ(r_ij) / Σ_{k ∈ C_i} φ(r_ik), with φ the SPH kernel at the pair
distance, so Σ_j w_ij = 1. Pair quota q_ij = ½ (w_ij + w_ji).

**D3. Budget.** Each face particle has the budget 1 (its represented area s²). Its free budget is
B_i = 1 − Σ α over its intact bonds (D < 1); a torn bond (D = 1, or released by the list sweep) returns its α. New
activations in one cycle are set in two passes, independent of thread order:
  pass 1: q_ij for every newly activating pair; Q_i = Σ of the new q_ij of particle i;
  pass 2: α_ij = q_ij · min(1, B_i / Q_i, B_j / Q_j).
A pair with α_ij < 10⁻⁶ is not bonded (stays in contact state).

**D4. Key and neutrality.** New key `bond.area` = `pair` (default; the current law, byte-identical) or `share`. With
`pair`, α ≡ 1 and no new code path runs. Per-pair record grows by one slot (α); `out.pairs` writes α (file v3 with
`share`). Symmetry-ghost pairs carry the α of their original pair; shares count ghost partners like real ones.

**D5. Booking.** W_b, E_b, W_s and the list-release booking use α_ij G_c (and α-scaled forces), so the global sums stay
per physical area.

**What it does in the check geometry (worked out from D1–D3, before any run; all pairs of a face activate in the
same cycle there):**
- aligned: every face particle has one partner, w = 1, α = 1: identical to `pair`;
- half-shifted interior: 4 equidistant partners, w = ¼ on both sides, α = ¼, so 4 × ¼ = 1 per particle;
- Σ α over all pairs = ½ (N_lower + N_upper), with N the number of face particles that have at least one bond. Both
  blocks have n × n face particles and all of them bond, so Σ α s² = n² s² = (6 µm)² on every registration.

**Known limits, stated now.**
- **Edges are resolution-limited.** Each bonded particle brings its full s², also where half of its square hangs over
  the other face's edge. Against the geometric overlap (6 µm − s/2)², the half-shifted patch then books
  n²/(n − ½)² = 1.19 / 1.09 / 1.04 at s = 1 / 0.5 / 0.25 µm (first order in s). This is why the judged reference
  below is the represented area n² s², and the overlap is reported.
- **Progressive activation in impacts.** A particle that bonds its first partner alone takes the whole budget; later
  partners get none until that bond tears. The area then stays with the first partner, which is the intended
  "persistent" behaviour, but whether the result converges in an impact is not tested here.
- **ρ_W is not fixed by construction.** D1 makes the booked energy count once; whether the work done follows
  (diagonal pairs open partly tangentially, δ = √(g² + |δ_t|²)) is what the runs test.

## 2. Check

**Engine:** `38639859c` plus D1–D5 (new commit on `cs12`, hash named in the preflight). Deck as the cohesive-work check
with all four amendments (D-3 keys and stretch, blocks 6 × 6 × 4 µm, δ_p = 0.01 µm and δ_c = 0.02 µm fixed in µm, approach
to g = +δ_p, press at 5 m/s, validity on the pre-pull residual 0.05 G_c A, press per step ≤ 0.1 δ_p), `bond.area =
share`.

- **Meshes:** s = 1, 0.5, 0.25 µm.
- **Registrations:** A (aligned), O (upper block shifted by (s/2, s/2)) and three **random** offsets R1–R3 (Peter,
  chat 2026-12-03: "why not randomized?"). The fractional offsets (Δx, Δy)/s were drawn uniformly in [0, 1)² with
  Python `random.Random(20261203)` before the freeze and are fixed here: **R1 (0.881, 0.045), R2 (0.175, 0.271),
  R3 (0.086, 0.896)**. The same fractions on every mesh, so each registration is followed across meshes. 15 runs.
- **Rotation arm (reported only):** upper block rotated in plane by 9.6° (drawn from the same generator, uniform in
  [5°, 40°)) about the face centre, s = 0.5 µm, one run. Within one patch the registration then varies from place to
  place, as in an impact; its edges overhang more, so it is not judged.
- **Judged:** ρ_W = W_sep / (G_c A_rep) and ρ_B = W_b / (G_c A_rep), A_rep = n² s² = (6 µm)², W_sep, W_b and G_c as
  the cohesive-work check §2 with its amendments.
- **Reported:** ρ with the geometric overlap; Σ α per face particle (min, max); pairs with α < 1 by type (interior,
  edge, corner); pairs released by the sweep; the time and opening at full separation; item 2 (slide and reopen,
  stick on, O and R1 at s = 0.5 µm).

**Rule.** **Pass** if on all 15 runs |ρ_W − 1| ≤ 0.05 and |ρ_B − 1| ≤ 0.05. **Fail** otherwise. **Not determinable**
if a run fails its validity test, or a model check fails.

**Model checks (before any new run is read).**
- **M0 neutrality:** `bond.area = pair` gives byte-identical rows to `38639859c` on D-3 and on the §51 O1 deck;
  T-A0 55/55.
- **M1 aligned:** A1 with `share` reproduces A1 with `pair` (α = 1 on every pair; ρ_B, ρ_W equal to the §50 values to
  round-off).
- **M2 budgets:** on O1, every face particle has Σ α ≤ 1 + 10⁻¹², and Σ α over pairs = n² to round-off.

## 3. Outcome rule (fixed before any run)

- **Pass:** `share` becomes the bond-area mode for later bonded runs. The bonded impact rerun (one deck of CS-23,
  R/16 and R/32, the bonded/torn switch of §31) is the next candidate check; Peter decides.
- **Fail:** recorded in multi-particle-tried.md with the failing registration. The next candidate is a facet-based
  bond (bond state on substrate skin facets with reference area, the particle side interpolated); Peter decides.
- No bonded impact run is made for this check.

## 4. Facts check (coldspray-procedure.md, before the freeze)

- **Covered:** bond law and keys (solver-facts §4); the stick law and its booking (§37–§38); list release at
  r > 2.51 s (§3); cohesive-work decks and validity tests (§50–§51).
- **Never used before:** a per-particle accumulator across pairs inside the bond update (two-pass activation);
  α in the stick cap; ghost pairs with a shared α (**no deck with bonded ghost pairs has run with stick on**,
  solver-facts §4; the check decks have none, so this is code-read only until an impact run).
- **To be answered by the preflight:** where activation is decided per pair (file:line), whether all activations of
  one cycle can be collected before any is applied, whether the SPH kernel value at r_ij is available there.

## 5. Exposure disclosure

The modeller has seen the §50 and §51 rows (all ratios above) and the D-3 values. The worked numbers in §1 follow from
D1–D3 and the deck geometry; no run with `share` exists.

## 6. Prediction (modeller, judgment, before any run)

- **Pass: 0.4.**
- ρ_B within 5 % on all 15: 0.75 (by construction, unless activation is not simultaneous on a random offset).
- ρ_W within 5 % on A and O: 0.6; on all three random offsets: 0.45.
- M0 byte-identical on the first try: 0.7.

## 7. Who does what

WSL A, task to be written after the freeze: preflight (§4) committed first; code on `cs12` with M0 before any `share`
run; script and model checks; runs; rows `count_area_{decks,runs,verdict}.csv`; write-up §52. Cost: a code change of
the order of the stick law (§37), 15 runs of minutes each plus the rotation run.

## Decisions taken in drafting (Peter, chat 2026-12-03)

1. **Torn bonds return their budget** (D3): "yes. I imagine strong shear between particles and this could break bonds
   but a new particle could be right around the corner."
2. **Judged reference A_rep = n² s² = (6 µm)²**, overlap reported: "I have no better idea."
3. **Random registrations** instead of one hand-picked offset: R1–R3 judged, rotation reported (§2).

## Amendment 1 (2026-12-04, Peter: "Write b"; before any code or run): under-count pre-check first

*Found by WSL A at the preflight (task 2026-12-03-c, `count_area_preflight.md` §6; fork `44a0b82e8`, geometry model,
no engine run). Reproduced by the modeller with an independent model (`scripts/ca_share_model_check.py`).* Three errors
in this spec:
1. **R1, R3 framed wrongly.** Offsets drawn in [0, 1)² shift the whole block: at 0.881 s the upper block overhangs one
   column, so one column (R1) or row (R3) per block has no partner. Bonded n(n − 1), Σα/n² = 0.83 / 0.92 / 0.96. The
   §1 sentence "both blocks have n × n face particles and all of them bond" holds for A, O and R2 only.
2. **D2–D3 lose budget at edges on O.** Where Q > 1 (edge and corner partners) the cap cuts α: Σα/n² = 0.857 / 0.923 /
   0.960 with simultaneous activation, 0.804 / 0.893 / 0.944 staged by p_E (which acts on min p_n, ∝ partner count).
   M2 fails by construction. The §1 worked numbers assumed no cut.
3. **Under-count (new, model only).** A pair activates only when r < s. After a press to g = −δ_p on the nearest
   pair, the lateral window is about 0.2–0.3 s. With uniform registration (every judged deck) every particle has the
   same nearest partner, so this never showed. With the rotation arm (9.6°), the model bonds **8 of 144** face
   particles at s = 0.5 µm and **72 of 576** at s = 0.25 µm. This affects `pair` and `share` alike: count-area-once
   removes the over-count, not this.

The model is static (rigid faces pressed to g = −δ_p); the engine press is a moving, deforming boundary, so the bonded
fraction in a run may differ. **Before any code, the under-count is checked in the engine.**

**Pre-check U (reported rows, fixed rule below; engine `38639859c`, `pair` law, no code change):**
- Decks: the §51 decks (cohesive-work amendments 1–4, D-3 keys and stretch, approach to g = +δ_p on the nearest cross
  pairs, press at 5 m/s to g = −δ_p on them, hold, pull) with the upper block rotated in plane by **9.6°** about the
  face centre (the angle drawn in §2). **s = 0.5 and 0.25 µm** (U05, U025). Card-level diff against A05 / A025.
- Reported: number of bonded pairs; bonded face particles lower / upper (count and fraction of n²); ρ_B, ρ_W against
  A_rep = (6 µm)² and against the overlap of the two rotated squares; the press force at end of press against A05 /
  A025; validity as the cohesive-work check (pre-pull residual 0.05 G_c A, press per step ≤ 0.1 δ_p).
- **Rule (fixed now), on f = bonded lower face particles / n² at s = 0.5 µm:**
  - **f < 0.5: under-count confirmed.** The `share` build (D1–D5) is not made. The modeller drafts a facet-type bond
    spec (activation on the face-normal gap within a lateral range, opening measured from the gap at bonding,
    one-sided shares); Peter freezes.
  - **f ≥ 0.9: no under-count in the engine.** The modeller drafts amendment 2 (option A: R1, R3 mapped to [−½, ½)²
    as R1 (−0.119, 0.045), R3 (0.086, −0.104); shares and budget on the lower body only, which the model gives
    Σα/n² = 1.0000 on every registration and order); Peter freezes; then task 2026-12-03-c resumes at step 3.
  - **0.5 ≤ f < 0.9:** Peter decides.
- **Prediction (modeller, before the runs):** f < 0.5: 0.75; f at s = 0.25 µm larger than at 0.5 µm: 0.7 (model
  0.056 → 0.125).

WSL A's minor defaults (preflight Q2: A_b scaled by α; Q3: the ghost reading of §5) are accepted for any later build.
Nothing in §1–§6 above is changed by this amendment; the 15-run check is suspended until the rule above sends it on.

## Outcome of pre-check U (2026-12-04, cloud, from WSL A's rows; verification §52)

**f = 8 / 144 = 0.0556 < 0.5: under-count confirmed.** Checked by the modeller against `count_area_u_judged.csv`.
U025: 72 / 576 = 0.125. Both runs valid (R_pre ≤ 0.00016 G_c A_rep). The engine counts equal the static model to the
particle. ρ_B = f (each bonded pair books s² G_c) and the work done follows it (ρ_W 0.0551 / 0.1238). The press force
at the end of the press is 0.045 / 0.062 of the aligned decks': the repulsive contact also carries the press on the
few near-aligned pairs. By the amendment-1 rule the `share` build is not made; the modeller drafts a facet-type bond
spec. Prediction: f < 0.5 (0.75) right; f rises with refinement (0.7) right.

## Amendment 2 (2026-12-04, Peter: "3"; before any run): pre-check F, load-driven press

**Why.** §52 pressed kinematically: the block stopped at g = −δ_p on the nearest pair, so only near-aligned pairs
engaged (press force 0.045 / 0.062 of A). In an impact the penetration is load-driven: the faces approach until the
engaged pairs carry the load, so more pairs may engage. The scope of the facet-type work depends on how many:
facet bond only (contact stays), or facet bond and facet contact.

**Pre-check F (engine `38639859c`, `pair` law, no code change):**
- Decks: the U05 / U025 geometry (rotated 9.6°, §52) and, as control, the A05 geometry, with the press replaced by a
  **prescribed normal force** on the upper block's top layer: linear ramp from 0 to F over 2 ns from the U/A press
  start, then hold F for 4 ns. **No pull.** Bond keys as §52 (bonds may form during the hold).
- Loads: **F₁ = F_A** (the end-of-press force of the §50 aligned run of the same mesh: 4.114·10⁻² N at s = 0.5 µm,
  8.210·10⁻² N at s = 0.25 µm; about 1.1 and 2.3 GPa on (6 µm)²) and **F₄ = F_A / 4**.
- Runs: FA05 (A geometry, F₁; control), FU05-1, FU05-4, FU025-1, FU025-4. Five runs.
- If no deck key applies a prescribed force to a node group without a code change, stop and ask.

**Quantities, at the end of the hold:**
- **f_F** = lower face particles with at least one bonded pair / n² (judged by the rule below);
- load-carrying fraction: lower face particles with at least one pair at g < 0;
- β = bonded pairs / n² (the pair law's booked area per A_rep; > 1 means over-count);
- the mean normal approach of the faces beyond first contact, and its ratio to δ_p;
- the upper block's rigid-body kinetic energy against the work of the load (settling), and the largest equivalent
  plastic strain in either block (yield).

**Validity:** normal termination; settled (rigid-body kinetic energy at the end ≤ 0.01 of the load's work); and
**not yielded** (largest equivalent plastic strain ≤ 0.02). A run that fails is reported, not used.

**Model check M-F (before any U run is read):** FA05 gives f_F = 1 and β = 1, and an approach within 25 % of δ_p
(the force F_A was produced by an approach of δ_p in §50).

**Rule (fixed now), on f_F of FU05 at the largest valid load (F₁; F₄ if F₁ is invalid; not determinable if both are
invalid):**
- **f_F ≥ 0.9:** under load the faces engage everywhere. Next: facet-type **bond only** (contact unchanged).
- **f_F < 0.5:** the contact itself leaves most of the face unloaded. Next: facet-type **bond and contact**.
- **0.5 ≤ f_F < 0.9:** Peter decides.
In each branch, the modeller drafts the spec and Peter freezes it. FU025 is reported (mesh trend), not judged.

**Prediction (modeller; rigid-face estimate: the engaged fraction ≈ 2π Δ/s with approach Δ ≈ √(δ_p s/π) at F₁):**
- f_F (FU05-1) ≈ 0.5; within [0.3, 0.8]: 0.6; ≥ 0.9: 0.15; < 0.5: 0.45;
- f_F rises with refinement (FU025-1 > FU05-1): 0.7;
- β (FU05-1) > f_F (some particles bond more than one partner): 0.6;
- F₁ yields (plastic strain > 0.02) on at least one U run: 0.4.

## Amendment 3 (2026-12-04, before any F run; questions from WSL A, task 2026-12-04-b)

*Found by WSL A (preflight, no run):* (1) the stretch to λ = 1.3 already takes both blocks to an equivalent plastic
strain of 0.1712 (§50 A05, §52 U05), so amendment 2's yield limit 0.02 fails every run before the load; (2) every
particle of both blocks has prescribed x, y, z velocity for the whole run (decks since §50), so a load cannot move
anything; freeing the upper block's z after the stretch releases about 1.4·10⁻⁶ J of stored energy against a load work
of about 4·10⁻¹⁰ J.

*Amended reading (modeller, adopted):*
- **Upper block rigid from the press start** (WSL A's option (c)): an /RBODY over the whole upper block, the force on
  its main node, its rotation locked (translation in z only; x, y held). The lower block stays fully prescribed as in
  §52. The test is then the engagement of two rigid, stretched lattices under the penalty contact, which is exactly
  the question (and the modeller's estimate).
- **Yield:** dropped as a validity condition (neither block can deform after the press start). The largest plastic
  strain per block at press start and end of hold is reported.
- **Settling (replaces the kinetic-energy test):** over the last 1 ns of the hold, the mean contact force on the
  lower body is within 5 % of F, and the approach varies by ≤ 10 % of its mean. If a run fails this with the 4 ns
  hold, it is rerun once with a 12 ns hold; that rerun is the one used.
- **M-F:** unchanged in intent (FA05 bonds every face particle, β = 1, approach within 25 % of δ_p).
- **Rule, revised before any run.** A rigid lattice is a lower bound on engagement: in an impact the face particles
  also move individually, which can only add engaged pairs. So only the upper branch is conclusive:
  - **f_F ≥ 0.9:** facet-type **bond only** (contact unchanged);
  - **f_F < 0.9:** Peter decides between facet bond and contact, and a check with deformable faces.
  Judged on FU05 at F₁ (F₄ if F₁ is not settled after the rerun). FU025 reported.
- Predictions of amendment 2 stand (the rigid-face estimate is now the set-up); the yield prediction is void.

*Amendment 3, implementation note (2026-12-04, WSL A step 5; FA05 attempt invalid by set-up, no count read):* in this
engine a sensor can only switch an /RBODY off (`rbyonf.F:326–363`), and /RBODY/ON needs a restart, which the hvi
contact lacks. **Adopted (WSL A's proposal):** the upper block gets an **/RLINK on z only** instead of the /RBODY. With
x, y prescribed throughout and z prescribed to 0 until the press start, every upper particle then shares one z
velocity, so the block translates rigidly in z under the load and the contact; nothing else changes. The load goes on
the top layer as F/n² per particle. Added check (with M-F, on FA05): after the press start, the spread of the upper
particles' z velocities is at round-off, and x, y follow the prescription; the starter's kinematic-condition warnings
are listed and explained. The invalid FA05 row stays as the record of the /RBODY attempt.

## Outcome of pre-check F (2026-12-04, cloud, from WSL A's rows; verification §53)

**Not determinable.** Checked by the modeller against `count_area_f_{runs,judged,verdict,mf}.csv`. The control FA05 is
valid and M-F passes (f_F 1, β 1, approach 0.965 δ_p; /RLINK-note checks pass on every run). No rotated run settles,
with the 4 ns hold or the 12 ns rerun: the rigid block rattles on the few engaged pairs (mean F_c / F 0.12–2.34 over
the last ns, approach 0.75–8.0 δ_p, varying by 0.18–1.58 of its mean). So the rule on FU05 is not applied.

**Reported, post hoc (not a verdict):** f_F at the end of the hold is the same after 4 and 12 ns (bonds form during
the first approaches and then stay): FU05 0.278 (F₁) / 0.139 (F₄), FU025 0.569 / 0.375; bonded at any time FU05-1
80 / 144 (0.56), FU025-1 380 / 576 (0.66). No run bonds more than one pair per particle (β = f_F). Even the
overshooting, unsettled approaches (up to 8 δ_p) never bond 0.9 of the face on a rigid lattice.
