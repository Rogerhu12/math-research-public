# A bounded change of world radius can preserve an entire family of fixed-source normal balls

Fix a world azimuth $\phi$ and orbit height $\eta$. Consider the curve $X(r)=(r\cos\phi,r\sin\phi,\eta r^\lambda)$ with $0<\lambda\le1$. Take a current $r_0>0$ and a permitted radial displacement $|t|\le T<r_0$. A given fixed ball has center $C$, radius $b>0$ and a permitted penetration $0\le\tau<b$. Assume $d=|X(r_0)-C|\ge b-\tau$, and put
$$
 n=(X(r_0)-C)/d,\quad m=d-b+\tau,\quad v=n\cdot X'(r_0),\quad
 A=|n_z\eta|\lambda(1-\lambda)(r_0-T)^{\lambda-2}.
$$
The closed interval cut out by
$$
 |t|\le T,\qquad m+vt-At^2/2\ge0 \tag{1}
$$
contains zero, and every $t$ in it satisfies $|X(r_0+t)-C|\ge b-\tau$. Indeed $n\cdot(X(r_0)-C)=d$, and $|n\cdot X''|\le A$ along the entire radial segment. Taylor's formula with integrated remainder gives the assertion by taking this component of the distance vector. At zero the bound and the true distance have the same value and derivative, including when the starting point realizes the allowed penetration. On this segment their difference is bounded above by
$$
 \tfrac12\left(2A+\frac{M^2}{d-MT}\right)t^2
 \quad\hbox{when }MT<d,\qquad
 M=\sqrt{1+\lambda^2\eta^2(r_0-T)^{2\lambda-2}} .
$$
For this upper estimate write the difference as the sum of the normal-component Taylor remainder and the difference between the vector length and its normal component. The latter is its squared tangential component divided by $|X-C|+n\cdot(X-C)\ge2(d-MT)$.

If $A>0$ the roots are $(v\pm\sqrt{v^2+2Am})/A$. The root of smaller magnitude has magnitude $2m/(\sqrt{v^2+2Am}+|v|)$, interpreted as zero when the denominator vanishes. For $A=0$ retain the linear half-space, or the entire trust interval if $v=0$. Intersect (1) over both normal-ball signs and any set of fixed sources. Centers with $d>b-\tau+MT$ may be omitted by the triangle inequality. The result is again one interval containing zero. If the new horizontal radius is affine in a common vector of spline controls at fixed $(\eta,\phi)$, its two endpoint inequalities are ordinary linear constraints on the entire vector. At each site they can be included in every restricted linear solve. Headings of different sources and the sign of their vertical normal components need no common choice. A source or a target with a varying position requires its own change to be included.

For a continuous family of sites and sources, a finite covering argument requires explicit fill bounds. If every allowed target and center in a pair of cells is within $h_X$ and $h_C$ of the corresponding tested target and center, substitute $b+h_X+h_C$ for $b$ when applying (1) at the representatives. Every true pair then meets the original distance requirement. This prescription is effective on separated pairs with a strict margin. At a tangent seam no uniform additive margin exists. One alternative for nearby pairs uses the actual local geodesics. Suppose that points $A_0,A_1$ are joined by an intrinsic unit-speed geodesic on the smooth surface, of length $l\le\pi/(2K)$, with normal curvature of absolute value at most $K$ on that geodesic. Then for either unit surface normal $N_0$ at $A_0$ and $D=A_1-A_0$,
$$
 2b|N_0\cdot D|\le bK|D|^2 .
$$
Indeed the tangent turns by at most $Ks$ from its initial direction, so $|N_0\cdot D|\le(1-\cos(Kl))/K$. Projecting onto the midpoint tangent gives $|D|\ge2\sin(Kl/2)/K$. For $K=0$ the chord is tangent. Thus $bK\le1$ handles the near pairs provided the stated actual-geodesic hypotheses have been proved. The discrete radial-window implementation only supplies the per-site finite inequalities and numerical checks of their actual endpoints. It gives no between-cell fill bound, continuous curvature bound, or certificate for two moving endpoints.
