# The first-jet pole value needs at least two sheets without a mirror

Use the [observable $(v,U)$](R940-a-conjugate-observable-on-the-actual-collar-gives-the-polar-degree-and-a-complete-order-test-from-only-the-first-jet.md) with strictly convex pole $P$, $e=N(P)$, positive $d,\sigma$ on the punctured cap and positive definite $B$ inside. Assume the map is nonconstant. Then its local index over $(0,-1)$ at the pole is at least two. No spatial or material reflection is required. The proof only needs the preceding hypotheses, in particular bounded curvature and continuity of the shape at the pole.

## Quadratic vanishing in polar distance

Write $r$ for distance from the pole, $\partial_r=-\partial_s$. We have $C=r+O(r^3)$ and $q=-1+O(r^2)$ from the radial Jacobi equation with bounded curvature. The unit meridian velocity is Lipschitz in ambient space, so $\beta=-r+O(r^3)$ by integrating its inner product with its final value. Also $N_z=1+O(r^2)$. Since $\alpha_s=-m\sigma$ and $\sigma=O(r^2)$ we obtain $\alpha=O(r^3)$ and $v=O(r^2)$. For the second observable use the exact cancellation
$$
 (\sigma-CV_z-qd)_s
 =m\alpha+a(\beta+CN_z)+CKd=O(r^3).
$$
The numerator vanishes at the pole and $\sigma$ is bounded below by a positive multiple of $r^2$. Thus $U+1=O(r^2)$ too.

## Energy of an annulus

In oriented normal coordinates the conjugacy equation is $\nabla U=J M\nabla v$ with $J$ the positive quarter-turn and $M$ the coordinate conductivity matrix, including the Riemannian area factor. It is continuous positive definite near zero, since $d/\sigma\to1$. Put $L=M(0)^{1/2}$. Under $x=L y$ the matrix becomes $(\det L)L^{-1}M L^{-t}$. Divide $U+1$ by $\det L$, so the transformed coefficient tends to the identity. For the resulting planar map $F$ and any fixed $b>1$, on a small enough closed disk of radius $\rho$ we have
$$
 \|DF\|_{\rm op}^2\le b\,\det DF.
$$
Indeed the two rows approach equal orthogonal lengths in relative terms, uniformly in the direction of the first row, with both rows zero when that row vanishes. The quadratic bound $|F|\le M_1|y|^2$ persists.

Take $\rho$ small enough that zero is the only zero in the disk. Let $k$ be the local index, $0<c<\min_{|y|=\rho}|F|$ and $0<h<\rho$ with $M_1 h^2<c$. Compose $F$ with the radial cutoff equal to 1 through radius $M_1 h^2$, zero from radius $c$, and linear in the logarithm between. Its Dirichlet integral on the disk is at least $2\pi/\log(\rho/h)$ by radial Cauchy–Schwarz. By distortion and the degree formula on the target disk of radius $c$ it is at most $2\pi b k/\log(c/(M_1 h^2))$. One can smooth the two cutoff corners within the target disk before passage to the limit. Let $h\to0$. We get $2\le bk$. Taking $b<2$ proves $k\ge2$.

## Let the pole normal vary

At a fixed spatial $P$ take simple rim roots of $\alpha=(X-P)\cdot T$. These are precisely the critical points of $|X-P|^2$. For an admissible $e$ with the projected pole value avoided by the trace, the full degree equals
$$
 \sum_{\alpha=0}\operatorname{sgn}\alpha'\,
 \boldsymbol 1_{\{\,\sigma> e\cdot(CV-qR)\,\}}\ \ge 2 .
$$
In fact multiply the two coordinates $v,U+1$ by $d,\sigma$ respectively. The resulting vector is $(-C\alpha,\sigma-e\cdot(CV-qR))$. Its intersections with the upper ray have positive sign exactly where $\alpha'>0$. Thus the pole-normal feasibility problem at a given $P$ only changes across explicit planes intersecting the normal sphere. For instance one distance minimum and one maximum cannot suffice for any admissible normal avoiding the trace. If there are just two minima and two maxima then both minima must lie on the strict upper side of the displayed test and both maxima on the lower side. For a piecewise affine loop of the **scaled pair** the same ray computation applies with segment interpolation of the coefficients, including the vector $CV-qR$.

The result concerns a positive disk. On a signed disk with a strictly convex positive neighborhood of the pole the local count still holds when the observable is nonconstant there, but other sheets can contribute with either sign.

In any case at least two distinct minima have positive second coordinate and at least two distinct maxima have negative second coordinate, since there are equally many maxima and minima. For any such selected two of each let $D_i=CV_i-qR_i$. For nonnegative weights $\lambda_i$ summing to one, give minima sign $\epsilon_i=1$ and maxima sign $-1$. A necessary condition **independent of the normal** is
$$
 \sum_i\lambda_i\epsilon_i\sigma_i+
 \left|\sum_i\lambda_i\epsilon_iD_i\right|>0 .
$$
It follows by summing the four strict inequalities and maximizing over unit $e$. If every selection fails for some choice of weights, no tilted polar normal is possible at the given $P$ with a loop avoiding the pole value.
