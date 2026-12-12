# R2543. Removing isolated persistent labels from a continuous-time material estimate

Let a compact material patch inside one smooth native cell have strictly negative Gaussian curvature at every original clock. Use a rational angular chart such as $y=\tan(q/2)$. On each of the finitely many closed native time slabs suppose $B_t(X)(v,v)$ has a semialgebraic numerator polynomial in time $N(t,X,v)$ of time degree $\le D$, with a bounded positive denominator smooth in space and semialgebraic on compact charts. Define $Z$ to be the projected set of labels where some direction is characteristic for a whole slab. Suppose $Z$ is finite on a neighborhood of the test patch. Then the scalar material estimate of R2523 holds **across $Z$** with some positive spatial gain, for all original times and all cotangent directions. It does not require any single-time or joint estimate at the exceptional labels. For R2151 one may take $D=408$. The finiteness hypothesis is a separate geometric test.

For precision there is an $M<\infty$ such that the gain can be taken $\gamma=1/[4(D+M)]$. Indeed the minimum over unit directions and the finite slabs of $\sup_{t\ {\rm in\ slab}}|N(t,X,v)|$ is a continuous semialgebraic function with zero set $Z$. The semialgebraic Łojasiewicz inequality bounds it below by $c\,{\rm dist}(X,Z)^M$ on each smaller closed coordinate rectangle. With empty zero set one uses a positive constant. R2523’s polynomial sublevel argument gives, for distance at least $h$ and any unit frequency, a sublevel measure bounded by $C(\epsilon/h^M)^{1/D}$. See S. Basu and A. Mohammad-Nezhad, [Improved effective Łojasiewicz inequality and applications, 2022, Theorem 1](https://arxiv.org/abs/2211.10034).

Use the dyadic spatial input $u_\lambda$ of R2523, with frequency $\lambda$ and physical localization windows of width $\lambda^{-1/2}$. Smooth time and spatial microlocal partitions may first separate the characteristic branches. Strict negative curvature gives a simple spatial root on each characteristic cone, so the normalized operator controls a transport $X_t=\partial_x+a_t\partial_y$ there, modulo uniformly bounded zeroth-order terms. Elliptic cones have the usual stronger estimate. Take $h=\lambda^{-\beta}$ with $0<\beta<1/2$. Windows whose centers have distance at least $2h$ from $Z$ obey precisely R2523’s frozen estimate with threshold $\sqrt\lambda$, except for the factor $h^{-M/(2D)}$. Their square-summed averaged $L^2$ norm costs
$$
 C\lambda^{-1/(4D)+\beta M/(2D)}
 (\|u_\lambda\|_2+\|p_t(X,D)u_\lambda\|_2).
$$

For the other windows **do not freeze the symbol**. In the coordinates of the local characteristic branch, each disk of radius $2h$ is contained in an $x$-strip of width $4h$. The elementary transport trace estimate is
$$
 \sup_x\|u_\lambda(t,x,\cdot)\|_{L_y^2}
 \le C(\|u_\lambda(t)\|_{L^2_{x,y}}+
       \|X_tu_\lambda(t)\|_{L^2_{x,y}}).
$$
This follows by writing the derivative of the angular $L^2$ energy and using the bounded divergence of $X_t$. The squared sum of the near cutoffs is bounded by a constant in those strips and by arbitrarily high inverse powers of the distance divided by $\lambda^{-1/2}$ outside slightly enlarged strips, by Schwartz decay and summation over the spatial lattice. Its supremum in $y$ has $x$-integral $O(h+\lambda^{-1/2})$ for finitely many bad labels. Cauchy–Schwarz in movie time and this trace estimate therefore bound the square-summed near averages by $C\lambda^{-\beta/2}(\|u_\lambda\|_2+\|X_tu_\lambda\|_2)$. In a characteristic cone the last transport norm is controlled by the scalar symbol and order zero. More explicitly, divide the homogeneous scalar symbol by the vanishing linear factor on this cone. The other factor is elliptic of degree zero there, so applying its localized inverse on the left gives the transport term plus a bounded order-zero remainder. For dyadic pieces of a general input, the commutators with the spatial and conic cutoffs are order zero with the square-summed bounds used in R2523. Localize inside the spatial test patch and extend the simple speeds smoothly. The rapidly decaying spatial tails of the dyadic kernels enter the order-zero term.

Choose $\beta=1/[2(D+M)]$ to balance the two estimates (one can increase $M$ if necessary). Summing spatial bands and then the temporal Fourier coefficients with $\langle n\rangle^{-2s}$, $s>1/2$, gives
$$
 \|z\|_{H^{-s}_t H_X^\gamma}
 \le C_s(\|p_t(X,D)z\|_2+\|z\|_2).
$$
The exponent and constants belong to that material patch. No spatial disk around an exceptional point has been removed.

The same proof applies to a closed semialgebraic curve set $Z$ if the time in the $O(h)$-neighborhood of $Z$ along every relevant unit-speed local characteristic segment is at most $C h^{1/k}$, uniformly in clock and footpoint. In characteristic flow coordinates, the one-dimensional bound on $\sup_x|u_\lambda|$ along each individual trajectory and integration over its footpoint replace the strip argument. The tails of the cutoffs obey the same bound by dyadically enlarging the neighborhood. This gives the exponent $1/[4(D+kM)]$. A characteristic curve lying inside $Z$ requires independent treatment. Thus the actual issue for this extension is whether a singular support curve can trap a common asymptotic ray.

[Full continuous clock degree and positive denominator](https://github.com/Rogerhu12/math-research-public/actions/runs/48946951703) · [Actual second-order temporal type at the triple-ray label](https://github.com/Rogerhu12/math-research-public/actions/runs/48947867113).
