# A linear bound on the reciprocal radial function controls both global normal balls of an entire star-shaped surface

Let $\sigma$ be the unit round metric on $S^2$, choose an origin, and let $u:S^2\to(0,\infty)$ be $C^2$. The entire embedded surface is $X(\omega)=\omega/u(\omega)$. If
$$
-\frac1r\sigma\ \preceq\ \nabla_\sigma^2u+u\sigma\ \preceq\ \frac1r\sigma
\qquad\hbox{on }S^2,
$$
then its closed image has reach at least $r$. The hypothesis is linear in the unknown function for each tangent direction. The conclusion includes long chords and both choices of normal. No lower bound on radial support is required.

## Proof on a great circle

Write $k_\omega=(u(\omega)^2+|\nabla_\sigma u(\omega)|^2)^{1/2}$. An outward unit normal is $N_\omega=(u(\omega)\omega+\nabla_\sigma u(\omega))/k_\omega$. For $\nu\ne\omega$ set $\theta=\arccos(\omega\cdot\nu)$ and choose any shortest unit-speed great-circle arc $\gamma$ from $\omega$ to $\nu$. Put $b(t)=u(\gamma(t))$. Variation of constants for $b''+b$ gives
$$
u(\nu)-(u(\omega)\omega+\nabla_\sigma u(\omega))\cdot\nu
=\int_0^\theta\sin(\theta-t)\,(\nabla_\sigma^2u+u\sigma)(\dot\gamma,\dot\gamma)\,dt .
$$
The kernel is nonnegative even when $\theta=\pi$. Therefore the absolute value of the left side is at most $(1-\cos\theta)/r$. In world coordinates,
$$
\begin{aligned}
 |N_\omega\cdot(X(\nu)-X(\omega))|&\le\frac{1-\cos\theta}{r\,u(\nu)k_\omega},\\
 |X(\nu)-X(\omega)|^2&=
 \left(\frac1{u(\nu)}-\frac1{u(\omega)}\right)^2+
 \frac{2(1-\cos\theta)}{u(\nu)u(\omega)}.
\end{aligned}
$$
Since $k_\omega\ge u(\omega)$, every ordered pair $p,q$ satisfies $2r|N_p\cdot(q-p)|\le |q-p|^2$. For a point at distance $|s|<r$ with nearest foot $p$, write it as $p+sN_p$. Its squared distance to a distinct $q$ exceeds $s^2$ by at least $(1-|s|/r)|q-p|^2>0$. Compactness gives a nearest point at every ambient point. This proves the claim.

## Geometric controls on a family

Positive convex combinations of fields satisfying the same two tensor bounds satisfy them on the whole sphere. Consequently a path of such combinations retains the full normal tube at every time. A lower bound $u\ge 2/D$ places the entire surface inside the radius-$D/2$ ball about the chosen origin. Adding a first spherical harmonic $a\cdot\omega$ preserves both tensor inequalities because $\nabla_\sigma^2(a\cdot\omega)=-(a\cdot\omega)\sigma$. Its positive range must still be checked.

The actual metric is $u^{-2}\sigma+u^{-4}du\otimes du$. If the moving angular chart is $\varphi_t$, the registered metric is the pullback of that expression by $\varphi_t$. The tensor bound above leaves this metric equation to be solved. A signed rolling test may hold when the stronger linear tensor window fails. In particular the mounted saddle's stationary fillet, referred to the initial diameter-ball center, gives a sampled magnitude about $6.46$ for this tensor at the planar end of the circular profile (one-sided from the fillet), whereas $1/.482$ is about $2.07$. Its signed-center calculations remain the applicable test on that hard patch.

## A local matrix condition with a tunable linear inner approximation

Write $q=\nabla u/u$ and $H=\nabla^2u+u\sigma$. Direct differentiation gives $G=u^{-2}(\sigma+q\otimes q)$ and $-\mathrm{II}=u^{-2}H/\sqrt{1+|q|^2}$ for the sign convention $\mathrm{II}=N\cdot D^2X$. Thus $|\kappa|\le1/r$ is equivalent to
$$
 \pm rH\preceq\sqrt{1+|q|^2}\,(\sigma+q\otimes q).
$$
A verified inner approximation can be imposed around any specified $q_0$ using $|\nabla u-uq_0|\le\delta u$. For $0<\eta<1$ set
$$
 A=\sqrt{1+(|q_0|-\delta)_+^2},\qquad
 B=\big[1-(\eta^{-1}-1)\delta^2\big]\sigma+(1-\eta)q_0\otimes q_0 .
$$
The linear matrix inequalities $\pm rH\preceq A B$ suffice. Indeed $(q_0+e)\otimes(q_0+e)\succeq (1-\eta)q_0\otimes q_0-(\eta^{-1}-1)\delta^2\sigma$ for $|e|\le\delta$. Multiply this comparison by $A$, then use $\sqrt{1+|q|^2}\ge A$ on the positive actual matrix. This implication requires no positivity assumption on $B$. If in addition $\sqrt{u^2+|\nabla u|^2}\le1/r_0$ with $r_0>r$, radial support exceeds $r$. Every normal offset of signed distance strictly less than $r$ is a locally regular star graph. Its radial projection covers the sphere with degree one, and its radius in a fixed direction increases strictly with signed offset. This gives the closed surface its global tube from these local matrix and support conditions.
