# Physical area after calibrating all three complete mirror arcs on the eleven-change quartics

**Two bounds proved over the whole motion.** On the calibrated physical spheres the difference in total area from the initial value satisfies
$
                   -.000218684<A_t-A_0<.000519300 .
$
Even allowing arbitrary changes of material coordinates, the same physical images force a common relative error above **7.1271 ppm**. This gives an explicit target for changing the images. A fourth scalar should bring the area to $A_0$ while preserving the exact lengths and the geometry.

Use the [calibration with arc lengths $2.286702,2.286702,1.534398$](./R940-calibrating-the-three-complete-mirror-arcs-on-the-macroscopic-eleven-patch-motion.md). Write $X_t$ for the original [eleven-change quartic motion](./R940-disjoint-actual-quartic-controls-and-one-spectral-comparison-over-the-entire-motion.md#the-motion-with-eleven-disjoint-changes), $Y_t=D_{\alpha(t)}X_t$ for the calibrated physical positions and $A_t$ for the actual area of $Y_t$. The time convention is $0$ to $71$ on the first half and the exchanged reversal on the second.

## A common cofactor for all quartic controls

We use the [earlier constant cofactor bounds and shared spatial moment matrix](./R940-all-physical-areas-after-exact-mirror-calibration-from-one-integrated-form-per-cell.md). Here the base tensor $W$ is that of the first **actual** position $X_0$, incorporating both the first quartic increment and all applicable compact changes. Since the original tensor at every time is within $74.75$ ppm of a shared comparison in all directions and $\|\alpha(t)\|_\infty\le36\cdot10^{-6}$, the Gram tensor $G_t$ of $Y_t$ satisfies
$$
    (1-d)W\le G_t\le(1+d)W,\qquad d=.000222.
$$
Indeed $e^{.000072}(1+.00007475)/(1-.00007475)<1+d$. For each material subcell use a fixed positive matrix $M$ chosen from the initial jet hull. Write
$$
 P_M(G)=\frac{\operatorname{adj}(M):G}{2\sqrt{\det M}},\qquad
 S_M(W)=\frac{\sqrt{\det M}}{2}(\lambda_2-\lambda_1),
$$
where $\lambda_i$ are the increasing eigenvalues of $W$ relative to $M$. At every point
$$
 \left|\sqrt{\det G_t}-\sqrt{\det W}-P_M(G_t-W)\right|
 \le d S_M(W)+\frac{d^2\sqrt{\det W}}{2(1-d)} .
$$
This follows from the arithmetic-geometric mean difference of the two eigenvalues relative to $W$ and the trace norm of the conjugated difference of the two linear functionals. Denote the integral of the right side by $E$. There is a single constant $c_0$ such that
$$
    A_t=c_0+\sum_{\ell=1}^3 e^{2\alpha_\ell(t)}P_\ell(t)+r_t,
 \qquad |r_t|\le E.
$$
Here $P_\ell$ integrates $P_M$ on the tensor square of the derivative of the $\ell$-th Cartesian component of $X_t$. All three $P_\ell$ have degree at most eight on each time link. The unknown $c_0$ cancels in all area differences.

## Actual controls, measure and rounding

In each of the $240\cdot102$ cells recover the material position controls of the 71 quartic links. Use all 355 rows, counting a shared endpoint twice. The [same eleven replacements](./R940-one-real-comparison-surface-and-a-certified-bridge-at-the-middle-of-the-quartic-motion.md) affect both adjacent links at every applicable endpoint and neither copy of the final middle pose. Their compact supports account for 960 cells when both angular sides are counted. This calculation adds no extra comparison or bridge.

The derivative columns before the fixed spatial scale are in units $L,C$ respectively. For angle width $2h$, radial width $\Delta v$ and fixed physical scale $s_0$ the cell integral uses the factor $16hLCs_0^2\Delta v$ including all eight reflected octants. On the final span the removed angular factor $1-v$ gives one more factor $\Delta v$ and the Bernstein weight $1-u$ in the unit radial coordinate $u$.

Each object's radial and angular derivative controls are of degrees five and three, with the higher angular tail in all four controls. Subdivide the actual initial jet into $16$ radial and $8$ angular subcells. On each use the binary midpoints of the three Gram hull entries for $M$, checking positive definiteness. Accumulate its three cofactor moments against all spatial Bernstein products to get one $48\times48$ matrix. For every pair of time controls $i,j$ in each Cartesian component, evaluate this form on the two sets of 48 spatial coefficients, multiply by
$$
     \binom4i\binom4j/\binom8{i+j}
$$
and add at index $i+j$, counting each off-diagonal pair twice if only one order is visited. As in the shared moment proof, only the fixed coefficient midpoints enter these bilinear products. For absolute coefficient bounds $a_i$ and radii $e_i$, and $N$ the integral of the absolute-entry sum of the frozen cofactor, include
$$
 N(a_i e_j+a_j e_i)
  +a_i a_j(\operatorname{rad}_1 T+10^{-12}|\operatorname{mid}T|_1)+10^{-250}
$$
for the variable tails and binary64 dot products. Both sums with subscript one are over matrix entries. The interval code uses the old arithmetic kernels with contraction disabled. Store separate string enclosures of lower and upper endpoints. The complete reduction checks that every angle occurs exactly once.

## Removing the nonlinear calibration parameters

For each link retain the six degree-eight mirror-moment rows and the three integrated area rows on the **same** subintervals, using midpoint subdivision to depth seven. Recompute the three Newton log scales on these intervals by the cited formula with its proven nonlinear error at most $11(.000036)^2$ for each coordinate. For a box $I$, first add the three area rows coefficientwise and take their common hull. Then add
$$
    \sum_\ell \big(\exp(2\alpha_\ell(I))-1\big) P_\ell(I).
$$
This operation bounds the sum even with rapidly changing log scales. The common area estimate comes from subtracting the single value at zero and adding $[-2E,2E]$. For a lower obstruction use the actual times $38.75$ and $53$, obtained by two simultaneous de Casteljau splits in the first case and a link endpoint in the second. Reflected reversal preserves area.

A common relative error $e<1$ against any single Riemannian metric $g$, with arbitrary material diffeomorphisms allowed, would imply
$$
    (1-e)\operatorname{area}(g)\le A_t\le (1+e)\operatorname{area}(g).
$$
Thus a positive area difference divided by twice an upper bound for all the $A_t$ gives a lower bound on the possible spectral error.

## Enclosures and reproduction

Use the six mirror rows from the cited corrected calibration, at 70dee902042e9181c0342b9d79ab727ecf35ebe7, run 49394491250, job 152027279542. The archive 16808264947 SHA-256 is 1fd5a2f59aa25a57d5b34ca8e7125d532c3097cd8fac6551f69524850e01af1f.

The following two runs of the spatial integral each cover 12,240 cells including 480 with a compact modification.

* [Source](https://github.com/Rogerhu12/math-research-public/blob/cf536e371e952a8ca9cfcc895e155baa6e1e1831/topics/visible-flex-new-mechanism/scripts/r940_one_shared_area_cofactor_on_the_seventy_one_quartic_links_with_eleven_position_changes.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/cf536e371e952a8ca9cfcc895e155baa6e1e1831/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49397741525, job 152038825209](https://github.com/Rogerhu12/math-research-public/actions/runs/49397741525/job/152038825209). Archive 16811734289 SHA-256 7847ee6f9faab0cb3569f71a8ff988212e7ebf22a4d7060648d2fbbbe706aca1. The area.json SHA-256 is 77f577d038fabfe1c3f89e4cdc88559e1849be48143bce19bb9eec2fa634c2b6.
* [Source](https://github.com/Rogerhu12/math-research-public/blob/cf536e371e952a8ca9cfcc895e155baa6e1e1831/topics/visible-flex-new-mechanism/scripts/r940_one_shared_area_cofactor_on_the_seventy_one_quartic_links_with_eleven_position_changes.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/cf536e371e952a8ca9cfcc895e155baa6e1e1831/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49397741525, job 152038825957](https://github.com/Rogerhu12/math-research-public/actions/runs/49397741525/job/152038825957). Archive 16815726047 SHA-256 abfb02487b0f3cdef948bc8f4408603150ad9e092debcc0773099660cf9f8e69. The area.json SHA-256 is 60b4eea32a2d285e158098e61154c0fb005a4005b1b49a6990a48d7563b13815.

For the joint calculation use these archives without reprinting the integrated moments.
[Source](https://github.com/Rogerhu12/math-research-public/blob/dd4c5eac28e20bb8fd393929e38592e7370b1fd0/topics/visible-flex-new-mechanism/scripts/r940_all_time_area_differences_with_the_exact_three_length_calibration_on_the_eleven_change_quartics.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/dd4c5eac28e20bb8fd393929e38592e7370b1fd0/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49404225662, job 152061962560](https://github.com/Rogerhu12/math-research-public/actions/runs/49404225662/job/152061962560). Archive 16815741058 SHA-256 4bccdfbf755735a575d37fb79b393b55a243e396d0e67d89f9bffe173f51e49c. The calibrated-range.json SHA-256 is f82179e18530f22327f8734b8f53b5aa85de8994ce2f46aad6e5212c5536f530.

The integral of $S_M$ is below $.218255472$. The total area upper bound $U$ is below $23.24109791$ and the one-pose allowance $E$ is below $.000049025422$. The lower extreme of the difference enclosures occurs on link 52 and exceeds $-.000218683009$. The upper one on link 38 is below $.000519299226$. In the separate two-clock calculation the program computes the lower endpoint of $(A_{38.75}-A_{53})/(2U)$ before formatting any interval as text. In ppm it gives more than $7.12710066$. The abbreviated printed ball for the numerator alone loses the sign in its formatting. The certified ratio uses the complete interval kept in memory. The initial physical area itself is only used as a reference for differences and need not be rounded or chosen from samples.
