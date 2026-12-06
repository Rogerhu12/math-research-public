# Every exact bending of the retained asymmetric upper cap preserves its local convexity everywhere

Let $D$ be the initial upper material disk above $y=1.34$ in the [one-sided strong cut](R940-a-one-sided-cut-breaks-the-intrinsic-stadium-cap-half-turn-without-sacrificing-the-whole-normal-tube.md). Suppose $Y_t:D\to\mathbb R^3$ is a family of $C^2$ isometric immersions of this fixed metric, continuous in the $C^2$ topology, beginning at the actual upper cap. Choose its normal continuously from the initial outward normal and use $B_t=N_t\cdot d^2Y_t$ on tangent vectors. Then
$$
                     B_t\preceq0\quad\text{on all of }D,\quad\text{for every }t.
$$
This includes its open cylindrical regions and its flat face. The assertion is pointwise local convexity. A global supporting plane relative to every distant point, injectivity, the required normal radius and a matching return still need separate arguments.

## A wrong-sign ruling on a compact disk

The following sufficient criterion applies to an oriented compact Riemannian disk with nonnegative Gaussian curvature. Assume an initial locally convex immersion and continuous exact $C^2$ isometric bending. If no positive-length interior intrinsic geodesic in the open flat locus can run from the material boundary back to the material boundary, the chosen sign of the second fundamental form is preserved throughout the disk.

At every fixed material point where $K>0$, the determinant of the shape operator stays positive. Continuity in time preserves the initially negative signs of both eigenvalues. At any fixed time, the set $O$ of interior points with a strictly positive eigenvalue is therefore open and contained in the interior of $\{K=0\}$. There the shape has rank one. We give the continuation argument at $C^2$ regularity.

Take parallel material coordinates $(u,v)$ in a flat neighborhood. Such coordinates are also available for the metric of a $C^2$ reference immersion: the continuous Levi–Civita connection one-form of a $C^1$ orthonormal frame has distributional derivative equal, up to orientation, to $K$ times area. On a flat chart it has a $C^1$ primitive. Rotating the frame by this primitive, with the sign cancelling the connection, gives a parallel $C^1$ frame. Its closed dual one-forms integrate to $C^2$ flat coordinates. The distributional curvature identity here follows by commuting derivatives of the $C^1$ tangent frame, or from the Gauss equation for the frame and normal of the fixed reference.

Use $L=B_{vv}\ne0$, $M=B_{uv}$ and $P=B_{uu}=M^2/L$ on a smaller rank-one neighborhood. Since the metric is constant, $Y_{ij}=B_{ij}N$. The Codazzi equations $L_u=M_v$ and $M_u=P_v$ hold in distributions: the third derivatives of $Y$ commute and the derivatives of its $C^1$ normal are tangent. Thus there are $C^1$ functions $\pi,\mu$ with
$$
 d\pi=M\,du+L\,dv,\qquad d\mu=P\,du+M\,dv=(M/L)d\pi .
$$
In the $C^1$ chart $(u,\pi)$ we have $\mu=f(\pi)$. Hence $q=-M/L=-f'(\pi)$ depends only on $\pi$. The inverse satisfies $v_u=q(\pi)$ at fixed $\pi$, giving
$$
 v(u,\pi)=v(u_0,\pi)+(u-u_0)q(\pi).
$$
The difference of two distinct $C^1$ slices in $u$ shows that $q$ is $C^1$ in $\pi$, without differentiating $B$ classically. Differentiation now gives
$$
             1/L=v_{\pi}(u_0,\pi)+(u-u_0)q'(\pi).
$$
Each fixed-$\pi$ line is straight in material coordinates and is tangent to the null line of $B$. Its spatial image is a unit-speed straight line after material arclength parametrization.

Continue the ruling in both directions in $O$. In parallel coordinates chosen with $u$ along the ruling and $v$ transverse, the reciprocal $1/B(\partial_v,\partial_v)$ remains affine in material arclength on overlapping charts with the same parallel frame. It cannot diverge at finite arclength. Its vanishing would instead make the continuous second form unbounded. A ruling approaching an interior point in finite length therefore still has strictly positive transverse curvature at the limit and extends there. It cannot have infinite length in either direction, since its unit-speed spatial image is straight in the compact image of the disk. Both ends consequently reach the material boundary. This gives precisely the boundary-to-boundary flat geodesic excluded by the criterion. Continuity supplies the assertion on the boundary itself. This proof uses neither a third derivative of $Y_t$ nor an assumption about the geometry of a planar umbilic set.

## The open flat component at the actual rim

At material station $s$ let $(x(s),z(s))$ be the true footprint on the inner planar core, and let $\Gamma(s)$ be its outer stadium offset. The complete component of the open flat locus touching the rim has the exact product coordinates
$$
 (\Gamma(s),y),\qquad
 1.34<y< Y_*(s),\qquad
 Y_*(s)=\min\left\{\sqrt{B^2(1-\epsilon)-x(s)^2},\
             3.77(1-.002)-.4x(s)-.2z(s)\right\}.
$$
Here the notation $(\Gamma(s),y)$ puts the two planar components in the world $xz$ plane. The metric on this sheet is $ds^2+dy^2$. Its height bound is continuous, uniformly greater than $1.34$, and finite. The size estimates $|x|<3.411$, $|z|<.343$, $B=3.72$ from the original cap suffice. On this whole sheet both smooth maximum tests select the squared planar gauge alone. The outer parallel leaves its height unchanged.

Every point of its upper boundary is a limit of points with $K>0$. Write $a$ for the squared planar gauge, $b=(x^2+y^2)/B^2$ and $\ell=(.4x+y+.2z)/3.77$. The horizontal Hessian of $a$ on its unit level is positive definite; the inner planar core has strictly positive curvature and the squared gauge is positively homogeneous of degree two. At the first $a,b$ transition both positive Hessian weights occur and the Hessian of $b$ is positive on the vertical kernel of the Hessian of $a$. Their sum is positive definite. At a first transition from $a$ to $\ell$, the positive quadratic term in $d(a-\ell)$ from smoothing is nonzero on the same vertical kernel. If the two thresholds coincide, moving slightly beyond puts the first smoothing into its positive-definite zone and the second retains a positive weight on that term. In each case these statements are evaluated on the actual core level: its horizontal normal derivative is nonzero at first contact, and the level point can be continued with a horizontal correction $o(y-Y_*(s))$ as $y$ increases. The thresholds are crossed to first order since $2y/B^2>0$ and $\ell_y=1/3.77>0$. The initial radius-$.996$ outer parallel preserves the strict curvature sign. Consequently no path in the interior of the flat locus can cross this upper frontier. An entire open product collar connects every material boundary point to this one component.

Any proposed interior flat geodesic with both ends on the rim must stay in that component. Lift its $s$ coordinate to the real line. The $y$ coordinate along a product-metric geodesic is affine in arclength. Both end values would equal $1.34$ while interior values are strictly greater, which is impossible. The criterion now proves the claimed sign on all the upper cap, including its other flat components separated from the rim.

The sign is a necessary condition on a continuous exact fixed-metric bending from the specified initial geometry. Single-tolerance data with no control of convergence of the shape operator do not inherit a pointwise second-fundamental-form sign solely from a small Gram error. For a smooth physical trial the largest eigenvalue of $B_t$ in its orthonormal material frame gives a direct test against the exact target. It tests a different quantity from global convex-hull support error and from a directional ball inequality on isolated sampled vertices.

## A necessary relation between nearby positions and their oriented normals

Fix one immersion of this cap in an exact family with normal radius at least $r$. Suppose a unit-speed material geodesic from $p$ to $q$ lies in the cap and has length $\ell\le U<\pi r/2$. Write $\Delta=Y(q)-Y(p)$ and $d_N=\arccos(N_p\cdot N_q)$. Then
$$
 \Delta\cdot N_p\le0\le\Delta\cdot N_q,\qquad
 (N_q-N_p)\cdot\Delta\ \ge\ r\cos(U/r)\,d_N^2 .
$$
In particular this holds on each subarc of the true material rim of length $U<\pi r/2$. Its initial material curve is a geodesic of the flat cylindrical collar, so it remains a unit-speed geodesic for each exact fixed-metric realization.

Indeed, along the geodesic let $T$ be its unit tangent and $k=-B(T,T)\ge0$. With the outward convention the symmetric derivative $S=dN$ has spectrum in $[0,1/r]$, whence $|N'|^2=|ST|^2\le k/r$. The normal path from either endpoint to each intermediate point has spherical length at most $U/r$. Its dot product with either endpoint normal is therefore at least $\cos(U/r)>0$. Integrating $Y''=-kN$ forward and backward gives
$$
 -\Delta\cdot N_p=\int_0^\ell(\ell-s)k(s)N(s)\cdot N_p\,ds,\quad
 \Delta\cdot N_q=\int_0^\ell s\,k(s)N(s)\cdot N_q\,ds.
$$
Add these and use $\ell\int k\ge r\ell\int |N'|^2\ge r d_N^2$.

For an arbitrary pair where only a short connecting path is known, apply this assertion if there exists a cap geodesic of length at most that path length. In this particular disk minimizers in its interior and along the product boundary are legitimate smooth geodesics: unfold the flat collar across its geodesic rim. The inequality uses the normals determined by the true immersed surface. Unconstrained directors passing the ordinary and opposite ball tests need not obey it. Finite material Gram residuals alone give no geodesic acceleration estimate.

The combined inequality has the stronger range $\ell\le U\le\pi r$. At a point of arclength $s$ the dot products with the endpoint normals are at least $\cos(s/r)$ and $\cos((\ell-s)/r)$. After multiplying by their nonnegative integration weights and adding, the factor in front of $k(s)$ is at least
$$
 (\ell-s)\cos(s/r)+s\cos((\ell-s)/r)\ge \ell\cos(\ell/(2r)).
$$
Indeed, with $a=\ell/(2r)$ and $t=|s/r-a|\le a\le\pi/2$, the expression divided by $2r$ is $a\cos a\cos t+t\sin a\sin t$. The inequality follows from $\tan a\ge a$ and $t\ge\tan(t/2)$ on this interval, with the endpoint limits understood. This proves
$$
 (N_q-N_p)\cdot\Delta\ \ge\ r\cos(U/(2r))\,d_N^2 .
$$
The two separate supporting halfspaces in the preceding paragraph were only proved under $U<\pi r/2$. The larger range for the sum includes pairs two consecutive reference arcs apart in the 16-mark cap.

A unit-speed space segment of length $b\le\pi r$ and curvature at most $1/r$ also has its directed chord within angle $b/(2r)$ of each forward endpoint tangent. To prove this at the first endpoint, fix any unit $W$ at angular distance $\pi/2+b/(2r)$ from the initial tangent. The spherical distance of $T(s)$ from $T(0)$ is at most $s/r$, hence $W\cdot T(s)\le\sin(s/r-b/(2r))$. Integrating gives $W\cdot\Delta\le0$. Intersecting these hemispheres yields the stated cone; reversing the segment proves the other endpoint bound. Consequently if a polygon has turning angle $\beta$ at a common vertex, the two true incident geodesic arcs each have length $b$, and its adjacent observed chords have lengths at least $c$, any vertex displacement bound $\delta<c/2$ must obey
$$
  \delta\ \ge\ \frac{c}{2}\sin\!\left(\frac{(\beta-b/r)_+}{2}\right).
$$
This last price only uses the intrinsic arclength and the normal radius. It applies together with the length-deficit inequality proved in the [whole upper mesh](R940-sliding-a-convex-auxiliary-disk-gives-the-entire-asymmetric-stadium-cap-a-macroscopic-material-chord-change-at-one-fixed-metric.md).

## Total turning couples the true rim tangent and the true cap normal

Write the true unit-speed boundary as $Y(s)$, with $T=Y_s$ and outward $N$. It remains a geodesic in the exact cap metric. By local convexity,
$$
 T'=-kN,\quad k=-B(T,T)\ge0,\qquad |N'|^2\le k/r,\qquad |N'|\le 1/r .
$$
On any arc of length $0<b\le\pi r$ the dot products of $N(s)$ with the two endpoint normals are bounded below by $\cos(s/r)$ and $\cos((b-s)/r)$. The sum of these lower bounds is at least $1+\cos(b/r)$. Consequently for the initial and final endpoint labels $i,j$ one has
$$
 (T_i-T_j)\cdot(N_i+N_j)\ge (1+\cos(b/r))\int_i^j k\,ds
 \ge (1+\cos(b/r))\max\left\{
 d_{S^2}(T_i,T_j),\ \frac r b d_{S^2}(N_i,N_j)^2\right\}.
$$
Indeed $\int k$ is the spherical length of the tangent image; Cauchy–Schwarz and the displayed derivative inequality give the second lower bound. Partition the whole closed rim into equal arcs $b$. Fenchel's total-curvature theorem then gives
$$
 \sum_i (T_i-T_{i+1})\cdot(N_i+N_{i+1})
 \ \ge\ 2\pi(1+\cos(b/r)).
$$
This is a check on *jointly specified* positions, unit tangents and outward unit normals. It does not follow from assigning at each vertex any direction that clears the other sample points. It holds for the fixed smooth cap metric; the finite one-ppm positional hinge estimate in the linked whole-cap result is a separate argument.
