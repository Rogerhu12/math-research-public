# R1725. Three moving upper disks on the true polar arms

**Proved on an open surface.** We extend [R1717](R1717-three-full-transverse-cuts-on-the-moving-polar-disk-with-room-between-the-arms.md) through a full half turn into three moving planar pieces. Each carries a closed material disk of radius $.294$ and can carry a fixed nonflat decoration inside it. There is one exact metric, a signed tube through $.285$ over the entire sweep, initial diameter below $2.85$, and full Euclidean material displacement above $.73$. The upper centres move from horizontal radius above $1.13$ to radius below $.52$ and back out. We check the signed tube across different arms as well as within each one.

This concerns an embedded disk **with boundary**. In particular the fact that three moving planar parts admit disjoint signed normal segments does not make the narrow gaps between them closable. Their intrinsic separation in a possible larger surface is a separate condition.

## Passing the cuts and turning back

Retain all the true data and the clock $0\le t\le.78$ of R1717. Use the same individual developed material coordinates $x,y$ of each arm there, and put
$$
 \xi=x\cos(pt)-y\sin(pt),\quad Y=x\sin(pt)+y\cos(pt),\quad w=\xi-1 .
$$
The unextended material reaches the slant line $x=1.754-y\tan(.03)$ for $|y|\le.288$. Add at each arm the closed $.002$ neighbourhood of the straight segment from $(1.749,0)$ to $B=(2.225,-.91)$, together with the disk of radius $.294$ at $B$. The first neighbourhood starts inside the old material and crosses the old cut transversely. It meets the old domain only near the start. Indeed the centreline points out of the slant cut since $.476-.91\tan(.03)>0$. As soon as $x>1.79$ the old material is absent, and until then the narrow extension is within the angular range of the slant formula. The second neighbourhood overlaps the end of the first one. This gives a compact disk with piecewise smooth boundary. The new material lies in distinct angular sectors in the initial development. The construction also allows smoothing the corners in tiny surrounding open neighbourhoods, since the bounds below are strict and all formulas extend there.

Over these additions $w>.23$. In the limit $p=1$ this follows by checking $1.749\cos t$ and $2.225\cos t+.91\sin t$ with the respective margins $.002,.294$, using concavity in $t$. The inequalities persist on close members. Thus the entire extension can use the single cylindrical formula (8) of [R1707](R1707-a-nonrotational-polar-disk-entering-a-full-cone-with-independently-bendable-windows.md). No enlargement of its strip of oblique rulings is needed.

With $\kappa=3.45,\ \varepsilon=.001$ and the seam curvature $k_0$ of R1709, put
$$
 W=\pi/\kappa+\varepsilon(1-k_0/(2\kappa)),\qquad
 \beta'(w)=
 \big(k_0+(\kappa-k_0)\chi(w/\varepsilon)\big)
 \chi((W-w)/\varepsilon),\qquad \beta(0)=0 .
$$
The integral of $\chi$ on the unit interval is $1/2$ by its reflection property. Thus $\beta(W)=\pi$ and the new formula agrees exactly with the previous data for $w\le.79$. For $w\ge W$ the surface is planar with the reflected horizontal material derivative and unchanged $Y$ derivative in the frame of its own contact. Since the minimum over the clock of $2.225\cos t+.91\sin t$ exceeds $2.22$, all three new disks lie strictly in these planes.

The cylinders preserve $d\xi^2+dY^2=dx^2+dy^2$ exactly and agree on open sets at the former slant boundaries. Their continuation through $W$ is smooth. Hence the extension preserves a single fixed metric and is strongly continuous in spatial $C^2$. The moving upper frames need not lie in a common horizontal plane for the true polar caps. All estimates in the next two sections are first made in the limit $p\to1$.

## The full signed tube

Write $X=1+\int_0^w\cos\beta$, $Z=\int_0^w\sin\beta$ in each window. The limiting bend rate is symmetric about $W/2$, so that for $w\ge W$,
$$
 X=A-\xi,\qquad A=2+W\in(2.911,2.912),
 \qquad 2/\kappa\le Z\le2/\kappa+.001 .
$$
Indeed $\cos\beta$ is antisymmetric and the surplus in the height integral over $2/\kappa$ is bounded by $\int_0^W(1-\beta'/\kappa)=.001$.

Use offsets $\sigma$ along the normal which points upwards on the core, with $|\sigma|\le.285$. In one window the normal segments are disjoint by the middle tangent projection of [R1709](R1709-three-moving-arms-of-a-polar-disk-with-a-common-metric-and-a-full-signed-tube.md). It applies up to angle difference $\pi$ because all intermediate cosines in that projection are nonnegative. This argument compares any two points at equal $Y$, including material beyond the old edge. The offset map is regular since $.285\kappa<1$.

Offset points with $0<w$ and $\beta\le\pi/2$ have $X_\sigma=X-\sigma\sin\beta>1$ by integration of $(1-\sigma\beta')\cos\beta$. For $\pi/2\le\beta\le\pi$ the offset height is at least
$$
 (1-\cos\beta)/\kappa-.285|\cos\beta|>.285 .
$$
Consequently there is no collision with offsets of the initial unbent plane.

For the cross-window check first omit the three new disks, retaining their connecting strips. In the old patches $X_\sigma>1$ and $|Y|<1.46$. On the new strips $|Y|<1.25$ by the two endpoint formulas and the width $.002$. Up to the planar continuation one has
$$
 X_\sigma\ge 1+(1/\kappa-\sigma)\sin\beta-.001\ge.999
$$
since the integrated absolute error from replacing $dw$ by $\beta'\,dw/\kappa$ is at most $.001$. On the planar continuation the developed radius on the strip is below $2.407$, so $X_\sigma>.504$ and
$$
 \xi+|Y|/\sqrt3\le 2(2.407)/\sqrt3<A.
$$
In all cases $|Y|<\sqrt3 X_\sigma$. Hence distinct windows lie in disjoint open sectors of angle $2\pi/3$ as far as these offsets are concerned.

Now include the upper disks. Their centres have horizontal coordinates in their own frames
$$
 U=A-2.225\cos t-.91\sin t>.506,\qquad
 V=2.225\sin t-.91\cos t,\qquad |V|<.92 .
$$
The distances between their centres are at least $\sqrt3(.506)>2(.294)$, and their limiting offsets are vertical. Consider the disk in one window as seen from either other window, at relative angle $\eta\,2\pi/3$ with $\eta=\pm1$. Its centre in the latter frame has coordinates
$$
 U'=-U/2+\eta\sqrt3 V/2,\qquad V'=-\eta\sqrt3 U/2-V/2 .
$$
Since $U'+.294<.84$, the only potential intersection is with the other strip on its planar continuation. There one must have $X_\sigma>.504$, forcing $\eta V>.53$. If $\eta=1$, the disk has second coordinate below $-.40$ throughout whereas the other strip has second coordinate at least $-.002$, by the two endpoints of its centreline. If $\eta=-1$, the disk has second coordinate above $.40$ throughout. Now $V<-.53$ forces $2.225\sin t<.38$, so the other strip has second coordinate below $.31$ throughout. This exhausts the possible intersections. 

The limiting signed map is therefore injective and regular on the entire material disk times the closed offset interval, at every time. The compactness argument in R1709 gives the same conclusion for all sufficiently close real members. On the extensions the needed convergence is immediate from the cylinder formulas. The glued charts and the formulas in neighbourhoods of the boundary give local injectivity also at boundary points.

## Diameter and two moving triples

Initially the old material has limiting horizontal radius below $1.330$. On the new strips up to $\xi=1+W$ we have $|Y|<.33$ from the segment equation and $X<1.17$. On the remainder the horizontal radius is the norm of an affine map. On the centreline clipped by $x\ge1+W-.002$ both endpoint norms are below $1.16$, and the transverse width adds at most $.002$. Thus the same $1.330$ bound holds. The three new centres have initial radius below $1.143$. Distances within or between the disks are below $\sqrt3(1.143)+2(.294)$. For all remaining pairs the horizontal distance is below $1.143+.294+1.330$ and the vertical difference is at most $.582$. This gives diameter below $2.85$. The old cut centres still give terminal diameter above $2.99$ and hence image discrepancy greater than $.07$ after any rigid motion, by the diameter test. 

For the material estimate use equal weights on the three old cut centres and the three upper centres. Within each triple subtract its own centroid, which weakens the residual for any common registration. Encode each resulting horizontal triple by its first complex coordinate, with the others obtained by multiplication by the cube roots of unity. For the first and last frames denote these numbers by $a_0,a_1$ on the old cuts and $b_0,b_1$ on the upper centres.

The squared residual averaged over the six marks after any orthogonal transformation and translation is at least
$$
 \frac{|a_0|^2+|a_1|^2+|b_0|^2+|b_1|^2}{2}
       -|a_1\overline a_0+b_1\overline b_0| .
$$
Indeed the horizontal cross covariance is the planar similarity with complex multiplier $(a_1\overline a_0+b_1\overline b_0)/4$, and the vertical row and column vanish. The correlation with an orthogonal matrix is bounded by the sum of the two singular values. This includes reflections.

Here $a_0$ is real. Bounds from the two window integrals and the planar return are
$$
\begin{array}{ll}
 1.148<a_0<1.153,&
 1.216<\Re a_1<1.221,\quad 1.233<\Im a_1<1.235,\\
 .686<\Re b_0<.687,& \Im b_0=-.91,\\
 .688<\Re b_1<.692,& .916<\Im b_1<.920 .
\end{array}
$$
For the cut centres use $w=.754$ initially and $w=1.754\cos(.78)-1$ finally, with
$$
 X=1+\sin\beta/\kappa+\int_0^\varepsilon(1-\beta'/\kappa)\cos\beta,\quad
 \kappa(w-.001)\le\beta\le\kappa w .
$$
These intervals give the first term in the residual above $3.45$ and the real and imaginary parts in the absolute value between zero and $1.06,2.70$ respectively. Consequently the displacement is greater than $.73$. All estimates have slack for sufficiently close true members. The upper centre radius at the intermediate angle $.39$ is less than $.52$ by $U,V$ directly.

Finally any small fixed $C^2$ graph with compact support in the interior of an upper disk can be added along its own moving normal using material coordinates. The metric there becomes $dx^2+dy^2+df^2$ for the fixed graph function $f$. All clocks act rigidly on that disk. The signed tube and strict estimates persist by compactness. The three functions may differ, and their graphs can have nonzero curvature. This last freedom does not solve for the missing surface between the upper disks or along the lateral boundaries.
