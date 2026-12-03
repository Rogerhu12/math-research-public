# A bound for every angular registration of the same physical latitude circles

Let $X(t,u)$ be a $C^2$ immersed annulus with its full oriented circles, $u\bmod 2\pi$. The following test keeps the *physical circles* fixed. It allows arbitrary positive angular registration and arbitrary common radial and angular metric profiles. It uses first derivatives of the one physical position. The earlier annular test using normal speed and the curvature of each latitude gives the corresponding differential equations when the metric error vanishes.

Write $h=|X_u|$, $P=(2\pi)^{-1}\int h\,du$, $e=X_u/h$, $q=X_t\cdot e$ and $S=|X_t-qe|$. Both $h$ and $S$ are positive. Define the one-form
$$
 \omega=(h\,du+q\,dt)/P .
$$
Suppose some degree-one $C^1$ angular registration $\Theta(t,u)$ with $\Theta_u>0$ and two positive functions $L(t),p(t)$ satisfy
$$
 (1-\epsilon)g\ \le X^*\mathrm I\ \le(1+\epsilon)g,\qquad
 g=L^2dt^2+p^2d\Theta^2,\qquad 0\le\epsilon<1.
$$
An invariant cross term can be removed by adding a function of $t$ to the angular coordinate on the annulus. A common monotone radial change is included in $L$. Put $Q=\sqrt{(1+\epsilon)/(1-\epsilon)}$. Every closed rectifiable material curve $\gamma$ of angular degree $k$ then satisfies
$$
 \left|\oint_\gamma\omega-2\pi k\right|
 \ \le\ (Q-1)\oint_\gamma
       \frac{|h\,du+q\,dt|+S\,|dt|}{P}.                                      \tag{1}
$$
The absolute values in the right integral are evaluated on the velocity of the parametrized curve. Thus if its left side is at least $\Delta>0$ and its right-hand integral without the factor $Q-1$ is at most $C$, the physical latitudes require
$$
 \epsilon\ \ge\ \frac{(1+\Delta/C)^2-1}{(1+\Delta/C)^2+1}.
$$
There is no differentiability bound on a hypothetical metric defect in this assertion.

## Two tangent directions

Set $a=1/\sqrt{1+\epsilon}$, $b=1/\sqrt{1-\epsilon}$. In the orthonormal frame for the physical metric
$$
 V=S^{-1}\left(\partial_t-\frac{q}{h}\partial_u\right),\qquad E=h^{-1}\partial_u,
$$
write $\sigma=p\,d\Theta(V)$ and $\tau=p\,d\Theta(E)$. The matrix $M$ of $g$ in this frame has second column $(\sigma\tau,\tau^2)^T$ and spectrum in $[a^2,b^2]$. Hence $a\le\tau\le b$. The $22$ entry of $(M-a^2 I)(b^2 I-M)\ge0$ gives
$$
 \sigma^2\le\frac{(\tau^2-a^2)(b^2-\tau^2)}{\tau^2}
 =a^2+b^2-\tau^2-\frac{a^2 b^2}{\tau^2}\le(b-a)^2 .
$$
Since $\int\Theta_u\,du=2\pi$, integration of $a h\le p\Theta_u\le b h$ gives $aP\le p\le bP$. Therefore $P\tau/p\in[1/Q,Q]$ and $P|\sigma|/p\le Q-1$. On an arbitrary tangent displacement,
$$
 d\Theta=\frac{\tau}{p}(h\,du+q\,dt)+\frac{\sigma}{p}S\,dt .
$$
Subtracting $\omega$ and integrating proves (1), including the prescribed period of the left side. The same bound applies to open paths with prescribed endpoint lifts if $2\pi k$ is replaced by their prescribed angular difference. Independently, the Schur complement of the latitude direction gives $(1-\epsilon)L^2\le S^2\le(1+\epsilon)L^2$ everywhere. This yields the familiar single-circle obstruction from the spread of $S^2$.

## Transporting a positive arc between two circles

At one $t$, let $\ell=P^{-1}\int_I h\,du\in[0,2\pi]$ be the measured angular arclength of a positively oriented arc. Its putative material angle $d=\int_I d\Theta$ lies in the interval
$$
 J_Q(\ell)=
 \left[\frac{2\pi\ell}{\ell+Q(2\pi-\ell)},\
       \frac{2\pi Q\ell}{Q\ell+2\pi-\ell}\right].                            \tag{2}
$$
Indeed the ratio of the largest to the smallest density $\Theta_u/h$ on that circle is at most $b/a$. Comparing the mass of $I$ to that of its complement gives (2), including its two limiting singleton intervals.

Transport both ends of an arc by $u'=-q/h$ over $[t_0,t_1]$. This is the meridian direction physically orthogonal to the circles; bounded $C^1$ coefficients on a compact strip give the unique circle flow and preserve the order of the endpoints. Write $u_1(t),u_2(t)$ for the two trajectories and $\ell_i$ for the normalized physical length of the transported arc on circle $t_i$. Then
$$
 \operatorname{dist}\big(J_Q(\ell_0),J_Q(\ell_1)\big)
 \le(Q-1)\int_{t_0}^{t_1}
        \frac{S(t,u_1(t))+S(t,u_2(t))}{P(t)}\,dt.                            \tag{3}
$$
Along either trajectory only the $\sigma$ term survives. Use continuous lifts of the ordered endpoints, integrate their derivatives, subtract and apply (2). A reversal of the global meridian parameter leaves the bound unchanged. A path test uses the same candidate physical annulus and the same registration throughout. A different foliation through the surface need not obey the numerical value computed on the original circles.

For a fixed closed contour, the first variation is also computable from the same variable position. For $X+\delta X$ with infinitesimal field $Z$, one has $h'=e\cdot Z_u$, $e'=(Z_u-eh')/h$, $q'=Z_t\cdot e+X_t\cdot e'$ and $P'=(2\pi)^{-1}\int h'\,du$. Hence
$$
 \omega'=\frac{h'\,du+q'\,dt}{P}-\frac{P'}P\omega .
$$
This linear form can be used with a worst contour in a spatial update. Experiments must separately enclose sampled quadrature, trajectory, and chord errors before making directed claims for a continuous surface.
