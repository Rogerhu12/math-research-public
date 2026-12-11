# R2174. Reduce every nearby thick initial image to one scalar field

**Theorem.** Let $F$ be the R2151 initial embedding and $S=F(S^2)$. There is one fixed spatial $C^2$ unit vector field $N$ along $F$ such that every connected embedded closed $C^2$ surface $T$ satisfying
$$
 d_H(T,S)\le .008,\qquad \operatorname{reach}(T)\ge .1\operatorname{diam}(T)
$$
has a unique representation in the strip $|u|<.1$ as
$$
 T=\{F(x)+u(x)N(x):x\in S^2\},\qquad u\in C^2,\qquad \|u\|_\infty\le .008/.99 .
$$
Only image distance and the required thickness enter. When $T$ is the initial image of a candidate motion, one fixed re-registration, applied at every time, makes this scalar representation its actual initial map.

## A common regular strip

The reference has reach at least .3308 by [R2245](R2245-full-time-curvature-and-reach-of-the-fixed-fine-sphere.md). Use $r=.33$. Its consistent unit normal $n$ is $C^1$ with $\|dn\|\le1/r$ in the induced metric. Approximate $n$ by a $C^2$ field in $C^1$ using local mollification and a partition of unity on the fixed material sphere, then normalize. Choose the approximation so that
$$
 |N-n|<.01,\qquad \|dN\|<3.1.
$$
A finite orthogonal symmetry group acting by smooth material maps can be retained by averaging before normalization with the exterior normal convention. The smoother transverse field avoids assuming $C^2$ regularity for the exact normal.

Set $\Phi(x,a)=F(x)+aN(x)$ for $|a|\le .1$. Projection of its horizontal derivative to $N^\perp$ has least singular value at least
$$
 n\cdot N-|a|\|dN\| > .99-.31>0
$$
because orthogonal projection between the two tangent planes has least singular value $|n\cdot N|$. Since the vertical derivative is $N$, the map is a local diffeomorphism in the open strip. For the true normal line, distance to $S$ at signed parameter $a$ is $|a|$ by reach. Consequently
$$
 \operatorname{dist}(\Phi(x,a),S)\ge .99|a|.
$$
Above the connected open tube of radius .099, preimages cannot escape the ends of the strip. The restricted local diffeomorphism is proper there by compactness of the closed strip. Its image is open and closed in the tube. It is a covering with one sheet since each point of $S$ has only its own preimage with $a=0$. Thus the inverse coordinates $(\pi,h)$ are single-valued $C^2$ on that tube.

## Why there cannot be a second sheet of the candidate

Write $d=.008$. A diameter chord of $S$ is normal at a maximizing endpoint. The reach inequality
$$
 |n(x)\cdot(F(x')-F(x))|\le |F(x')-F(x)|^2/(2r)
$$
gives $\operatorname{diam}(S)\ge 2r$. This inequality follows by excluding the two open balls tangent at $F(x)$ of radius approaching $r$. Hence $\operatorname{diam}(T)\ge .66-2d=.644$ and $\operatorname{reach}(T)>.064$.

Take $y\in T$, $x=\pi(y)$, $p=F(x)$. Then $|y-p|\le d/.99$. For any unit tangent $\tau$ of $T$ at $y$, follow a unit-speed geodesic for length $s=.04$, to $y'$. Such a geodesic exists through this length by compactness and the continuous geodesic equation. The ambient acceleration bound by reciprocal reach gives
$$
 |y'-y-s\tau|\le s^2/(2\cdot .064).
$$
Pick $p'\in S$ within $d$ of $y'$ and set $b=d+d/.99<.0161$. Then $|p'-p|\le s+b$. Combining with the chord inequality gives
$$
 |n(x)\cdot\tau|\le\frac{s}{2\cdot.064}+\frac{b}{s}+\frac{(s+b)^2}{2rs}
 <.835 .
$$
In particular $|N(x)\cdot\tau|<.845$. The kernel of $d\pi_y$ is the line through $N(x)$, so $\pi|_T$ is a local diffeomorphism. It is a covering by compactness and a diffeomorphism by connectedness and simple connectivity of the target sphere. Take $u=h\circ(\pi|_T)^{-1}$. The distance estimate and single-valued inverse give the bound and uniqueness.

## Use for the fixed-metric search

For a motion $G_t$ starting at $T$, precompose the whole family by $(\pi\circ G_0)^{-1}$. This preserves the $C^2$ topology in time, all images and their reaches, all material displacement infima over rigid motions, and every relative quadratic-form inequality by pullback. The resulting reference is the actual induced metric of $F+uN$. Thus a single scalar spatial function suffices to parameterize all nearby thick initial shapes in this distance window up to the common material choice. A finite set of projected normal directions only explores a subset of these functions. Refinement must keep the chosen initial shape fixed.
