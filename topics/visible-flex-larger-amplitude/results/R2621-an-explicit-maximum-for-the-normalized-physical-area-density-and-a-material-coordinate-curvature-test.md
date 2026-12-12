# R2621. An explicit maximum for the normalized physical area density and a material-coordinate curvature test

Let a closed uniformized physical sphere have metric $g=M(x)\sigma$ on the unit round sphere, $|K_g|\le k$, area $A$, injectivity radius at least $i$, and three marks at the round north pole, south pole and one equator point with physical intrinsic distances at least $a$. Take $k>0$ and set
$$
 l=\min(i,a,k^{-1/2}),\quad w=\tan(\pi/12)\exp(-1-2\pi A/l^2),\quad s=w^2/(1+w^2).
$$
Then $\max M\le1/(12ks)$. This makes the upper constant of [R940](../../visible-flex-new-mechanism/results/R940-a-uniform-physical-normal-tube-and-three-separated-marks-bound-the-normalized-sphere-density-and-the-real-seat-clock.md) explicit. On the R2151 initial surface one may take $k=9.2$, $i=\pi\cdot.3307$, $a=.086\pi/2$ by R2159, R2593 and the reach comparison of R940. Use $A\le\pi(3.30655+.3307)^3/(6\cdot.3307)$ by the tube formula. The bound is coarse. Smaller numerical upper bounds can be substituted throughout.

Put $M_*=\max M$ and suppose $M_*>1/(12ks)$ at $p$. Set $s_1=1/(12kM_*)<s<1/4$, and let $r_1$ have $\sin^2(r_1/2)=s_1$. For $\Delta_\sigma\log M=2(1-K_g M)\ge-2kM_*$, integration of the radial circle means from the maximum, followed by Jensen, bounds the physical area over the round cap $B(p,r_1)$ below by
$$
 4\pi s_1 M_* (1-s_1)^{2kM_*}\ge \pi e^{-2/9}/(3k).
$$
Write $L(r)$ for the physical length of the round circle. Cauchy–Schwarz gives $\int_{r_1}^{\pi/6}L(r)^2\,dr/\sin r\le 2\pi A$. As $\int_{r_1}^{\pi/6}dr/\sin r>1+2\pi A/l^2$, there is an intervening circle of length $L<l$. Its boundary is contained in an intrinsic ball of radius $L/2+\epsilon$ about any point of the circle. For small $\epsilon$ this is a geodesic disk, by the injectivity radius. The exterior of the round cap contains at least two marks since $2r<\pi/2$. At least one lies outside the closed intrinsic disk since its diameter is $<a$. The complement of the intrinsic disk is connected and avoids the circle, so the entire inner round cap lies in that disk. Radial Jacobi comparison using $K_g\ge-k$, then $\epsilon\downarrow0$, bounds its area above by $2\pi(\cosh(1/2)-1)/k<\pi e^{-2/9}/(3k)$, a contradiction. The comparison extends to the physical $C^{2,1}$ embeddings by smooth $C^2$ approximation, decreasing the reach and the mark distances by arbitrarily small amounts as in R940, and using convergence in the marked conformal chart.

**Whole-material scalar test.** For an equivariant physical trial metric $b$, let $g_0=M\sigma$, $J=dA_b/dA_0$, and $a_0=MJ$. In the notation of R2617,
$$
 \|R\|_{L^1(dA_\sigma/(4\pi))}
 =\frac1{4\pi}\int |2(K_0-K_bJ)-\Delta_{g_0}\log J|\,dA_0.
$$
Indeed $\Delta_\sigma=M\Delta_{g_0}$ on functions and $\Delta_\sigma\log M=2(1-K_0M)$. The spherical Green kernel $\log((1-p\cdot y)/2)$ has gradient whose norm integrates to $\int_0^1\sqrt{(1-z)/z}\,dz=\pi/2$ in round probability measure. Consequently $\operatorname{Lip}_\sigma M\le\pi M_*(1+kM_*)$, and
$$
 \operatorname{Lip}_\sigma a_0\le\pi M_*(1+kM_*)\|J\|_\infty+M_*^{3/2}\|\nabla J\|_{g_0,\infty},\qquad
 \operatorname{Lip}_\sigma K_b\le\sqrt{M_*}\|\nabla K_b\|_{g_0,\infty}.
$$
Moreover $\|\Delta_\sigma\log a_0\|_\infty\le2+M_*(2k+\|\Delta_{g_0}\log J\|_\infty)$. These formulas account for the varying first fundamental form in the native signed residual. If the small-mean criterion in R2617 fails, apply the first paragraph also to the physical trial sphere in its own marked conformal coordinates. Its resulting maximum bounds $G$ in R2617 directly, so its final Green estimate still applies with this larger maximum in $H$. Use weak Laplacians when their one-sided classical densities match without a seam measure (for example when the first derivatives match).
