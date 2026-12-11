# Searching for a rigid passage from the lower disk

The [R1749 assembly](../results/R1749-a-common-upper-disk-on-three-full-returns-through-the-moving-arms.md) has a point on its straight return that cannot belong to a closed solution. This search allows other positions, independent of the cross section of a proposed rigid return. It is exploratory. The complete [source](../scripts/r1749-static-passage.cpp) contains both searches and all parameters. The [native run 48702209210, job 149704351510](https://github.com/Rogerhu12/math-research-public/actions/runs/48702209210/job/149704351510) used Ubuntu with the source named `four.cpp`, compiled by `g++ -std=c++17 -O3 -o four four.cpp` and executed by `./four | tee four.txt`. The SHA-256 of the resulting output stream was `f3494ab9dc3fd98695c971b10be74416bfdb99bb4e66f881dc71ab4254afdcaf`.

In the frame of the fixed lower core take a trial point $X$ at fixed radius, angle and height. Use $17$ times for the $75$ material marks across the three windows on the R1745 disk. At each mark compare the smallest upper estimate for the intrinsic distance to $X$ with the largest tested lower one over those times. The upper one is the single shot from the mark in the [R1741 numerical record](2026-12-11-r1741-sampled-two-label-regions.md). The lower one allows projection onto the chord direction or onto the initial normal, with the single-end loss used there when the chord is sufficiently long. The code also tests the two tangent balls and the initial diameter constraint against inner centres. These are necessary tests. In this survey no normal at the trial location is specified.

For a tested interval $[R,H]$ of the required physical radius use $R$ for the curvature and local tangent tests. For the initial diameter test require that $X$ lie within $9H$ of every initial inner centre with ball radius $H$. This follows for an exact point at any true radius in the interval by the triangle inequality, since any shift of the centre between the two radii is bounded by their difference. The source includes spatial padding in the distance estimates. It uses an approximate curvature ramp, without interval validation of the trigonometric functions or quadrature. All grids are therefore finite diagnostics.

The polar grid takes $178$ radii from zero through $1.77$ in steps of $.01$ and $210$ angles starting at $-.4$ with increment $2\pi/(3\cdot210)$. The following rows give the number of surviving radius-angle pairs with padding $.0001$. The height $.58$ was also tested with padding $.011$.

| Height | $[.266,.274]$ | $[.274,.282]$ | $[.282,.290]$ |
|---|---:|---:|---:|
| .44 | 100 | 139 | 205 |
| .49 | 39 | 70 | 126 |
| .54 | 11 | 36 | 69 |
| .58 | 3 | 14 | 44 |
| .62 | 3 | 19 | 48 |
| .67 | 6 | 25 | 64 |
| .72 | 20 | 42 | 87 |
| .77 | 988 | 326 | 136 |
| .82 | 2040 | 1418 | 829 |
| .87 | 3488 | 2752 | 2127 |
| .58 with larger padding | 20 | 40 | 86 |

At height $.58$ with the smaller padding the surviving radii ranged from $1.39$ to $1.40$, $1.43$ to $1.47$, and $1.47$ to $1.55$ in increasing order of the tested intervals. Their angles were inside $[.786,.867]$. For the largest interval the other two central heights $.54,.62$ both admitted radii in the vicinity of $1.50$. This suggests using a much broader bend in the vertical section, keeping the material width narrow in the transverse direction. A surviving point does not show that adjacent points, their tangent planes, or a whole curve can be used together.
