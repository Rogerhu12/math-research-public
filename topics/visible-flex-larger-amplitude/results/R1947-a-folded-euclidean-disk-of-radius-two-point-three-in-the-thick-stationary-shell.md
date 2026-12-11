# A folded Euclidean polar disk inside the thick stationary four-turn sphere

**Status.** Proved. On the stationary four-turn input one can retain a true Euclidean material disk through radius $2.30$, with an ordinary central flat receiver collar and genuinely nonplanar outer latitude circles. The full reference closure still has initial diameter below $9.84$, reach above $.998$, material discrepancy above $2.07$, and genuine image change. Its moving metric is exact on the two retained polar annuli and the belt. The chord comparison below rules out extending that metric across the remaining shoulders if the entire folded disk, or even the stated $1.25$ prefix, is retained at this low height. It is a geometric construction and a quantitative limit on that construction.

Use the constants, actual inclination $k=15/17$, $h=8/17$, width $w=1.04$, extended width $w_*=1.043$ and continuous hard belt of [the stationary reference](R1931-a-fixed-four-turn-belt-with-a-macroscopic-quarter-material-slide.md). Its complete inward unit centers have radius below $3.92$. Their four panel supporting half-spaces have common constant
$$
 d_h=h(d/2-cS)+\sqrt2 c m_0,qquad
 L=h(S/\sqrt2+1.044)+m_0 .
$$
The two high ones are $h|y|+kz\le d_h$; the other two are $h|x|-kz\le d_h$. The signed quarter-turn symmetry is $J(x,y,z)=(-y,x,-z)$. The open upper belt has true world radii greater than $2.38$: on every panel use $A-kw_*>2.38$, and on every turn the horizontal $p$ projection is at least $(b+A)/\sqrt2>3.3$ in its own frame. The turn variable $v=(\pm k)u+Y/c$ shows that the highest core center satisfies
$$
 z\le ch kS+h w_*+\sqrt2 s m_0 < .877 .
$$
Here $s=15/\sqrt{514}$ is the signed-frame constant in absolute value. The planar center segments satisfy the same estimate by their endpoints. All simple bounds below follow from $1.23<S<1.233$, $.749<c<.751$, $.661<s<.663$, $0\le m_0\le.0001$, and $1.4142<\sqrt2<1.4143$.

## An explicit extruded face of the convex core

Let
$$
 T_0(y)=\min\{L,(d_h-h|y|)/k\},qquad a=(d_h-kL)/h.
$$
Then $.897<L<.904$, $1.003<d_h<1.009$, and $.40<a<.50$. Convolve $T_0$ in the real $y$ line with an even, nonnegative, smooth unit-mass kernel supported on $[-.008,.008]$, obtaining $T$. For example use a constant times $\exp[-1/(1-(t/.008)^2)]$ on that interval. Its concavity gives $T\le T_0$, and $T$ equals $T_0$ off the two transition intervals about $\pm a$. There $T\ge L-2(h/k).008>.888$. Thus the complete old core lies in the hypograph of $T$: off the transitions this follows from its vertical bound and the high panel constraints, and on the transitions from $.877<.888$.

Add to the core every point
$$
 (x,y,T(y)),\qquad |x|\le2.35,\quad |y|\le1.75,
$$
and its signed quarter-turn copy, then take the convex hull. The support bounds are also preserved by $J^2$. Everywhere on the new upper patch, $T>.20$, since $(1.003-.471\cdot1.75)/.883>.20$. The old high panel supports hold by construction; the low panel function is at most $.471\cdot2.35-.882\cdot.20<.932$. On every turn the new absolute $p$ projection is at most $4.10/\sqrt2<2.90$, strictly below $P_0=P-\cos B\ge (d-2cS)/\sqrt2>3.01$. The original two-panel proof therefore preserves *every* hard normal support: if $(v,b_D)$ are a new point's $p,D$ components, the neighboring inequalities are $(v-P_0)\cos B+(|b_D|-m_0)\sin B\le0$. Together with $v\le P_0$ they give the same inequality at all intermediate absolute normal angles. Each endpoint center already satisfies the actual smooth turn's support there. This argument applies to the lower patch by symmetry. Every added core point has norm below $\sqrt{2.35^2+1.75^2+.904^2}<3.92$.

Every tangent support plane to the new roof with normal $(0,\pm\sin\theta,\cos\theta)$, $0\le\theta\le\alpha=\arctan(h/k)$, supports the entire enlarged core. Concavity and the hypograph comparison cover the original core and the upper addition. For the lower one, compare to the upper flat point at $y=\pm.39$, $z=L$ (the estimates above give $a-.008>.39$). The difference of the two projections is at most
$$
 (2.35-.39)\sin\theta-(.20+L)\cos\theta<0
$$
because $\tan\theta\le h/k=8/15$ and $1.96(8/15)<1.097$. These distinct supporting planes also show that the two added extrusions really occur on the two sides of the same convex body.

At signed distance one the upper face, with its unit normal, therefore contains the exact smooth cylinder
$$
 (x,Y(y),Z(y))=
 \left(x,y-\frac{T'}{\sqrt{1+(T')^2}},\
             T+\frac1{\sqrt{1+(T')^2}}\right).
$$
Its signed meridian arclength from the center is
$$
 v(y)=\int_0^y\sqrt{1+T'(t)^2}\,dt-\arctan T'(y).
$$
It is strictly increasing. In $(x,v)$ its metric is exactly $dx^2+dv^2$, and $|Y(v)|\le|v|$. Its absolute meridian curvature is $\theta'/[\sqrt{1+(T')^2}+\theta']<1$, with $\theta(y)=-\arctan T'(y)$ on $y\ge0$. The other principal curvature is zero. The whole Euclidean disk $x^2+v^2\le2.30^2$ occurs strictly inside this patch: $|x|<2.35$ and
$$
 v(1.75)\ge1.75+\alpha+(17/15-1)(1.75-.50-.008)>2.39 ,
$$
where $\alpha>.48$. The central material radius $.24$ has an open planar collar. The latitudes outside the bend have genuinely nonplanar members. For instance, the circle of radius $1.25$ contains an open horizontal arc near its $x$ axis and points on the strictly lower tilted plane near its $v$ axis. The scalar second form turns on smoothly with compact angular sectors of flatness, so the nonconstant form need not have any finite angular Fourier expansion.

Add the unit ball to the enlarged convex core. Its relative smooth approximation as in the stationary reference fixes open neighborhoods of the actual belt and the entire disk of radius $2.30$ (and its reflected mate), since each now lies strictly inside a smooth piece of the true parallel surface. These protected sets are separated: the disk horizontal radius is at most $2.30$, while the belt has horizontal radius $>2.38$. The core radius bound leaves the same initial whole diameter $<9.84$; the convex distance smoothing and the arbitrarily small relative corrections give reach $>.998$. Apply the same material angle slide and compensating ambient rotation as in the stationary reference. On these additional polar annuli the material metric is $dr^2+r^2dq^2$. The small distinguishable fixed receivers may still be placed strictly inside radius $.24$. The original six marks and the image separation proof then give the same macroscopic comparisons on the actual closed shell.

## Where a cross-time chord prevents completion

Take the upper high panel mark at $X=0,Y=w$ and the polar mark at $x=0,v=-1.25$. Their initial points lie in the very same high tilted supporting plane. Indeed $v(y)=1.25$ has $y\ge k(1.25-\alpha)>.66$ (use $\alpha<.50$), beyond the roof transition at $.508$. The horizontal radius of that polar mark is $y+h>1.13$ and is at most $1.25$. The high belt mark has horizontal radius $a_h=A-kw$, with $2.38<a_h<2.45$. Their initial spatial separation along the plane is thus $d_0=(a_h-y-h)/k<1.50$.

At the quarter slide, undo the common ambient rotation. The belt mark moves to the low panel of radius $A+kw>4.2$ and the disk mark to its developed $x$ axis, of radius $1.25$ and height $H=1+L$. Their terminal chord exceeds $4.2-1.25=2.95$. Any proposed closed completion has $D_0\ge2(A+kw)>8.4$ from the two opposite initial low rim marks. If its initial reach is at least $r=D_0/10$, then $d_0<2r$. The reach chord comparison gives the initial intrinsic distance at most $2r\arcsin(d_0/2r)\le \pi d_0/2<2.36$. A common material metric would preserve that intrinsic distance to the terminal state, where it is at least the terminal chord. This contradiction depends on the actual low polar height, the protected large polar prefix and the common quarter-slide material action. It does not exclude a smaller protected prefix or a new elevated polar body.
