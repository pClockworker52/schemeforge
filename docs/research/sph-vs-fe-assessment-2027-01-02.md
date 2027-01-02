# Particles (SPH) against finite elements: critical assessment (2027-01-02)

Asked for by Peter after the R/64 sphere. Judged against the goal: a converged local bond in 3D that also works for several particles. By the modeller, who built and refined the particle route, so read it with that in mind. Measured facts and judgement are kept apart. No plan, no decision.

## Short answer

1. **Particles do the job for the ball without a bond, but only on a fine mesh.** Read like the reference, R/64 is 8 % off; the goal was 10 %.
2. **Finite elements look better suited to today's model,** by about one mesh size or more, and the reason particles were chosen no longer holds under the present strength law. This is shown in 2D only. No 3D finite element ball has been run with this law.
3. **The method is not the largest risk. The strength law is.** It decides whether there is a settled answer at all, in either method.

## Measured

| | Particles | Finite elements |
|---|---|---|
| Older law (Johnson-Cook type, no strong rate term) | ran on, but the edge flow did not settle (sections 72 to 78) | stopped: all 27 brick runs in 3D (section 13), 2D quads at 400 and 600 m/s (section 79) |
| Present law, 600 m/s | 3D ball ends normally on R/16, R/32, R/64 | 2D quads end normally up to R/256, also at 800 m/s (section 80) |
| Map off the finest 2D mesh, R/16 / R/32 / R/64, same recipe | 0.163 / 0.147 / 0.083 (3D ball) | 0.154 / 0.050 / 0.037 (2D) |
| Each against itself, map, R/16 to R/32 / R/32 to R/64 | 0.193 / 0.077 | 0.126 / 0.055 |
| The same, stretch | 0.163 / 0.068 | 0.069 / 0.029 |
| Largest plastic strain, 600 m/s | 0.54 | about 0.5 |
| 3D contact | facet contact, used in all sphere runs | elastic contact test passed within 5 % (section 13) |
| Bond | works in the slice | none |
| 3D ball with the present law | done | **never run** |

- **The first particle layer heats too much:** by 48 % of its rise on the sphere, and not settling (section 84; also on the slice, section 83). The bond is read at that surface.
- **The present law removes most of the edge flow.** At 400 m/s on R/64 it takes the largest plastic strain from 2.58 to 0.27 and the edge flow to a fifth (section 79.11; rate term alone, without heat).
- **It is used beyond the data.** About a quarter of the plastic work at 600 m/s and a third at 800 m/s happens faster than 3e7 per second, where we have no data. If the strength stays flat above that, the 2D mesh does not settle at 600 m/s and stops at 800 m/s (section 80).

## The four points, including those against the modeller's own work

1. **The law may give a clean answer to the wrong problem.** Cold spray is known for strong flow at the rim; our law suppresses that flow. This hits both methods. If the law is too strong, both the settling and the good behaviour of the mesh are products of it.
2. **Comparing with a finite element reference favours finite elements.** That is why the table also compares each method with itself; there the lead is smaller, but it stays. It is still 2D against 3D.
   On the same day the modeller's own reading of the ball turned out to be worse than the one of the reference (sphere plan, section 13.2). With the faulty reading this assessment would have come out clearly harder on the particles.
3. **The question comes late.** Particles were chosen because the mesh collapsed under the older law. When the present law was adopted around 24 December, the modeller should have asked whether that still held, and refined particles instead.
4. **Switching could be another detour.** The bond would have to be carried over and tested again, its settling is open in either method, and later particles hitting already deformed ones could bring the mesh collapse back. Our particles keep their starting neighbours, so they are not safe there either; neither method has been tried.

## What carrying the bond over would take (from reading the code, not tried)

The bond acts on facets whose corners are weighted sums of particle positions. On a mesh each corner would be one mesh node. That part looks simple. The bond also reads the metal's strength from the particles; that would have to come from the elements. The engine accepts this contact only for particle bodies today.

## Cost

Not shown to be lower per run: an elastic R/32 brick ball took 54 min on 8 threads of the WSL machine. The gain would come from a coarser mesh: in 2D, R/32 is already closer (0.050) than the particles on R/64 (0.083), and one halving costs about 16 times. Whether that holds for a 3D ball is open.

## Judgement

- **The particles stay usable.** They reach the goal without a bond on R/64, and they are the only route with a bond today. But R/64 takes 30 h here (estimate for the WSL machine 11 to 15 h), before several particles. R/128 would take weeks here.
- **If a 3D finite element ball behaves like the 2D mesh, it is the better tool for the bond work,** with the particles as an independent check.
- **First the law, then the method.** If aluminium's strength does not keep rising at these rates, a move to finite elements could fail just as in section 13, and nothing shows that the particles would settle. Peter moved this literature question to "before any comparison with experiments" on 2026-12-24 because the method had to be tested first. That test is now largely done.
- **Then a small test:** the ball in 3D finite elements with the present law, without a bond, on R/16 and R/32. It answers whether the mesh survives in 3D and how close it comes on coarse meshes.

| Law holds | Ball in finite elements | Then |
|---|---|---|
| yes | survives and settles | carry the bond over, particles as the check |
| yes | fails | stay with particles, on R/64 |
| no | not worth running | the question is a new one: what sets the width of the flow at the rim |
