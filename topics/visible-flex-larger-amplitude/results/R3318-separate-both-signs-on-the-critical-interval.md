# R3318. Separate the two signs on the actual B peak interval

For piece 13 of $Y_*$ put $A=10^9((dY_*)^TdY_*-g_B)$ and take eigenvalues with respect to $g_B$. Throughout this **whole** piece, including both endpoints, the pole and all material directions,
$$
 \tfrac12(\lambda_{\max}-\lambda_{\min})<1.02 .
$$
This holds also for the final sixteen-position version of R3310. Over the entire movie a positive error at least $1.16$ and a negative error at most $-1.16$ can never share a label and a time. This separates the two pressure sets in the actual movie without any tangent-line hypotheses. Below I give a further strict decrease of the true maximum that leaves all sixteen neighborhoods fixed. The step size depends on the separation, which still needs quantitative control for iteration to $.01$.

## The trace-free test

On the 981 shoulder cells of R3179 piece 13, take the full original price in that result with $d=.013$. Retain all cells at or below $.85$. Their number is 433 with upper price below $.779$. On the other 548 repeat the $N=960$ phase grid, 112 radial intervals and 432 angular intervals per quadrant. Use the preconditioned symmetric matrix residual $R$ and the same reflected product filter $H_{.254}\otimes H_{.254}$ as in R3179. For each matrix record
$$
 h=(R_{11}+R_{22})/2,\qquad
 D(R)=\sqrt{(R_{11}-R_{22})^2/4+R_{12}^2},
$$
taking maxima separately for $h+D,D-h,D$. The upper bounds in ppb are

Measurement | Positive | Negative magnitude | $D$
---|---:|---:|---:
Raw | 1.239837 | 1.217632 | .696368
Product filter | 1.250460 | 1.223935 | .698108

[Run 49088857225 source](https://github.com/Rogerhu12/math-research-public/commit/c2b81667ab1eeeda7d1dd7e74433a59e9fc12cd7). The input is the R3179 part for the original shoulder of piece 13. See TARGET_CELLS and the final PAIR_SIGN. Report and paired-array SHA-256

    1795f3ef78cd9bb736594b28e1d6e254f41f902985af662bb6b07830e10a6b69
    d25b1b733c2e62309b6cb73471bd40dfd86f015eafb35a692ded19a0aec5a737

Fix a phase node. Denote the continuously preconditioned initial metric by $G$ and the corresponding physical residual in ppb by $R$. Every repeated test checked $1-1.32(k+2\cdot10^{-7})>.90$. Hence $\|G-I\|<.10$ throughout the cell by R3179. For the spatial norming of $D$, fix an arbitrary unit vector in the two components $((R_{11}-R_{22})/2,R_{12})$. Its linear functional on the matrix has operator-norm dual norm one. Apply R3275 to this scalar and take the supremum over the unit vector **after** the spatial bound. The reflected tensor rule is legitimate because the reflected off-diagonal entry changes sign, preserving $D$. The projection is linear, so the same filter acts before the norm. With native mass $<1.91$, single spectral mass $<.008$, correction mass $<.0131$, clock sum $<7$ and frame mass $<4.70$, the R3179 entry calculation and R3275 measurement allowance give
$$
 D(R)<1.013(.698108+1.935\cdot .013)+.002<.736 .
$$
Use $|h|\le\|R\|<1.1(1.348765)$ by R3275. Subtract the same scalar times the **metric** when returning to actual directions. The half-gap on the cell at this node is bounded by
$$
 \|G^{-1/2}(R-hG)G^{-1/2}\|
 <\frac{.736+.10(1.1)(1.348765)}{.90}<.983 .
$$
For a single material point and two arbitrary fixed initial unit directions take half the difference of their signed squared-speed errors. The common phase denominator and degree bound are unchanged, since both directions are fixed in time. R3179 gives $1.036(.983+.000202)+.000202<1.02$ on the continuum. Take the supremum over both directions. The disk price is below $.34$. On the insertion supports of piece 13 the final R3363 price is below $.56156$, and R3310 only adds a support on piece 8. On all other pieces the two final motions cost below $1.156$ by R3275 and R3310.

## A smooth signed variation with a whole interval of strict descent

Take the final R3310 movie $X$. In time and ambient space form the two compact sets $K_\pm$ of $(t,X_t(p))$ where some $g_B$-unit direction has the corresponding signed residual at least $1.16$ ppb. They are disjoint by injectivity and the half-gap estimate. Both avoid the closed graph over the union of insertion supports and the graph over the complement of the interior of piece 13. Call that forbidden compact set $L$. Only nonempty pairs matter below.

Let $r$ be the smaller of $1/4$ and one fifth of the least pairwise distance among $K_+,K_-,L$. Convolve the difference of indicators of the closed $2r$-neighborhoods of $K_+,K_-$ in $\mathbb R^4$ with a nonnegative smooth unit-mass bump supported in the radius $r$ ball, for instance the normalized exponential of $-1/(1-|y|^2/r^2)$ inside and zero outside. The resulting $\chi$ is identically $\pm1$ near the respective signed sets and zero near $L$. Set
$$
 V(t,x)=-\chi(t,x)x,\quad C=1+\sup|d_xV|+\sup|d_x^2 V|,
 \qquad X^a_t=X_t+a V(t,X_t),\qquad 0\le a\le 10^{-11}/C.
$$
If one of the signed sets is empty take its indicator to be zero. For $0\le a<b$ in this interval the whole-domain peak in ppb satisfies
$$
 M(X^a)-M(X^b)>1.99\cdot10^9(b-a).
$$

Indeed every signed value initially below $1.16$ stays below $1.181$, by the tangent multiplier bound $2aC+(aC)^2$ times the original squared speed. On a signed plateau the squared speed is multiplied exactly by $(1\mp a)^2$. By R3179 the original shoulder witness gives
$$
 (1.234086-.013)/(1+.013412+2\cdot10^{-7})>1.204 .
$$
R3275 preserves this bound on the unmodified motion, and R3310 retains the exact peak. Therefore some signed value stays above $1.183$ for the entire step interval. Every maximizer at $b$ is on its original signed plateau. For that same direction the signed value decreases at rate greater than $1.99\cdot10^9$ in ppb throughout. Evaluating it at $a$ proves the inequality.

Finally the ambient map at each time is bi-Lipschitz with lower constant $1-aC$. For a surface with reach at least $R$, its image has reach at least
$$
 \frac{(1-aC)^2R}{1+aC+aCR}.
$$
In the two-point formula, project the old chord to the old normal before applying the derivative, since its tangent part goes to the new tangent. Bound the Taylor remainder by $aC$ times half the squared chord. The claimed bound follows using the lower Lipschitz estimate on the new chord. R3179, R3302, R3363 and R3310 permit $R=\min(.3308,1/3.02388)$, leaving this lower bound above $.3307$. Smooth ambient composition preserves the required spatial topology. The initial and final maps, the prescribed intervals and all exterior times are fixed. The step can be very small because it depends on the separation of the signed sets.
