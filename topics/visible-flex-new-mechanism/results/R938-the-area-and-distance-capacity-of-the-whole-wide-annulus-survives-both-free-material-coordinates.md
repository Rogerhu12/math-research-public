# Area and distance bounds for every registration of a fixed two-rim annulus

Let a compact physical annulus have induced metric $I$, area measure $\mu$, and two marked boundary components $L,R$. Fix a target $g=d\rho^2+p(\rho)^2d\theta^2$ on $0\le\rho\le S$, with angular period $2\pi$ and $p>0$. Both boundary components are preserved by the registration. The distance used below is the intrinsic distance within the annulus. Joining on its prescribed collars does not affect the argument.

Suppose a degree-one diffeomorphism $\Phi$ obeys
$$
(1-\epsilon)\Phi^*g\le I\le(1+\epsilon)\Phi^*g,\qquad 0\le\epsilon<1.
$$
Write $a=\sqrt{1-\epsilon}$ and $b=\sqrt{1+\epsilon}$. For either end $i$, any available numbers $l_i(q)\le d_I(q,i)\le h_i(q)$ may be used. Then the point $q$ must have a registered radial coordinate in the interval
$$
J_q=\left[\max\{0,l_L(q)/b,S-h_R(q)/a\},
\ \min\{S,h_L(q)/a,S-l_R(q)/b\}\right].
$$
Indeed the exact target distances to the left and right rims are $\rho$ and $S-\rho$, by a radial path and the Lipschitz bound on $\rho$. Taking infima in the metric comparison gives both bounds. The straight Euclidean distance to the complete physical rim is one choice of lower bound. The length of the actual path at fixed original angle to the end gives an upper bound.

For a closed target interval $H=[c,d]$, let
$$
 m_g(H)=2\pi\int_c^d p(\rho)\,d\rho .
$$
An empty point interval prevents the assumed registration. Otherwise it necessarily satisfies
$$
 \mu\{q:J_q\subset H\}\le(1+\epsilon)m_g(H),\qquad
 (1-\epsilon)m_g(H)\le\mu\{q:J_q\cap H\ne\varnothing\}.
$$
The preimage of the target band lies between the two indicated sets, and the original metric inequality bounds its two-dimensional area Jacobian between $1-\epsilon$ and $1+\epsilon$. This also holds for all measurable target sets with the corresponding inclusion and intersection tests. Testing connected intervals gives a computable necessary condition. In particular, the full annular area alone gives $\epsilon\ge |\mu(\Sigma)/m_g([0,S])-1|$. Spatial bending and both material coordinates may change in subsequent constructions. A failed test applies to the specified physical image, target and hard boundaries.

## An enclosure from one finite Cartesian position

Use the exact finite Fourier and quintic Hermite field with one set of shared primary triples at all radial knots. On one cell take $V=X_u\times X_t$, where $t$ is the actual input meridian parameter. Its norm integrates to physical area independently of labels. Let $m=\operatorname{avg}(V)$ on that cell, and suppose component intervals $[l_i,h_i]$ bound $V_i$ there. Jensen's inequality and the variance bound for a variable in an interval give
$$
 |m|\le \operatorname{avg}|V| \le
 \sqrt{|m|^2+\tfrac14\sum_i(h_i-l_i)^2}.
$$
For the upper bound take the mean of $|V|^2$, and apply Cauchy–Schwarz. These estimates avoid a first-order loss from a changing direction of the oriented area element. They can be intersected with the direct interval bound on $|V|$.

The normalized radial integral of a degree-five position control multiplied by a degree-four derivative control has the exact positive weight
$$
 \int_0^1 B_i^5 B_j^4 =
 {\binom5i\binom4j\over10\binom9{i+j}}.
$$
Apply this identity to each angular midpoint using signed interval products. A composite midpoint rule of width $w$ on the angular subcells costs at most $w^2\sup|V_{uu}|/24$ in the vector average. The three terms $X_{uuu}\times X_t+2X_{uu}\times X_{tu}+X_u\times X_{tuu}$ are all evaluated or bounded from the same field. Cumulative upper lengths to the rims use the supremum of $|X_t|$ on the corresponding physical cells. Taking lower straight distances to the full collection of rim boxes makes every resulting $J$ an outer interval for every point of its cell.

For a complete reference $A(t)dt^2+Q(t)d\theta^2$, use directed integrals of $\sqrt A$ and $2\pi\sqrt{AQ}$ for cumulative radial lengths and areas. Whole cells whose outer interval lies in the target band contribute a lower area bound. Every cell whose outer interval can meet that band contributes its upper area bound to the second inequality. The tests apply to nonlinear registrations as well as to the computed pair of harmonic material coordinates. On a fixed registered partition, the derivative of physical area under a Cartesian change $Y$ is $\int N\cdot(Y_u\times X_t+X_u\times Y_t)\,dt\,du$, with the orientation $N=V/|V|$. It gives shape directions for the same physical image that the interval estimates measure.

The two harmonic coordinates and their transported physical area and the band estimates ask different numerical questions. The latter need no harmonic solve or derivative information for a proposed registration.
