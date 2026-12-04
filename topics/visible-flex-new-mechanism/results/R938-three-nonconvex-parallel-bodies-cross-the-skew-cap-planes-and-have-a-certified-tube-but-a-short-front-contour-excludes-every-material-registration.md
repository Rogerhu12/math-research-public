# Three plane-crossing spheres have a certified normal tube and a front contour too short for the marked metric

**Proved.** The three closed surfaces below contain the two specified skew circular polar patches, cross both polar tangent planes, have diameter at most $4.636$ and reach at least $.47$. Each is incompatible with the required rotational metric at relative tolerance $10^{-6}$ under every registration of its interior that retains the two hard half-turns. The construction and obstruction concern full surfaces.

Use $H=1.435$, $a=1.003$, $b=1.006$, $C_\pm=(0,0,\pm H)$ and $n_\pm=(1,0,\pm1)/\sqrt2$ as in the [hard lens theorem](R938-a-thick-completion-of-the-two-skew-circular-caps-must-miss-a-whole-lens-and-cross-a-polar-support-plane.md). Put $\rho=.47$, $Q_i=C_i-\rho n_i$, $O=(-.95,0,0)$, $R=1.848$, and $k\in\{.39,.415,.445\}$. Let $\psi$ vanish with its first derivative on $t\le0$, and let $\psi''$ rise monotonically from zero to one on $0\le t\le.025$ using the polynomial $35w^4-84w^5+70w^6-20w^7$, $w=t/.025$. Take $\psi''=1$ above that interval. Thus $0\le\psi'\le t_+$ and $\psi\ge(t-.025)_+^2/2$.

Let $q_i=|(I-n_in_i^T)(Y-Q_i)|$ and use
$$
 F_i=n_i\cdot(Y-Q_i)-k\psi(q_i-b),\qquad F_0=(|Y-O|^2-R^2)/(2R).
$$
Use the compact convex smooth maximum $M_\eta$ given by the integrated symmetric Beta$(5,5)$ density on $[-\eta,\eta]$, exact for separated arguments, and set
$$
 F=M_{.002}(F_0,M_{.024}(F_+,F_-)),\qquad K=\{F\le0\},\qquad S=\partial(K+\rho\overline B).
$$
All counts below also apply at the ends of smooth transitions by continuity. For a contributing entry of a binary smooth maximum its value is within $\eta$ of that maximum. Indeed, while the arguments are within $\eta$, the difference from the smaller one is monotone in their difference and equals $\eta$ at separation $\eta$.

## The whole spatial surface and both normal signs

Every zero of $F$ belongs to $|Y-O|\le R$. A contributing polar term there has $F_i\ge-.026$. The operator Hessian of $\psi(q_i-b)$ lies in $[0,I]$: its two tangential-plane eigenvalues are $\psi''$ and $\psi'/q_i$, and its normal eigenvalue is zero. Smoothing adds positive semidefinite squares, giving $D^2 F\ge-k I$ throughout space. The following lower gradient estimate is needed only on the zero level.

If both plane terms contribute there, $x>H-\sqrt2(\rho+.026)>.733$ and $x\le.898$, $|y|<.765$. Both $q_i\le R+|H-.95|/\sqrt2<2.192$. By reflection and the projection of $e_z$ into a polar plane, $|q_+-q_-|\le\sqrt2|z|$. Thus
$$
 .024\ge|F_+-F_-|\ge\sqrt2|z|[1-.445(2.192-b)],
$$
and $|z|<.037$. The exact formula $q_\pm^2=(x+H\mp z)^2/2+y^2$ now gives $q_i<1.846$. Each plane gradient has horizontal $x$ component at least $(1-.445(1.846-b))/\sqrt2>.442$. The spherical gradient's $x$ component is greater than $.90$ here. Their convex combination has norm greater than $.442$. If only one plane term contributes, its gradient projected on $n_i$ is exactly one, and any contributing sphere gradient has
$$
 n_i\cdot(Y-O)/R\ge[(H+.95)/\sqrt2-\rho-.026]/R>.64 .
$$
If just the sphere contributes its gradient has norm one. These bounds prove $|\nabla F|>.442$ at every boundary point.

Every ray from $O$ meets the level just once. The active plane satisfies
$$
 \nabla F_i\cdot(Y-O)\ge(H+.95)/\sqrt2-\rho-.026
 -k\big[(q_i-b)_+(q_i+.344)-(q_i-b-.025)_+^2/2\big]>.14
$$
by $q_i<2.192$ and the fixed point's projected distance to $Q_i$ being less than $.344$. A contributing sphere term has $F_0\ge-.002$ and strictly positive radial derivative on the level. Finally $F(O)<0$ and $F>0$ outside the closed radius-$R$ ball. Transversality proves the stated single crossing and smooth spherical topology.

At a core boundary point $Y$ the semiconvex Taylor inequality, applied to each $Z\in K$, gives
$$
 N(Y)\cdot(Z-Y)\le k|Z-Y|^2/(2|\nabla F(Y)|).
$$
It proves the exterior rolling-ball inequality at every radius less than $.442/.445>.993$, hence exterior normal rays of such lengths have unique nearest points. The core outward curvatures are bounded below by $-.445/.442$, so its radius-$\rho$ parallel is regular. For its boundary $S$ the core itself provides the center of the inward tangent ball of radius $\rho$. The same core point's exterior tangent ball of radius $2\rho<.993$ yields the radius-$\rho$ outer tangent ball of $K+\rho\overline B$ by shrinking its radius by $\rho$. Thus $S$ has reach at least $\rho$ for both signs, across every material pair. Its diameter is at most $2(R+\rho)=4.636<10\rho$.

For the radius-$b$ core disk about $Q_i$, its maximum squared distance to $O$ is $(.95-\rho/\sqrt2)^2+(H-\rho/\sqrt2)^2+b^2+\sqrt2 b(H-.95)<3.31$. The opposite polar term there is less than $-2H/\sqrt2+\rho+b<-.55$. Its own term is exactly the face plane, so the entire radius-$a$ disk sits in an open planar patch of $S$. On the positive $x$ axis the point $Y=(.82,0,0)$ has $F(Y)<0$: $q_i=(.82+H)/\sqrt2>1.594$ and $F_i<-.026$ using $k\ge.39$ and the lower bound for $\psi$. The true front point on $S$ therefore has $x>.82+\rho=1.29$. Its inward radius-$\rho$ ball contains points whose $x\pm z$ exceed $.82+\sqrt2\rho>H$. Thus each of the two originally supporting tangent planes is genuinely crossed.

## Why this physical repair still cannot realize the metric

Write $x_a=a/\sqrt2$, $z_a=H-x_a$. The upper and lower near marks are $A_\pm=(x_a,0,\pm z_a)$. Their half-turned images have chord $2(H+x_a)>4.28$. In the symmetry plane $y=0$ there is a short actual contour connecting $A_+$ to $A_-$. Here are the signs needed to estimate its entire length.

The upper front core starts at $x=(a-\rho)/\sqrt2$, $z=H-(a+\rho)/\sqrt2$ and proceeds to $z=0$. Throughout the containing rectangle with $x$ between that initial value and $.898$, $z$ between zero and its initial value, both $x+H\mp z$ are positive. At any relevant level point $F_x>0$: the polar $x$ derivatives are at least $(1-.445(2.192-b))/\sqrt2$ and the spherical one is positive. Put $t_\pm=(x+H\mp z)/\sqrt2-b$. Then $F_+-F_-\ge\sqrt2 z$ and, with $c$ the upper term's weight, the inner smooth maximum has $z$ derivative at least
$$
 (2c-1)/\sqrt2-(1-c)kz ,
$$
since $0\le\psi'(t_-)-\psi'(t_+)\le\sqrt2 z$. In its transition $2c-1\ge (F_+-F_-)/.024$ because the symmetric density decreases away from zero; beyond the transition the upper term alone has strictly positive $z$ derivative. The sphere derivative is nonnegative. This proves $F_z\ge0$ and the unique front branch runs monotonically rightwards as its height decreases, all the way to $z=0$. Continuation cannot leave through the left side by these signs or the right side beyond the containing ball.

The true parallel contour has the very same normal; by reflection its tangent lies in $y=0$, and parallel displacement multiplies its signed tangent along that principal direction by the positive factor $1+\rho k_{\rm core}$. The upper contour therefore still increases in $x$ and decreases in $z$. The frontmost possible coordinate is $-.95+R+\rho=1.368$. Its upper arclength is bounded by the sum of its horizontal and vertical variations. With the reflected lower contour this gives
$$
 d_S(A_+,A_-)\le 2(1.368-x_a+z_a)<2.78 .
$$
No reference metric with one-part-per-million relative Gram error can multiply this length by the factor required by the far chord under the material half-turn. This rules out all three spatial surfaces themselves, even though their complete finite surface grids clear the earlier forbidden two-ball lens. For any mirror-registered carrier with such a monotone front contour, the same proof gives a necessary front extent $x_{\rm front}\ge x_a-z_a+(H+x_a)\sqrt{(1-10^{-6})/(1+10^{-6})}>2.127$. A nonmonotone contour can instead pay the required actual arclength by additional excursions.

The [official measurements](../notes/2026-12-04-47406320598-three-polar-plane-crossing-spheres-clear-the-two-circle-lens-on-both-grids-but-have-a-short-front.md) distinguish sampled distance margins from the all-point spatial and intrinsic statements above.
