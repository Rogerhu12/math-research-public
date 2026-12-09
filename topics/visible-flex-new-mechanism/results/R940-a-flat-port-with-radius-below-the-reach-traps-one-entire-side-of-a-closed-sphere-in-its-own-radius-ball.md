# A small circular port confines one entire side of an embedded sphere

Let $S\subset\mathbb R^3$ be an embedded sphere of positive reach $r$. Suppose $S$ contains the actual Euclidean circle $C$ of radius $a$ and center $c$, with $a<r$. At least one of the two components of $S\setminus C$, including its closure, lies in $\overline B(c,a)$. No curvature condition on either side of the circle or on its normal along the circle is needed.

Let $D$ be the ordinary planar filling disk. For every $x\in D$,
$$
\operatorname{dist}(x,S)\le \operatorname{dist}(x,C)=a-|x-c|<r .
$$
The nearest-point projection $\pi_S$ is consequently single-valued and continuous on $D$ and fixes the circle. The triangle inequality gives $|\pi_S(x)-c|\le a$. If each side contained a point outside the closed ball, the map $\pi_S|_D$ would contract $C$ in the sphere minus those two points. A Jordan circle separating the two punctures represents a generator of the fundamental group of that open cylinder, a contradiction. The existence of the filling and the confinement both concern physical positions, irrespective of a material parametrization. This proof also works at $a=r$ if the stronger condition $\operatorname{dist}(x,S)<r$ is independently known everywhere on the disk.

More generally, take a planar Jordan domain $U$ with boundary on $S$ and inradius strictly less than its reach. The same proof puts one entire side of $S\setminus\partial U$ in
$$
 \bigcup_{x\in\overline U}\overline B\big(x,\operatorname{dist}(x,\partial U)\big).
$$
This union projects orthogonally into $\overline U$ and has height at most the inradius on either side of the plane. The normal-core opening bound with additional prescribed lower-shell and upper-height hypotheses has a different scope and a stronger factor in that geometry. [Related normal-core result](R940-the-connected-normal-core-forces-a-horizontal-opening-of-at-least-two-rolling-radii-between-a-closed-lower-lid-and-a-genuine-upper-lobe.md).

For the two-ended circular annulus construction suppose the outer port has radius $R$ and the inner port has radius $a<R/5$. Its closed surface has $D_0\ge 2R$ at the initial phase. If $\mathrm{reach}\ge D_0/10$ at a phase with both port radii preserved, then $r\ge R/5>a$. The outer side contains the outer circle and cannot fit in a ball of radius $a$. The entire inner cap must therefore lie in the radius-$a$ ball about its current port center. In particular a rigid tilt by angle $\alpha$ about that center moves each point of the cap by at most $2a|\sin(\alpha/2)|$. A separate translation of the inner center and any material motion of the annulus must still be estimated. This rules out using an arbitrarily long attached rigid cap to amplify a small tilt in the large radius-ratio construction. It does not cover the compact central model with $R/a<2.30$ unless its actual added tails make the ratio exceed five.
