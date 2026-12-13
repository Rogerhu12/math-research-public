# Terminal pressure including the Gram Hessian

On the same B metric and late R2707 rows as the [barrier test](2026-12-13-terminal-log-determinant-tests.md), the small Ritz search using the actual residual Hessian found negative directions. The tested updates did not improve the largest sampled spectral residual. In particular reducing a mean squared excess does not verify the required uniform accuracy.

Use the ordinary Cartesian $(1229,768,76)$ increment at each pose separately. Flatten a symmetric matrix as $(a,\sqrt2 b,c)$ after whitening by the initial Gram and use units of $10^{-11}$. Write $D$ for the resulting residual. Use the R3127 spectral squared-excess loss at cutoff $c$ and regularization $\rho$. For an increment $v$ in these units and its whitened differential $B_v$ before rescaling, the contribution to the second variation beyond the R3127 Gauss–Newton matrix is
$$
 2\cdot10^{-11}\sum \left\langle\nabla\ell(D),B_v^T B_v\right\rangle .
$$
This follows from the exact quadratic change of the metric. Use the damped Gauss–Newton matrix for the generalized Ritz denominator and the displayed quadratic form for the numerator. A value below $-1$ makes the combined model negative along that direction.

Take the 28 stages, training shift $.489$ with nine radial probes per cell, cutoff schedule $1.04,.985,.94,.905$ with changes every six stages, $\rho=\max(10^{-6},.001\cdot.68^j)$, seed 193713. At stages $0,2,5,8,12,17,22,27$ include the eight-step Ritz calculation with one random restart direction and test the extra steps on the actual quadratic residual. Reconstruct the physical tangents on two independent grids with eleven radial probes and shifts $.317,.863$. In part order the last smallest Ritz values were approximately $-3.13134$ and $-.02568$. These are floating-point model diagnostics only.

Clock | Input peaks | Last iterate peaks
---|---:|---:
$1$ | 1.18528, 1.20868 | 1.55247, 1.54587
$.972$ | 1.46751, 1.47329 | 3.03495, 3.02951

The saved best training row on both independent grids reproduces the input peaks. The high curvature cost of a coefficient step in this loss does not measure the peak reduction. All reported comparisons here are finite-grid tests. The Schur update of the common initial map changes the problem and cannot be counted as another refinement on B.

[Run 49110709663 source](https://github.com/Rogerhu12/math-research-public/commit/7eea1425bdbd55eea8b70809ab7b694516288297), parts 0–1. SHA-256 of the two reports followed by those of the two state archives

```
a69b7c922bb30bb009375ab1403ccf0a92c4d6580c15406053d2cc33bbfb6b5d
64ccc0088d54123833af06d35d02e982eb3120bb94b8d44a484e482b77bb0fe8
cea717e64dbd4258a0c9e7d22dbe558a1b5739de1400f9bd17353e24a24982ba
e26b174f4967c4bfb290b913ce3864d181bbabf26e401b9a8051fea09ae39f15
```
