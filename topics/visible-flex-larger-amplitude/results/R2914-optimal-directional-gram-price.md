# R2914. Exact optimal directional cost for a joint convex Gram test

Use R2910 for one sign and point. Permute coordinates to $v\otimes z$. Restrict the coefficient space to the span of the rows of the two blocks of each of $Q,U$, of dimension $r\le12$. The orthogonal complement does not enter either differential. Write $K=Q^TQ-U^TU$ in the restricted coordinates.

**The exact price.** Keep the affine part of the signed form. Replace its quadratic part by a convex quadratic matrix function dominating the original on every actual coefficient and material direction. Minimize the maximum additive excess over unit coefficients and directions. The optimum is
$$
 \rho=\min_{\tau\ge0,\,S^T=-S}
 \left\{\tau:\ K+\tau I_{2r}+
 \begin{pmatrix}0&S\\-S&0\end{pmatrix}\succeq0\right\}.
$$
This uses one matrix of order at most 24, independently of the number of controls or times. For $r=0$ take zero. With a minimizing skew matrix, use the positive spectral part of the adjusted matrix, namely $(K+\left(\begin{smallmatrix}0&S\\-S&0\end{smallmatrix}\right))_+$. Use this positive part in the Schur test of R2910. It attains the optimum. Projection from the original coefficients cannot increase the price.

**Proof.** For any symmetric $H$ partitioned into four square blocks of the same size, nonnegativity on products $v\otimes z$ is equivalent to positive semidefiniteness after a skew-block adjustment as above. The adjustment vanishes on products. The sum of the positive cone and the adjustment space is closed, since the trace bounds the positive part in any convergent sequence of such sums. Its dual consists of positive matrices
$$
 \begin{pmatrix}A&B\\ B&C\end{pmatrix},\quad B=B^T.
$$
Each is a limit of sums of products times their transposes. Add $\epsilon I$ to make $A$ invertible and whiten $A$ by the same congruence on both factors of the block diagonal. Diagonalize the new $B$ by another common congruence. For diagonal entries $b_i$ subtract the outer products of $(e_i,b_i e_i)$. Only the lower block $C-B^2\succeq0$ remains by Schur complementation. Its spectral decomposition gives the remaining products, and the congruences preserve products. Separation proves the equivalence.

Every convex homogeneous quadratic replacement is nonnegative in every direction. Its worst excess must therefore cover the negative minimum of the original quadratic part on unit products, or zero if larger. Applying the equivalence to $H=K+\tau I$ proves that this lower bound is $\rho$, with attainment. The adjusted matrix has no eigenvalue below $-\rho$. Discarding its negative part therefore charges at most $\rho$ on products and gives the required convex replacement.

For example let the two variable increments have first two components $(z_1v_1+z_2v_2,z_1v_2-z_2v_1)$ and $(z_1v_1-z_2v_2,z_1v_2+z_2v_1)$ with zero third components. Their norms always agree. The unadjusted difference is four times the determinant on the full matrix space, so R2910 by itself can charge a positive price while the present cost is zero. This distinction matters when optimizing paired initial and moving changes. It does not decide whether the resulting full family of constraints is feasible.
