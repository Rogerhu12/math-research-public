# Material derivative cost of the physical static corrections

The [signed-distance construction](../results/R940-independent-static-corrections-give-a-whole-motion-by-averaging-signed-distances-in-material-labels.md) allows each time to be corrected independently if the corrections share material labels, stay inside specified position, derivative and focal windows, and have Gram error below $.35$ ppm. Test the derivative window first by [the stress inequality (5)](../results/R940-a-static-stress-test-for-the-whole-motion-with-the-focal-constraint-in-the-dual.md). This note gives numerical integrals. It does not certify their signs by intervals.

## Original fixed middle

[Run 49223356736](https://github.com/Rogerhu12/math-research-public/actions/runs/49223356736), job 151429867452, [script](https://github.com/Rogerhu12/math-research-public/blob/9651e61fe05c0f4ab8fe295d2cac5e895eacd7c0/topics/visible-flex-new-mechanism/scripts/r940_rotated_gradient_stresses_for_the_original_middle_and_independent_static_corrections.py), arguments 120 0 75 87 139. The [workflow](https://github.com/Rogerhu12/math-research-public/blob/9651e61fe05c0f4ab8fe295d2cac5e895eacd7c0/.github/workflows/angular-projection-at-seventeen-spheres.yml) retains all the archive hashes and the original material maps from the [142-piece tests](./R940-common-angular-speed-and-the-time-fitting-of-entire-closed-spheres.md). The SHA-256 of the ordered potential coefficients is beb8b6e8e86695fea0972883c2124819a89774a741e3eb88a53ac391933809f2.

Use all 102 spans of the combined radial mesh and 120 angular intervals per quadrant. One time-index unit is half a link. The potential $w$ is bilinear per rectangle with the mirror boundary conditions of the stress test. Write $A=dX$ in the orthonormal frame of the original true middle metric, $E=A^TA-I$, $D$ for the material-coordinate matrix of this frame, and $P=[w_\phi,-w_v]D^{-T}$. For a positive number $\mu$ minimize the integrated quadratic
$$
 \|T-10^6E\|_F^2+\mu\|2AT-P\|_F^2
$$
in symmetric $T$ and the potential. With $U:T\mapsto 2AT$, eliminate $T=(I+\mu U^*U)^{-1}(10^6 E+\mu U^*P)$ pointwise, giving a sparse system in the potential only. Use $2\times2$ equal midpoint quadrature per rectangle to solve. Keep the same potential, recompute $T$ from the displayed function and integrate again on $3\times3$ equal midpoint quadrature.

In the following formulas the integral uses $dv\,d\phi$ and $M=\int\|T\|_*$. Define
$$
 c=10^6\int\langle T,E\rangle/M,\qquad
 b=\int\|2AT-P\|_*/M,\qquad
 d=\int {\rm tr}(T_-)/M .
$$
Then if the maximum derivative change is $10^{-6}Q$ the necessary error in ppm is at least $c-bQ-10^{-6}d Q^2$. There is no assumption about the displacement or the focal radius. The two right columns below solve $c-bQ-10^{-6}dQ^2=.35$ at $\mu=5000$.

| Time in links | Work $c$, 3 by 3 | Cost $b$, 3 by 3 | ppm at $Q=360$, 3 by 3 | $Q$ at .35 ppm, 2 by 2 | $Q$ at .35 ppm, 3 by 3 |
|---:|---:|---:|---:|---:|---:|
| 0 | 54.597 | .035316 | 41.819 | 1530.1 | 1504.0 |
| 37.5 | 35.302 | .034344 | 22.874 | 1024.6 | 1003.1 |
| 43.5 | 31.995 | .035434 | 19.174 | 896.8 | 882.1 |
| 69.5 | 13.142 | .043052 | −2.422 | 299.8 | 296.1 |

The first three tests suggest that the original derivative center and $Q=360$ will not suffice at the true middle. The last test is inconclusive. This is compatible with reducing isolated maxima of the physical poses close to 90 ppm. It points toward moving the continuous derivative center, changing the metric or both.

## Pair test with a free comparison tensor

The same argument can use two physical inputs $X_i,X_j$ with separate divergence-free rotated gradients and opposite stresses $T,-T$. The material orthonormal frame still uses the original middle to measure derivative changes. Replace $E$ in the work by $A_i^TA_i-A_j^TA_j$ and sum the two nuclear residual costs with independent potentials (reverse the sign of the second potential). The negative-part costs sum to one. If the two new tensors are within relative $\epsilon$ of any common positive tensor $g'$, then
$$
 c-bQ-10^{-6}Q^2 \ \le\
 \frac{2\cdot10^6\epsilon}{1-\epsilon}
               \left(\sqrt{1+.000106}+10^{-6}Q\right)^2 .
$$
Indeed in the original frame $(1-\epsilon)g'$ is bounded above by either new tensor, hence by the displayed square times the identity. This gives a comparison independent of the choice of $g'$.

[Run 49224137921](https://github.com/Rogerhu12/math-research-public/actions/runs/49224137921), job 151432373300, [script](https://github.com/Rogerhu12/math-research-public/blob/4d9ff85b6d9238dfd690ee7650fcea38a98f6923/topics/visible-flex-new-mechanism/scripts/r940_two_physical_times_with_independent_rotated_gradients_and_an_unknown_common_metric.py), arguments 120 0,142 0,284 0,75 75,142 87,142 75,209. SHA-256 of the ordered potential coefficients 31f369e13c220289799ba74073a37ed528b758af9b7a70ccf44c649e067c02a0. The two local matrix rows for the physical gradients have independent columns for the two potentials. Run 49223973030 had stacked those columns in the wrong direction and stopped with a dimension error.

| Time pair in links | $\mu$ | ppm at $Q=360$, 3 by 3 | $Q$ for 1 ppm, 3 by 3 |
|---|---:|---:|---:|
| 0,71 | 50000 | 4.29 | 436.7 |
| 0,142 | 50000 | 4.47 | 417.9 |
| 0,37.5 | 5000 | 27.58 | 1103.9 |
| 0,37.5 | 50000 | 26.04 | 1160.5 |
| 37.5,71 | 50000 | 0 | 253.5 |
| 43.5,71 | 50000 | 0 | 244.3 |
| 37.5,104.5 | 50000 | 0 | 333.0 |

Each number in the third column is the nonnegative part of the sampled lower estimate. For the 0,37.5 pair with $\mu=5000$ the smaller grid gives 27.86 ppm. The larger grid gives $c=80.567116$, $b=.07006122$. This pair motivates an integral certificate using the original enclosed geometry.

## Allowing larger derivative changes at the same material points

[Run 49224235242](https://github.com/Rogerhu12/math-research-public/actions/runs/49224235242), job 151432692667, [script](https://github.com/Rogerhu12/math-research-public/blob/07cb7fa068928cd9def8b03b229bbc7cd759f430/topics/visible-flex-new-mechanism/scripts/r940_displacement_limited_physical_derivative_centers_for_independent_static_corrections.py), arguments 0 75 87 139, ordered coefficient SHA-256 a52fdbec7b347b6011a915e5e12b43fccd79a2f1bfad05f10730871d9d38b720. At each static input minimize quadratic strain by sparse normal equations with updated Gram squares. Split the position displacement and the linearized focal and support inequalities from the metric equations. Project displacement onto a ball of radius .000091 in the inner loop. Use true test quantities in the line search. Fit on 180 angular intervals per quadrant with three radial offsets and check on 480 intervals with five offsets. These tests use the original true middle.

| Time | Final RMS ppm | Final peak ppm | Maximal sampled position change in millionths | Maximal sampled derivative change in millionths | Focal product |
|---|---:|---:|---:|---:|---:|
| 0 | 70.777 | 134.007 | 14.90 | 600 | .998489 |
| 37.5 | 42.454 | 196.779 | 49.40 | 1405 | .998263 |
| 43.5 | 33.867 | 225.736 | 84.95 | 3805 | .998437 |
| 69.5 | 8.655 | 67.313 | 92.66 | 3036 | .995889 |

The broad error can decrease with larger derivative motion, in particular near the middle. All four new peaks increase and lie in the narrow range $.12754\le v\le.12972$. Those new peaks and the integral test must both be addressed when changing the centers.
