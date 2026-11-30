# R940B. A negative-curvature ball forces metric error under every re-registration of the returned-vertical seed

The two intrinsic metrics in this statement are the true induced metric $h$ of the initial returned-vertical S bend and the fixed material $g$ of R940B. The test applies before the accepted spatial update in the S-bend run. The quantitative obstruction uses a whole ball. Pointwise Gaussian curvature alone does not bound relative Gram error.

## Area comparison with the correct direction

Write $A_{-k}(R)=2\pi(\cosh(\sqrt{k}R)-1)/k$, with $A_0(R)=\pi R^2$. Let $x$ be a point of an embedded surface with a regular intrinsic ball of radius $R$ on which $K_h\le-k$. Suppose that a diffeomorphism $\Psi$ satisfies
$$
 (1-\eta)g\le\Psi^*h\le(1+\eta)g,\qquad 0\le\eta<1 .
$$
On the $g$-ball about $\Psi^{-1}x$ of radius $R'=R/\sqrt{1-\eta}$ suppose $K_g\ge-k_0$. Then
$$
 A_{-k}(R)\ \le\ (1+\eta)A_{-k_0}(R').
$$
Indeed the inverse image of the $h$-ball lies in this $g$-ball, and the two-dimensional area density of $\Psi^*h$ is at most $1+\eta$ times that of $g$. In geodesic polar coordinates the radial Jacobi coefficient $j$ satisfies $j''+Kj=0$, $j(0)=0,j'(0)=1$. Comparison with $\sinh(\sqrt{k}\,r)/\sqrt{k}$ gives the lower area on the regular $h$-ball. On the $g$-ball the reverse inequality applies until the cut time in each direction. Integrating to the earlier of that time and $R'$ gives the stated upper bound, even with cut points. One can obtain both scalar comparisons by differentiating the Wronskian against the respective model coefficient while $j>0$.

## A whole ball on the physical S bend

Take true spine arclength $\sigma_0=W/4$ and physical tube azimuth zero. In the original tube coordinates, before the equal-meridian registration,
$$
 h=(1-a\theta'(\sigma)\cos p)^2d\sigma^2+a^2dp^2,\qquad
 K_h=-\frac{\theta'(\sigma)\cos p}{a(1-a\theta'(\sigma)\cos p)} .
$$
This curvature follows directly from the diagonal metric, or from the two principal curvatures of the tube. Put $R=3/10$. A unit-speed segment of length at most $R$ satisfies $|\sigma-\sigma_0|<.57$ and $|p|<.13$ in the lift through zero, because $1-ak>.53$ and $a=2.37$. These estimates also preclude a first exit into either shoulder. Throughout the resulting coordinate rectangle the positive-turn slope is the constant $k=39/200$. Indeed $1.625\le\sigma_0<1.773$, the first slope change ends before $.018$ and the plateau toward the center extends beyond $3.23$. Thus $\cos p>.99$ and $K_h<-.12$ on the whole rectangle. The ball has no conjugate point, by the Jacobi equation. Two distinct shortest segments there would form a geodesic bigon inside the same coordinate rectangle. Gauss–Bonnet on an innermost simple such bigon would make the sum of its two positive interior angles equal to the integral of the strictly negative curvature. Hence there is no cut point before $R$. The lower area comparison is justified on this actual ball.

On the central target, $m^2=1+a^2k_{\rm ref}^2+D_t^2$, $D=a-\sin^4(\pi t/L)/512$ and
$$
 K_g=-\frac{D_{tt}}{Dm^2}+\frac{D_t m_t}{Dm^3}.
$$
The concrete input has $0\le k_{\rm ref}<.182$, $|k_{\rm ref}'|\le .84(15/8)/[(1-d)d\,4.65^2]<15$, $|D_t|<.004$, $|D_{tt}|<.008$, $m\ge1$ and $D>2.36$. Thus $|m_t|<15.4$, $K_g>-.04$. The two intrinsic curved shoulders are convex parallel profiles and the unmarked planar faces are flat. The only other region needing an estimate is the stationary relief together with its three small marks. The horizontal S bend starts at height zero. At $\sigma_0$ its center has height $\le-\sigma_0\cos(.692)$ and the rim adds at most $a k\sigma_0$. The physical point lies below $-.49$ since $\sigma_0\ge1.625$ and $\cos(.692)>.769$. All of these stationary graph patches lie above height $1.23$. In particular every point of that relief is more than $1.7$ from $x$. If $\eta\le1/5000$ and $\Psi$ preserves the stationary disk, the image of the comparison $g$-ball lies within $R\sqrt{(1+\eta)/(1-\eta)}<.31$ of $x$ in physical intrinsic distance. It therefore misses that entire relief. This verifies the curvature bound wherever the upper area argument uses it, independently of how the other coordinates are registered.

Finally
$$
 A_{-.12}(R)\ \ge\ \pi R^2(1+.12R^2/12)=\pi R^2(1+.0009).
$$
For $s=R/\sqrt{1-\eta}$ the positive power series gives $A_{-.04}(s)\le\pi s^2(1+.04s^2/11)$: after the first correction the successive ratios are bounded by $.004/30$. At $\eta\le1/5000$ the putative upper bound divided by $\pi R^2$ is below $1.000401(1+.00033)<1.0009$. This contradiction proves $\eta>1/5000$ for any such registration of the specified initial physical shape. A different spatial shape has a different curvature field and must be assessed on its own. In a shape search a collection of negative sampled curvatures can suggest where to change the surface; it establishes the same obstruction only after confirming the ball hypotheses.
