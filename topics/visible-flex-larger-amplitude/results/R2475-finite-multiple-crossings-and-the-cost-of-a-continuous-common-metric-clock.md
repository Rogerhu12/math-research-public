# R2475. Finite multiple crossings of the common-metric linearization and the cost of a continuous clock

The neighboring topic's R940 proves a local interior right inverse for finitely many physical positions when no material characteristic line belongs to more than two positions and every double crossing has nonzero Poisson bracket. The present results concern a fixed number of positions larger than two in the frozen transverse model, the loss in continuous time, and a distinct continuous-clock division estimate. The hypotheses for a variable-coefficient global right inverse on R2151 are open.

## Common physical initial metric

At a fixed material point and cotangent ray let $v=J\xi/|\xi|$, $J$ a quarter turn in the chart. After eliminating the two tangential modes, the common metric contributes the single scalar $h(v,v)$, and the normal symbol at time $t_i$ is $p_i=|\xi|B_i(v,v)$, up to a harmless common sign and factor. In a joint physical solve include the initial surface among the positions, give its equation zero right side, and vary its three coordinates. That row requires $h=\delta g_{F_0}$. A prescribed immobile initial surface instead sets $h=0$. These are different linear problems. A once-chosen new initial surface must still be held fixed through the later refinements.

At a simultaneous null direction with $B_i v\ne0$, $\partial_\xi p_i=2J^\top B_i v=c_i v$, $c_i\ne0$, when $|\xi|=1$. Put $b_i=v\cdot\partial_x p_i/c_i$. With the convention $\{p,q\}=p_\xi q_x-q_\xi p_x$, the bracket divided by $c_i c_j$ equals $b_j-b_i$. A common change of transverse phase shifts all $b_i$ together. Use $x$ below for the scalar coordinate in the $v$ direction.

## Any fixed finite number in the frozen transverse model

For distinct real $b_1,\dots,b_m$, $\lambda\ge1$ and $P_i=-i\partial_x+\lambda b_i x$, one has
$$
 \sqrt{\lambda}\Big(\sum_i\|u_i\|_2^2\Big)^{1/2}
 \le C(b_1,\ldots,b_m)\left[
 \Big(\sum_i\|P_i u_i\|_2^2\Big)^{1/2}
 +\sqrt{\lambda}\left\|\sum_i u_i\right\|_2\right].
$$
Here the norms extend over the full transverse line. The common tensor adjoint at frequency $\lambda$ controls the sum with coefficient $\lambda$, which suffices.

Rescale $X=\sqrt{\lambda}x$ unitarily. On $I_k=[k,k+1]$ put $v_i=e^{ib_iX^2/2}u_i$ and let $d_i$ be its mean. The square-summed error in replacing $v_i$ by $d_i$ is at most $\pi^{-1}(\sum\|P_{i,1}u_i\|^2)^{1/2}=E_k$, with norms on this interval. Form the positive Gram matrix of $e^{-ib_iX^2/2}$ on $I_k$. Its least eigenvalue $g_k$ is positive since a vanishing exponential polynomial in $X^2$ on an interval has all its coefficients zero. Moreover $g_*=\inf_{k\in\mathbb Z}g_k>0$. Each off-diagonal entry tends to zero as $|k|\to\infty$ by integration by parts and the diagonal entries equal one. Thus
$$
 \|u\|_{L^2(I_k;\ell^2)}
 \le E_k+g_*^{-1/2}\bigl(\|\textstyle\sum_i u_i\|_{L^2(I_k)}+\sqrt m E_k\bigr).
$$
Square-sum the intervals using the triangle inequality. This proves the claim and gives a computable constant. For $|k|\ge2$ the off-diagonal entries are bounded by $3/(|b_i-b_j|(|k|-1))$, so only finitely many interval Grams require direct bounds. A bounded number of separated slopes gives a uniform estimate when their relative values stay in a compact set off the coincidence diagonals.

## Continuous-clock limitations and a positive case

For continuously many slopes $b$ in an interval the same estimate with $\sum_i u_i$ replaced by $\int u_b\,db$ and with squared $L^2(db)$ norms fails already at $\lambda=1$. Take smooth compactly supported $a(b)$ and $\chi$, each of unit $L^2$ norm, and
$$
 u_b(X)=a(b)e^{inb}e^{-ibX^2/2}R^{-1/2}\chi(X/R).
$$
Its joint norm is one and its squared-sum transport norm is $\|\chi'\|_2/R$. For fixed $R$ the sum has arbitrarily small norm as $n\to\infty$ by rapid Fourier decay, uniformly on the fixed compact $X$ support. Then take $R\to\infty$. This example presupposes a whole interval of times characteristic at the same material covector. It identifies a genuine cost for uniformity over many times, without establishing the existence of that degeneracy on the actual movie.

There is a different estimate for an isolated simple crossing in the time variable. Suppose $p(t)=(t-t_*)a(t)$ on an interval, with smooth $|a|\ge m>0$. In the scalar equation $p(t)w(t)-h=f(t)$ take $h=-f(t_*)$. Then
$$
 a(t)w(t)=\int_0^1 f'(t_*+s(t-t_*))\,ds,\qquad
 \|\partial_t^k(aw)\|_2\le (k+\tfrac12)^{-1}\|\partial_t^{k+1}f\|_2 .
$$
Indeed the rescaling at each $s$ costs at most $s^{-1/2}$ in $L^2$, and differentiation contributes $s^k$. Thus time regularity can replace the isolated scalar singularity with a constant independent of a clock mesh. Several simple zeros of the same ray require the same value of $f$ at every zero in this purely pointwise equation. Transverse spatial propagation is what supplies a different mechanism in the finite crossing model.

For two nearby times, subtract their equations and divide by their separation: the new left side is $p_2\delta_t w+(\delta_t p)w_1$, with the common $h$ eliminated. The bracket candidate at a coalescing coincidence is consequently $\{p,\partial_t p\}$. This is a diagnostic, not a uniform nonlinear inverse. R2151 also has material spline joins of only certified $C^2$ regularity. An application to its full sphere would need a uniform construction across those joins, the variable coefficients and clock, low spatial frequencies, and a nonlinear iteration preserving thickness and material labels.

Source for the neighboring theorem: [R940 at its pinned commit](https://github.com/Rogerhu12/math-research-public/blob/8deb0e2a4b2f00b73c3303cf126debb27101e5a0/topics/visible-flex-new-mechanism/results/R940-a-local-half-derivative-right-inverse-at-the-actual-crossing-waist-directions.md).
