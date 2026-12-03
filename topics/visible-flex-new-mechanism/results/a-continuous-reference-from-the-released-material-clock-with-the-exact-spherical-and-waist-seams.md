# A continuous reference from the one returned positive clock, including the exact waist and spherical seam

The three closed positions recovered in run 47193974953 were compared with the same two finite radial tables. Their small derivative residuals were measured on a finite grid. The following construction selects one everywhere $C^2$ reference metric using the archived scalar controls and original meridian nodes. Its definition can be held fixed for every subsequent spatial refinement. This selection is a new exact reference; a bound on its difference from the catalogued tables requires the comparisons below.

For this hairpin waist the complete true perimeter is $4(1.28)=5.12$. Take $R=2.56/\pi$ as that geometric perimeter divided by $2\pi$, and use its exact arclength label $u$ so that $|\partial_u\gamma|=R$ at all phases. Decimal constants specifying this new reference denote exact decimal rationals. An evaluation of $R$ in binary floating point belongs to the numerical comparison. Use the original spherical scale $S=7/20$ and receiver radius $P=21/100$, with receiver angle $r_b=\arcsin(P/S)$ and $v_B=\cos r_b$. The material length coordinate on the free bridge is denoted by $s$, increasing from the waist toward the cap. Start with the smooth piecewise-polynomial log-slope $b(x)$ on $0\le x\le1$ from the released design. Its spline controls and the inherited pulse coefficient are read as exact binary rationals. Use the exact endpoint expression $\operatorname{atanh}(v_B)$ in its lift, and the original positive length coefficient $L$ in the end term $L(x-1)/P$ times the fixed end cutoff. The remaining terms vanish with two jets at the two endpoints, as do the local transition errors there. Thus $v=\tanh b$ satisfies
$$
 v(0)=v_x(0)=0,\quad v(1)=v_B,\quad v_x(1)=(1-v_B^2)L/P=LP/S^2.
$$
Only $C^1$ regularity of $v$ is required below.

Let $0<x_1<\cdots<x_m<1$ be the archived material quadrature nodes, and $d_i>0$ their returned clock values. A concrete positive continuous interpolant is obtained from the piecewise-linear interpolant of $\log d_i$ on these nodes, adding the two endpoint values $\log(L/R)$ and $\log(L/P)$, and then exponentiating. Call it $D(x)$. Using these data once fixes $D$ independently of every subsequent numerical grid. Set $\phi(x)=[4x(1-x)]^2$, and take
$$
 d_z=D\exp(zv\phi),\qquad M(z)=\int_0^1 v d_z\,dx.
$$
If $v$ has a strictly positive interval and a strictly negative interval in $(0,1)$, $M$ is strictly increasing from $-\infty$ to $+\infty$. On a closed subinterval with $v$ bounded away from zero, $D$ and $\phi$ have positive minima; the matching-sign exponential there diverges at the corresponding end in $z$, and the opposite-sign part stays absolutely bounded by $\int |v|D$. If $v\ge0$ and is positive somewhere, the same proof and dominated convergence give image $(0,\infty)$, which contains the desired $\log(R/P)$ when $R>P$. No assertion requires an unobserved change of sign. A true interior turning value of the original $v$ can be bounded separately.

Choose the unique $z_*$ with $M(z_*)=\log(R/P)$ and define, by genuine definite integrals,
$$
 p(x)=R\exp\bigl(-\int_0^x v d_{z_*}\,dy\bigr),\qquad
 s(x)=\int_0^x p d_{z_*}\,dy .
$$
There is no free translation of $s$: $s(0)=0$. The map $s$ is an increasing $C^1$ diffeomorphism, including its endpoints. Even though $D$ may have corners, the *physical* profile $p(s)$ is $C^2$:
$$
 p_s=-v,\qquad p_{ss}=-{v_x\over p d_{z_*}}.
$$
These formulas are continuous at every archived knot and require no derivative of $D$. At the waist the two-jet of $p$ is $(R,0,0)$. At the receiver it is $(P,-v_B,-P/S^2)$. On the subsequent exact disk, with outward polar coordinate $r=r_b-(s-s(1))/S$, the physical profile is $S\sin r$ and has precisely those three values. At the other end the waist cylinder has constant radius $R$. Hence $ds^2+p(s)^2du^2$ extends over both seams as one $C^2$ metric and is smooth at the genuine round pole. Reflect the cap–bridge at the cylindrical waist to complete the closed material sphere. The same reference is used for every member of a candidate motion.

There is an explicit two-sided error check for a numerical normalization. For any $z_0>0$ and any interval $J$ where $|v|\ge v_0>0$, $D\ge d_0>0$, $\phi\ge h_0>0$,
$$
 M'(z)\ge |J|v_0^2 h_0 d_0\exp(-z_0\|v\phi\|_\infty)=m_0>0
 \qquad(|z|\le z_0).
$$
An enclosure $|M(0)-\log(R/P)|\le e\le z_0m_0$ implies $|z_*|\le e/m_0$. Integration of $v d_z$ then encloses the entire $p$ and $s$ on interval cells using the same unique root. For comparing two positive continuous clocks $d_1,d_2$ at fixed $v,R$, $\sup|\log(p_1/p_2)|\le\int |v||d_1-d_2|$, and
$$
 \sup|s_1-s_2|\le\|p_1\|_\infty\int|d_1-d_2|
  +\|p_2\|_\infty\left(\exp\int |v||d_1-d_2|-1\right)\int d_2 .
$$
For comparison with the old finite antiderivative these integral bounds also need its value at zero, its local derivative residual, and any jumps of its primitive at knots. Physical curvatures or two-jet convergence require the separate $v_x/(p d_i)$ and label comparisons. These comparisons distinguish a genuine globally fixed reference from an after-the-fact refit to each sampling mesh.

## Consuming an existing spatial field

If $X_{\rm old}(t,u)$ is stored in normalized physical length $0\le t\le1$, a directly reusable map on this reference is $X_{\rm old}(s/s(1),u)$ on the bridge. Match the exact two endpoint radial jets to the retained waist and disk using the fixed-width two-sided Hermite correction in physical $s$. The normalized first tangents for Gram testing are $X_s$ and $X_u/p(s)$ and both derivatives of the correction must be included. On the disks one can refine the returned Dirichlet potentials within their original boundary conditions. This defines a common metric and a method of comparing maps; it does not give an isometric spatial bridge.

[Returned common clock and three original-label positions](../notes/R938-the-three-returned-closed-positions-on-the-same-recovered-meridian-clock.md) · [Whole-disk control at fixed Dirichlet data](a-fixed-positive-Dirichlet-disk-can-be-refined-on-the-same-spherical-metric-with-a-scalar-whole-disk-error-bound.md)
