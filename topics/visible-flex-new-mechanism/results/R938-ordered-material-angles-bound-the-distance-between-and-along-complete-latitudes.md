# Ordered material angles give distance constraints on and between complete latitudes

**Proved under the stated whole-surface metric and reach assumptions. The topic remains incomplete.**

Suppose a closed embedded $C^2$ sphere $X$ has reach at least $r>0$ and satisfies
$$
 (1-\epsilon)g\preceq I_X\preceq(1+\epsilon)g,\qquad 0\le\epsilon<1
$$
on its entire domain. Assume that $g$ has a circle of isometries, two regular poles, and the specified material latitudes as its orbits. Write $g=d\rho^2+p(\rho)^2d\theta^2$ away from the poles. In a material chart with a mixed coefficient, $\theta=u+\int g_{tu}/g_{uu}\,dt$; for a reflected diagonal metric $\theta=u$. On a single latitude the angular separation is independent of this choice of angular origins. Between two different latitudes the horizontal registration, or an enclosure for it, is needed. The following test uses only positions and angular labels.

For latitudes $i,j$ (possibly equal) and $0\le\delta\le\pi$, let $K_{ij}(\delta)$ be the intrinsic $g$-distance between points on these latitudes with unsigned longitude difference $\delta$. The rotations and a reflection of the displayed metric make this well defined. Then
$$
 \beta\le\delta\quad\Longrightarrow\quad K_{ij}(\beta)\le K_{ij}(\delta).
 \tag{1}
$$
Indeed, along any comparison path missing the poles lift the angle with initial value zero. After a reflection if necessary its final value is $\delta+2\pi n$. Multiply the lifted angle everywhere along this path by $\beta/(\delta+2\pi n)$. The multiplier has absolute value at most one, so the new path has the required endpoints up to rotation and its speed cannot increase. If $\delta=0$ there is nothing to show. For a path hitting a pole, rotate the portion following its first pole crossing to give the new terminal longitude. This changes neither the continuity at the pole nor the length. Taking infima proves (1).

Let $F_r(d)=2r\arcsin(d/(2r))$. A near spatial chord of length at most $d<2r$ and horizontal angular separation at least $\Delta$ gives
$$
 K_{ij}(\beta)\le F_r(d)/\sqrt{1-\epsilon}\qquad(0\le\beta\le\Delta).
 \tag{2}
$$
The short-chord theorem for a set of positive reach bounds the intrinsic length in $X$ by $F_r(d)$. The lower metric comparison bounds the length in $g$ and (1) gives all smaller angular separations. Conversely a chord of length at least $H$ and angular separation at most $\delta$ gives $H\le\sqrt{1+\epsilon}\,K_{ij}(\delta)$. See the [two-latitude theorem and the original short-chord reference](R938-a-near-chord-and-a-distant-meridian-between-two-hard-latitudes-bound-the-common-metric-error.md).

Now take any chain of latitude indices $i=i_0,i_1,\ldots,i_k=j$. For each edge use an independently observed near chord, with upper length $d_a<2r$ and lower angular separation $\Delta_a$. If
$$
 \delta\le \min\!\left(\pi,\sum_a\Delta_a\right),\qquad C=\sum_a F_r(d_a),
$$
then
$$
 H\le\sqrt{\frac{1+\epsilon}{1-\epsilon}}\,C,\qquad
 \epsilon\ge\max\!\left(0,\frac{H^2-C^2}{H^2+C^2}\right)
 \tag{3}
$$
for $H^2+C^2>0$. For $C=0<H$ the observations are inconsistent for every $\epsilon<1$. Choose increments $0\le\beta_a\le\Delta_a$ with $\sum_a\beta_a=\delta$, and use the material point of longitude $\sum_{b\le a}\beta_b$ on each intermediate latitude. Inequality (2) and the triangle inequality give (3). This argument aligns endpoints in the common reference metric. It needs no alignment of the *spatial* near chords across edges. One may use several physical states if the metric comparison holds on each with the same $g$ and each supplies its own whole-sphere reach bound. Separate design attempts do not satisfy that premise by their mere availability.

For a finite certified search, place on each edge an outward upper cost for $F_r(d_a)$ and round its angular capacity down in units of $\pi/m$. Round the far angular demand up in the same units. Shortest paths can be computed on states $(i,b)$ with $0\le b\le m$. Traversing an edge with capacity $l$ leads to $(j,\min(m,b+l))$ at that edge's cost. Any path from $(i,0)$ ending at the desired latitude with sufficient accumulated capacity proves the one-sided upper cost in (3). This works with repeated latitudes and with edges whose distance witnesses were obtained at different material phases. A single path suffices, regardless of search optimality. Cartesian position boxes may be used by decreasing $H$ and increasing $d_a$, and any uncertainty in the horizontal registration must also be included in the angular bounds. No inclusion of a continuous limiting candidate in sampled boxes follows automatically.

A one-latitude example gives a quantitative distinction from meridian-width tests. On the unit sphere parametrize the equator by spatial angle $u+(b/2)\sin(2u)$ for $0<b<1$. Extend this longitude smoothly to the original longitude near each pole using a radial cutoff in $[0,1]$. The physical surface still has reach one. Two pairs on the equator with the same material separation $\delta$ centered at $0$ and $\pi/2$ subtend the spatial angles $\delta+b\sin\delta$ and $\delta-b\sin\delta$. For small $\delta>0$, (3) with one edge therefore uses $H=2\sin((\delta+b\sin\delta)/2)$ and $C=\delta-b\sin\delta$. Passing to zero gives $\epsilon\ge 2b/(1+b^2)$ for any invariant reference metric in these prescribed labels. The same lower bound follows by comparing the two squared angular speeds $(1+b)^2,(1-b)^2$ at the equator. Here finite position chords also yield strictly positive bounds without estimating either speed from derivatives.
