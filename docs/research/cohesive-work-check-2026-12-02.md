# Cohesive-work check, 2026-12-02: does a bonded patch cost G_c·A₀ whatever the grid? (plan Step 1; frozen)

Status: **frozen 2026-12-03 (Peter: "Freeze"), as drafted in db912c8.** Nothing below had been run or computed at the freeze. `kind = check`; no hunch, no budget
slot. Plan: docs/plans/2026-12-02-after-scouts.md, Step 1. Source of the idea: ChatGPT scout C1
(scout/chatgpt-2026-12-02.md).

**Why.** The bond law (formalism eq. 12) gives every bonded cross-body pair the area s² and G_c = ½ σ_B δ_c per s², and
breaks a bonded pair when it leaves the candidate list (beyond r ≈ 2.51 s at the latest, solver-facts §3). If the
number of bonded pairs per unit area, or list releases, depend on spacing or on how the two grids are aligned, the
separation work of a fixed physical patch changes with the mesh. That would be one source of non-convergence in every
bonded impact run, independent of the edge field. The only test so far is §26 D-3: one spacing (s = 1 µm), aligned
grids, W_b/(G_c A) 0.9997. §37 also found that the old law books G_c A at reopening without work input, so this check
judges the **work done on the bodies**, not only the booked W_b.

## 1. Set-up

- **Engine:** `38639859c` (cs12 with the energy-consistent `bond.stick`; the CS-23 engine). No code change.
- **Deck:** the §26 D-3 blocks and bond keys (centre normals, Y′ = −10⁶, p_E = 0, t_on as D-3, the D-3 material),
  BCT off, every particle under /IMPVEL as D-3. Physical block size fixed at 6 × 6 × 4 µm per block (D-3 at
  s = 1 µm); δ_c = 0.02 s₁ with s₁ = 1 µm **fixed in µm** on every mesh (so G_c per physical area is the same).
- **Meshes:** s = 1, 0.5, 0.25 µm.
- **Grid alignment:** A (aligned, as D-3) and O (upper block shifted laterally by (s/2, s/2)).
- **Item 1, pure opening:** press δ_p = 0.02 s₁, hold until bonded, pull normally at a prescribed speed until every
  pair is broken (D = 1 or released). Six runs (3 meshes × A, O).
- **Item 2, slide and reopen (reported only):** press, slide tangentially by u = 0.02 s₁, hold, pull; `bond.stick`
  on; A and O at s = 0.5 µm; plus one run with a larger candidate-list range **if** the preflight finds a key that
  sets it without a code change.

## 2. Quantities

- **A₀:** the overlap of the two faces' represented squares: (6 µm)² for A, (6 µm − s/2)² for O. Also reported with
  (6 µm)² for O.
- **W_sep:** work done on the bodies by the prescribed motion over the pull, W_in (from the prescribed velocity, as
  §37's correction), minus the change of body energy (kinetic + internal, `tl_diag`) between the start of the pull
  and the end of separation, minus contact-damping work in that interval.
- **Judged ratios:** ρ_W = W_sep / (G_c A₀) and ρ_B = W_b / (G_c A₀), with G_c = ½ σ_B δ_c per unit area (σ_B as D-3, 78.1 MPa).
- **Reported:** number of bonded pairs per µm², pairs broken by list release, D at release, the time and opening at
  full separation, the energy residual of the run.

## 3. Rule

**Pass** if on all six item-1 runs |ρ_W − 1| ≤ 0.05 and |ρ_B − 1| ≤ 0.05. **Fail** otherwise. **Not determinable** if
a run fails its own energy residual by more than 0.05 G_c A₀ (the small-W_in caveat of solver-facts §3), or if the
D-3 reproduction (§4) fails.

## 4. Model checks (before any new run is read)

- **M0:** rerun D-3 as in §26 on `38639859c` with stick off: byte-identical rows to §26 (solver-facts: stick off is
  byte-identical on D-3/D-4).
- **M1:** on the M0 run, ρ_B reproduces 0.9997 and ρ_W is computed by the §2 definition (this fixes the W_in
  bookkeeping before any new deck).

## 5. Outcome rule (fixed before any run)

- **Pass:** the pair representation stays. The next effort goes to the independent G_c observation (plan Step 2,
  stratum T-Gc).
- **Fail:** recorded in multi-particle-tried.md. A persistent-area prototype (bond work attached to physical patches,
  ChatGPT C1) becomes a candidate; Peter decides.
- Either way, no bonded impact run is made for this check.

## 6. Who computes what

WSL A, task 2026-12-0x-a after this spec is frozen: preflight (§7), decks committed with a byte diff against D-3, script
with definitions in the docstring committed before any run is read, M0–M1, then the six runs and item 2. Rows
`results/cohesive_work_{decks,runs,verdict}.csv`; write-up verification §50 on `coldspray/opencourant-sph`. Cost:
small decks (s = 0.25 µm: 24 × 24 × 16 particles per block), minutes each.

## 7. Facts check (coldspray-procedure.md, before the freeze)

- **Covered:** eq. 12 and `bond.stick` (§35, §37–§38); D-3 deck and its W_b/(G_c A) (§26); list release at
  r > 2.51 s (§31); stick-off byte identity on D-3 (§38); W_in from the prescribed velocity (§37); small-W_in residual
  caveat (solver-facts §3).
- **Never read or used before (WSL A reports in the preflight):**
  - a D-3 deck at spacings other than 1 µm, and with offset grids;
  - δ_c held fixed in µm across meshes (earlier ladders scaled δ_c with s);
  - a key that sets the candidate-list range or padding (whether one exists without a code change);
  - contact-damping work as a separate quantity over a pull interval.

## 8. Prediction (modeller, judgment, before any run)

- **Pass: 0.45.** For: D-3 gives 0.9997 aligned; pair counting per area is exact on aligned square grids at any s.
  Against: offset grids change which pairs fall inside the activation and list ranges; the §37 booking finding shows
  booked and done work can differ.
- **Aligned runs all within 5 %: 0.8. Offset runs all within 5 %: 0.5.**
- **ρ_W and ρ_B differ by more than 0.05 on some run: 0.35.**

## Amendment 1 (2026-12-03, pre-data; relayed by Peter to WSL A; WSL A preflight Q1–Q3)

Nothing had been run; no deck written. WSL A's preflight (`results/cohesive_work_preflight.md`, 92b7218) found that
the spec mixed two decks and double-counted energies. Corrections, by section:
- **§1 bond keys:** D-3 exactly, including the λ = 1.3 lateral stretch, Y′ 0.2, p_E 175 MPa (the keys quoted in §1
  came from the §37 shear deck, which has no stretch and σ_B ≈ σ_y). Lengths fixed in µm on every mesh:
  δ_p = 0.01 µm, δ_c = 0.02 µm.
- **§2 G_c:** G_c = ½ σ̄_B δ_c, σ̄_B the mean booked σ_B over the bonded pairs, reported per run.
- **§2 A₀: in unstretched (reference) coordinates**, (6 µm)² aligned and (6 µm − s/2)² offset, as D-3 (the bond law
  books s² per pair in reference coordinates; D-3's 0.9997 uses 36 µm²). This replaces the "λ² × overlap" in the
  answers as first relayed (WSL A Q4, 2026-12-03); with λ², M1 would fail by construction (0.592).
- **§2 W_sep:** W_in is §37's −∫F_c·v dt over the pull; **ρ_W = (W_in − ΔE_c − W_damp) / (G_c A₀)**, ΔE_c the change
  of the contact (penalty) energy sum from the interface file over the pull. The body-energy change is reported
  separately and flagged if it exceeds 0.01 G_c A₀. Reported variant: the interval from the first record with no
  compressed pair.
- **§4 M1:** rerun of the D-3 deck with only the output key `tl.out_interval` added (D-3 writes no `tl_diag.csv`); its
  interface file must be byte-identical to M0's before ρ_W is read.

**Open (amendment 2, for Peter):** how the offset decks make contact (WSL A Q5: under the radial gap g = r − s the
half-shifted faces never touch with D-3's press-then-stretch order).

## Amendment 2 (2026-12-03, pre-data; relayed by Peter; WSL A Q5)

Under the radial gap g = r − s (`hvi_contact.F90:54–55`) the half-shifted faces never touch with D-3's
press-then-stretch order (nearest cross pairs at g/s = +0.225 before, +0.358 after the stretch). **On all six item-1
decks, aligned and offset alike: stretch to λ = 1.3 first, then press until the nearest cross pairs reach
g = −δ_p = −0.01 µm, then hold and pull.** M0 and M1 stay on D-3 unchanged (press, then stretch). Same history on every
judged deck, so aligned and offset differ only in the grid. Decks: fork `hvi/decks/cw_cs12.py` (WSL A, 308b653).

## Amendment 3 (2026-12-03, pre-data; before any item-1 run was evaluated; WSL A Q6–Q7)

- **§3 validity (Q6):** "not determinable" is decided on the energy residual **before the pull** (stretch, press,
  hold; no bond work booked), against 0.05 G_c A₀. The residual over the pull equals (ρ_W − ρ_B) G_c A₀ minus the
  stored bond-energy change, so it contains the difference under test; it is **reported, not used for validity**.
- **§4 M1 (Q7):** M1 passes if **D-3's own formula** (exact σ_B 78.1066 MPa) reproduces 0.9997; the amendment-1 value
  (G_c from the mean booked σ_B, 1.0000000 on the D-3 rerun) is reported beside it. 0.9997 is the booked-to-exact σ_B
  ratio, not a work difference.
- **M0 deviation accepted, reported:** the T01 time history differs from §26 in its hourglass-energy columns only, at
  about 10⁻²¹ J (cause not traced; thread-order round-off likely); deck files, interface file and all 39 shared D-3
  row columns are byte-identical.

## Amendment 4 (2026-12-03, Peter: option 1; after §50; **post hoc for the offset arm**)

§50 was not determinable: O1 failed its pre-pull residual because the deck's approach (606 m/s at s = 1 µm) drove the
first contact through g = −δ_p within one engine step. Already seen before this amendment (disclosed in §50): the
bonded pair counts of every valid run (aligned n², offset (2n − 1)²) and R_pull of O05 (0.58 G_c A₀). So the offset
arm's verdict is labelled **post hoc**; the aligned arm stays pre-data (no ρ of any item-1 run was computed).

- **Offset decks O1, O05, O025 are rerun** with the approach stopping at g = +δ_p = +0.01 µm on the nearest cross
  pairs, then the press from +δ_p to −δ_p at the aligned decks' press speed (5 m/s), then hold and pull as before.
  Added validity condition: press speed × engine step ≤ 0.1 δ_p on every run (reported per run).
- The §50 offset runs are superseded and not evaluated further (O025's §50 run is never read).
- **Aligned runs A1, A05, A025 stand** as run and validated in §50.
- **Item 2:** SO05 rerun with the same approach change; SA05 and SAL05 evaluated as run. Reported only, as before.
- Rule §3, quantities §2 and amendments 1–3 unchanged. Judged over the three §50 aligned runs and the three rerun
  offset runs.

## Verdict (2026-12-03, cloud, from WSL A's rows; verification §50–§51)

**Fail.** Checked by the modeller against `results/cohesive_work_judged_r2.csv`. Aligned arm (§50 runs, pre-data):
ρ_W 1.0007 / 1.0004 / 0.9995, ρ_B 1.0000 (s = 1 / 0.5 / 0.25 µm), within 5 %. Offset arm (amendment-4 reruns, **post
hoc**): ρ_B **4.0000** on every mesh, ρ_W 2.81 / 3.48 / 3.75. All six runs valid.
- ρ_B = 4 is an identity of the half-shifted grid: every facing particle bonds its four equidistant cross partners,
  (2n − 1)² pairs, and (2n − 1)² s² = (12 µm − s)² = 4 (6 µm − s/2)². It does not shrink with refinement.
- The work actually done approaches the booking: 4 − ρ_W = 1.19 / 0.52 / 0.25, about halving with each halving of s.
- Item 2 (reported): the larger candidate-list range (Asort 0.6) changes nothing on the aligned slide (byte-identical).
By §5: recorded in multi-particle-tried.md; a persistent-area (count-area-once) prototype is a candidate; Peter decides.
Prediction: pass 0.45 wrong; aligned within 5 % 0.8 right; offset within 5 % 0.5 wrong; ρ_W ≠ ρ_B 0.35 right.
