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
