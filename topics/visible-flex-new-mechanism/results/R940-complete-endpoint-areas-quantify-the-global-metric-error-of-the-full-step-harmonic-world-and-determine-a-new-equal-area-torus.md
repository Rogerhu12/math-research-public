# Endpoint areas of the full-step harmonic world torus

The closed [full-step convex world mixture](R940-full_step_convex_world_mixtures_reduce_the_harmonic_torus_spectrum_and_preserve_the_certified_initial_carrier.md) has a strict area obstruction independent of its material registration. If $(1-\varepsilon)g\preceq G_t\preceq(1+\varepsilon)g$ on a surface, then $(1-\varepsilon)A_g\le A_t\le(1+\varepsilon)A_g$. The actual endpoints therefore require $\varepsilon\ge |A_1-A_0|/(A_1+A_0)$.

The world uses the saved 77 by 87 periodic quintic control nets with all twenty-direction mixture updates. Exact Gauss integrals of the area-vector first and squared-norm second moments, on each of four subrectangles of each material cell, bound the complete nonpolynomial area between its mean vector norm and its RMS norm. The initial area lies in $[15.25449243,15.26002455]$. The last raw area lies in $[14.99469690,14.99911598]$. With the declared last squared physical scale it instead lies in $[15.92619255,15.93088615]$. Consequently **every material registration and every common metric of that world have relative error greater than $0.02136097547$**. Its strict initial geometry, endpoint motion and independently verified dynamic windows remain physical statements.

The same raw controls define a different family $F_t^A=\sqrt{A_0/A_t^{\rm raw}}F_t^{\rm raw}$. On every time interval an actual material point has nonzero cross product throughout the interval, certified by its three quadratic Bernstein normal coefficients. Thus this family exists continuously and has *exactly* constant area. The terminal scale belongs to $[1.0084771198,1.0088085868]$. Evaluating the complete interval of scales in the signed Procrustes quadratics proves terminal motion greater than $0.31325457D_0$ and $0.37417354D_0$ for proper and improper motions, respectively. The terminal diameter witness gives an absolute image discrepancy greater than $0.06616229$. Its initial surface and its initial diameter are exactly the previous certified surface and $D_0\le11224846/4194304$. Two directed endpoint contact lower witnesses using an actual initial chord have ratios above $0.97124390$ and $0.97123550$. They provide neither a tube upper estimate nor a violation for this new movie. Its full curvature, double-normal and common metric values require its own evaluation. Pointwise continuum equality of area density is a stronger condition than this global area equality.

[Directed endpoint integrals, world normalization and signed checks](../scripts/r940_certify_both_endpoint_areas_and_the_unique_equal_area_endpoint_motion_of_the_full_step_world_simplex_torus.py), blob c8743dac02f20502102ee0a052d21aa00981b960. Run 48329437506, job 148393497447, artifact 16299190110 (1612 bytes), SHA-256 08ca55ab2648fc44b4e3728101f24ac5adc2b83f4b1121d6aae2adb5a84c7362.

## Tighter diameter of the fixed initial section

The lower chord from the directed endpoint calculation and the actual complete initial quintic image give
$$
2.66697284749790<D_0\le715910324/268435456<2.66697378457.
$$
Every positive quintic spline panel was converted to its tensor Bernstein hull by integer knot extraction. Coordinates were rounded to denominator $2^{28}$. After $j$ tensor midpoint subdivisions the error per coordinate is at most $(1/2+5j)2^{-28}$. Consequently an integer chord allowance of $2+18j$ units covers both endpoints. A global integer pair hierarchy exhausts all panel pairs, then all vertex pairs of inconclusive hulls. Only panels participating in an inconclusive pair are split. The successive counts of such panels were 7, 9, 9, 6, 7, 4 and 0. The last global cover used 6825 panels and 48,463,920 integral vertex tests.

This improves the earlier control-diameter upper bound by more than $0.00923804$ on the same physical surface. It reduces the sufficient tube threshold from $0.2676211834$ to $0.2666973785$. The equal-area motion bounds above now exceed $0.31433965D_0$ and $0.37546963D_0$, and the terminal diameter gap gives absolute image discrepancy greater than $0.07078131$. All of these improvements use the same directed chord and the same world nets.

[Integer Bernstein diameter refinement](../scripts/r940_sharpen_the_true_common_initial_diameter_of_the_equal_area_harmonic_torus_by_adaptive_integer_bernstein_control_hulls.py), blob 0364d8318f229610fde4c09ff342648a0fab153c. Run 48331848541, job 148402196112, artifact 16300480773 (523 bytes), SHA-256 c825aa44dca5576c6a36e106f476f8f1c543a18e327c2fde019fee3b88328c98.

## Whole-time area of the raw quintic family

Within each time slab let $a\in[0,1]$ denote its monotone cubic blending coefficient, and $U_j,V_j$ the two raw tangents of endpoint $j$. The area vector has quadratic Bernstein coefficients
$$
J_0=U_0\times V_0,\qquad J_m=(U_0\times V_1+U_1\times V_0)/2,\qquad J_1=U_1\times V_1 .
$$
For each true spatial cell choose a constant vector $n$ of norm at most one, shared by its three coefficients. For each coefficient $J_i$ bound its area contribution above by the root mean square of $|J_i|$, and below by the mean of $n\cdot J_i$. Integrating these coefficients over all cells yields lower and upper quadratic polynomials for **every** raw area, by the triangle inequality and the support inequality in the same material cell. The ten-point Gauss formula in each dimension integrates $J_i$ and $|J_i|^2$ exactly, since the degrees are at most 9 and 18 respectively in each material variable.

The implementation isolates the Gauss nodes with Arb and checks the combined coefficient error in each interpolating and derivative stencil below $2^{-48}$ and $2^{-40}$ respectively. Material positions are exact binary64 dyadics bounded by 2 in each coordinate. For a six-term dot product, $32u$ times the sum of absolute products bounds arithmetic roundoff, $u=2^{-53}$. The two consecutive stencil applications (true coefficient norms below 2 and 200) therefore have component error below $2^{-32}$ in each tangent. Computed tangent components and area-vector components were bounded by 32 and 256. This gives component error less than $2^{-24}$ in each cross product, including their average for the mixed coefficient. The squared norm and its 100-weight mean are covered by the added $1/2048$; a projected first moment uses $10^{-6}$ and a final $10^{-7}$ accounts for the 6699-cell sum. Support vectors are shortened by the factor $1+10^{-12}$. All arithmetic guards passed.

The 332 complete intervals have strictly positive area. Their area lower bounds exceed 14.36011279 and their upper bounds are below 15.43282111. At scale denominator $2^{32}$ all lower numerator bounds are at least 4270080682 and all upper numerator bounds are at most 4427499816. Each slab retains its three separate lower/upper area coefficients so the sharper local bound at any specified dyadic time can be evaluated before certifying curvature or a nonlocal chord.

[Complete directed polynomial moments and normalized physical scales](../scripts/r940_enclose_the_actual_whole_area_of_every_intermediate_torus_on_all_quintic_time_intervals_with_three_quadratic_area_vectors.py), blob 95876f28c071f0c7aeeb166cf53044815f5c51e9. Run 48332844161, job 148405748566, artifact 16298423239 (33658 bytes), SHA-256 eb9f8786ace0f19638bd7f9480d47d5f70faafa99639c9f56b4994e1742d5f15.

## The normalized world misses the required tube at two true interior times

Transfer the old certificate on a raw time interval only when its previously verified raw radius dominates the newly required raw radius. With the sharper true initial diameter upper bound and complete area brackets this licenses one interval. We used the actual initial lower chord for the following failures, so changing the initial diameter estimate cannot remove them.

At blend zero of interval 15, material point $(0.5249803401529789,0.784053266979754)$, the raw tangent direction $(-0.04932467266917229,1)$ gives
$$
 |k_{\mathrm n}(F_t^A)|D_0/10>1.02475293216.
$$
At blend $5.459412932395935\cdot10^{-6}$ inside interval 318, the ordered source and target materials are $(0.8521827226504683,0.9299508221447468)$ and $(0.852204174734652,0.9308468904346228)$. The exact signed chord expression $2|N_x\cdot(F_y-F_x)|/|F_y-F_x|^2$ on the normalized world, times $D_0/10$, exceeds $1.00396052916$. Each printed material value names an exact $2^{-30}$ dyadic in the saved witness. The scales at the two tested blends were enclosed using the three time-area coefficients above. Thus the precisely equal-area movie retains its strict motion results but fails the thickness requirement. It must change shape before a joint solution for this carrier can succeed.

[Time-specific true world checks and radius transfer](../scripts/r940_verify_actual_time_specific_tube_witnesses_and_transfer_only_dominated_raw_radii_to_the_equal_area_harmonic_torus.py). First run 48333448883 stopped on a missing pinned world-module import before science. Corrected configuration dfdcb24a6088c01e488e9a2ed164b08df054ab3c, run 48333812467, job 148409210653, artifact 16299917258 (4811 bytes), SHA-256 957189fd68fc68e99143f310578afdf826ad2f99fd397280fd9050d7d5be8f37.
