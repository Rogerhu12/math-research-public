# The bending near the long diameter of a rolled flat disk is limited

Use reach units and suppose a connected closed $C^2$ embedded surface of reach at least one and diameter at most ten contains
$$
 P(x,y)=(\Gamma(x),y),\qquad x^2+y^2\le l^2,\qquad l=3.99 ,
$$
where $\Gamma$ is a unit speed plane curve with curvature $k$ in the convention $dN$ for the outer normal. If its polar metric continues as $dt^2+j(t)^2d\theta^2$ outward with the same angle and meridians through $T=.10$, then
$$
 C_0=\frac1{.20}\int_{-.10}^{.10} k(l\sin u)\cos^2u\,du<.49 .
$$

Use the [frame identities and inner centers](./R940-the-near-saturated-off-axis-spindle-cannot-even-continue-three-tenths-of-a-reach-as-an-exact-radial-collar.md). Here $j(0)=l$, $q(0)=1$, $0<q\le1.42$, $l\le j\le4.112$ by $j\le W(t)=l\cosh t+\sinh t$ and $|q-1|\le\int_0^t W$. On any sector of half-width $h$ the averaged identity $(j\bar c)'=q\bar a+[m]/(2h)$ implies
$$
 |j\bar c-l\bar c(0)|\le (1.42+1/h)t.
$$
At the entrance $c=k(l\cos\theta)\sin^2\theta$. On the sector of half-width $.4$ at zero its initial average is at most $.16/3$. Whenever the circle is positive definite, $\gamma=K\le c$ everywhere, so $\gamma\le.054+.983t$ at all times.

Suppose $C_0\ge.49$. On each sector of half-width $.10$ about $\pi/2$ and $3\pi/2$, $\bar c\ge.970 C_0-2.863t$. Let $e$ point along the straight axis toward that sector. At the entrance $Y=V\cdot e=\cos u$, $|X|=|U\cdot e|=|\sin u|$, $N\cdot e=0$, with $u$ measured from the sector center. Hence $Y\ge\cos(.20)>.98$ and $\overline{|X|}\le.05+t^2/2\le.055$ by $U_t=-mN$ and $|N_t|\le1$. Both mean center heights then satisfy
$$
 \frac d{dt}\overline{(P-N)\cdot e}=\overline{Y(1-a)-mX}
 \ge.98(.970 C_0-.054-3.846t)-.055 .
$$
Its integral through $.10$ exceeds $.0168$ and initially the mean is $3.99\sin(.1)/.1>3.9833$. Both mean heights would exceed four, contradicting the inner-center bound.

For example if $k\ge0$ with $k=1/1.005$ from $|x|=.0011$ through $.40$, an open central plane of half-width $.001$ is allowed. Only $|u|<.00028$ can be lost from this curvature plateau in the test. The true average exceeds $(1-.00028/.10)\cos^2(.10)/1.005>.98$. This excludes that placement for the prescribed normal sign. Shortening the disk changes the available diameter and the bound must then be recomputed.
