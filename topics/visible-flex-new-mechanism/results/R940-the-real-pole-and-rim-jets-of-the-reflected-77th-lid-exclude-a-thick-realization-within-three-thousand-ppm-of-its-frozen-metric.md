# The rigid pole and rim of the 77th reflected lid exclude the fixed high-excess metric to 3000 ppm

Let the reference cap have metric $g=E(r)\,dr^2+r^2\,d\theta^2$, $0\le r\le1$, where $E$ is the fixed high-excess profile with its entire flat center included. Keep the upper and lower polar positions of the [actual 77th doubled lid](R940-two-reflected-outward-lids-cancel-the-height-term-in-a-four-mark-macroscopic-witness.md). Keep its upper rigid open flat polar disk in the prescribed material coordinates and its flat outer rim with the prescribed boundary points. Arbitrary new interior positions and arbitrary regular changes of material coordinates fixing those data are allowed. A closed $C^2$ embedding with reach at least one tenth of its own initial diameter cannot have $(1-\varepsilon)g\preceq G\preceq(1+\varepsilon)g$ on this cap for $\varepsilon\le.003$. This single-state obstruction permits any metric outside the cap. The same statement applies to a film with this initial state. The previously proved embedding and simultaneous two motions of the 77th film still hold.

Write $s(r)=\int_0^r\sqrt E\,dr$, $L=s(1)$ and $a=5/256$. On the open center $s=r$ through $r=.02$. Let $p$ denote its pole and $x$ the rim point at material angle $\pi$. A globally minimizing geodesic of the induced metric from $p$ to $x$ has physical length at most $\sqrt{1+\varepsilon}L$, by the prescribed material meridian as competitor. A minimizing segment exists by compactness. In local coordinates the metric is $C^1$; the weak Euler equation for a unit-speed minimizer first makes its momentum absolutely continuous, then continuous velocity and the continuous right side give a $C^2$ geodesic. Its world curvature is bounded by the reciprocal of the reach.

Stop this geodesic at its first hit on the rim. Up to this hit it is inside the cap and its length in $g$ is at most $L+\Delta$, where $\Delta=L(\sqrt{(1+\varepsilon)/(1-\varepsilon)}-1)$. Use unit $g$-arc length on this part and put $v=ds/dl$. Then $|v|\le1$ and $\int(1-v)\,dl\le\Delta$. The geodesic is a straight ray in the actual flat polar disk and its angle at first crossing $r=a$ is its starting material angle $\theta_0$. Thereafter the radius is at least $a-\Delta/2$ up to the first rim hit: a decrease by $b$ in $s$ uses at least $2b$ of the excess, and $r=s$ below $a$. Suppose $a-\Delta/2>0$. The weighted angular action obeys
$$
 \int r^2\dot\theta^2\,dl \le 2\Delta,\qquad
 \int\frac{dl}{r^2}\le J_a+\frac{\Delta}{(a-\Delta/2)^2},\qquad
 J_a=\int_a^1\frac{\sqrt E}{r^2}\,dr .
$$
For the second inequality integrate $v/r^2$ as an exact derivative, also on portions on which $v<0$, then bound the integral of $(1-v)/r^2$. Both integrals start at the first crossing of $a$. By Cauchy–Schwarz this bounds the angular travel from $a$ to the first rim hit. That hit may precede $x$. The remaining physical length is at most $\sqrt{1+\varepsilon}\,\Delta$, since the part up to the first hit already has physical length at least $\sqrt{1-\varepsilon}L$. The two rim points lie on the literal Euclidean unit circle. Consequently the initial material angle differs from $\pi$ modulo $2\pi$ by at most
$$
 A_\varepsilon=
 \sqrt{2\Delta\left(J_a+\frac{\Delta}{(a-\Delta/2)^2}\right)}
 +2\arcsin\left(\frac{\sqrt{1+\varepsilon}\,\Delta}{2}\right).
$$
This argument controls the true minimizing geodesic despite arbitrary derivatives of a uniformly near reference metric.

In world coordinates take $p=(B,Y,0)$, $x=(-1,0,0)$ and $d=|x-p|$. Put $e=(x-p)/d$. The polar tangent in the direction $\theta$ is $(\cos\phi\cos\theta,-\sin\phi\cos\theta,\sin\theta)$, with the actual tilt $\phi$ of the rigid disk. At $\theta=\pi$ its scalar product with $e$ is $c_0=((1+B)\cos\phi-Y\sin\phi)/d<0$. The start angle to the chord is therefore at least $\alpha=\arccos(c_0\cos A_\varepsilon)$ when $A_\varepsilon<\pi/2$. At $x$ the tangent lies in the actual horizontal rim plane, hence its angle to $e$ is at least $\beta=\arctan(Y/(1+B))$. The two reflected poles imply $D_0\ge 2Y+.81$; set $R=(2Y+.81)/10$. If reach is at least $.1D_0$, the unit tangent has speed at most $1/R$ on the sphere of directions, so the start and end contribute at least $R(\alpha-\sin\alpha)$ and $R(\beta-\sin\beta)$ to true length minus chord. Indeed the tangent angle on the first $R\alpha$ is bounded below by $\alpha-l/R$, and likewise from the terminal end. These intervals are disjoint since $R(2\pi)<d$. Thus necessity reads
$$
 d+R(\alpha-\sin\alpha+\beta-\sin\beta)\le \sqrt{1+\varepsilon}L .
$$

At $\varepsilon=.003$ the directed calculation gives $\Delta<.008200$, $A_\varepsilon<1.237490$ and a necessary length strictly above $2.7371344$, while the competing meridian gives a strict upper bound $2.7332687$. At one ppm the gap exceeds $.0548331$. The calculation encloses the height, pole tilt, positions and $L,J_a$ using the actual binary pose and 65536 intervals for the true radial profile, including the entire polar disk. In $J_a$ each speed range is multiplied by the exact integral of $r^{-2}$ over its cell. The strict obstruction retires this fixed metric with these fixed rigid data. Releasing the polar pose or changing the radial metric changes the proposition.

Source/configuration `41a356c93edf0d41f3745b79480ba6abe12a1f45`. Native run `48316430481`, job `148346969420`, artifact `16292176363` (295 bytes), archive SHA256 `f06339ac1a968bb30d3b66e1a8979d7250f1763d0e6b464d54542883871dee9d`.
