# Varying the upper registration and testing whole-body diameter

The [R1741](../results/R1741-a-forbidden-segment-from-an-inner-gap-to-the-exterior-of-the-three-arms.md) obstruction uses an exterior witness forced by diameter. This numerical diagnostic adds that test to the marked-pair scan, varies both the closest phase and the upper return, and includes the disk with no such return. It motivated the choice in [R1745](../results/R1745-an-earlier-closest-phase-and-shorter-approach-to-each-upper-disk.md).

The full [source](../scripts/r1745-upper-lenses.cpp) fixes all trial lists and output fields. The native [run 48700958857, job 149700142022](https://github.com/Rogerhu12/math-research-public/actions/runs/48700958857/job/149700142022) used Ubuntu with this source as `four.cpp`, compiled by `g++ -std=c++17 -O3 -o four four.cpp` and executed by `./four | tee four.txt`. The resulting stream had SHA-256 `d4c8a489a8c8824dd2487b359649748a2cd4b97eb51aa424f7b5c734a4a55490`.

## Reading the outputs

Use the same label cost routines as the [earlier diagnostic](2026-12-11-r1741-sampled-two-label-regions.md). Each return uses $B,\tau$ and a tangential approach of indicated length $a$. A zero in all three columns denotes the original disk without added approaches or platforms. The marks include the three lower arms and two circles, with the straight approaches and twelve additional boundary marks per upper disk when present. The source visits $17$ layouts and three trial radii apiece. A trial radius is a putative $\rho=.1D_0$. The upper probe is the lesser of $.28985$ and $(\sqrt3(A-B)-.06)/3.97$ when the upper platforms are present. This last value is a boundary probe of the R1729 separation test. It is not itself certified feasible. The other trials are $.2541$ and its midpoint with the upper probe.

The search retains the pair lower estimates from $33$ phases but checks the initial placement for the diameter witness. It uses the box beginning at $(-.32,-1.7,0)$, with side lengths $1.22,1.38,1.32$ and grid spacing $.035$. The padding $.003$ is much smaller than half a grid step. Connectivity is therefore heuristic and the ramp calculations use numerical quadrature. For each row the source gives the centre separation slack $8\rho-\max |U_i-U_j|$, the near-phase margin, and a tested excess
$$
 \max_{X,i}|X-U_i|-9\rho-.003
$$
over grid points $X$ in sampled forbidden components touching interior tangent balls. Here $U_i$ are the marked inner ball centres. Positive excess suggests a crossing of the diameter support. Negative values merely fail to find such a crossing on this mesh. The remaining fields report component counts by side, largest size and one maximizing grid point with the pair indices that marked it. The maximum is over sampled points and known centres only.

## Representative upper probes

| $B$ | $\tau$ | $a$ | $\rho$ | Centre slack | Tested excess |
|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | .28985 | .29200 | −.35045 |
| 2.18 | .39 | .224 | .28985 | .02726 | .11745 |
| 2.20 | .36 | .224 | .28985 | .09515 | .02253 |
| 2.22 | .34 | .224 | .28662 | .11613 | .00576 |
| 2.24 | .331 | .224 | .27790 | .06890 | .03170 |
| 2.26 | .31 | .224 | .26917 | .04546 | .05224 |
| 2.28 | .30 | .224 | .26045 | −.00143 | .09097 |
| 2.20 | .315 | .11 | .28985 | .18215 | −.10038 |
| 2.23 | .29 | .11 | .28226 | .18045 | −.06284 |
| 2.26 | .27 | .11 | .26917 | .10812 | −.01446 |
| 2.28 | .26 | .11 | .26045 | .03052 | .02397 |
| 2.28 | .245 | .01 | .26045 | .03052 | −.00946 |

For $B=2.20,\tau=.315,a=.11$ the midpoint probe $.271975$ also had positive centre slack $.02996$ and negative tested excess $-.00841$. Its lowest radius failed the centre separation test. At the upper probe the nearest sampled excess came from the point $(.415,-1.385,.630)$, using indices $296,109$. This layout therefore received a separate exact open-surface check. A construction of a compatible closed surface and an all-time reach estimate for it are outstanding.
