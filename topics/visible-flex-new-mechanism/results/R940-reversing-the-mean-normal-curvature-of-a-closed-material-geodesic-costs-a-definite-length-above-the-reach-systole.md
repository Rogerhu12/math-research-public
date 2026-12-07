# A closed material geodesic cannot reverse its average normal curvature close to the reach systole

Let a closed material geodesic of length $L$ belong to a $C^2$ embedded surface with reach at least $r>0$. Use a continuous coorientation $N$. If the integral of the signed normal curvature of this geodesic vanishes, then
$$
 \frac{L}{2\pi r}\ \ge\ \sqrt{\frac{1+\sqrt{1+16/\pi^2}}{2}}\ >1.14 .
$$
Consequently the same bound is necessary if the initial and terminal integrals have opposite signs in a $C^2$-continuous isometric family with a uniform reach bound. No differentiability in time is used. The statement applies to arbitrary spatial shapes of the intervening geodesic.

Use unit arclength, write $T$ for the unit tangent and choose the other unit surface tangent $\eta$. The Darboux equations along a geodesic read $T'=kN,\ N'=-kT-\tau\eta$. The shape-operator bound gives $k^2+\tau^2\le r^{-2}$. The closure gives $\int T=0$. Let $R=L/(2\pi)$ and write $\langle\cdot\rangle$ for normalized arclength averages. Periodic Wirtinger applied to $T$ gives $R^2\langle k^2\rangle\ge1$, so $q=R/r\ge1$. It suffices to treat $q\le5/4$.

Since $\int k=0$, it has a periodic primitive $\phi$, centered so that its range is $[-m,m]$. It traverses that interval and returns, with $|\phi'|\le 1/r$. Hence $4m\le\int|k|\le L/r$ and $m\le5\pi/8<\pi$. Set $x=2m/\pi$, so $0\le x\le q$. For the periodic vector field $U=\cos\phi\,T-\sin\phi\,N$, differentiation gives $U'=\tau\sin\phi\,\eta$. The same Wirtinger bound and Cauchy–Schwarz yield
$$
 \langle\cos\phi\rangle
 =\langle T\cdot(U-\langle U\rangle)\rangle
 \le R\sqrt{\langle\tau^2\rangle},\qquad
 R^2\langle k^2\rangle\ge\max(1,x^2).
$$
For the second inequality use both the earlier inequality and $\langle k^2\rangle\ge(4m/L)^2$.

There is a lower bound from the true travel through the full range. The nonnegative weight $\cos\phi-\cos m$ is traversed twice, each time with speed at most $1/r$. Equivalently apply the fundamental theorem to its primitive between the two extrema, on both complementary intervals of the parameter circle. Thus
$$
 \langle\cos\phi\rangle\ge C(q,x)
 =\frac{2}{\pi q}\sin(\pi x/2)+(1-x/q)\cos(\pi x/2).
$$
This decreases with $x$, since $C_x=-(\pi/2)(1-x/q)\sin(\pi x/2)$. Its value at $x=q$ is positive. Combining with the Darboux energy gives
$$ q^2\ge C(q,x)^2+\max(1,x^2). $$
For $x\le1$ the right side is smallest at $1$. For $1\le x\le q\le5/4$ its derivative is at least $2-\pi/5>0$, because $0<C\le1$. Substitution of $x=1$ gives $q^2\ge1+4/(\pi^2 q^2)$ as claimed. The evaluated threshold is smaller than $5/4$, which covers the discarded large-$q$ case.

In an exact common metric the same fixed material geodesic is a geodesic at every time. Its signed curvature integral is continuous, so the endpoint assertion follows. For [a reflected saddle waist](R940-a-sign-reversal-on-saddle-waists-needs-opposite-turns-and-staggered-circular-mouths-on-a-thick-rotational-surface.md) the true minimum-radius parallel has $p'=0$ and its normal curvature is initially constant with magnitude $1/p$. At the reflected end its sign reverses relative to the same material orientation. The bound above applies to that particular radius $p=L/(2\pi)$ even when all intermediate parallels leave their planes. A finite tolerance on the metric entries alone does not impose this exact registered geodesic equation.