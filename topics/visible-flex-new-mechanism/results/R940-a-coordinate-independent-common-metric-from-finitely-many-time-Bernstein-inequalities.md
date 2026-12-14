# A coordinate-independent common metric from finitely many time Bernstein inequalities

**Proved.** Let $M$ be a compact smooth material surface and let $X_t$ be a continuous family of $C^2$ immersions in the $C^2$ topology, polynomial in time on finitely many specified links. Fix the link degrees, parameter intervals, and $0<\epsilon<1$. Write $G_t=X_t^*e$. The following conditions are equivalent.

1. At each $p$ there is a single symmetric tensor $h$ such that $(1-\epsilon)h\prec G_t(p)\prec(1+\epsilon)h$ for all $t$.
2. At one **uniform finite dyadic depth** $d$, at every $p$ there is a single $h$ with those same strict inequalities for all time Bernstein control matrices of $G_t$ after subdivision, retaining degree twice each corresponding position degree.
3. A single smooth metric on $M$ gives maximum relative spectral error strictly below $\epsilon$ on the full family.

For any successful $d$, there is a canonical $C^1$ metric given by a strictly concave **three-variable** problem at each material point. No material triangulation or choices on polar and mirror seams enter this definition. If the immersions have higher spatial regularity, the metric inherits the regularity of their first derivatives.

## Uniform depth

For (1) to (3), compactness of time and strictness extend each pointwise solution as a constant matrix on a small coordinate neighborhood. Use a finite subcover and a smooth partition of unity. Convexity preserves the strict comparisons, and compactness gives a uniform margin. For (3) to (2), consider one degree-$n$ polynomial matrix $G$ on a link. On a subinterval $[a,a+\ell]$, its $j$th coefficient is
$$
 G(a)+\sum_{k=1}^j
 \frac{\binom jk}{\binom nk}\,
 \frac{\ell^k}{k!}\,\partial_t^kG(a).
$$
This follows by expanding in powers of $(t-a)/\ell$ and converting monomials to degree $n$ Bernstein form. The remainder is $O(\ell)$ uniformly on each compact chart and on all finitely many links. Use the one-sided polynomial at a junction. At sufficiently large depth, preserve the margin for the metric in (3). Condition (2) implies (1) directly by convexity.

A successful interval computation may have tested different time depths for different spatial coefficients and different links, with local trial matrices varying in space. If every accepted spatial coefficient has **one** metric coefficient through all times, let $d$ be any common upper bound on those depths. Subsequent time subdivision uses nonnegative weights of sum one. The same metric coefficient therefore works at all deeper subdivisions. Sum over the spatial Bernstein weights at any fixed material point, using its own actual parameter values in the enclosed quantities. This gives (2) at the common $d$, even when the spatial subdivisions used in one angular coefficient differ from those in the other angular coefficients. A limiting polar frame can be fixed along any one tested approach at a pole. No agreement of the distinct trial matrices across spatial boxes is required.

## A unique center and freezing it

At each $p$ write $B_j$ for the time controls in (2), with multiplicity. Take the unique maximizer
$$
 h_d(p)=\arg\max_h\sum_j
 \left[\log\det((1+\epsilon)h-B_j)
      +\log\det(B_j-(1-\epsilon)h)\right]                         \tag{1}
$$
over the strict inequalities. The matrices in (2) are positive definite by summing or combining the strict comparisons. The feasible set for $h$ is open, bounded and convex. At its boundary at least one determinant tends to zero, while all others are bounded above. The maximum is attained in the interior. For a slack $S$ and a variation $U$ of $h$, the Hessian of a log determinant term on $U$ is
$$
 -(1\pm\epsilon)^2 \big\|S^{-1/2}U S^{-1/2}\big\|_F^2 .
$$
This gives uniqueness and a nonsingular derivative of the stationarity equations. Those equations and the implicit function theorem give the asserted regularity. A change of material basis adds constants to the objective independent of $h$. Thus the pointwise definition is intrinsic. It respects any material symmetry that permutes the full multiset of control forms, including link reversals at equal degree.

For 86 degree-one position links and 56 degree-three links, depth nine gives $(86\cdot3+56\cdot7)2^9=332800$ controls per material point. Equation (1) defines a single metric even when a later physical optimization changes all positions. To study refinement at fixed metric one must evaluate (1) only on the frozen reference motion at fixed depth and tolerance, then use that same tensor on every later candidate. Reoptimizing (1) on a new motion does not prove such convergence.

The [point evaluation code](../scripts/r940_one_coordinate_invariant_metric_center_from_the_full_time_bernstein_inequalities.py) uses a few separating eigenvector inequalities for a starting matrix and Newton steps for the three entries. It scales slacks before minimizing the negative sum. Its independent interval check tests the returned rounded tensor on a whole time history at the specified material point. That check certifies feasibility when it passes. It does not assert that the rounded tensor is the exact maximizer or that other material points are covered.