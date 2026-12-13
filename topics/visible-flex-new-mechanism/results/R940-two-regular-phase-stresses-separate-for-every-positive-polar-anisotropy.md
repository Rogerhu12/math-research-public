# Two regular phase stresses separate for every positive polar anisotropy

**Proved.** In the [fractional pole calculation](./R940-a-single-exponential-price-for-two-phase-rows-at-a-pole-with-fractional-radial-curvature.md), remove the smallness hypothesis on $\mu$. The high-frequency determinant bound there holds at **every** $0<\mu<1$, locally uniformly in this interval for the universal two by two matrix. This allows a large-anisotropy elliptical cap in the regular pair of the [four moving rows](./R940-four-moving-stress-rows-have-a-common-polar-matrix-and-small-unscaled-errors-on-both-edges.md). The key is that all the leading contributions in the derivative series can be summed before estimating from below.

Use $\delta=10/3$, $p=2+\delta$, $q=2+2\delta$, $D=\det A$, $U=K_\delta/(p^2\sqrt D)$ and write
$$
 c_j(d)=(-1)^{|j|}\prod_{\nu=0}^{|j|-1}
                       \frac{\nu+1+d/2}{\nu-d/2},\qquad
 C_d=\lim_{j\to+\infty}(-1)^j c_j(d) j^{-1-d}.
$$
The constants at $p,2\delta,q$ are real and nonzero by the convergent logarithmic remainders of the product. Put $u_j=U/c_j(p)$. In (6) of the fractional calculation,
$$
 \begin{aligned}
 T_m(\xi)&=\sum_{s\ge0} A_{m,s}\xi^s,\\
 A_{m,s}&=\sum_{|k|+|n|+|m-k-n|=m+2s}
        c_{k+n}(2\delta) P(k,n)u_k u_n,\\
 P(k,n)&=(p-1)\big[p^2-2p(k^2+n^2)+4(p-1)kn\big].
 \end{aligned}
$$
We claim that on every compact complex subdisk of $|\xi|<1$, with all derivatives,
$$
 \frac{T_m(\xi)}{U^2 m^{1+\delta}}\longrightarrow
 -\frac{2p(p-1)C_{2\delta}}{(1+\delta)C_p}
       \left(1+2\sum_{s\ge1}\frac{(-1)^s}{c_s(p)}\xi^s\right).            \tag{1}
$$
To see this, the three integers $k,n,m-k-n$ have total negative part $s$. First discard the terms with negative third integer. For them $m<j=k+n\le m+s$. At fixed $j$ the sum of the absolute values is at most $C U^2(1+|j|)^\delta$. Indeed the larger of $|k|,|n|$ is at least $|j|/2$ and absorbs the quadratic factor, leaving a summable factor of the smaller index. Hence these terms contribute zero in the limit at fixed $s$. The same bound summed over $|j|\le m+s$ gives
$$
                    |A_{m,s}|\le C U^2(1+m+s)^{1+\delta} .               \tag{2}
$$

For $s>0$ one of the first two integers must now be negative. If both are negative they have bounded magnitude. The remaining contribution is exactly
$$
        2u_s\sum_{n=0}^{m+s}c_{n-s}(2\delta)P(-s,n)u_n .
$$
After division by $U n^\delta$ the summand at $n\to+\infty$ tends to
$-2p(p-1)(-1)^s C_{2\delta}/C_p$. Summing the powers proves (1) for each positive coefficient. For $s=0$ the surviving indices satisfy $k,n\ge0$ and $k+n\le m$. Split at $k\le n$ and exchange the other half. For fixed $k$ the limit of the normalized inner sum over $k\le n\le m-k$ gives the same expression as for $s>0$ with $s$ replaced by $k$ (without the factor two). The diagonal contributes zero after normalization since the series of absolute diagonal terms is bounded by a constant times $U^2\sum_{n\ge0}(1+n)^{-3}$. More precisely the product has exponent $2\delta+1+2-2(p+1)=-3$. The half-sum including $u_k$, after normalization, is dominated at fixed $k$ by $C(1+k)^{-p-1}$ since $k+n\le2n$. Consequently its full constant coefficient limit is
$$
          -\frac{4p(p-1)C_{2\delta}}{(1+\delta)C_p}
                                           \sum_{k\ge0}\frac{(-1)^k}{c_k(p)} .
$$
The integral below gives $1/2$ for the last series, as required in (1). Bound (2) now gives the asserted local convergence with derivatives.

Indeed put $a=p/2>1$. The analytic series
$$
             F(\xi)=\sum_{s\ge0}\frac{(-1)^s}{c_s(p)}\xi^s
                      =a\int_0^1 (1-t)^{a-1}(1-\xi t)^a\,dt             \tag{3}
$$
follows by expanding the binomial and integrating each coefficient, whose successive ratio is $(s-a)/(s+1+a)$. Continuity up to $\xi=1$ along the real interval gives $F(1)=1/2$. For $0\le\xi<1$,
$$
       -F'(\xi)=a^2\int_0^1 t(1-t)^{a-1}(1-\xi t)^{a-1}\,dt
                    \ \ge\ \frac{a}{2(2a-1)}>0.                        \tag{4}
$$
Thus the differentiated limit in (1) is separated from zero on the real interval. Convergence is only being used on compact subsets of the open unit disk.

It follows that $|T'_m(\mu^2)|\asymp U^2m^{1+\delta}$ for all sufficiently large $m$ at each fixed anisotropy, uniformly on compact subintervals. In the notation of the fractional calculation the absolute determinant before changing from polar parameters to the two actual regular stresses is
$$
 4m\mu^{2m+1}\left|(p-4m^2)u_m\,
       \frac{q-4m^2}{q^2\sqrt D\,c_m(q)}T'_m(\mu^2)\right|
                        \asymp\mu^{2m}m^{-2\delta}.
$$
All entries have the old polynomial upper bound times $\mu^m$ by (2). A fixed invertible change of regular central tensors preserves both conclusions. Together with the [singular pair](./R940-pole-direction-and-eigenvalue-ratio-separate-at-the-first-fractional-order-of-the-singular-stresses.md), whose normalized recurrence needs only $0<\mu<1$, this removes the high-frequency determinant smallness restriction for all four rows. Low modes, independence of the two regular values and existence of the large background are separate conditions.