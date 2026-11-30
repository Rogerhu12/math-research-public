# Quantitative reach for the degree-four arithmetic reference sphere

**Proved.** The $d=4$, $\alpha=9/8$ arithmetic reference is an actual closed $C^2$ embedded sphere with $D<4.24$ and reach at least $0.185$, hence $\operatorname{reach}/D>0.0436$. In particular the required ratio $0.03$ also holds on some $C^2$ neighborhood of this reference among compact parametrized embeddings. This establishes a geometric margin at the lower angular degree. The reference alone is stationary, and the visible held displacement of a nontrivial finite family is a separate requirement.

The reproducible certificate is [arithmetic_d4_baseline_reach.js](../scripts/arithmetic_d4_baseline_reach.js), runnable by Node.js with no external packages or input. Source SHA-256 is 487bdf803cdae793c95615123ae74b8dc9cc9820b5806d379543b4235892954a; the one successful JSON line including its final LF has SHA-256 2b99b68a990dfb9ee00f6f73ad03bd121c9b24ee4a8e07f08f0130af57793578. The original execution used the same standalone JavaScript computation in V8. No scientific output file is needed.

## The compact interval certificate and exterior

Write $t=\tanh x$, $q=1-(81/64)(1-t^2)$, $k=(1-t^2)/4$, and take
$$h''=kh,\quad y''=(q+k)y=[1-(65/64)(1-t^2)]y,\qquad
(h,h',y,y')(0)=(1,0,1,0).$$
The reconstruction of FLATPOLECLOSED gives radius $b=h/y$, height $z_x=1/y^2,\ z(0)=0$, $U=hy'-h'y$, meridian derivatives in arclength $b_r=p=-U/\sqrt{1+U^2}$ and $z_r=a=1/\sqrt{1+U^2}$. The azimuthal curvature is $a/b$; the meridian curvature is $h^4q(a/b)^3$. Evenness of $h,y$ and oddness of $z$ give the other half.

All compact-interval checks are outward-rounded integer interval arithmetic at fixed scale $2^{80}$. The seven polynomial ODE variables are $t,h,h',y,y',v=1/y,z$, with $t'=1-t^2$, $v'=-y'v^2$, $z'=v^2$. Rational constants and every product/division are rounded out by signed integer floor and ceiling. On each step of width $1/128$ the script first encloses the solution by the previous endpoint box plus the symmetric box of width $M/128$, with componentwise $M=(3,1,2,20,20,40,4)$. It checks strict componentwise $|{\rm RHS}|<M$ on that box, which proves containment by the integral equation/first-exit argument. The Taylor coefficients through degree eight at the endpoint and the degree-nine coefficient on the enclosing box are obtained by ordinary polynomial products and division by the derivative index. The latter bounds the ninth derivative divided by $9!$ everywhere on the step; Horner evaluation with $[0,1/128]$ encloses the whole step, and with $1/128$ the next endpoint. The checked geometry consists of polynomial inequalities after multiplication by the strictly positive denominators.

All 512 consecutive steps on $[0,4]$ pass. They give $b<11/10$, $z<181/100$, $a/b<6/5$, $|h^4q(a/b)^3|<7/4$ throughout; $a>22/25$ on $[0,3/2]$; $U(1)>0$, $q(1)>0$; and $z(3/2)-z(1)>37/100$. At four they also give $t>.99$, $h>9/5$, $h'>0$, $y>10$, $y'/y>9/10$, $h'/h<1/5$, and $z(4)+1/180<181/100$.

For $x\ge4$, put $s=y'/y$ and $\ell=h'/h$. The Riccati equations $s'=q+k-s^2$ and $\ell'=k-\ell^2$ preserve $s\ge.9$ and $0\le\ell\le.2$: $t\ge.99$ makes $q+k>.9^2$ and $k<.2^2$, and $h'>0$ since $h''=kh$. Positivity of $y,h$ also follows directly from the flat-pole construction. Thus $U=hy(s-\ell)\ge.7hy$, $h\ge1.8$, and $y(x)\ge y(4)e^{.9(x-4)}$. Hence $z_\infty-z(4)<1/180$, $a/b\le1/(.7h^2)<6/5$ and $|h^4q(a/b)^3|\le1/(.7^3h^2)<7/4$. On $x\ge1$, $U_x=h y q>0$, so $b$ decreases and $z$ increases throughout this branch. This finishes each global bound, including at the $C^2$ poles by continuity. The reference fits in the centered ball of radius $\sqrt{(11/10)^2+(181/100)^2}$, so $D<4.24$.

## From the meridian to the full reach

For a compact $C^2$ embedded hypersurface the tangent two-point bound $2|(q-p)\cdot n(p)|\le |q-p|^2/r_0$ for all distinct points implies reach at least $r_0$. Indeed if an ambient point of distance $\delta<r_0$ had two nearest points, its displacement from either one is normal and expanding the equality of squared distances gives $|q-p|^2\le2\delta|(q-p)\cdot n(p)|$, a contradiction. Compactness provides the nearest point. We use this directly.

For two points on the surface with angular offset $\theta$ and respective meridian data $(b_1,z_1),(b_2,z_2)$, write $C_i=(b_i,z_i)$, $n_1=(a_1,-p_1)$ for the meridian normal. The denominator $|q-p|^2$ is $|C_2-C_1|^2+2b_1b_2(1-\cos\theta)$. The absolute normal numerator is at most $|n_1\cdot(C_2-C_1)|+a_1 b_2(1-\cos\theta)$. Therefore the full quotient is bounded by the maximum of the meridional quotient and $a_1/b_1$, omitting a term with zero denominator by continuity; the pole case follows by a limit. On a meridional arc of length $L$, the curvature bound $K_*=7/4$ gives $2|n_1\cdot(C_2-C_1)|\le K_* L^2$ by integrating the tangent variation from its value at the first endpoint.

If both points have $x\ge1$, or both $x\le-1$, radius and height are monotone along the arc, so $L\le|\Delta b|+|\Delta z|\le\sqrt2\,|C_2-C_1|$. If both have $|x|\le3/2$, then $dz/dr=a>22/25$ throughout their arc, so $L\le(25/22)|C_2-C_1|$. Every other pair separates by height at least $z(3/2)-z(1)>37/100$, using monotonicity on the whole meridian and reflection. For that pair the trivial $2|n_1\cdot\Delta C|/|\Delta C|^2\le2/|\Delta C|$ suffices. The reciprocal full quotient is accordingly at least
$$\min\{5/6,\ 1/(2K_*),\ (22/25)^2/K_*,\ 37/200\}=37/200.$$
This proves the reach bound and $0.185/4.24>0.0436$.

Finally a $C^2$-convergent sequence of compact embeddings near this one cannot violate the weaker $0.03D$ bound. For point pairs away from the diagonal, the chord quotient converges uniformly. For pairs tending to the diagonal, a local graph and its Taylor expansion bound the limiting upper quotient by the largest reference absolute principal curvature, at most $7/4$; compactness gives a finite graph cover. The diameters also converge. The strict reference margin gives the assertion.

