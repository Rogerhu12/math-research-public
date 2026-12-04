# The relieved rim admits a convex closure for every locally convex polar tail

At the end of the true $.24$ shoulder every outward rim tangent plane strictly supports the *entire spatial rim* at its point of tangency. The condition persists at sufficiently short true angularly smooth extensions into the flat sleeve. It has a consequence for the single-positive-region design: any isometric polar disk that is locally convex from that rim all the way to its pole must put the whole disk inside each outward rim supporting plane. The conclusion concerns a completed disk, including competitors whose global convexity was not assumed. A further negative-curvature region changes the hypothesis. At a prescribed numerical cutoff the stated rim inequalities must hold for the actual data.

## Direct support of the whole spatial curve

Let $e=X_u/P$, $T=X_s$ and $N=e\times T$. Let $\theta$ be the outward normal azimuth of the strictly convex **horizontal projection** of the rim. Write $n=(\cos\theta,\sin\theta)$, $\hat e=(-\sin\theta,\cos\theta)$, and $X_h=h n+b\hat e$. Set $a=|e_h|$. From the [true shoulder](R938-a-complete-thick-negative-shoulder-exhausts-the-marked-characteristic-sector-before-a-single-spindle-bridge.md) one has $h>.293$, $|b|\le1.184$, $a>.9978$, $T_z>.83$, $|e_z|<.065$, $-.5832\le N_z<0$. The vertical height is between $.83(.24)$ and $.24$. The two horizontal components of $N$ in this frame are $T_z/a$ and $-e_z N_z/a$, respectively greater than $.83$ and of absolute value $<.039$. The material angular acceleration is $e_u=-vT-P\ell N$ in the convention of the positive circumferential quantity $\ell$, where $|v|<.039$ and $P\ell\ge1/13.91$. The azimuth $\theta$ increases once around the rim.

Fix a point $q$ and orient a shorter azimuth interval from it in the increasing direction, with length $\delta\le\pi$. For $0\le\delta\le.2$ the two normals have dot product greater than
\[
 .83^2\cos(.2)-2(.039)\sin(.2)-.039^2>.65 .
\]
The vertical product is nonnegative. Hence $N(q)\cdot e_u<-.65/13.91+.039<0$ along the whole short arc. Since $N(q)\cdot e(q)=0$, the support inequality is strict away from $q$; the same second derivative argument applies to the decreasing direction. For $.2\le\delta\le\pi-.2$,
\[
 N(q)\cdot e \le -.83(.9978)\sin(.2)+.039+.5832(.065)<0 ,
\]
so the height above the supporting plane keeps decreasing along the increasing arc. The corresponding derivative has the opposite sign on the decreasing arc. Finally, within $.2$ of the opposite azimuth the horizontal scalar product $N_h(q)\cdot X_h$ is at most
\[
 -[.83\cos(.2)-.039\sin(.2)](.293)+[\sin(.2)+.039](1.184)<.05 ,
\]
whereas at $q$ it is greater than $.83(.293)-.039(1.184)>.196$. The vertical contribution to the difference is at most $.5832(.24)(1-.83)<.024$. This covers the entire circle. All distant pairs have a strict compact margin; the near-pair bound is explicitly quadratic in the material separation. Thus the supporting inequality persists under sufficiently small $C^2$ changes of the rim and $C^1$ changes of the compatible normal on it. The finite width actually used must either meet the same bounds or be checked independently. This argument uses the genuine short extension and the original registered plane projections, not an arbitrary continuation of the Gauss directions.

## Closing the locally convex disk and testing curvature-bounded support

Let $Q$ be the closed, strictly convex footprint bounded by the projected rim. The lower boundary of the spatial convex hull of the rim is the graph of a convex function $w$ on $Q$. It takes the given boundary heights: every projected boundary point is exposed in $Q$ and has only its original lift in the convex hull. Continuity at the boundary follows by compactness and that unique lift. This construction also covers a planar rim by taking its filled planar region. Every outward rim tangent plane supports this lower graph from below, since $N_z<0$ and it supports the entire rim.

On a locally convex candidate tail with this true first frame, its neighborhood past the cut is a convex lower graph on the exterior side of the footprint. Indeed the outward normal points downward and $T_h\cdot n=-N_z/a>0$. The candidate and $w$ agree on the common edge. Their union is locally convex: on a crossing line the old tangent plane lies below the lower graph, so the one-sided slope of $w$ as the line leaves $Q$ is at most the exterior graph slope. Convexity on the two sides and these one-sided inequalities give convexity of each local line restriction. Lines tangent to the footprint follow by taking limits. Attach the remainder of the candidate and its regular pole. This constructs a compact, complete, locally convex immersed topological sphere with a strictly convex point on the positive-curvature core. The local-to-global convexity theorem identifies its image with a convex boundary, covered once since the boundary is a sphere. Thus any two points in the polar disk satisfy $N(p)\cdot(X(q)-X(p))\le0$. [Van Heijenoort](https://doi.org/10.1002/cpa.3160050302) gives the local-to-global theorem; the earlier [different fixed outlet](R938-the-fixed-true-oval-outlet-forces-global-convex-cap-symmetry-and-rules-out-the-unchanged-positive-tail.md) used an explicitly convex cone at that outlet.

In particular, if the entire intervening **open** annulus has $K>0$ and reaches the true positive core through the same component, its shape is definite with the required outward sign by continuity. This applies to a single strictly positive tail after its genuine flat inlet. For a general design containing additional open flat subsets the sign of the second form there must be established or local convexity assumed. The condition is not implied on an arbitrary $C^2$ flat material patch by the scalar equality $K=0$ alone.

There is a stronger test at radius $r$ for two normals whose shorter great-circle arc remains in the true strictly convex Gauss image. On this arc the support function $h_S$ of the auxiliary convex body has
\[
 h_S''+h_S\ge r
\]
if the actual cap principal curvatures are all at most $1/r$. Indeed this left side is the radius-of-curvature tensor in the unit great-circle direction. For arc length $d\le\pi$, integrate the scalar ODE with positive sine kernel. Writing $C_i=X_i-rN_i$ gives
\[
 N_1\cdot (C_0-C_1)\le0,\qquad N_0\cdot (C_1-C_0)\le0 .
\]
The endpoint inequalities extend by continuity to the boundary. A strictly convex polar interior with the registered rim Gauss curve $Z=f(\Theta)$ and north-pole side covers the upper component $Z>f(\Theta)$: the Gauss map is injective there by strict convexity and global support, it is a local diffeomorphism, and compactness leaves only the given rim in its boundary. In particular the same-longitude arc from the rim normal to any higher true core normal is eligible. Unequal-longitude pairs are eligible when their shorter great-circle arcs lie in this upper component. No curvature estimate for the artificial lower filling is used. The weaker $r=0$ supports hold for every pair on the candidate cap.

## Position design on a strictly positive interior band

Take a prescribed sphere immersion $N$ and a material metric $P^2du^2+\lambda^2dx^2$. Form the matrix $M=[N_u/P,\;N_x/\lambda]$ in an orthonormal sphere tangent basis. If the actual positive convex position has this Gauss map, its only possible positive radius tensor is
\[
 R_*=(MM^{T})^{-1/2}.
\]
Indeed outside flat points a support-function trial $X=hN+\nabla_{S^2}h$ has radius tensor $R=\nabla^2_{S^2}h+hI$, and $RM$ must be orthogonal for isometry. This gives the formula by symmetry and positivity. The unknown $h$ is a scalar. The bound $R\succeq rI$ and the error of approximating $R_*$ are convex constraints on its second jet. To obtain positional two-jets at an edge with full rank, match
\[
 h=N\cdot X,\quad \nabla h=X-hN,\quad RN_i=X_i,\quad
 X_{ij}=(\nabla_{N_j}R)N_i+R\nabla_jN_i-\langle N_j,RN_i\rangle N .
\]
These are linear data on the first three jets of $h$ for fixed $N$. On a flat circle $M$ can lose rank, and a finite smooth $R$ cannot yield two independent spatial tangent columns there. A strict positive interior cutoff or a separately controlled singular boundary limit is necessary in that chart. True two-sided normal balls across the remaining negative shoulder, the cap diameter and the full material-family conditions still refer to the actual entire closed position.
