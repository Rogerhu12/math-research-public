# The nonreal initial sphere passes the necessary hard-disk length test for every material pair and every time

Let $S_0$ be the [fixed relatively smoothed initial sphere](R940-a-fixed-relative-box-spline-regularization-defines-the-complete-smooth-nonreal-initial-metric-with-explicit-geometric-error.md), with the actual metric induced by that embedding. Let $D$ be its protected disk up to the material radius $P=3.999$. At time $t$, let $H_t$ denote the registered nonreal disk motion, which preserves the disk's intrinsic metric. Write $d_0$ for distance in the **whole** initial sphere. The entire time interval and every pair of disk materials satisfy

$$
       |H_t(p)-H_t(q)|\le d_0(p,q),
       \qquad p,q\in D,\quad 0\le t\le\pi/4 .
$$

Consequently no initial-surface path between hard-disk points can contradict an isometric extension by being shorter than their moving world chord. The problem of isometrically moving the complementary cap with the required thickness and unmarked displacement remains open.

## Complementary-cap estimate and the passage to the whole sphere

Let $d_C$ be the intrinsic distance constrained to the closed complementary cap. The [near-angle comparison](R940-a-uniform-native-minimizing-window-and-certified-cap-potentials-test-continuous-rim-materials-through-every-physical-phase.md) gives, on the short rim-angle window, a native connecting geodesic shorter than the injectivity radius of the entire initial sphere. This native geodesic realizes whole-sphere distance. It bounds the moving chord because the whole hard disk keeps its intrinsic metric. It also bounds the moving chord by $d_C$, since $d_C\ge d_0$.

For the other rim pairs, each verified scalar function has tangential gradient norm at most one on the actual complementary cap. Its value difference therefore bounds $d_C$ from below. The maximum certified difference covers the moving world chord over each continuous rectangle of endpoint angles and all intervening times. Accounting at the original angular resolution gives

| Material endpoint regions | Number | Full phase interval verified |
| --- | ---: | ---: |
| Two labels nearest the same station | 1,024 | 1,024 |
| Distinct stations in the short-angle window | 114,688 | 114,688 |
| Distinct stations outside the short-angle window | 409,088 | 409,088 |
| **All unordered rectangles** | **524,800** | **524,800** |

The last two targeted volume loads reduced the outstanding original count from 206 to 24 and then to zero. The first applied opposite point loads at rim indices 244 and 378. The second concentrated both signs on the remaining arcs near 378 and 232. The computational upper bound on the moving chord at each center pair includes the true phase-interpolation error. Both initial and moving boundary-arc allowances are included for arbitrary endpoint positions inside the rectangles.

Apply the [hard-disk rim reduction](R940-the-full-hard-disk-length-test-reduces-exactly-to-its-rim-and-an-Enneper-circle-has-a-uniform-free-near-angle-window.md). A rectifiable initial path between two arbitrary disk materials may leave the disk many times. Each complementary excursion between two rim points costs at least their terminal chord. Along the retained native portions, the moving hard map bounds the chord by the original arc length. Summing these inequalities and taking a limit over excursions gives the displayed whole-sphere statement. No lower bound on a particular complementary path is substituted directly for whole-sphere distance.

## Independent integer replay

Run **47782335079**, job **146504070227**, reconstructed all 41 integer fields on the 56,447 candidate free tetrahedra and checked **2,314,327 field–tetrahedron incidences**. It recalculated all barycentric endpoint values and spatial error allowances from the registered physical bank and all 129 phase nodes. The smallest certified nonlocal surplus, after both angle allowances and the phase error, is **203,052 / 6,553,600 > 0.03098**, at station pair 58 and 171.

For an integer gradient $g$ and certified scale $M$, no angular estimate is needed if $|g|\le M$. Otherwise, let $A,E$ describe the normal cone by $\sin\angle(N,\pm A)\le E/|A|$. Write $D_A=|A|^2$, $d=|g\cdot A|$, $u=d^2(D_A-E^2)$, $v=E^2(D_A|g|^2-d^2)$, and $w=D_A^2(|g|^2-M^2)$. If $D_A>E^2$, the sufficient angular constraint is $\sqrt{u}\ge\sqrt v+\sqrt w$. The replay checks $u-v-w\ge0$ and $(u-v-w)^2\ge4vw$ as integers. This is independent of the original program's rounded square-root lower bound for the normal component. Each field's full spatial slope bounds the error between an enclosed true boundary position and the nominal point used for interpolation.

## Reproduction and retained evidence

- Final two-load program `scripts/r940_separate_the_last_material_rim_cluster_on_both_sides_by_certified_complementary_cap_potentials.py`, source blob `0789c4fbb6c283261d264a6f76205a267d7fe71f`, config `a0a4860514ec0ac7b09e6bb989913163f7e6292b`. Run **47781321444**, job **146500716486**, trigger `d1a99e11241a2eb317968573e06a747d7ea5b2a9`, 226.869705317 s. Artifact **16043420228**, 11,494,998 bytes, SHA-256 `04a24d01e7cbe0c63f7c8e4db8e18c4b1c7eb34c1601bdc3910c4251a4c18d7f`.
- Independent replay `scripts/r940_recheck_every_complementary_cap_calibration_by_an_independent_squared_normal_cone_test_and_price_all_continuous_rim_cells.py`, source blob `16a812d66dc617468da5471b96030895ee8af099`, config blob `2e8e7182948ab65c92a1f16fc452b6397ac01647`. Trigger `5ea42cad2d299726980209856811b31f240a50d4`, 2.574181977 s. Artifact **16042857057**, 7,701,790 bytes, SHA-256 `7826dd5692e3697f37211eaa02e387ff56db28a3a010883c4fdf1fa63ef4277b`.
