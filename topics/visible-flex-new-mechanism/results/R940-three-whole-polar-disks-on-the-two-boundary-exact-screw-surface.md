# Three whole polar disks on the two-boundary exact screw surface

**Proved.** In the [two-boundary construction with the enlarged first return](R940-both-rigid-polar-disks-and-a-second-exact-flat-return-on-one-thick-screw-surface.md), the second annulus can carry a different rigid patch containing a third pole and a whole neighborhood of it. The two rigid patches together have area $>25.65$ and positive Gauss integral $>9.216$. On the entire material the metric is fixed, both opposite-center tests hold at $R=.87$ throughout the motion, the initial diameter remains below $8.6578$, and both strict terminal material bounds above $.30D_0$ survive. The embeddings and the motion in the spatial $C^2$ topology have the regularity of the two-boundary construction. Both exterior fillings remain open.

## The new piece

Use the [second flat annulus](R940-two-disjoint-flat-annuli-on-one-exactly-isometric-thick-two-boundary-screw.md) with station $w_2=\pi/192$. Keep its notation $P,N,T,V=N\times T$, $D=\cos(81^\circ)T-\sin(81^\circ)V$, $E=N\times D$, $a=.88$, $l=.09$, $O_2=P-aN$. Its stadium is the boundary of the radius $a$ neighborhood of $O_2+[-l,l]D$ in the $(N,D)$ plane. Write
$$
 Q=O_2-lD,\quad m=-E,\quad \alpha=-80^\circ,\quad
 b=\cos\alpha\, N+\sin\alpha\,D,\qquad c=-\sin\alpha\,N+\cos\alpha\,D .
$$
On the circular part about $Q$ use normal $\cos x\,N+\sin x\,D$ for $230^\circ\le x\le310^\circ$. Set $\delta=x-280^\circ$, $I=[-50^\circ,30^\circ]$. At this arc use the cylindrical side toward $m$ to start a bend. Take
$$
 r=1.8,\quad B=34^\circ,\quad
 G(t)=Q+r(\sin t\,m+(1-\cos t)b),\quad L_t=\cos t\,m+\sin t\,b,
$$
$$
 n_t(\delta)=\cos\delta(-\sin t\,m+\cos t\,b)+\sin\delta\,c .
$$
Use $G(t)+a n_t(\delta)$ on $[0,B]\times I$. On the end sphere about $G(B)$ take the unit normals
$$
 \cos u\,n_B(\delta)+\sin u\,L_B,\qquad
 0\le u\le90^\circ,\quad\delta\in I,
$$
and include the whole polar disk $89^\circ\le u\le90^\circ$ with all azimuths. The two overlapping parts of the sphere are taken as a union. The actual smooth polar chart is regular at its pole.

Choose the six closing zones of the flat annulus on the other semicircle at six angles strictly between $5^\circ$ and $40^\circ$. Their opposite intervals are then away from the new sector. The two triples of infinitesimal rigid motions have full rank on this open arc by the [moment argument](R940-a-complete-flat-geodesic-meridian-on-the-thick-moving-screw.md#closing-the-two-planar-ends-exactly) about the center of that semicircle. Restore the small curvature loss with half-period symmetry away from the new sector and its antipode. Local smoothing of the old straight-to-circle junctions and these choices leave a circular arc of precisely radius $a$ on a slightly larger open sector. Its center and initial angle in the template may change by $o(1)$, which is absorbed by the common rigid placement of the entire new piece. No control zone crosses the new patch.

At each bend end use transverse length $v=(r-a\cos\delta)(t-t_{\rm end})$ on the bend, matching the signed cylindrical coordinate at zero and $v=au$ at the sphere. The first jets agree. Use the [logarithmic smoothing](R940-two-genuine-polar-disks-on-the-same-exactly-isometric-thick-punctured-torus.md#the-second-end) across the joins. The bend has principal magnitudes $1/a$ and $|\cos\delta|/(r-a\cos\delta)$, both at most $1/.88$. The smoothed second forms are convex combinations in the limiting metric up to a uniformly vanishing error, so there is strict focal margin at $.87$. Retain a thin full cylindrical neighborhood inside the unsmoothed part of the waist and extend from it across the new sector. These operations all use a single rigid frame on this patch, hence preserve a pitch-independent metric. The piece beyond the waist collar attaches on one boundary interval. Rounding the corners inside extended regular charts leaves a disk attached on that interval, with no change to genus or boundary count.

## Self distances and the stadium

At either center radius $\lambda=a\pm R$ replace $a$ by $\lambda$ in the unsmoothed formulas. Each center has distance exactly $\lambda$ from the center arc $G$ and has its own unique nearest point on that arc. In the first two coordinates $(p,q)$ around $Q$ along $m,b$, a bend center projects in $(p,r-q)$ to $(r-\lambda\cos\delta)(\sin t,\cos t)$, with positive coefficient. At the end sphere the projection is
$$
 (r-\lambda\cos u\cos\delta)(\sin B,\cos B)
       +\lambda\sin u(\cos B,-\sin B).
$$
The projection on $(\sin t,\cos t)$ for $0\le t\le B$ is maximized uniquely at $B$. The 1-Lipschitz inequality for distance to $G$ thus gives the opposite-center bound, with equality only for the same ray at the same foot.

Every new outward center lies in the half-space $(Y-Q)\cdot D\le0$. Indeed $\sin\alpha<-.984$, $\cos\alpha<.174$, $\cos\delta>.64$ on $I$ and $\cos B>.829$. These give $n_t\cdot D<0$ throughout the bend sector, and $L_B\cdot D<-.55$. Even for all azimuths with $u\ge89^\circ$ the latter component dominates. The nearest point of the stadium segment is therefore $Q$, at distance at least $1.75$. All inward stadium centers are within $.01$ of the segment. Equality in the resulting comparison can occur only at $t=0$ along the same ray. For the reverse comparison the squared distance from $G(t)$ to the outward stadium centers equals
$$
 r^2\sin^2t+\big(1.75-r(1-\cos t)\big)^2
 =1.75^2+2r(r-1.75)(1-\cos t).
$$
Indeed its planar projection is beyond the $Q$ end along $b$ and still inside the outward stadium. Subtracting $.01$ in distance gives the required inequality. At $t=0$ equality requires the common foot. This proves the two mixed tests against the entire limiting stadium.

## Exact angular minimization and pitch cover

The [directed checker](../scripts/r940_keep_a_third_pole_with_the_enlarged_two_pole_return_and_the_moving_screw.js) uses the original physical coefficients. Run with Node once for each integer argument 0 through 14. For a point with coordinates $(p,q,z)$ in $(m,b,c)$ about $Q$ write
$$
 M_J(x,y)=\max_{\theta\in J}(x\cos\theta+y\sin\theta),\quad
 d=r-q,\qquad H=M_{[0,B]}(d,p).
$$
The squared minimum to the bend centers of radius $\lambda$ is
$$
 p^2+d^2+z^2+r^2+\lambda^2-2rH-2\lambda M_I(r-H,z).
$$
The maximizing projection for $t$ works for every $\delta$ since $r-\lambda\cos\delta>0$. Put
$$
 f=r-p\sin B-d\cos B,\qquad g=p\cos B-d\sin B .
$$
For the sphere and whole polar tip the squared minimum is
$$
 \lambda^2+f^2+g^2+z^2
 -2\lambda\max\left\{M_{[0,90^\circ]}(M_I(f,z),g),
      M_{[89^\circ,90^\circ]}(\sqrt{f^2+z^2},g)\right\}.
$$
For each arc shorter than $\pi$, bound its maximum below by the endpoint maximum, and above by the norm unless the derivative excludes an interior maximum. In the latter case the larger endpoint gives the maximum. For a box, evaluate the distance at its rounded midpoint and subtract a radius enclosing the entire box. This uses the distance Lipschitz bound.

For old screw centers use 1536 latitude cells with 12 integration subcells in the old relative table about $w_2$. Use the [signed normal jet and triangular moment](R940-two-disjoint-flat-annuli-on-one-exactly-isometric-thick-two-boundary-screw.md#removing-the-common-zero-and-pricing-the-remote-pairs) in the first 73 cells to either side with three jet subcells per cell. In that notation the coordinates of $C_\sigma-Q$ along $m,D,N$ are
$$
 x_0=u\,m\cdot U,\quad y_0=l+u D\cdot U,\quad z_0=a+\sigma R+u^2P_2.
$$
Rotate the last two coordinates to $b,c$ before the angular test. For old plus against new inward, one may alternatively take the distance to the full circle of centers $G$, namely
$\sqrt{z^2+(\sqrt{p^2+d^2}-r)^2}$, and subtract $.01$. If $p\le0$ and $d\ge0$, the closest point on the center arc is $Q$ and one can instead use $\sqrt{x_0^2+y_0^2+z_0^2}-.01$.

For comparison with the [other two poles](R940-one-rigid-disk-on-the-moving-two-pole-handle-and-the-curvature-and-area-still-required-outside-it.md), let the first coordinates be in $(e,N_1,J)$ about $O_1=X_1-N_1$, with $e=X'_1/|X'_1|$ and $J=e\times N_1$. Use 768 latitude cells with 14 integration subcells from the same second station. At the first station intersect the two neighboring position and phase enclosures with those transported from the forward cell midpoint by the interval derivative of position and the change in $\omega(L+\int U')$ respectively. Here $U'$ denotes the screw's angular correction derivative. Evaluate $e,N_1$ at the actual station in this phase. Use half-degree closed intervals on the two center arcs.

1. The radial distance of $G$ to the first axis exceeds $4.03876$. The first negative neck, limiting waist and sphere have inward and outward radial bounds $.37,2.11$. Thus the opposite-center distances exceed $4.03876-\max(.37+1.75,2.11+.01)>1.91$.
2. The distance of $G$ to the outward centers of the first positive elbow and sphere exceeds $1.750074$. Here use the [first elbow formulas](R940-two-genuine-polar-disks-on-the-same-exactly-isometric-thick-punctured-torus.md#all-mixed-comparisons-with-the-screw) with bend angles $[80^\circ,230^\circ]$, cap angles $[84^\circ,254^\circ]$ and all azimuths from $84^\circ$ tilt. Subtract $.01$ for our inward centers.
3. Every point of the first quarter circle $(2\sin t,0,2-2\cos t)$ is at distance $>1.90757$ from our new outward centers by the angular formulas above. Subtract $.13$ for the first inward centers.

The eight screw jobs took 139 visits for 137 positive pitch leaves, with leaf counts $14,15,16,20,20,21,14,17$. The least lower bounds for old plus and old minus respectively were $>1.740009,1.78082$ near and $>1.78402,1.75114$ remotely. The seven first-handle jobs took 90 visits for 82 positive leaves, with counts $14,14,18,10,10,9,7$. Neither cover left an unresolved interval.

## Diameter, positive widths and area

At $h=-.245$ the screw job gives $|C_--Q|<5.73285$. The new inward center is within $2r\sin(17^\circ)+.01<1.063$ of $Q$. Initially the new center arc $G$ in the first frame lies in
$$
 [-.705,.168]\times [1.768,2.417]\times[3.910,4.137].
$$
The first negative inward centers have axial coordinate between $-2.61$ and $.01$ and radius below $.37$. Hence their distances to the new inward centers are less than
$\sqrt{3^2+(\sqrt{3^2+4.3^2}+.37)^2}+.01<6.39$.
For the first positive side use $\sqrt{3^2+3^2+4.3^2}+.13+.01<6.19$.
The new inward centers and the stadium inward centers are all within $1.153$ of $O_2$. Thus the limiting inward-center diameter bound $6.91771$ from the two-boundary surface suffices.

All the strictly separated comparisons persist by compactness and uniform convergence of first jets. Within the new patch and at its join with the annulus, a hypothetical failing sequence with coalescing limit feet is contained in a complete local chart with uniform strict focal margin, including across both smoothing regions. Here one can extend the small rigid sectors before trimming, and the circular arc of the flat template has an unchanged open neighborhood on both its angular sides. Apply the [short intrinsic path bound](R940-short-intrinsic-paths-on-the-complete-curvature-controlled-extension-separate-opposite-signed-ball-centers.md) there. The original crossings are unchanged. Choose all smoothing, positive crossing widths and closing corrections sufficiently small, in the order of the flat annulus proof. This yields the claimed two signed tests and permits the initial diameter bound $8.6578$ after adding $2R$.

Finally let $w=80\pi/180$ and $S=\sin30^\circ+\sin50^\circ$, with $B=34\pi/180$ in integrals. The bend area element is $a(r-a\cos\delta)\,dt\,d\delta$ and the signed Gauss density is $-\cos\delta\,dt\,d\delta$. The spherical sector has area $a^2 w$ and positive Gauss integral $w$. Even omitting the extra polar tip outside this sector, the limiting contributions are
$$
 a B(rw-aS)+a^2w>1.8119,\qquad B S>.75128,\qquad w>1.39626
$$
for area, negative mass and positive mass respectively. These strict decimal bounds follow for example by the alternating sine series through degrees 11 and 13 using $3.14159265<\pi<3.14159266$. The smoothed joins and boundary trims have vanishing area and bounded curvature. With sufficiently small fixed choices this retains more than $1.811$ area and $1.396$ positive mass in addition to the first rigid disk's $23.84$ and $7.82$. The two compressing disks remain inward. The third polar disk covers part of an exterior filling but does not identify either remaining boundary.
