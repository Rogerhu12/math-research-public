# A 43,200-coordinate refinement at the frozen 23408 metric

The actual closed parent `ce1c86173a877559eb6a89121ea03991bf51f04e53036ecac0e5aaa2a8c7bd13` and its successor `1630f392f3298f857e370bcc2961274494a6bf4ae3b29b86d9d770c12cf0f7dd` have the same complete initial immersion and metric `2340801b43ca697fed059cdf1247e59e1eb596681376b4a208643ea56f1756b1`. The common material domain, time range and four physical marks are fixed. The extra Cartesian displacement is a periodic degree-five spline with 96 radial controls times 25 real Fourier components and six independent functions $\tau P_l(2\tau-1)$, $l=0,\ldots,5$. Its angle is $u-h$ and its value rotates by $R_h$. The time factors vanish exactly at the initial phase. The direction uses every angular frequency through 12 in all three ambient coordinates.

The producer in `scripts/3f95_r262_enriched_fixed_waist_descent.py` prices 5,666 near-extreme rays, retains 614 active sites, and solves a nine-direction finite minimax problem inside the enlarged basis. Its reported finite linear gap is $4.741\,10^{-14}$. The true position differential along the selected direction is $-4.93587677466\,10^{-5}$ and its two-sided finite difference is $-4.93587679131\,10^{-5}$. The full nonlinear line accepts the dyadic scale $1/128$. Its direction is `d14b341d6b79f417975c60af2a45ee1e7a09f74edc99430a9965cedca1382654`, archive `857493a9d2964b4eeac8c80ae651a9704e7dc9aaca4ce55614b7595148d1ab25`.

| Fixed-target peak in ppm | Parent | Child |
|---|---:|---:|
| Grid 1 | 179.059048 | 178.348718 |
| Grid 2 | 190.766015 | 180.379720 |
| Grid 3 | 188.982672 | 182.246467 |
| Grid 4 | 189.184350 | 182.229146 |
| Independent grid 5 | 190.482028 | 181.994558 |

The first four grids have 536,304 sites in total. All 2,910 retained physical rays passed with minimum margin .00240808523. The observed maximum absolute curvature was 2.58319247, the material witness .19599265695, and the minimum area factor .1204326560. On the separate 424,440-site fifth grid the curvature was 2.57723455. These are finite observations. They leave the whole-domain Gram and geometric inequalities open for this child.

To reproduce, pass the composed stationary-shoulders then zero-time-Legendre definition to the producer as `--definition`, the full parent and fixed metric above as `--expected-parent` and `--expected-metric`, and `--inputs` in frozen-family order (original c493 factory, c65 discovery NPZ, old 53d reference NPZ, c493 exterior NPZ, exterior, reference). Save the proposed direction with `--out`. Use `scripts/3f95_r262_enriched_fixed_waist_observer.py` with the same composed predecessor, `--enrichment` pointing to that direction, `--sequential-scalar 1/128`, the original 2,910 retained-ray pack and the original four-grid settings. Append `--fifth-enriched` for the independent observation. The complete field definition records the order of the stationary and zero-time corrections. Reversing them generates the distinct b4f50 family.

