# The sharp cubic area cost of a compressed contact band with a local pressure example

**Proved.** Let $g$ be the smooth fixed metric with the [geodesic oscillator exclusion](./R940-one-rational-polynomial-middle-excludes-the-contact-oscillator-at-every-allowed-radius.md) for $0<r\le R$. Let $F$ be a nonexpanding homeomorphism in intrinsic distances from this material surface to a $C^{1,1}$ surface of reach at least $r$. On the latter take an embedded band of radius-$r$ circular contacts, in orthogonal coordinates
$$
       X(s,u),\qquad 0\le s\le L,\quad 0\le u\le1,\qquad
        |X_s|=1,\quad X_s\cdot X_u=0,\quad |X_u|=J>0 .
$$
For each $u$ the curve of $s$ is a shorter great arc on one supporting sphere, with $h\le L\le\pi r$, $h>0$. Assume $X$ is $C^1$ and $\alpha=F^{-1}\circ X$ is Lipschitz. No uniform Lipschitz bound for $\alpha$ or positive lower bound for $J$ over a sequence of such bands is imposed. The arc speed in $g$ can differ from one on the entire band. With $A$ the physical band area and $\Delta$ its material area minus $A$,
$$
                            \Delta\ge c(g,R,h) A^3,\qquad c(g,R,h)>0.             \tag{1}
$$
In particular the contribution of one such band to the area of a competing pose is bounded by a constant times the cube root of the total area loss. The hypotheses on the coordinates are local along the transverse direction. With an initial unit circle parameter not orthogonal to $X_u$, the mixed entry is independent of $s$ since $X_{ss}$ is normal to the surface, so an arc origin shift gives the stated coordinates on any resulting common subinterval.

The exponent is optimal for a local band. This remains true for a local area obstacle equilibrium with positive pressure of order $A$ and stress equal to area stress minus a positive reaction in an uncompressed direction. Thus the [linear area price of longitudinally active arcs](./R940-active-circular-bands-cost-a-definite-fraction-of-their-area-even-for-a-one-sided-metric-comparison.md) cannot be inferred from just that equilibrium and an upper metric constraint. Neither example gives an equilibrium on a closed surface.

## Control of the width from the physical circles

Write
$$
         X=a(u)+b(u)\cos(s/r)+d(u)\sin(s/r),\qquad
                       X_u=J(s,u)e(u).
$$
The first formula follows from the circle, with coefficients $C^1$ by evaluation at three fixed times. The unit direction $e(u)$ is a binormal of that circle, since the surface normal is radial and $X_u$ is perpendicular to $T=X_s$. In particular $e$ is independent of $s$, is $C^1$ in $u$ and $J$ has the same three-term trigonometric form. We have
$$
              T_u=J_s e,\qquad |J_s|\le |e'|\le |J_s|+J/r .                     \tag{2}
$$
Indeed $e'\cdot T=-J_s$, and its normal component is bounded by $J/r$ by differentiating the radial normal along $u$ and using the reach inequality for normals. These derivatives are classical here because the radial field on the circles has the displayed coefficient regularity.

Write $a_0(u)=\int_0^L J(s,u)\,ds$. With constants independent of the band, on any interval at fixed positive distance from its two $s$ ends,
$$
         J(s,u)\ge c_0 a_0(u),\qquad
         \sup_{[0,L]}(J+|J_s|)+|e'|\le C_0 a_0(u).                             \tag{3}
$$
For the upper estimate use equivalence of norms on the three-dimensional space, uniform since $h\le L\le\pi r$, $h/\pi\le r\le R$. Explicitly a coefficient sequence of norm one cannot have integral of the absolute value tending to zero by compactness and linear independence on a limiting nonempty interval. For the lower bound normalize by $a_0$. An interior zero in a nonnegative limiting profile would have zero derivative. By (2) the corresponding normalized $|e'|$ would tend to zero, so the limit would have zero derivative everywhere, contradicting normalization.

## Assume losses smaller than cubic

Suppose (1) fails along a sequence with $\Delta=o(A^3)$. We can arrange $A\to0$. Indeed $A$ is bounded by the fixed total material area. If it stays bounded below on a subsequence, choose a transverse subinterval of areas tending to zero slowly enough that $\Delta$ is still little-oh of their cubes. This is possible by continuity of integrated width, since the losses on subbands are nonnegative. Retain the notation $A,\Delta$.

By nonexpansion, the pullback material metric in these coordinates dominates $ds^2+J^2du^2$ a.e. The two-dimensional material area density $D$ therefore satisfies
$$
                        D\ge J|\alpha_s|_g,\qquad D\ge|\alpha_u|_g .
$$
In fact both singular values with respect to the physical metric are at least one, so their product dominates the operator norm. By the area formula $\int (D-J)=\Delta$.

Choose a fixed interior $s$ interval $I$ of length less than a quarter of the injectivity radius of $g$, with fixed positive end margins, for instance centered at $L/2$ and translated to a common origin. By (3) the weighted integral with weight $a_0(u)\,du$ of the longitudinal length excess
$$
                \int_I (|\alpha_s|_g-1)\,ds
$$
is $o(A^3)$. From the first and last quarters of the transverse parameter in this weight choose $u_1,u_2$, respectively, with length excess $o(A^2)$ on each. Sections can be chosen where the a.e. derivative formulas hold on the slices. Put
$$
                      W(s)=\int_{u_1}^{u_2}J(s,u)\,du .
$$
Then $W/A$ converges along a subsequence in $C^1(I)$ to a strictly positive trigonometric width $Q$ of the same form at a limiting radius $r_*>0$. Use (3), the three coefficients and $\int_{u_1}^{u_2} a_0\ge A/2$. Also the two physical binormals and all intermediate ones differ by $O(A)$.

## Two nearby material geodesics

On each of the chosen longitudinal segments the endpoint distance in $g$ is at least $|I|$, since the physical circular arc realizes the physical intrinsic distance. Consequently each $\alpha(s,u_i)$ lies within $o(A)$ uniformly of the corresponding constant-speed material minimizing geodesic $\gamma_i(s)$ with the same endpoints. The speeds of $\gamma_i$ are $1+o(A^2)$. For clarity, at any parameter point both material distances to the endpoints are at least the respective physical sublengths and at most those sublengths plus $o(A^2)$. With $l=|I|$ and $t$ the fraction of the interval, the function
$$
                 (1-t)d_g(z,p)^2+t d_g(z,q)^2
$$
has minimum $t(1-t)d_g(p,q)^2$ at the corresponding geodesic interpolation from $p$ to $q$. At our point it is at most $t(1-t)l^2+o(A^2)$. Choose $I$ sufficiently short also for a uniform positive Hessian lower bound for both squared distances in a common convex normal ball. Such a length exists by compactness and smoothness. This proves the asserted proximity.

For a.e. $s$,
$$
   d_g(\alpha(s,u_1),\alpha(s,u_2))\le W(s)+E(s),
   \quad E(s)=\int_{u_1}^{u_2}(|\alpha_u|_g-J)\,du,\qquad \int_I E=o(A^3).
$$
For every $s$ the distance is at least the physical chord, of length $W(s)+O(A^2)$ by integrating $J e(u)$ and (3). Hence
$$
             A^{-1} d_g(\gamma_1(s),\gamma_2(s))\longrightarrow Q(s)
                       \quad\text{in } L^1(I).                                 \tag{4}
$$
In particular the differences in geodesic initial data are $O(A)$ in local coordinates. Indeed choose a pair of well separated times from two fixed small subintervals with distance $O(A)$ by the integral estimate. The short geodesic is determined smoothly by its values there with a uniform inverse bound. The geodesic flow thus gives, along a subsequence, a common unit speed limiting geodesic $\gamma$ and smooth convergence of the difference divided by $A$ to a Jacobi field $Y$ along it. Differences here can be taken in a smooth chart containing the short arcs. Equivalently one may use the logarithm map based at $\gamma_1$. By (4) we have $|Y|=Q$.

There is no hidden longitudinal shift in this Jacobi field. For fixed interior $s$ and any fixed real $b$, compare the first material site at $s$ with the second at $s+bA$. Their distance divided by $A$ tends to $|Y(s)+b\gamma'(s)|$. It is bounded below by the physical chord in the same units. That chord equals in vector form before division
$$
      W(s)e(u_1)+ b A T(s,u_1)+O_b(A^2)
$$
by (2)–(3) and the circle equation. Hence
$$
                   |Y(s)+b\gamma'(s)|^2\ge Q(s)^2+b^2 .
$$
Using both signs of $b$ and $|Y|=Q$ gives $Y\perp\gamma'$. Thus the positive $Q$ itself solves $Q''+K_g(\gamma)Q=0$. Its trigonometric form contradicts [the one-dimensional width gap](./R940-active-circular-bands-cost-a-definite-fraction-of-their-area-even-for-a-one-sided-metric-comparison.md). This proves (1).

## The cubic obstruction is sharp even with local pressure balance

In a material Fermi chart about any small geodesic, write $g=dy^2+j(t,y)^2dt^2$ with $j=1+O(y^2)$. For $|y|\le\varepsilon$ take $a_\varepsilon=1-C\varepsilon^2$ with fixed $C$ sufficiently large and use
$$
                      X(t,y)=\gamma(a_\varepsilon t)+y e
$$
for a unit speed plane circle of radius $r$ and $e$ perpendicular to its plane. The physical metric is $dy^2+a_\varepsilon^2dt^2\le g$. A fixed short positive range of $t$ gives area comparable to $\varepsilon$ and loss comparable to $\varepsilon^3$, with a uniformly positive arc length. This local cylinder has the required two-sided ball property.

For the first-variation statement use instead a $C^{1,1}$ plane curve repeating circle arcs of alternating signs $\sigma=\pm1$, each of radius $r$ and half-angle $b\in(0,\pi/2)$. Its tangent angle oscillates linearly in arclength between $-b$ and $b$. Choose $b$ small enough to fit several arcs in the chart. Extrude by $y e$. This whole infinite extruded graph has reach at least $r$. In horizontal graph coordinate $x$, $q=\sin(\text{tangent angle})$ has $|q'|\le1/r$. At normal offset $z$ of magnitude less than $r$, the new horizontal coordinate $x-zq$ is strictly increasing onto the line. At fixed new horizontal coordinate the height increases with $z$ at rate $1/\sqrt{1-q^2}$, by the graph formula a.e. or separately on the smooth pieces. Hence the open normal layers are disjoint, giving uniqueness of every nearest foot at distance less than $r$.

Write $s=a_\varepsilon t$ and let $v=\gamma'(s)$, $N$ the chosen normal, $v'=\sigma N/r$ on each arc. The only active direction in the upper metric constraint is $e$. Take tangent stress $T=(I_{\rm tan}-e\otimes e)\,dA$, so the reaction is positive semidefinite and acts only on that active direction. Put focal pressure in the $v$ direction with density $p=\cos\theta/\cos b-1$ against physical area, where $\theta$ denotes angle from the midpoint of each arc. Then
$$
                        \int L(V)\,dF_{\rm pressure}+\int DV:dT=0
$$
for every smooth ambient test supported away from the boundary of the band under consideration. Indeed $\int DV:dT=-\int(\sigma/r)N\cdot V\,dA$ by longitudinal integration by parts. The circular pressure functional is $-\sigma(f''+f)/r$ with $f=N\cdot V$ and derivatives in angle. The equation $p''+p=-1$ gives the opposite interior term, and the endpoint terms cancel because $p=0$ there and the two absolute endpoint slopes agree with opposite signs of the arcs. The ratio of pressure mass to area on complete arcs is $\tan b/b-1>0$, independent of $\varepsilon$. The example explains why a better bound must use additional input such as the rest of the surface, the ends of a contact chain or constraints on the longitudinal material clock.
