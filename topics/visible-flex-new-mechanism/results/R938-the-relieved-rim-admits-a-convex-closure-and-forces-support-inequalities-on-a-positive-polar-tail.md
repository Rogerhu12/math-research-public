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

## A regular support chart can include the true flat inlet

The singular radius tensor at a flat circle in the original Gauss chart does not require truncating every support-function trial away from that physical circle. There is an explicit change of ambient coordinates that retains the entire registered flat patch. It applies to a cap with $N_z<0$ on its flat inlet, positive semidefinite shape on the adjoining disk, and strictly positive shape elsewhere up to the regular pole. It also applies locally to each of its two given hard boundary pieces without assuming that a solution between them has been found.

Let $e_z$ be the world vertical and $Q_0=I-2e_z e_z^T$. Choose $M>0$ with $-M e_z$ outside the construction. For $Y=X+Me_z$ put
\[
 \widehat X=M^2 Q_0(Y/|Y|^2-e_z/M),\qquad Q_Y=I-2YY^T/|Y|^2.
\]
The differential is $\mu Q_0Q_Y$, where $\mu=M^2/|Y|^2$. Both factors after $\mu$ are reflections, and their product preserves orientation. Hence $\widehat N=Q_0Q_YN$. For original principal curvatures measured as eigenvalues of $dN$ relative to $dX$ the transformed values are
\[
 \widehat\kappa_i=\frac{|Y|^2\kappa_i-2\,Y\cdot N}{M^2}.
 \tag{1}
\]
To verify the term with the sign, differentiate the reflection in a tangent vector $v$. Its normal derivative contribution obeys $(dQ_Y[v])N=-2(Y\cdot N)Q_Y v/|Y|^2$ since $v\cdot N=0$. The two transformed tangent columns then give (1).

By compactness we have $N_z\le-\eta<0$ in a neighborhood of the flat inlet, retaining a true open sleeve. For large $M$ one has $Y\cdot N<0$ throughout that neighborhood. There the whole transformed shape, including each old rank-one flat point, is positive definite. On the remaining compact interior portion $\kappa_{\min}$ has a positive lower bound, so the $|Y|^2\kappa_{\min}$ term dominates $2Y\cdot N$ uniformly. This establishes strictly positive shape on the full transformed candidate disk. The true negative-curvature shoulder before the inlet stays outside this chart and is glued in the original world. A second flat patch where $N_z>0$ requires a different chart or a separate test of (1).

For the known $.24$ shoulder even the sign of the vertical limit is quantitative. On its final $.21$, $|n|\ge .814(.46)^2(.36)$, where $n$ is the meridian second form entering $N_{z,s}=m e_z+nT_z$ and $n<0$. Here $|m/n|\le[2(.814)(.46)(.36)]^{-1}$, $|e_z|<.065$ and $T_z>.83$. Thus $N_{z,s}<-.036$ there and $\max N_z<-.0075$ at the original rim. It follows that sufficiently short true extensions preserve, for example, $N_z<-.007$. A large $M$ supplies a mathematical regularization even when a much smaller measured value gives better numerical conditioning. The rest of the unknown cap has no asserted quantitative uniform eigenvalue lower bound. The transform tends to the identity on bounded world sets as $M\to\infty$. If the original rim Gauss curve is a strictly increasing longitude graph, its transformed curve is still one for large $M$ by $C^1$ closeness on the actual hard rim. The transformed pole-side Gauss map is then one-to-one on the disk for large $M$: its interior has positive orientation, its boundary is a simple degree-one curve, and its total spherical area is close to the original value strictly between $0$ and $4\pi$. The degree counts on the two complements differ by one and cannot contain an additional complete sheet.

For direct construction use the two **transformed** physical hard pieces and a regular candidate normal $\widehat N$; taking the old $N$ as the transformed normal would change this problem. In its spherical domain let $\widehat X=h\widehat N+\nabla h$, with $\widehat R=\nabla^2h+hI>0$, and set
\[
 W=e_z/M+Q_0\widehat X/M^2,\qquad
 X=W/|W|^2-Me_z,\qquad
 \mu=M^2|W|^2=1-2\widehat X_z/M+|\widehat X|^2/M^2 .
 \tag{2}
\]
Exclude $W=0$ on the chosen patch. For $\widehat M=[\widehat N_u/P,\widehat N_x/\lambda]$, a positive radius tensor realizes the original metric exactly if and only if
\[
 \widehat R=\mu(\widehat X)(\widehat M\widehat M^T)^{-1/2}
\]
throughout this chart. The only nonlinear coefficient here is the displayed convex quadratic in $(h,\nabla h)$. The normalized original first form of any candidate is $(\widehat R\widehat M)^T(\widehat R\widehat M)/\mu^2$. All transformed hard Cartesian two-jets are evaluated from the same smooth diffeomorphism; in a regular support chart the preceding linear matching conditions therefore also apply at the physical flat inlet. Conversely (2) restores the original six hard traces. Local regularity of this new chart supplies neither a solution of the radius equation nor the global two-sided normal tube of the reconstructed original sphere. In particular a curvature bound in the transformed world cannot replace full bounds or ordered-pair checks after (2).
