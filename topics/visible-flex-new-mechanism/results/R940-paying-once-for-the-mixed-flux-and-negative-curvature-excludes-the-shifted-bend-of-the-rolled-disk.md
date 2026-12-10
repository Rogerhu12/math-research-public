# The mixed flux of a rolled disk and its negative Gaussian curvature have a common constraint

Use the setting of the [rolled Euclidean disk](./R940-a-long-sector-average-test-at-the-first-tenth-of-a-tube-radius-for-a-rolled-flat-clock-disk.md) in units of reach one. Let $D$ be an upper bound for the diameter, $l$ the disk radius, $k$ the signed directrix curvature for the outer normal in the convention $dN$. Assume a $C^2$ closed embedded continuation with the exact metric $dt^2+j(t)^2d\theta^2$ on $0\le t\le T$, $j(0)=l$, $j'(0)=1$. Fix long and short sector half-widths $h,b\in(0,\pi/2)$. Put
$$
 C_0=\frac{1}{2h}\int_{-h}^h k(l\sin u)\cos^2u\,du,\qquad
 W(t)=l\cosh t+\sinh t,\quad Q=W'(T),\quad
 w=l\left(\frac{\sinh T}T-1\right)+\frac{\cosh T-1}T .
$$
Define
$$
 Y=\cos(h+T),\quad Z=\sin h+T^2/2,\quad v=\frac{Y}{1+QT/l},\quad
 p=\frac{l C_0-T/(4h)}{W(T)}-\frac{b^2}3-\frac{w+T/(4b)}l .
$$
Suppose $h+T<\pi/2$, $Q\le2$, $l C_0\ge T/(2h)$ and
$$
 v\left(1-\frac T{2hl}-\frac T{2bl}\right)\ge Z/2 .
$$
Then necessarily
$$
 \boxed{\quad D/2-1-l\,\frac{\sin h}{h}\ \ge\ T\left(vp-h/4-T^2/12\right) .\quad}
$$
One may replace $b^2/3$ by the positive part of the true initial average of $c$ on any short sector of half-width $b$.

## Integral estimate

Use the [meridian frame and integrated Codazzi equations](./R940-the-near-saturated-off-axis-spindle-cannot-even-continue-three-tenths-of-a-reach-as-an-exact-radial-collar.md), in particular
$$
 2|m|\le1+E,\qquad 1-a\ge c-\gamma+E
$$
with $E=\max(0,-K)$ and $\gamma=K$ on positive definite circles and zero otherwise. Since $j''=-Kj$, variation of constants gives $j\le W$ and $q=j'\le W'$. Hence $q\ge1-\int_0^t W=2-W'(t)\ge0$ and $j\ge l$. Let $B(t)=\int_0^t E(s)\,ds$. On a short sector use $(j\bar c)'=q\bar a+[m]/(2b)$ with $[m]$ the difference at its two ends. Its initial average is at most $b^2/3$ since $c(0,\theta)=k(l\cos\theta)\sin^2\theta$ at the positive short end. When $\gamma>0$ each $c\ge K$, so at all times
$$
 \gamma(t)\le b^2/3+\frac{W(t)-l+(t+B(t))/(2b)}{l}.
$$
For either long sector define $A(t)=\int_0^t\overline{1-a}(s)\,ds$, which is nondecreasing. In its integrated equation retain $q\bar a=q-q\overline{1-a}$. This gives
$$
 j\bar c\ge l C_0-t/(2h)-Q A(t)-B(t)/(2h),
 \qquad
 \bar c\ge\frac{l C_0-t/(2h)}{W(T)}-\frac{Q A(t)+B(t)/(2h)}{l}.
$$
Here the first numerator in the lower bound for $\bar c$ is nonnegative. Integrating $\overline{1-a}\ge\bar c-\gamma+E$ and using monotonicity of $A,B$ yields
$$
 (1+QT/l)A(T)\ge Tp +\left(1-\frac T{2hl}-\frac T{2bl}\right)B(T).
$$
For the signed axial unit vector $e$ toward the end in question, $V\cdot e\ge Y$ by unit turn rate. Also $|U\cdot e|\le|\sin u|+t^2/2$ with $u$ measured from that end, by $U_t=-mN$ and $|N\cdot e|\le t$. Hence
$$
 \frac{d}{dt}\overline{(P-N)\cdot e}
 \ge Y A'(t)-h/4-t^2/4-ZE(t)/2.
$$
The coefficient assumption makes the total contribution of $B(T)$ nonnegative on integration. Initially the signed height of the mean center is $l\sin h/h$. The two mean centers are at distance at most $D-2$ since every two inner unit-ball centers are. Adding the estimates proves the claim.

## Consequence for an actual displaced bend

Take $l=3.97$, $D=10$, $h=.19$, $T=.23$, $b=.32$. If $k\ge0$ everywhere and $k\ge.994$ for $.24814\le |x|\le.99$, then $C_0>.640$. Indeed $.063\le |u|\le.19$ lies in this plateau range after applying $l\sin u$, and $.994\cos^2(.19)(.19-.063)/.19>.640$. Such a plateau includes the 32-cell asymmetric disk with its central two flat cells, at least the next three cells on each side at $.99401$, and jumps smoothed within $10^{-5}$ of each end, since $l/16=.248125$ and $4l/16=.9925$. Its different outer bends play no role.

Here $1.947<Q<1.948$, $4.307<W(T)<4.308$, $w<.151$, $Y>.913$, $Z<.216$ and $v>.820$. The coefficient test holds with left side above $.61$. At $C_0=.640$ the right side of the boxed inequality exceeds $.063$ while its left side is below $.054$. All these enclosures follow for example by summing the Taylor series through degree ten with error bounded by $2(.42)^{11}/11!$ for the displayed trigonometric and hyperbolic arguments. Thus no such radial continuation exists even with a freely varying sign of curvature. This excludes neither a nonradial shared metric on the exterior nor a continuation solely specified by small relative Gram error.

Nor can one use the identical geometric directrix with opposite outer normal in this example. In axes with the initial tangent horizontal, denote by $\theta$ the turning angle with $\theta(0)=0$ for the specified nonnegative curvature. At $x=\pm.9$ we have $\pm\theta(\pm.9)\in[.647,.9]$ and the corresponding horizontal displacements have signed sizes at least $\sin(.9)$ since $|\theta(x)|\le|x|$. If the normal is reversed, the two inner centers at $(\pm.9,\pm\sqrt{l^2-.9^2})$ have horizontal difference at least $2(\sin(.9)+\sin(.647))$. Their axial difference is $2\sqrt{l^2-.9^2}$. Their separation therefore exceeds eight, which again is impossible.
