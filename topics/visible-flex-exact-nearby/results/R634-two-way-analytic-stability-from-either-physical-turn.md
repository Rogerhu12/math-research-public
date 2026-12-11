# Two-way analytic stability from either physical turn

On the [spatially closed R607 body](R634-closing-the-spatial-period-on-the-physical-two-turn-annulus.md) any sufficiently close analytic spatial circle at **either** true turn, of the same material speed and with the marked dihedral symmetries, gives an isometric immersion across the full fixed two-turn metric. Closeness may be imposed on any fixed common positive complex angular strip, with the perturbation real on the real circle. The full opposite circle and frame depend continuously in each finite smooth norm and are analytic on some common smaller strip. Both sides then continue a short way into the positive wings. This gives open propagation, not independent specification of both ends. The proof works also about nearby regular analytic circles giving a smooth solution with $Q>0$ throughout.

## Spatial Cauchy input

In the conformal time $t$ pointing into the negative band take the angle direction preserving the chosen positive shape orientation. Set $w_t=uw,\ k=w^2K=-u_t$. For the supplied circle $C$ use angular primes, $V=C'/w,\ j=|V'|,\ E=V'/j,\ B_0=V\times E$ and
$$
 Q=\sqrt{j^2-u^2},\qquad U=(-uE+Q B_0)/j,\qquad N=U\times V,\qquad P=U'\cdot N.
$$
Then $V'=-u U+QN$ gives the angular frame equations. Reversing both time and angle at the other end preserves the shape orientation. All these data are close on a smaller strip. The [physical Gauss–Codazzi evolution](../notes/2026-12-10-e68bc6c3-R634-one-physical-zero-gauss-graph-between-the-two-actual-turns.md) is
$$
 Q_t=P_\theta+uS,\qquad P_t=S_\theta-uP,\qquad S=(k+P^2)/Q .
$$
It is regular also at $k=0$. A common short initial interval follows by analytic Cauchy evolution. Indeed in the Fourier algebra with weight $e^{\sigma|n|}$, staying near the analytic initial datum bounds $1/Q$ uniformly on a smaller strip. The angular derivatives in the norm estimate for the difference from that stationary datum cost at most $C\sum |n|e^{\sigma|n|}|\widehat{\rm difference}_n|$ plus a bounded forcing. Taking $\sigma'=-C-1$ gives existence for a common short time by Fourier projection of the difference equation and compactness on smaller strips. Applying the same estimate to differences on an interior strip, where the derivative of one factor is already bounded, gives uniqueness and continuity. This also gives positive-side passage.

## Dissipation at the far turn

In the strictly negative open interval put
$$
 a=\sqrt{-k},\qquad q=1/Q,\qquad p=P/Q,\qquad b=a q,\qquad Z_\pm=p\pm b.
$$
Direct substitution gives
$$
\begin{aligned}
 (\partial_t-p\partial_\theta)q&=-q[p_\theta+u(p^2-b^2)],\\
 (\partial_t-Z_\mp\partial_\theta)Z_\pm
 &=-u(p+Z_\pm Z_+Z_-)+\frac{a_t}{2a}(Z_\pm-Z_\mp).
\end{aligned}                                                     \tag{1}
$$
From the end of the short initial passage to the far turn the positive part of $a_t/a$ is bounded. It vanishes near the terminal simple zero approached through $-k>0$. Wherever $a_t\le0$, the last term cannot increase the maximum of the two absolute values at a maximizing component. This remains true after any number of angular derivatives or for differences of two solutions. Work on real characteristics before estimating analyticity.

On compact intervals inside the negative band take the smooth transport solutions. For the difference from the given solution, the speed differences multiply angular derivatives of the given solution. The maximum $E_n$ of the absolute differences through angular order $n\ge1$ obeys $D^+E_n\le C_n E_n$ while $E_n\le1$, with $C_n$ depending on the given solution through order $n+1$, $u$ and the upper bound for $(a_t/a)_+$. Indeed at derivative order $n$ the only derivative of the perturbed field of order $n+1$ is in its transport operator. Take signs at maximizing components to obtain the inequality. The estimate for $n=1$ gives continuation up to each time strictly before the turn for sufficiently small data by the characteristic ODEs. Higher derivatives are then bounded successively since order $n\ge2$ enters only linearly after transport. The bounds are independent of the final time short of the root.

The first equation of (1) retains the actual reciprocal $q$ without dividing by a vanishing speed. Along its transport $q$ stays above and below positive constants, and differences through order $n$ are controlled by those of $Z_\pm$ through order $n+1$ and the initial differences. Thus $P,Q$ have bounds at every fixed angle order. The regular original equations give time derivative bounds, limits and continuous dependence up to the turn with the regularity of the metric.

## Common positive angular width at the exit

Let $M_n$ be the largest absolute angular derivative of order $n$ of the two fields $Z_\pm$. We have fixed bounds on $M_0,M_1$. Differentiating (1) and using dissipation gives, with $C$ independent of $n\ge1$,
$$
 D^+ M_n\le C M_n+
 \sum_{i=1}^n {n\choose i}M_i M_{n+1-i}
 +C\sum_{i+j+l=n}\frac{n!}{i!j!l!}M_iM_jM_l .
$$
For a decreasing radius $\sigma\le1$ use the finite sum $D=\sum_{n=2}^N M_n\sigma^{n-1}/n!$ and $E_*=M_1+D$. The transport contribution to the upper derivative of $D$ is at most $E_*(E_*+\sigma\partial_\sigma D)$ by multiplication of the derivative series. The cubic sum costs at most $C'(1+E_*)^3$ by multiplication of the three undifferentiated series after removing the constant term. Hence
$$
 D^+D\le C''(1+E_*)^3+(\sigma'+\sigma E_*)\partial_\sigma D.
$$
Take the initial radius small so that $D<1/2$ by angular analyticity, uniformly in $N$. At $D=1$ one has $\sigma\partial_\sigma D\ge1$ and $E_*$ bounded. Choosing $\sigma'=-L\sigma$ with fixed sufficiently large $L$ prevents that crossing for every $N$ and every final time short of the root. The argument on the compact transition range $1/2\le D\le1$ is identical with $1/2$ in place of one. This gives a common positive analytic radius for $p,b$.

In the separate equation for $q$, on a smaller strip $-p$ has bounded derivative, is real on the real axis, and $p_\theta+u(p^2-b^2)$ is bounded. Backward complex characteristics starting near the real line stay in the initial strip by the exponential bound on their imaginary parts. The exponential solution formula gives uniform analyticity of $q$. Its positive real lower bound permits inversion on a still smaller common strip. Real smooth convergence and a common strip bound imply convergence on smaller strips by Fourier tails. The short regular Cauchy argument now applies at the far turn.

Recover the frame and position by their meridian ODEs from the periodic initial data. Flatness propagates the angular equations. Thus there is no angular frame period or translation error at any later time. Symmetry follows by uniqueness and embedding on the compact band persists by $C^1$ closeness. No numerical size of this analytic neighborhood is required here.
