# Cohesive-work check (schemeforge WSL A task 2026-12-03-a): preflight, part 1 (before any run)

Spec: schemeforge `docs/research/cohesive-work-check-2026-12-02.md`, frozen as drafted in db912c8 (freeze commit
75aa69c changes only the status line). Engine source: `cs12` has no engine change since `38639859c`
(`git diff --stat 38639859c HEAD -- engine` is empty); binary `~/oc_runs/ocroot_38639859c`. Nothing has been run for this task.
No output of any earlier run has been read beyond the deck and sidecar files named below.

**Status: stopped at preflight. Two items in the spec contradict each other or the D-3 deck (Q1, Q2 below).
Both change the decks or the judged quantity, so I ask the modeller before writing decks.**

## 1. The D-3 deck and its keys (spec §7 item 1)

Generator `hvi/decks/d3_cs12.py` (case `D3`); §26 run `~/oc_runs/hvi_cs12/d3/D3n06tlb` (engine `01efb1558`; §37
reran it byte-identically on `0153cae04`, `~/oc_runs/hvi_stick/d3_new`).
- Blocks: `N_SIDE, N_LAY = 6, 4`, `S = 1e-6` (`d3_cs12.py:43-44`), `sd.cubic_net` with particles at cell centres;
  upper block = lower + 4 s in z (`:84-85`). Facing layers one spacing apart (gap 0).
- Material: LAW2 perfectly plastic, E 70 GPa, ν 0.3, ρ 2700, σ_y 300 MPa (`:45`, `:86`); B = E/(3(1 − 2ν)) =
  58.3 GPa (`:46`) sets k = stfac·B·s.
- h = 2^(1/6) s (`:87`). Every particle under /IMPVEL in x, y, z (`:105-112`).
- Schedule (`:48`, `:93-102`): press 0 … T1 = 2 ns by **δ_p = 0.01 s** (`CASES["D3"]`, `:49`); **lateral stretch λ 1 → 1.3**
  T1 … T2 = 12 ns; hold to T3 = 14 ns; pull at V_PULL = 1 m/s by δ_p + 1.5 δ_c.
- Sidecar (`:127-131`; run file `D3n06tlb_hvi.inp`): `contact.stfac = 1`, `surface.normal = centre`,
  `bond.model = cs12`, **`bond.Yp = 0.2`**, **`bond.pE = 1.75e8`**, `bond.skin = skin.txt`, `cohesive.delta_c = 2e-8`
  (0.02 s), `out.interval = 2e-11`, no `bond.t_on` (default 0, `hvi_mod.F90:228`), no `bond.stick` (off);
  `tl.*` from the cs18b set (`tl.visc = lammps`, q1 0.1, q2 0, `tl.hg_alpha = 5`, `tl.bct = off`). **No
  `tl.out_interval`, so the D-3 run wrote no `tl_diag.csv`.**
- σ_B = σ_y (Y(λ) − Y′)/(1 − Y′) with Y = 1 − 1/λ² = 0.408 at λ = 1.3: 300 MPa · 0.2604 = 78.1 MPa (`:136-137`).
  W_b/(G_c A) uses A = N_SIDE² s² = 36 µm², the reference (unstretched) pair area (`:181`).

The keys **Y′ = −10⁶, p_E = 0, t_on = 1 ns, δ_p = 0.02 s** in spec §1/§7 are those of the §37 shear deck
`hvi/decks/stick_cs12.py:42-44` ("the D-3 geometry"), which has **no stretch**, so skin Y = 0 and
f_B = (0 + 10⁶)/(1 + 10⁶), σ_B = σ_y (1 − 10⁻⁶) ≈ 300 MPa, not 78.1 MPa.

## 2. A key for the candidate-list range or padding (spec §7 item 3)

Yes, without a code change: the starter card **`/SPHGLO`, field ALPHA2 (Asort) = SPASORT**
(`starter/source/general_controls/computation/hm_read_sphglo.F:90`; default 0.25 at `:74` and when 0 at `:96`; the
upper bound `MIN(HALF, …)` is commented out at `:95`, so there is no upper bound). The engine keeps a pair on a sort
cycle if r ≤ (h_i + h_j)·√(1 + SPASORT) (`engine/source/elements/sph/sptrivox.F:141`), so the latest release
opening g_L = 2h√(1 + SPASORT) − s scales with it (§31: 2.51 s at 0.25). The D-3 deck writes no /SPHGLO (default
0.25). The deck writer has the option (`sphdeck.write_deck(..., sphglo=...)`, schemeforge
`docs/research/opencourant/scripts/sphdeck.py:131`). Also on the card: KVOISPH / LVOISPH (list length;
truncation). h itself also sets the range but changes the kernel; not used.

## 3. Contact-damping work over an interval (spec §7 item 4)

`hvi_wd` is the cumulative contact damping work (`hvi_mod.F90:109`, summed each cycle in `hvi_contact.F90:235`). It
is written as global slot 2 `W_d` of the interface file (`hvi_out.F90:175`) at every interface record, and as
`w_contact_damping` in `tl_diag.csv` (`tl_mod.F90:1038`). Damping work over [t_a, t_b] = W_d(t_b) − W_d(t_a), read at
interface records. Body kinetic and internal energy: `tl_diag.csv` columns `e_kin`, `e_int` per body (`tl_mod.F90:1036-1038`), written only
when `tl.out_interval > 0` (`:969`), an output-only key.

## 4. Questions for the modeller (via Peter), before any deck is written

**Q1. Bond keys and σ_B.** Spec §1 asks for "the D-3 bond keys (centre normals, Y′ = −10⁶, p_E = 0, t_on as D-3, the
D-3 material)" and §2 for "σ_B as D-3, 78.1 MPa". These do not go together. D-3 has Y′ = 0.2, p_E = 175 MPa,
t_on = 0 and the λ = 1.3 stretch; that is what gives 78.1 MPa. Y′ = −10⁶, p_E = 0, t_on = 1 ns and δ_p = 0.02 s come
from the §37 shear deck, which has no stretch, and there σ_B ≈ 300 MPa. With these keys and G_c taken at 78.1 MPa,
ρ_B would read about 3.84 by construction (300/78.1).
Options:
- (a) Use the §37 keys, with no stretch, and compute G_c from the booked σ_B. Under the frozen schedule that is
  σ_y·f_B = 300·(1 − 10⁻⁶) MPa (σ_B is also written per pair in `out.pairs`).
- (b) Use D-3 exactly: λ = 1.3 stretch, Y′ 0.2, p_E 175 MPa, t_on 0, σ_B 78.1 MPa. The press is δ_p = 0.02 s₁ (spec)
  or 0.01 s (D-3). A₀ is in reference coordinates, as D-3's W_b/(G_c A).

**Q2. W_sep and the penalty energy at the start of the pull.** At the start of the pull the pairs are pressed
(g = −δ_p) and hold the penalty energy E_c = ½ k δ_p² per pair (k = stfac·B·s). E_c is released during the pull and
comes back as work done by the contact on the bodies. Spec §2 subtracts ΔE_body and ΔW_d, but not ΔE_c. So, as
written, W_sep ≈ W_b − E_c(start).
From the deck parameters alone (not a run): with δ_p = 0.02 µm fixed, E_c(start)/(G_c A₀) is 3.89 / 7.78 / 15.56
at s = 1 / 0.5 / 0.25 µm (option a, σ_B 300 MPa), 14.9 / 29.9 / 59.8 with 78.1 MPa. ρ_W would then measure the
press, not the cohesive work.
Options:
- (a) Also subtract the change of stored contact energy over the interval, so
  W_sep = W_in − ΔE_body − ΔW_d − ΔE_c. E_c is written as global slot 1 of the interface file (`hvi_out.F90:174`).
- (b) Start the interval at the first record where no listed pair has g < 0, so E_c = 0 there.

**Q3 (reading; asked so it is fixed before the script).** §37's W_in is −∫F_c·v_presc dt, the work done through the
prescribed motion on the contact. If "W_in" in spec §2 means that quantity, subtracting ΔE_body counts the body
energy twice; if it means the work of the /IMPVEL constraint on the bodies, which is not written, then
W_in − ΔE_body = −∫F_c·v dt. Under rigid translation in the pull ΔE_body should be ≈ 0, so the readings agree only if
it is. My reading: W_in = §37's −∫F_c·v_presc dt, and ΔE_body is reported separately rather than subtracted. If
|ΔE_body| > 0.01 G_c A₀ on any run, I flag it.

## 5. Planned for M1 (deviation, to be listed)

The D-3 deck writes no `tl_diag.csv`. M0 reruns it unchanged, for byte identity. M1 needs ΔE_body, so it reruns the
same deck plus the output-only key `tl.out_interval`. Its interface file is checked byte-identical to M0's before ρ_W
is read.

# Part 2 (2026-12-03, after the modeller's answers; still before any deck or run)

Modeller's answers (amendment 1, approved by Peter, pre-data; received via Peter in the session. **Not yet in the spec
file**: `claude/exciting-fermi-qy077p` 0aa1269 has no "Amendment 1" section), verbatim:
> 1. Use D-3 exactly, including the lambda = 1.3 lateral stretch, Y' 0.2, p_E 175 MPa; lengths fixed in um:
>    delta_p = 0.01 um, delta_c = 0.02 um. A0 = lambda^2 x overlap area ((6 um)^2 aligned, (6 um - s/2)^2 offset).
>    G_c = 1/2 * mean booked sigma_B over bonded pairs * delta_c; report sigma_B per run.
> 2. Subtract the change in contact (penalty) energy Delta E_c from the interface file over the pull interval.
>    Report your option (b) (interval from the first record with no compressed pair) as a variant.
> 3. Your reading: W_in as §37 (-integral F_c . v dt); rho_W = (W_in - Delta E_c - W_damp)/(G_c A0); body-energy
>    change reported separately, flagged if > 0.01 G_c A0.
> M1 deviation accepted as you describe (output-only key; interface file byte-identical to M0 before rho_W is read).

Two further points block the decks and M1 (stopped again; no deck written, nothing run).

**Q4. A₀ = λ² × overlap against M1.** cs12 gives every bonded pair the reference area s² (eq. 12); D-3's committed
W_b/(G_c A) = 0.9997 (fork `hvi/results/cs12_d3.csv`, column 30; §26) uses A = 36 s² = 36 µm², unstretched
(`d3_cs12.py:181`). With A₀ = λ²·36 µm² = 60.84 µm² the same run gives ρ_B = 0.9997/1.69 = 0.592, so M1 ("ρ_B
reproduces 0.9997") fails by definition and every item-1 run would fail by the factor 1/λ². Options: (a) A₀ in
reference coordinates (36 µm² aligned, (6 µm − s/2)² offset), as D-3; (b) λ²·overlap as answered, with M1's target
restated as 0.9997/λ².

**Q5. The offset grid does not touch.** The gap is radial: g = r − s₀ (`hvi_contact.F90:54-55`; contact.dc = 1,
contact.gap = radial default), normal along the centre line (`surface.normal = centre`). With the D-3 z-spacing kept
(facing layers s apart) and the upper block shifted by (s/2, s/2), the nearest cross pairs sit at r = s√(1 + λ²/2):
g/s = +0.225 at λ = 1, +0.358 at λ = 1.3, against a press of δ_p/s = 0.01 / 0.02 / 0.04. No pair comes into contact
and none bonds: ρ = 0 by construction. Placing the upper block lower does not rescue the D-3 order (press, then
stretch): touching at λ = 1 (facing layers s/√2 apart) opens to g/s = +0.061 by λ = 1.118, where Y first exceeds
Y′ = 0.2, so nothing bonds; touching at λ = 1.3 (layers 0.394 s apart) means g/s = −0.19 at λ = 1 before the
stretch (deep overlap, with 4 partners per particle at 45° tilted normals). Options (modeller's choice):
- (a) O decks: stretch first with the blocks apart, then press the offset block in z until the nearest cross
  pairs reach g = r − s = −δ_p at λ = 1.3 (facing layers about 0.394 s apart, 4 partners per particle); a
  deviation from the D-3 order on O only.
- (b) contact.gap = normal (diagnostic option, not frozen, windowed and non-conservative per its comment at
  `hvi_contact.F90:74-78`).
- (c) Drop the O arm / redefine "offset" (e.g. a smaller shift).
