# R3200. Quadratic accuracy of a finite family of convex position tests and a minimax fit on the 393 clock

Use the unscaled $P$ of R3116 and the full initial $g_*$. A state at each clock knot is a Cartesian displacement from a compact convex set of spatial $C^2$ fields of finite dimension. Interpolate the displacements affinely between consecutive knots. Prescribe zero at both endpoints. Assume the geometry of the entire choice set has been checked as in R3192. This section concerns the metric, in ppb with $D=10^9$.

## Exact expansion, and a contraction loss quadratic in the spacing of a net

Use orthonormal initial directions. At time $u$ on an intervening interval let $T$ be the three by two matrix of $dP$ and $Z$ the matrix of the interpolated displacement differential. Write
$$
 L(Z)=D(T^TT-I+T^TZ+Z^TT),\qquad G(Z)=L(Z)+DZ^TZ.
$$
Fix **anchor** fields at the knots, with interpolated differential $C$. They need not coincide with the states being optimized. Test
$$
 \begin{pmatrix}
 pI-L(Z)&\sqrt D\,Z^T\\
 \sqrt D\,Z&I_3
 \end{pmatrix}\succeq0,\qquad
 pI+L(Z)+D(C^TZ+Z^TC-C^TC)\succeq0.                 \tag{1}
$$
These are affine matrix inequalities in the free coefficients and $p$. The first is exactly $G(Z)\preceq pI$. The matrix on the right is precisely $pI+G(Z)-D(Z-C)^T(Z-C)$. Thus (1) implies both signed bounds. There is no error in the expansion inequality, and the only excess in contraction is the square of the **difference** from the anchor derivative. In particular a very small Gram target does not require an equally small bound on the entire displacement derivative.

Let $p_*$ be the minimum whole-motion price over the prescribed knot sets. In each knot set take a finite $\eta$-net of derivatives in the uniform operator norm for $g_*$. In (1) minimize over the original convex sets, trying every choice of anchors from the nets. If $v_\eta$ is the best of these convex optima then
$$
 v_\eta-D\eta^2\le p_*\le v_\eta.                 \tag{2}
$$
Indeed a minimizing sequence has a limit in the compact product, and the uniform Gram price is continuous. Take anchors nearest its minimizing states. The derivative discrepancy on any intervening interval is at most $\eta$, by convexity. Reuse the same minimizer and raise the tested price by $D\eta^2$. This proves the left inequality, and the right follows from sufficiency. There is no sum over time intervals. For instance $\eta=10^{-7}$ costs at most $.00001$ ppb. For a displacement with derivative norm as large as $7.4\cdot10^{-6}$ the corresponding zero-anchor charge would be $.05476$ ppb.

At each fixed material point the two matrices have degree at most twelve on the **entire** interval. The interval square representation of R3172 gives positive semidefinite blocks of sizes 35 and 30 for the first, 14 and 12 for the second, with affine matching of coefficients. Thus on a finite material set (2) is a two-sided guarantee from finitely many semidefinite problems whenever the knot constraints admit such representations. One must keep the state variables at the shared knots common across intervals. For the full sphere the same continuum conclusion (2) holds. On grids approaching all labels one may add a common spatial modulus of continuity for both $G(Z)$ and the second signed test in (1) before using the finite set upper estimate. A common modulus exists by compactness in regular charts. Its numerical size would need to be certified.

An alternative sufficient test needs only small blocks. At the degree-twelve Bernstein index $j$ put $q=j/12$, $Z_q=(1-q)Z_0+qZ_1$ in terms of the two endpoint derivative matrices. The exact coefficient of $Z^TZ$ is
$$
 Z_q^TZ_q-\frac{q(1-q)}{11}(Z_1-Z_0)^T(Z_1-Z_0).
$$
Use (1) coefficient by coefficient, with the affine rows of the full polynomial matrices. For the first inequality this is a $5$ by $5$ Schur test with $Z_q$. For the second it uses the actual Bernstein products with the fixed $C$. Positivity of all these coefficients implies (1). The extra expansion allowance in the first test, relative to the true $j$th Gram coefficient, is exactly the nonnegative difference term above times $D$. In the second test a comparison to the $j$th Gram coefficient costs at most $D\eta^2$ if both endpoint discrepancies are at most $\eta$. Apply the displayed identity to $Z-C$ and discard the nonpositive part. These are sufficient coefficient tests. The two-sided statement (2) for the real-time minimum uses the interval tests.

## Fitting all directions by one moving threshold

A sparse proposal procedure avoids enumerating nets. For a list $Y_i$ of symmetric two by two matrices the minimizer over $X_i$ of
$$
 \rho\max_i\|X_i\|_{\rm op}+\tfrac12\sum_i\|Y_i-X_i\|_F^2
$$
is obtained by clipping every eigenvalue to a **common** interval $[-t,t]$. Write $s_k$ for the absolute eigenvalues, including both per matrix. Use $t=0$ if $\sum s_k\le\rho$, and otherwise the unique positive solution
$$
 \sum_k(s_k-t)_+=\rho .
$$
For a fixed threshold, diagonalize each $Y_i$. Removing the off-diagonal entries of $X_i$ in that basis preserves the norm cap and lowers the squared distance. This gives the clipping formula. Differentiating the remaining scalar objective gives the equation. Starting with all indices, compute $(\sum s_k-\rho)/n$ on the current set and delete indices below that mean. On deletion the mean can only rise. Every deleted index stays inactive, so this gives the answer in finitely many steps, with zero handled as above.

The computation uses this proximal map in a residual splitting iteration for the linearized Gram at each physical knot. The actual gradient square is included in candidate selection and updated on the right hand side with damping. A fixed-point or optimality assertion for the nonlinear iteration is unnecessary. All prices after the fit use the actual saved positions. The finite net guarantee is separate from the proposal calculation.

Use all angular spans at R3144 level two. Subdivide each old radial span by $8,4,2,1$ according as its left endpoint is below $.08$, between $.08$ and $.175$, between $.175$ and $.48$, or at least $.48$. Preserve the seam and interpret the final radius as in R3140. At knot 19 compare the three differential penalties given by adding $2\cdot10^{-8},2\cdot10^{-10},2\cdot10^{-12}$ to the diagonal trace in the normal equations. For each fit use the held grid and the permissible multiples from the R3192 geometric test. Use the winning penalty on all thirteen other moving knots. Retain the same nine multiples at each knot for the dynamic program, with zero at 12 and 27. In addition to the $20000$ ppb library ceiling, impose a raw differential bound below $7400$ in nanounits after the dyadic step, relative to the moving $F$ metric. The R3192 curvature reserve covers the corresponding variance because $3.02429(7.4\cdot10^{-6}/.99999999)^2<2\cdot10^{-10}$. The normal loss below $.000015$ and the same position bound fit the R3116 support test. The original terminal displacement bounds remain unchanged. The full step replay and selection use actual quadratic prices on all fifteen intervals.

## Actual recovery and independent comparisons

[Job 150991940829](https://github.com/Rogerhu12/math-research-public/actions/runs/49086153513/job/150991940829) reports the following trial maxima at knot 19, in ppb and rounded up. The raw held column keeps the unattenuated vector. The final column uses the best permitted step on that separate selection grid.

Trace increment | Fit | Raw held | Geometry multiplier | Selected
---:|---:|---:|---:|---:
$2\cdot10^{-8}$ | 1.108898 | 1.236189 | .07515907287597656 | 1.444381
$2\cdot10^{-10}$ | 1.003762 | 1.266615 | .06188404560089111 | 1.444221
$2\cdot10^{-12}$ | 1.003284 | 1.259551 | .061718642711639404 | 1.444304

Thus the second trace increment is used on the other thirteen knots. The smaller and larger library steps coincide on every selected word. The largest verified projected price in the fourteen corresponding R3192 certificates is $104.65498789988727$ ppb. Taking the exterior into account gives the whole-motion bound **below $104.655$ ppb**, for the entire convex library on the moving band. All tests use the differential and curvature reserves specified above.

The chain takes eight eighths of every allowed multiplier. Its largest degree-twelve control value on the selection grid is below $1.444300$ ppb. The same upper number holds for the control maxima on both held grids, the independent $(687,299,.313)$ grid and the refined partition grid with three shifts at phase $.281$. On each held grid the seven direct time samples per interval give a maximum below $1.444221$ ppb, compared with $1.492808$ ppb rounded up on the input. These finite prices exceed the corresponding R3192 results. Thus this refit improves the conservative projected bound while the earlier fields retain the lower peak on the replay grids. Neither comparison asserts global minimization over the continuous coefficients.

Artifact 16668573580 contains the following files with their SHA-256 values.

* `minimax-active.npz` — `eff40a59820bd2c37b7c2cf0f2c330e759ba6485236ec749a08470dc2d519d57`
* `minimax-active.json` — `0c045a5953bb5e3530d2670dd2fa408bb948e0125f8705e4603db5fb340a3703`
* `minimax-active-chosen.json` — `2892d3f6bbb308a702751aafa02006c0bd0b56b02feb912e6ff6b24fd83aae97`
* `minimax-active-held-0.json` — `6c4e366e0d81134c85c5e259c0b4f2b14e063a4ace18f0f33d615cfd89b72f40`
* `minimax-active-held-1.json` — `c0dd3b0262379677d500ea6352a6eacedc36c744ef87b5f215eae7e7c9c1984d`
