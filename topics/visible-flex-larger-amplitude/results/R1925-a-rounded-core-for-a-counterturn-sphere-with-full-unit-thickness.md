# R1925 A rounded core for a counterturn sphere with full unit thickness

Use the circular limit of R1905, changing the onset of the counterturn on a short interval to retain the whole ruling segment. The next regularity problem is to smooth the sharp changes of curvature while keeping genuine common material coordinates. The full first form on the free faces is still open.

Let $d=5.09,\ Q=.67,\ w=1.004/Q,\ L=6.14$. There is a continuous family of closed embedded $C^{1,1}$ spheres with reach at least one and initial diameter below 9.97339 in this limit. It contains the flat belt, positive-width Cartesian extrusions of all eight meridians, both polar crossings, and their specified motion. Every horizontal slice of the solid is invariant under contraction of either horizontal coordinate towards zero. We use a core of interior unit centres and its unit parallel body. The local tests below also address all normal cones where different parts of the core meet.

## Data for the core

Use the R1905 notation with $q=|k|,\ h=\sqrt{1-q^2},\ c=(1+q^2)^{-1/2}$ and now with $S=\tfrac12\arccos(-q^2)$, $e=0$. These are actual circular turns. Work in the upper long and short horizontal coordinates $x,y$ respectively. Reflect to the other quadrants, exchange the two horizontal axes for negative k and use $J(x,y,z)=(-y,x,-z)$ for the lower construction. Set
$$
\begin{gathered}
 a_0=d/2-cS,\quad C_s=h(w-qcS),\quad C=h(w+qcS),\\
 A=a_0+qC/h,\quad B=a_0-qC/h,\quad
 p=a_0+qC_s/h,\qquad Y=a_0-qC_s/h,\\
 O=Y+2h,\quad Z=C_s+2q,\quad
 a=\arccos(-q),\quad m=.006+.414(1-(q/Q)^2),\\
 b_l=L-a-m,\quad H=C+\sqrt{b_l^2-(A-m)^2},\qquad
 \ell=(A-m)/(H-C).
\end{gathered}
$$
For the short arm let $\delta_0=.72\sin^2(\pi q/Q)$. Put $\delta=\max(\delta_0,q)$ through $q=.12$ and $\delta=\delta_0$ above. These rules agree in a neighborhood of .12. Take the positive-length solution as in R1905, using
$$
\begin{split}
 v&=\min(T,a)-\delta,\\
 X&=O-2\sin v,\qquad V=Z+2\cos v,\\
 b&=(L-\pi-a+2v-X)/(1+\cos T),\quad
 M=X+b\cos T,\quad H=V+b\sin T .
\end{split}
$$
The same derivative argument as in R1905 proves uniqueness and continuity. The new enclosures below check the brackets on these data directly.

In the central slab $|z|\le C_s$ use the full rectangles
$$
 |x|\le a_0+qz/h,\qquad |y|\le a_0-qz/h .
$$
In the upper first quadrant take $C_s\le z\le H$ and begin with
$$
\begin{split}
 0\le x\le x_0(z)&=\min(a_0+qz/h,\ A-\ell(z-C)),\\
 0\le y\le y_0(z)&=
 \begin{cases}
 O-\sqrt{4-(z-Z)^2},& C_s\le z\le V,\\
 X+(z-V)\cot T,& V\le z\le H .
 \end{cases}
\end{split}                                                     \tag{1}
$$
These are precisely the two axial **interior centre** profiles. The downward corner in the second equation is allowed since $T\ge v$. At zero inclination $V=C_s=C$ and the two linear upper profiles coincide.

## Cutting the corner

Set
$$
 u=h(z-C_s)-q(y-Y),\quad r=h(y-Y)+q(z-C_s).
$$
The high plane is $r=0$. In the plane of the exterior centres at $r=2$ the two distinguished lines have equations $u=0$ and $c(p+qu-x)=0$. They meet at a corner. We use the circular rounding tangent to both, of radius
$$
 R=\min(2.01,(p-.02)/(1/c-q)),\qquad
 x_*=p-(1/c-q)R ,
$$
centred at $(x_*,R)$ in the $(x,u)$ plane. Equivalently use all the linear tests
$$
 d_\beta=R+(x_*-x)\sin\beta+(u-R)\cos\beta,\quad
 0\le\beta\le\arccos(qc),\qquad D=\min_\beta d_\beta .
$$
The two endpoints of this angular interval give the original line equations. In (1) impose the additional condition
$$
 r\le0\quad\text{or}\quad D\ge0,\quad D^2+(2-r)^2\ge4.          \tag{2}
$$
Use the second and third inequalities together in the second alternative. The resulting closed solid, including its copies and central slab, is denoted by K.

The body can be described by a single y ceiling over each of the specified $(x,z)$ positions. Here and below the following bounds are checked by the enclosure at the end. Put
$$
 \bar Y=\max(Y,X,M),\quad z_*=C+(A-x_*)/\ell,\quad
 r_*=h(\bar Y-Y)+q(\min(H,z_*)-C_s),\quad
 r_{\rm all}=h(\bar Y-Y)+q(H-C_s).
$$
We have $x_*>0$, $Y,X,M>.005$, $m>0$, $B>0$, $C_s>0$ and $H>V$. The coordinate u is nonnegative throughout (1). At the short arc it equals $2\sin(a-\alpha)$ for inclination $\alpha\in[v,a]$, and it is affine on the straight with last value $2\sin(a-v)+b\cos(a-T)>0$. Decreasing y can only increase u.

* At $x\le x_*$, one has $D=u$ for $u\le R$ and $D\ge R$ otherwise. The axial circle inequality
$u^2+(2-r)^2\ge4$ holds throughout (1). On the straight this follows from the nonnegative outward change of squared distance from $(O,Z)$, and decreasing y preserves it since $\bar Y<O$. In the case $R\le2$ the certificate gives $r_{\rm all}<2$ and $R^2>(r_{\rm all})_+(4-(r_{\rm all})_+)$. Hence no shortening occurs in this entire strip.
* At $x>x_*$ one has $z<z_*$ and $r\le r_*<2$. For $r>0$ condition (2) is $D\ge\sqrt{r(4-r)}$. The left side is nonincreasing in y and x. The right side increases strictly in y. At $y=.005$ feasibility is strict, as checked below. Thus the ceiling is positive and continuous, falling weakly as x grows. At $z=H$ either $H>z_*$ or the upper corner $(m,M,H)$ has strict clearance in (2) or negative r, so the top rectangle remains complete.
* In particular $x=0$ and a full positive width retain $y_0(z)$, and $y=0$ and a full positive width retain $x_0(z)$. For $C_s\le z\le C$ at $x=x_0(z)$ and $r=0$ the terminal angular expression $c(p+qu-x)$ vanishes. The ceiling there is exactly the high plane. In fact at fixed z the entire segment inward in x from that edge on the high plane is in K. This uses the next check. At $z=C_s$ the whole rectangle remains. These descriptions also show continuity in the parameters, including the exchange at zero. At zero the cuts cannot affect the upper profiles since $r=y-Y\le0$ there.

It is essential here that $y_0(z)\ge a_0-qz/h$ up to C. The negative circular arc starts tangent to that line and lies above. If $T\le a$ then the straight has slope at least $-q/h$ too. If $T>a$ then $q<.33$ by $T<1.904$ from the enclosures. On this range $\delta\ge q$. Above .12 use the increasing sine on $[.12,.33]$ and split at .2, giving $\delta_0>.20$ on the first part and $>.33$ on the second. Since $cS<.847$ and $\delta\le.72$,
$
 V-C_s=2[h\sin\delta+q(1-\cos\delta)]\ge2qhcS=C-C_s .
$
Thus the straight cannot interfere. With the old quadratic onset one has $V-C_s=O(q^2)$ while $C-C_s$ is first order and the limiting straight slope is strictly negative. That would remove part of the belt corner in (1). This is why the short initial interval is changed.

The core has ordinary piecewise smooth boundary. For example at an active angular constraint with $r>0$ the minimizing angle is unique whenever $D<R$. For $x>x_*$ the sine coefficient in $d_\beta$ is negative. If $u<R$ its interior minimum is the direction of $(x-x_*,R-u)$ in the sine and cosine coordinates, unless restricted by the endpoint. If $u\ge R$ the minimum is the terminal angle. At $x\le x_*$ any active circle uses the axial endpoint. The possible central tie $D=R$ is inactive by the strict tests above. At $D=0$ the upper graph matches the high plane through first order. At $r=0,D<0$ that plane is locally exact. In all these statements one may use the positive part of D in the lower circular graph for $r<2$. Across the straight and arc joins the ceiling is the minimum of the available branches. The core is invariant under contraction of either horizontal coordinate alone.

## Exterior normals and the local radius

The unit generators of the exterior normal cones at exposed faces are as follows. Normals of planes are normalized in use. Write $e_u=(0,-q,h)$ and $e_r=(0,h,q)$ and
$$
 b_\beta=-\sin\beta\,e_x+\cos\beta\,e_u,\qquad
 t_\beta=\cos\beta\,e_x+\sin\beta\,e_u.
$$
At an active circle take
$$
 N=\tfrac12\big((2-r)e_r-D b_\beta\big).
$$
The additional generators are the two x planes with normals $(h,0,-q)$ and $(1,0,\ell)$, the short straight with normal $(0,\sin T,-\cos T)$, the high plane with normal $e_r$, and the top with normal $e_z$. Reflected and lower faces have the corresponding transformed normals. All their horizontal components have the signs of the coordinates. For the circular part with $x>x_*$ this follows from $2-r>0$ and $D\ge0$, and on the remaining axial arc the y component is $\sin\alpha>0$.

These generators suffice also for any direction from a nearest point of K to an exterior point. Indeed the local domains are intersections of graph inequalities with a common strict inward direction. One can decrease x and y, and at the top decrease z with sufficiently small speed. At axes the transverse constraint is inactive. At an angular minimum the unique active derivative gives the derivative of the envelope. Equivalently the one-sided directional derivatives of the ceiling are the minima of the active smooth derivatives. The strict linearized inequalities give actual interior paths. Polarizing their cone gives precisely the indicated positive hull. At a coincidence of the straight and the axial arc with $T=v$, take the common normal. At the bottom of (1) the axial arc departs tangentially from the high plane. If the arc vanishes, retain the incident plane normals.

For a circular normal at P and a nearby point $P+w$ of K the inequality is
$$
 4N\cdot w \le |w|^2-(t_\beta\cdot w)^2 .                     \tag{3}
$$
Indeed its exterior centre is on the line $r=2,\ d_\beta=0$, and the squared distance to that line is at least four by (2), also for $r\le0$. The axial case uses $\beta=0$. At a high-plane contact with $D=0$ the same inequality holds with $N=e_r$. Planes bounding K locally give instead a zero right hand side.

### Passing through the seams

We prove for each fixed phase the uniform local inequality
$$
 4n\cdot w\le(1+o(1))|w|^2,\qquad w\to0,                       \tag{4}
$$
for $P,P+w\in K$ and unit exterior cone normals n at P. It is important to allow the base point P itself to vary.

First clarify the face estimates for such sequences. If $r=0,D<0$ approaches $D=0$, use a minimizing angle at P. When the other point has positive r, its $d_\beta$ is nonnegative and no larger than the change in this linear expression. Squaring gives (3) with $N=e_r$ also for these sequences. The argument works below $C_s$ on the old high plane too, since $u\le0$ there at $r=0$. A high-plane point limiting to $D<0$ has just the plane estimate. At the joining height V of the short straight, if $v<T$ the straight line locally supports the whole axial graph on both sides since its slope is strictly smaller than the entering one. If $v=T$, include its limiting normal as circular at that join. A straight interior centre at distance s along the straight has its exterior centre $(O,Z)+s T_T$ in the short section. This is at least two from all the earlier circular centres, by $\sin(\alpha-T)\ge0$ for $T\le\alpha\le a$. Decreasing y only increases that distance. Thus in this last case the straight estimate through the join is (3) with $\beta=0$. In every case there is at most one distinct limiting circular normal in the estimates at a given point.

Pass to a subsequence with limiting unit displacement direction w normalized as $\hat w$, and limiting active generators and coefficients in n. These coefficients stay bounded since all the incident generators admit a common strict inward direction, also at a limit. If (4) were violated by a fixed positive margin, every generator with positive limiting coefficient would have to annihilate $\hat w$, by the separate face estimates. Only a circular generator N can incur a positive second-order cost. Normalize its limiting coefficient to one before taking the norm of the sum. For one additional unit plane normal E, orthogonal to $\hat w$, the condition needed is
$$
 1-(t_\beta\cdot\hat w)^2\le \min_{\mu\ge0}|N+\mu E|
        =\sqrt{1-(N\cdot E)_-^2}.                               \tag{5}
$$
Here the subscript minus denotes the negative part in magnitude. When two plane normals besides N have positive limiting coefficients, all three lie in the plane perpendicular to $\hat w$. If the two plane normals are independent, the least norm with both coefficients nonnegative is attained on a boundary of the quadrant. An interior minimum would give zero norm, excluded by the common strict inward direction. Dependent ones reduce to one. The same argument reduces any extra generators to the extreme rays of the plane cone. Thus the one-plane check suffices.

The short straight normal makes a nonnegative dot product with the active circle:
* At the axial join use $\cos(T-v)>0$.
* Off the axial strip, write $2-r=2\cos\lambda,\ D=2\sin\lambda$ at the circular point with $0\le\lambda<\pi/2$. The dot product is
$$
 \cos(a-T)\cos\lambda+\sin(a-T)\sin\lambda\cos\beta .
$$
When $a-T\ge\pi/2$ the enclosure gives $V>z_*$, excluding contact there. When $T>a$ the enclosure gives $1-(r_*)_+/2>\sin(T-a)$, sufficient for positivity. On the remaining range both terms are nonnegative.
* There is no active circular face on the top, by the strict test there and $H>V$. At $x\le x_*$ the straight departs strictly from the circle after V. A plane portion with negative r cannot be a circular face.

For the low x plane $x=a_0+qz/h$ up to height C, any active circle meets it at $r=0$ and the angle at that contact is the terminal $\beta=\arccos(qc)$. Indeed the terminal linear expression is zero. If another were strictly negative this is an open planar portion instead. The direction $t_\beta$ then lies along the edge and is orthogonal to both normals, so the left side of (5) is zero.

For the upper x plane let $P_0=(1,0,\ell)$ and $E=P_0/|P_0|$. For independent normals with $N\cdot E<0$ one has
$$
 1-(t_\beta\cdot\hat w)^2=
 \frac{(t_\beta\cdot P_0)^2}{|P_0|^2-(P_0\cdot N)^2}.
$$
On the axial portion $\beta=0$ this gives exactly the sufficient test
$$
 (1+\ell^2\sin^2 v)^3\ge1+\ell^2,
$$
since the adverse angles lie in $[v,\pi/2)$.

For the remaining angles write
$$
 P=\ell h\cos\beta-\sin\beta,\quad J_0=\ell q,\quad
 E_0=\cos\beta+\ell h\sin\beta .
$$
Then $t_\beta\cdot P_0=E_0$, $|P_0|^2=P^2+J_0^2+E_0^2$ and
$-N\cdot P_0=P\sin\lambda-J_0\cos\lambda$. For this to be positive requires $P>0$. The ratio
$$
 \frac{P\sin\lambda-J_0\cos\lambda}{\sqrt{P^2+J_0^2}}
 \le h\sin\lambda-q\cos\lambda
$$
follows by increasing P to $\ell h$. The enclosure gives an upper bound below $\sqrt{2/3}$ using $\cos\lambda\ge1-(r_*)_+/2$. Put $w_0=(P^2+J_0^2)/|P_0|^2$. Thus
$$
 1-(N\cdot E)^2\ge1-2w_0/3\ge(1-w_0)^{2/3}.
$$
Since $1-w_0=E_0^2/|P_0|^2$, this is (5). All the limiting estimates now give (4).

## From a local radius to the full solid

Suppose some exterior cone normal n at P and another point Q of K give
$$
 \frac{|Q-P|^2}{2n\cdot(Q-P)}<2,\qquad n\cdot(Q-P)>0 .
$$
By (4) the infimum t of these ratios is positive and achieved at distinct points. The cone graph is closed by the active-face descriptions, including the cones at the joins. For any such n the open ball of radius $s\le t$ centred at $P+sn$ avoids K by definition, with P its unique nearest point when $s<t$. In particular a nearest point relative only to a small neighborhood of P is already a global nearest point if the distance is at most t, since a local nearest direction belongs to its exterior cone.

The minimizing ball has at least two feet P,Q. Each is locally isolated among the feet by (4) and $t<2$. If the radii to P and Q are not opposite, move the centre slightly toward their midpoint. Its distances to both points become strictly smaller. The minima on disjoint compact neighborhoods of P,Q are still attained off the artificial boundaries by the original strict local separation there. They would provide two different local feet at distances below t, impossible by the preceding paragraph.

Thus the radii are opposite. The horizontal sign conditions force both radii to be vertical. Indeed if the outward normal at P is n then $Q=P+2tn$ and the normal at Q is $-n$, incompatible with either nonzero horizontal component. Move the centre and both points by multiplying their common horizontal coordinates by a factor slightly below one. The moved points still belong to K by horizontal contraction. The local distances are therefore at most t, giving global feet in both neighborhoods as above. Both distances must equal t and the moved points themselves are feet. Continue down to factor zero by closedness and the same local argument at each endpoint. This would put an exterior ball centre on the vertical axis between two points of K, whereas that entire axial interval is in K. This proves the global exterior radius two.

## The unit parallel boundary

Let $\Omega=K+\overline B_1$ and use its boundary. Each exterior unit cone normal n at P in K gives the boundary point $P+n$, with inner and outer unit balls about P and $P+2n$. Conversely each boundary point has such a representation by nearest projection. The projection is unique at distances below two. The level is $C^{1,1}$, for example by differentiating the squared distance using the unique projection. To see the local Lipschitz bound for the projection, apply
$4n\cdot(Q-P)\le |Q-P|^2$
in both orders for the two feet. For two exterior points at distances at most $s<2$, their difference dotted with the difference of the feet is at least $(1-s/2)$ times the squared distance between the feet. This proves the required local bound and the level has nonzero gradient. The two unit balls at every boundary point imply reach at least one by the tangent-ball inequality.

Horizontal contraction of either coordinate preserves $\Omega$. Every horizontal level strictly between $-H-1$ and $H+1$ has the axis in its interior, and each horizontal ray meets the boundary once. In fact every nonvertical normal on this parallel boundary has positive horizontal radial projection, since the horizontal components of the core point and normal have matching signs. Vertical normals are possible only on the top and bottom, as is seen from the positive horizontal components of all other incident generators. Thus the intermediate portion is a cylinder, capped by the two planar rectangles at heights $\pm(H+1)$ with J interchange. The sections tend to these rectangles by compactness and inclusion of the rectangles at nearby heights from the inner balls. We obtain embedded spheres. Continuity of the core in Hausdorff distance follows from (1)-(2) and the continuous ceilings, including the vanishing initial arc. The unit distance levels then vary continuously with their normals, by uniqueness of the feet and the uniform distance gradient bound.

The prescribed meridians and their Cartesian strips are present by the axial profiles and their fixed positive clearances in the transverse coordinates. To recover the entire belt, the two incident panel centre planes run all the way to their common edge
$$
 (a_0+qz/h,\ a_0-qz/h,\ z),\qquad -C\le z\le C.
$$
Up to $z=C_s$ on the upper half these are the slab faces. Up to C on the remaining part they persist by (1)-(2), including the high panel up to $C_s$ and the low panel up to C. The circular R1777 turns are exactly the positive normal arcs of this edge in the plane perpendicular to its ruling. Their interior centres range over the displayed segment by the ruling formula. At the upper mouth the long straight panel ends at $z=C$ and the short one at $z=C_s$ in centre coordinates. The width endpoint uses the genuine material coordinates $X\bmod 4d,Y_{\rm belt}=\pm w$. The meridian lengths from these mouths to the poles are the common L. At the flat polar overlaps the ordinary Cartesian coordinates agree, exactly as in R1905.

## Initial diameter

At $q=Q$, $M>Y,X$. For $C_s\le z\le C$ the core fits in horizontal boxes of semiaxes $(A,M)$, and from C to H in the linear interpolation to $(m,M)$ by the x clip. The central slab is covered by the convex hull of the two end rectangles there. It therefore suffices to bound the diameter of the boxes given by the triples
$$
 (A,M,C),\quad (m,M,H),\quad (A,M,C_s),\quad (p,Y,C_s)
$$
and their lower J copies. For any two triples $(x,y,z),(u,v,w)$ test $(x+u)^2+(y+v)^2+(z-w)^2$. The upper diameter bound is $7.9733829163562$. Adding two proves the stated estimate on the entire boundary.

## Numerical exploration and outward checks

For $y=.005$, $r<0$ up to height C. Above C only $x\ge x_*$ needs a test. At the largest allowed x use the lower bound
$$
 D\ge R-\sqrt{(x-x_*)_+^2+(R-u)_+^2}.
$$
When $x\ge x_*$ and $q(x-x_*)+u-R\ge0$ one can use the exact terminal value $c(p+qu-x)$ instead. This follows from the angular minimization above. The side test divides $[C,\min(H,z_*)]$ into sixteen intervals if nonempty. At the upper corner take the same bound with $x=m$, $u=2\sin(a-v)+b\cos(a-T)$ and $y=M$. In both tests require a strictly negative r or a positive D with $D^2>r(4-r)$. The alternative $H>z_*$ also suffices on top.

The interval arithmetic has outward integer endpoints at scale $10^{13}$ as in R1905. The angle estimates use alternating Taylor enclosures with an extra unit on either side, checking each proposed inverse cosine bracket by direct values. The floating-point solve only proposes candidate brackets for T. Monotonicity and the two outward residual signs check each returned bracket. The recorded runs have the following roles. The first three used the original onset. Of those results only the inclination ranges where that law agrees with the specified law are used in the proof.

1. Run 48774294642, job 149946052700, artifact 16518012012 tested 68 phases for each of four rounding choices, with upper radii 2.01, 2.36, 2.85 and 9, further cut by the $x_*$ allowance. All four returned. Maximum sampled opposite centre deficits were .000437, .000471, .000546 and .000588 rounded up. This exploratory routine included a small-r replacement of the computed normal by a panel normal and did not verify the full ruling segment. Its sampled verdicts are not proof criteria. The 66,907-byte ZIP SHA256 is 7e513a09d0a842fd5277e53a11166ee95ae7a86392d7a96f6ac41bd7c650a7ac and corners.json SHA256 is 0584e980d56de150f43988af5dad440cb31690dc705caa37afd600520b164a1e.
2. Run 48776240428, job 149952728917, artifact 16518951452, returned 1,790 interval boxes and zero missing. Its first nine checks in the log all passed. These include $x_*>.019$, $\min(Y,X,M)>.418$, $B>.315$, $2-r_*>.0604$, and the two x-edge curvature tests. The minimum of $2-3[(h\sin\lambda-q\cos\lambda)_+]^2$ using the upper limiting angle exceeded .3008, and that of $(1+\ell^2\sin^2 v)^3-(1+\ell^2)$ exceeded .0897. The last u value exceeded 1.885. The old top test asked only for $H>z_*$ or $r_{\rm all}<0$. It failed to certify 1,550 boxes. The driver then stopped when the printing loop rebound the period d to a dictionary. Only the completed log checks above are used. The 3,892-byte ZIP SHA256 is e025be201cf49d8e50db643d984b52ace1cd796f730a4c1b5e3e3b65a70326bd.
3. Run 48776767801, job 149954537049, artifact 16519581455, checked the actual top corner clearance and the remaining wall inequalities, plus the initial diameter. All 365 interval boxes passed. In particular the side clearance score exceeded .0335, the new top score exceeded .703, $O-\bar Y>.907$, $H-V>.0133$ and $\pi-T>1.2388$. The 86,682-byte ZIP SHA256 is ca3a09aa0e08e67880fd13f0f756afb13914d037ab88bf685bb703bd151654e0 and rounded_geometry.json SHA256 is beb22ba6241fd39720d621e7626968d6f3bda5f6895f8050ca6b798ba9d138ec.
4. Run 48777673485, job 149957657804, artifact 16518858160, used only the changed onset window $0\le q\le.12$. All 100 interval boxes passed. The lower bounds include $x_*>.0118$, $2-r_*>1.52$, $\pi-T>1.2394$, a slope score above 1.087 and an axial clip score above .274. The 40,256-byte ZIP SHA256 is 8b0e0093332dcf63bf17da80c9c6d4c889c18a102431148dee9141b72b81909b and onset.json SHA256 is 66929224997bfd98a731fd2c3c369e0ece9730f6d7a5dd6c8fd8ec40cfb72e23.

Recover the four sources using scripts/r1839/restore_workflow_sources.py and notes/r1925-118.json through notes/r1925-121.json. Use Python 3.11, with NumPy 2.2.6 and SciPy 1.15.3 needed only for the first exploration. The original second source emits its completed checks before the printing error. To inspect those checks alone without that error, stop the reporting loop just before the line starting with if bad. This makes no change to any enclosure.
