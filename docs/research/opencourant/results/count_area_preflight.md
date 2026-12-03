# Count-area-once check (schemeforge WSL A task 2026-12-03-c): preflight (spec §4), before any code

Spec: schemeforge `docs/research/count-area-once-2026-12-03.md`, frozen as drafted in 36c702b (freeze commit 965bfd7).
Fork `cs12` at `07e7d4af4`: `git diff 38639859c HEAD` touches only `hvi/` (decks, scripts, notes), so the engine
source is `38639859c`. **No engine code has been written and nothing has been run for this task.** No output of any
earlier run was read. The only computation is the pure-geometry model `hvi/scripts/ca_share_model.py` (fork `cs12` `44a0b82e8`; D2–D3 applied to
the deck geometry of `hvi/decks/cw_cs12.py`; no engine).

**Status: stopped at preflight. D1–D5 can be built as written (§1–§5 below), but on the check's own deck geometry
D2–D3 do not give the spec's §1 worked numbers on O, R1 and R3 (§6). M2 then fails by construction, and ρ_B misses the
5 % band on those registrations at s = 1 and 0.5 µm for an edge-counting reason. I ask the modeller (Q1) before any
code.**

## 1. Where activation is decided per pair

- Test: `hvi_bond.F90:142–145` (`act = ton .and. g < 0 .and. yij > Y' .and. pij > p_E .and. sfl > 0`; f_B).
- Applied: `hvi_bond.F90:152–160` (state 0 → 1; f_B, σ_B = f_B σ_flow, Y and p_n at activation, D, κ, δ_t reset).
- Caller: `bond_owner` from `bondstep` (`hvi_contact.F90:253–279`) in the owner pass (`pass == 1`).
  - Real pairs: `hvi_contact.F90:161–180`, each pair once, on the owner (smaller user id, `:167`, `:173–177`).
  - Symmetry-ghost pairs: `hvi_contact.F90:183–198`, record on the real particle (`:196`), weight ½.
- Pair inputs: Y_ij = min skin Y, p_ij = min p_n of the previous gather pass, σ_flow,ij = min (`hvi_contact.F90:272–276`).
  p_n of a particle = Σ of its pair normal forces / s² (`:311`, `:214`).
- A record exists only once its pair has had g < 0 (`hvi_contact.F90:261–267`). A contact-only record whose pair
  leaves the list is freed by `bond_sweep` (`hvi_bond.F90:248–249`); a bonded one is broken there (`:250–258`).

## 2. Can all activations of one cycle be collected before any is applied?

**Not as the code stands:** each pair is activated inside the owner pass as soon as it is visited, one thread per owner.

**Buildable, in `share` mode only,** with the existing barrier (`my_barrier`, used at `hvi_contact.F90:129, 143, 231`):
- **(a) owner pass:** as now, except a pair that passes the test with state 0 is marked *pending*. It keeps state 0;
  its f_B, σ_B, Y, p_n are kept in a share-only array.
- **barrier**
- **(b) per particle i:** over all its cross candidates and ghosts, owned or not, read the owner's record (as the gather
  pass does, `hvi_contact.F90:259`, `:280–293`):
  - Φ_i = Σ φ(r_ij) over pending pairs and intact bonded pairs (state 1, so D < 1);
  - B_i = 1 − Σ α over the intact bonds.
- **barrier**
- **(c) per particle i:** Q_i = Σ q_ij over its pending pairs, with q_ij = ½(φ_ij/Φ_i + φ_ij/Φ_j).
- **barrier**
- **(d) owner:** α_ij = q_ij · min(1, B_i/Q_i, B_j/Q_j).
  - If α_ij ≥ 10⁻⁶, apply the activation of `hvi_bond.F90:153–160` with α stored.
  - Otherwise the pair stays in contact state and is tested again next cycle.

Each sub-pass writes only its own particle's arrays or the records it owns, and sums in candidate-list order. The
result does not depend on the thread count or thread order.

- Pairs torn by the law or released by the sweep in (a) are state 2 and are no longer counted in (b). So their α
  returns to the budget in the same cycle (D3).
- With `pair` none of (a′)–(d) runs, and no extra barrier is called.

## 3. Is the kernel value at r_ij available there?

**Not in `hvi_contact`.** No smoothing length is passed in; `pair_force` returns the gap g = r − s_ij (`:52–55`).

**Available in `tl_mod`:**
- h0(n) = `spbuf(1, n)` (`tl_mod.F90:142`);
- the solver's cubic spline `kernel(r, h)`, support 2h (`tl_mod.F90:1055–1072`).
- Both are private (public list `:34–38`).

cs12 requires every hvi body to be Total Lagrangian (`hvi_mod.F90:338–341`), so h0 exists for every particle that can
bond.

**Plan:**
- make `h0` public in `tl_mod`;
- add a value-only copy of the cubic spline to `hvi_bond`;
- φ_ij = W(r_ij, ½(h0_i + h0_j)), the same h̄ as TL's own cross-particle pairs (`tl_mod.F90:264`);
- r_ij from the current positions (ghost: `xspsym`), the same as pass (a) in that cycle.

A bonded pair beyond 2h̄ has φ = 0: it is still bonded and still holds its α, but takes no share of new partners.

## 4. Per-pair record layout and where α goes

- Record `rec_r(nrr = 17, slot, particle)` (`hvi_bond.F90:35–41`). **α goes into a new slot 18 (`ir_alpha`)**, set
  only at a `share` activation.
- Pending flag and pending values: separate arrays, allocated only with `share`.
- Memory: one double per record slot, +1/17 of `rec_r`. For example, the §38 R/32 deck: about +0.04 GiB.
- `out.pairs`:
  - with `share`: file **version 3**, 17 fields, i.e. version 2's 16 fields (W_proj = 0 with stick off) plus α as
    field 17;
  - with `pair`: version 1 or 2 as now, unchanged.

**D1/D5 scaling, where the law books or acts (all `share`-only branches; `pair` runs the old statements):**

| Quantity | Where | With `share` |
|---|---|---|
| Tension force (1 − D) k (g n + δ_t) | `hvi_bond.F90:269` | × α (stiffness α k) |
| Stick force (1 − D) k δ_t,el | `:278` | × α; the cap α τ_B s² over α k leaves δ_cap unchanged (`:172`) |
| d₀ = σ_B s²/k, δ_c | `:210–211`, `:252–253` | unchanged |
| W_b increment (wdiss with k) | `:217` | × α (wdiss is linear in k at fixed d₀, δ_c, so G = α ½ σ_B δ_c s²) |
| E_b | `:226`, `:228` | × α |
| W_s, W_proj (projection, cap release, slip at the cap) | `:178–198` | × α |
| List-release booking | `:255` | × α |
| A_b (bonded area sum) | `:230` | × α (my reading of D5 "global sums per physical area"; **not named in D5**, see Q2) |
| Contact time step and nodal stiffness of a bonded pair | `hvi_contact.F90:278`, `:285` | **unchanged** (k ≥ α k, conservative) |
| Repulsive contact penalty | `pair_force` | unchanged (D1) |

## 5. Ghost pairs and their original

- A ghost pair is recorded on the real particle n under key −(uid_parent · 64 + condition) (`hvi_contact.F90:196`),
  energies weighted ½. The mirror pair is a separate record on the parent, for the ghost of n. Nothing links the two.
- **My reading of D4** ("ghost pairs carry the α of their original pair; shares count ghost partners like real
  ones"):
  - a ghost partner enters Φ_i, Q_i and the budget of i with weight 1;
  - its own Φ, B and Q are those of its parent (the ghost is the parent's mirror image).
  - The two mirror records then get α from mirror-equal inputs. They are equal by symmetry, not bitwise forced.
- Code reading only: the check decks have no ghost pairs (spec §4).

## 6. Finding: the spec's §1 worked numbers do not follow from D2–D3 on the check decks

`hvi/scripts/ca_share_model.py`:
- Geometry from `cw_cs12.py`: lower face n × n at (i, j) s; upper shifted by (f_x, f_y) s in reference coordinates;
  both stretched by λ = 1.3; pressed until the nearest cross pairs reach g = −δ_p; h = 2^(1/6) s.
- Every pair with r < s activates (all activation conditions other than p_E are equal over the face).
- B = 1 at first activation. The model applies D2–D3 exactly, in two orders:
  - **simultaneous:** all pairs in one cycle, as spec §1 assumes;
  - **staged:** by the pair's smaller partner count (see (a)).

| Registration | s (µm) | n² | Pairs (r < s) | Bonded particles lower / upper | Σα, simultaneous (/ n²) | Σα, staged (/ n²) |
|---|---|---|---|---|---|---|
| A | 1 / 0.5 / 0.25 | 36 / 144 / 576 | n² | n² / n² | n² (1.0000) | n² (1.0000) |
| R2 (0.175, 0.271) | 1 / 0.5 / 0.25 | 36 / 144 / 576 | n² | n² / n² | n² (1.0000) | n² (1.0000) |
| O | 1 | 36 | 121 | 36 / 36 | 30.850 (0.8569) | 28.958 (0.8044) |
| O | 0.5 | 144 | 529 | 144 / 144 | 132.850 (0.9226) | 128.558 (0.8928) |
| O | 0.25 | 576 | 2209 | 576 / 576 | 552.850 (0.9598) | 543.758 (0.9440) |
| R1 (0.881, 0.045) | 1 / 0.5 / 0.25 | 36 / 144 / 576 | 30 / 132 / 552 | n(n − 1) each | n(n − 1) (0.8333 / 0.9167 / 0.9583) | same |
| R3 (0.086, 0.896) | 1 / 0.5 / 0.25 | 36 / 144 / 576 | 30 / 132 / 552 | n(n − 1) each | n(n − 1) (0.8333 / 0.9167 / 0.9583) | same |

**(a) O: the pairs do not activate in one cycle, and edge budgets cap α.**
- p_E acts on min(p_n,i, p_n,j). On the half-shifted face, p_n,i is proportional to the number of i's contacting
  partners, because all of them are at the same gap:
  - interior particles have 4 partners;
  - lower-block particles have 2 on the low x and y edges and 1 at the (0, 0) corner;
  - the upper block has the mirror-image counts on its high edges.
- So during the 5 m/s press, interior pairs pass p_E first, then edge pairs, then corner pairs, at about ½ and ¼ of
  the interior's |g| per step of partner count.
- Even with simultaneous activation (the spec's assumption), Σ q = ½(N_lower + N_upper) = n² holds, as the spec
  says. But α = q · min(1, B/Q) is cut wherever Q > 1:
  - Q > 1 occurs next to an edge or corner, for example on the upper (0, 0) particle (Q = 13/8, lower (1, 1) as well);
  - per-particle Σα falls to 0.385 there;
  - Σα = n² − 5.15 on every mesh (an edge/corner deficit independent of n).
- Staged activation lowers Σα further, because interior pairs take budget from particles whose edge partners
  activate later.

**(b) R1, R3: one face column (R1) or row (R3) of each block has no partner.**
- The offset is a fraction of s in [0, 1) applied to the whole upper block.
- At f_x = 0.881 each upper column pairs the lower column one to the right, at a lateral offset of 0.119 s.
- That leaves the upper column n − 1 and the lower column 0 without any cross pair within r < s. Their nearest cross
  distance is about 1.5 s.
- So only n(n − 1) particles per block bond. R3 is the same in y (f_y = 0.896).
- The spec's "both blocks have n × n face particles and all of them bond" holds for A, O and R2 only.

**Consequence under the frozen rule (before any code or run):**
- **M2** ("Σα over pairs = n² to round-off" on O1) **fails by construction**: model 30.85 (simultaneous) or about
  28.96 (staged), against 36. A failed model check makes the check **not determinable** (spec §2).
- If the judged runs were made anyway:
  - D1/D5 give W_b = Σα G_c s² at full separation;
  - so ρ_B ≈ Σα / n², outside 5 % on O1, O05 (and O025 in the staged order: 0.944), and on R1, R3 at s = 1 and
    0.5 µm (0.833, 0.917);
  - this edge-counting deficit shrinks as about 1/n, but would decide the verdict at the coarse meshes;
  - the `share` law's interior behaviour (α = ¼ per diagonal pair) is what the check is meant to test, and the rule
    as written would not isolate it.
- The interior claim holds in the model: on O every interior particle has 4 pairs at α = ¼ (simultaneous order).

## 7. Questions for the modeller (via Peter)

**Q1 (blocking): how should the check handle the face edges?** The verdict on O, R1 and R3 is set by them under the
frozen rule. Options I can see, none chosen:
1. **Run as frozen.** M2 fails on O1 and the check is not determinable before any `share` run is judged.
2. **Map the random fractions to [−½, ½)²** (R1 → (−0.119, 0.045), R3 → (0.086, −0.104); R2 and O unchanged; the same
   registration in the interior). Then all n² particles of R1, R3 bond 1:1 and Σα = n² (model). O is still left with
   the budget cap at its edges.
3. **Judge against the represented area of what bonds**, A_rep = Σα s² or ½(N_lower + N_upper) s², instead of n² s².
   - Under that reference, ρ_B = 1 holds by construction.
   - ρ_W then tests whether the work done follows the booked area, which is the open question of spec §1.
   - M2 would read "Σα ≤ 1 per particle, Σα = Σ over pairs of what was booked".
4. **Interior-only judging** (pairs whose particles both have a full partner set). This needs a per-pair W, which
   the engine does not write for W_in.

**Q2 (minor; my default unless told otherwise): A_b.** D5 names W_b, E_b, W_s and the list release, not A_b. I would
scale A_b by α too (bonded area per physical area). A_b is used only in the separation test (A_b = 0 after the pull),
which does not depend on the scaling.

**Q3 (minor; default as §5):** the ghost reading in §5.

Nothing further is done until Q1 is answered. M0, the code and the decks would not change under options 1–3, except
the R1/R3 deck offsets under option 2.
