# R2429. The physical wave energy must decay at a transverse parabolic arc at finite cubic price

Let a smooth parabolic arc of an immersed surface have $dK\ne0$, rank-one second form, and kernel transverse to the arc. On its negative-curvature side choose an ordinary material chart $(x,y)$, with the arc $x=0$ and the saddle at $x>0$. Let two R2238 waves have fixed wavelength parameter $h>0$, bounded physical amplitude roots $r_i=hA_i$, and a uniform positive margin in the inverse-phase Jacobian in the normalized asymptotic coordinates below. Suppose the magnitudes of the R2413 cubic tent numerators, multiplied by $h^3$ and divided by the actual dual stress norms for a smooth positive reference metric, are at most $\epsilon$. Locally up to the arc,
$$
 |r_1|+|r_2| \ \le\ C\,{\epsilon\over h^2}\sqrt{x}.
$$
The constant is local and depends on the smooth geometry, reference metric and fold margin. In the chosen chart the ideal wave tensor is therefore $O(\epsilon^2 x/h^4)$. A vanishing price forces both roots to vanish on each incoming characteristic. These are statements about the cubic price; a conclusion for the exact odd Gram requires the fifth-order allowance of R2413.

**Coordinates at the arc.** Transversality of the null line to $x=0$ gives a nonzero $dy^2$ coefficient in the second form. Since $K$ vanishes simply, after restricting the chart we may write the form as
$$
 c(x,y)\big[(dy-a(x,y)\,dx)^2-x\,d(x,y)\,dx^2\big],
 \qquad |c|\ge c_0>0,\quad d\ge d_0>0 .
$$
On a small strip take $u,v$ to be the entering $y$-labels at $x=0$ of the respective real flows $dy/dx=a\pm\sqrt{xd}$. These ordinary differential equations are uniformly Lipschitz in $y$ up to the edge. Their label derivatives $u_y,v_y$ are bounded above and away from zero by the scalar variational equation. We have $du=u_y(dy-(a+\sqrt{xd})dx)$ and the analogous formula for $dv$ with the other sign. In this chart the mixed coefficient of the second form is $b=c/(2u_yv_y)$. It stays bounded away from zero and infinity. The physical covectors $du,dv$ have bounded length and coalesce at the edge. The coordinate tangent vectors of $(u,v)$ have length $O(x^{-1/2})$; in particular all components of the reference metric in these coordinates are $O(x^{-1})$.

**Transport budget.** Along $u=\text{constant}$ one has $|dv/dx|=2\sqrt{xd}\,v_y=O(\sqrt{x})$, while $|K|\asymp x$. R2413 bounds the dual stress norm $M$ by $C/x$, since its line and area costs are each bounded by a constant times the largest reference metric component under the assumed Jacobian margin and bounded amplitudes. Consequently the R2417 weighted length from the edge to $x$ satisfies
$$
 \int M\, {|K|^{1/4}\over |b|}\,|dv|
 \le C\int_0^x s^{-1/4}\,ds \le C' x^{3/4}.
$$
The transported scalar $|K|^{1/4}r_1$ tends to zero at the edge by boundedness of $r_1$. Integrate the R2378 curvature-weighted derivative formula, or R2417, from $0$ to $x$. Division by $|K|^{1/4}$ proves the estimate. Exchange the two labels for $r_2$.

The exponent is sharp for these two scalar prices. On the genuine graph $F(x,y)=(x,y,y^2/2-x^3/6)$ one can take $u=y-2x^{3/2}/3,\ v=y+2x^{3/2}/3$. For $r_i$ a fixed multiple of $\sqrt{x}$, $\partial_v(|K|^{1/4}r_1)=O(x^{-3/4})$ along $u=\text{constant}$. Its cubic numerator is $O(h^2 x^{-1})$, and the singular line of the R2413 stress has dual cost at least $G_{22}\asymp x^{-1}$ for a smooth uniformly positive reference metric. The normalized cubic price stays bounded. The same applies on the second characteristic; no smooth extension of this particular oscillatory position through $x=0$ is asserted.

**An invariant material test at the exact edge.** At a parabolic point let $\nu$ span the second-form kernel. The limiting characteristic covectors annihilate $\nu$; their squares and the second form are all multiples of the same rank-one tensor. For any symmetric residual $E$ their joint best spectral fit, allowing an arbitrary signed normal height, has error exactly
$$
 { \sqrt{(E\nu)^T G^{-1}(E\nu)} \over \sqrt{\nu^TG\nu}} .
$$
In a $G$-orthonormal frame with first vector $\nu/|\nu|_G$, these changes affect only the lower-right entry of $E$. Its norm is bounded below by that of the fixed first column. Choosing the remaining diagonal entry as the negative of the first attains equality. Apply this to $E=g_t-g_0$ to price the two residual components which require a genuine material position correction at that parabolic point.
