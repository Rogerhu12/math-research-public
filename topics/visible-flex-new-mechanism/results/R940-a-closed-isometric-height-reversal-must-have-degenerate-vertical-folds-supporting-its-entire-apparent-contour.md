# A closed isometric height reversal needs degenerate vertical folds on every exposed side

Suppose two marked closed \(C^3\) embeddings have the same first form and the same two horizontal coordinate functions \(P=(x,y)\). Write them \(X_j=(P,h_j)\). Choose a global vertical reflection if needed so that the same material orientation induces their exterior orientations. Assume corresponding positive Gaussian curvature points have the same exterior convex or concave sign, a necessary condition if the embeddings occur in one exact \(C^2\)-continuous movie. The intermediate poses need not share the projection.

If the two embeddings do not then differ by just a constant height, there are material points where \(dh_1=-dh_0\ne0\) and the tangent plane is vertical. Let \(F\) be the compact set of all such vertical tangencies. Let \(F_{\rm deg}\) consist of the points in \(F\) at which \(K=0\) or the normal curvature in the vertical tangent direction vanishes. Then
\[
                 \operatorname{conv} P(F)=
                 \operatorname{conv} P(F_{\rm deg}).              \tag{1}
\]
Thus every horizontal supporting direction of the changing apparent contour must be supported by at least one degenerate point. When \(K<0\) on \(F\), the projected contour is otherwise regular, and all its singularities are ordinary cusps, a convex hull with interior requires **at least four cusps**. In particular complete circular negative necks with parallel axes cannot simply reverse while all their rigid neighbors translate axially, even if the rigid neighbors are nonrotational or the projected mouth disks overlap.

## A changing sheet cannot avoid vertical tangencies

The shared forms give \(dh_1^{\otimes2}=dh_0^{\otimes2}\). The sign of \(dh_1\) relative to \(dh_0\) is constant on each connected component of \(\{dh_0\ne0\}\). On a component \(U\) with minus sign the two spatial maps differ by a horizontal-plane reflection and a vertical translation. The material choice of exterior orientation therefore reverses the signed second form there. In particular \(K\le0\) on \(U\). Its boundary is contained in \(\{dh_0=0\}\), where the tangent plane is horizontal. The subset with vertical tangent in any such component stays away from this boundary. The union \(F\) is closed as well: at a limiting vertical tangent \(|dh_0|_g=1\), so the sign is defined there and still negative.

Suppose \(U\) has no vertical tangencies. The vertical normal component is bounded away from zero on its closure by compactness, and has fixed sign there. In the local coordinates \(x,y\) put \(q=(h_x,h_y)\) for \(h=h_0\). Extend \(q\) by zero outside \(U\); it vanishes on the boundary and is locally Lipschitz across it. Indeed near a boundary point the horizontal projection is a coordinate chart and the original smooth gradient vanishes on \(\partial U\). Differences across the boundary are bounded by the Lipschitz bound times distance to it. The extension is zero on a neighborhood of every vertical tangent. On \(U\), put \(D=\det D^2h\le0\). The identity \(dq_1\wedge dq_2=D\,dx\wedge dy\) there and Stokes on the closed material surface give \(\int_U D\,dx\wedge dy=0\). Weak derivatives of the zero extension vanish almost everywhere off \(U\), including any positive-area boundary. The fixed sign of the projected area form on \(U\) gives \(D=0\).

A second integration proves \(q=0\). In projected charts one has the distributional identity
\[
  2D=-\partial_{xx}(q_2^2)-\partial_{yy}(q_1^2)
                          +2\partial_{xy}(q_1q_2).
\]
It follows by the product rule and \(\partial_xq_2=\partial_yq_1\), which the zero extension also satisfies. This calculation can be made on all sheets at once: push the compactly supported fields forward by \(P\), summing their contributions with the common projected orientation; or use a partition of unity over projection charts on the compact closure. Testing with \(|P|^2\) (and a compact cutoff identically one on the image) yields \(\int_U |P|^2 D\,dx\wedge dy=-\int_U|q|^2dx\wedge dy\). This contradicts \(dh_0\ne0\) on \(U\). Each changing component therefore contributes a point of \(F\). If there are no changing components, \(dh_1=dh_0\) everywhere and the assertion about the constant height follows.

## Supporting a contour by ordinary negative folds is impossible

Fix a horizontal support direction \(e\), write \(w=e\cdot P\), and \(x\) for the perpendicular horizontal coordinate. Suppose every foot at the maximum \(w_*\) on \(F\) has \(K<0\) and nonzero vertical normal curvature. The projected contour is regular at each such ordinary fold. In detail, use some horizontal normal direction to write the surface as a graph of a horizontal coordinate over a horizontal parameter and vertical height \(z\). The fold is the vanishing of the graph derivative in \(z\), with nonzero second derivative in \(z\), so the implicit function theorem makes its projected curve regular. At a support maximum its tangent must be perpendicular to \(e\). The surface normal is thus parallel to \(e\), and the graph can in fact be written \(w=f(x,z)\). If \(w=m(x)\) on the projected fold, differentiation of \(f_z=0\) gives
\[
                 m''=\frac{\det D^2f}{f_{zz}} .
\]
At the maximum \(m''\le0\); the numerator is strictly negative, so \(f_{zz}>0\). It follows by compactness that in a whole strip \(w>w_*-\epsilon\) **every changing vertical tangent** is, in these same coordinate directions, a strict left turn of its section \(x=\mathrm{constant}\): \(w\) has a strict local minimum as a function of \(z\). Points on unchanged sheets can have either turn.

Take a regular section \(x=x_0\) arbitrarily near one of the supporting feet and a regular cut \(w=c\) in this strip below the resulting minimum. The fold graph over \(x\) ensures a changing minimum persists for these choices. The common horizontal projection makes the section and cut precisely the same on the material surface at both endpoints. The component of the section in \(w\ge c\) containing the minimum is a compact simple plane arc with both ends on the cutting line, or a simple closed plane curve. Regular section and cut values exist by Sard; this use needs no smoothness in time.

On this planar arc or circle the horizontal coordinate \(w\) is identical in the two embeddings. Every rightmost point of any of its right superlevel arcs has *the same* vertical tangent orientation at both ends: it must be a vertical tangency, and a changing one could only be a local minimum. The sign of the difference of the two endpoint heights of such an arc is its orientation at a rightmost foot. This is the Jordan arc argument in the [rotational endpoint theorem](R940-two-rotational-poses-in-any-exactly-isometric-closed-movie-must-be-the-same-marked-rigid-shape.md#a-superlevel-arc-determines-the-order-of-its-ends). Isolate the selected left minimum from coincident critical values, if necessary by shifting the common horizontal coordinate on both plane traces just in its small neighborhood, with its two cutoff transitions away from stationary points. This leaves both curves simple and creates no rightmost foot there. The two child arcs and their parent have the same ordered endpoint-height signs \(s_1,s_2,s\) in the two embeddings. Noninterleaving of their four heights forces the short left turn to have sign \(s_1+s_2-s\) in both. If a section is a circle and the minimum cuts its only remaining arc, the sign comes directly from that one right arc. These facts contradict \(dh_1=-dh_0\) at the selected left turn. For the full proof with the auxiliary shift and without distinct-height hypotheses see the [four-foot ordering argument](R940-two-rotational-poses-in-any-exactly-isometric-closed-movie-must-be-the-same-marked-rigid-shape.md#a-left-turn-is-pinned-by-its-two-right-turns).

Since no direction can have exclusively ordinary negative supporting feet, the support functions of the two compact sets in (1) are equal. If \(K<0\) on \(F\), the Gauss map is locally invertible there, the preimage of the horizontal normal circle is a compact 1-manifold without boundary, and the changing choices select entire components. On each circle the signed normal curvature in the vertical direction is continuous; at ordinary cusps its zeros are simple and hence even in number on that circle. With finitely many ordinary cusps and nonempty convex-hull interior, (1) requires at least three noncollinear cusp images; the even total number is at least four.

## Complete parallel necks with rigid pieces

Consider finitely many true circular collars with parallel axes, horizontal planar lips and arclength meridians \((r_i(s),z_i(s))\). On each changing collar \(r_i>0\) decreases and then increases with a single interior minimum or a minimum plateau, and the height derivative is of a single nonzero sign in its interior. Reverse its height about a horizontal plane, keeping the horizontal positions of the original labels. Let the remaining compact surface pieces move by independent translations in the vertical direction, consistently with the marked lips. **If any collar reverses in this way, the two full collections cannot both form closed embeddings.** No convexity, number of radial turns in the rigid pieces, or positive-curvature sign tests on those pieces are needed.

To see this directly even for degenerate minima, choose a horizontal coordinate in which the center of some changing collar is furthest right. Cut by a common regular vertical plane at perpendicular coordinate close to that center. Retain only the half to the right of a vertical line a little to the right of **all** the changing axis centers, but to the left of the chosen collar's right waist branch. Every visible circle intersection from another changing collar is its right branch \(w=w_i+\sqrt{r_i(s)^2-d_i^2}\), where \(d_i\) is the perpendicular offset of the cutting plane. In this half the square root is positive and strictly increasing in \(r_i\), hence such a section has no local rightmost point in its changing interior (a minimum plateau still has a route to larger radii on both sides). The material section is common because all horizontal projections agree. The previous right-arc ordering now contradicts the changing waist sign. This covers overlapping projected footprints and also nonseparating collars. In the one-neck case it applies in particular to **any** two rigid caps joined to the respective circular ends: they may be nonrotational and may cross the axis repeatedly. What this excludes is the prescribed axial sliding of these full lips and the reversal of the whole neck, rather than a return that physically tilts or bends its rigid seats.


## A negative annulus with four exposed cusps and its actual radius cost

A concrete local change produces precisely the missing singularities. In units \(a>0\) take horizontal circle sections
\[
 X(z,\theta)=(vz\,e_x+r(z)n(\theta),\,z),\qquad
       r(z)=a+\tfrac12 b z^2,\quad b>0,\ v>0 .
\]
Take a compact interval longer than \([-v/b,v/b]\) in each direction. Reflection across a horizontal plane gives the second exactly isometric embedding of this annulus. Its height is monotone before reflection and its Gaussian curvature is everywhere negative. This is an open return, with its radial and diameter costs specified below.

In general \(K=-r''/[r(1+(r'+v\cos\theta)^2)^2]\). Vertical tangencies occur at \(z=-(v/b)\cos\theta\). With \(u=\cos\theta\) and \(\gamma=v^2/(ab)\), their scaled projection is
\[
 x/a=(1-\gamma)u+\tfrac12\gamma u^3,\qquad
 y/a=(1+\tfrac12\gamma u^2)\sin\theta .
\]
The derivative of this plane curve is a scalar times the unit angular tangent. That scalar divided by \(a\) is \(1-\gamma+\tfrac32\gamma u^2\). For \(\gamma>1\) there are four simple zeros and ordinary semicubical cusps: at a zero the second derivative is a nonzero multiple of the tangent, and the third derivative has a nonzero independent normal component. For \(\gamma=2\) the four tips simultaneously attain the coordinate bounds \(|x|/a\le2/(3\sqrt3)\), \(|y|/a\le(4/3)\sqrt{2/3}\). Their convex hull is the whole rectangle of those bounds, so **every supporting direction** in (1) sees a true cusp. The four cusp germs occur on one genuine smooth embedded strict-saddle annulus.

The full quadratic example cannot meet \(D/R\le10\). If \(1<\gamma<8/5\), the largest \(|x|\) on the contour is strictly attained at \(u=\pm1\), both ordinary folds: for a cusp cut to compete requires
\[
 |1-\gamma/2|\le (2/3)(\gamma-1)\sqrt{2(\gamma-1)/(3\gamma)} .
\]
On \(1<\gamma<2\) the left side decreases and the right side increases, with equality at \(8/5\). Consequently an entire contour passing the supporting-direction test must have \(\gamma\ge8/5\). At \(z=0,\ \theta=\pi/2\), put \(t=ab\). The maximum absolute principal curvature there is
\[
 \frac{\lambda}{a},\qquad
 \lambda=\frac{1+(\gamma-1)t+\sqrt{[1+(\gamma-1)t]^2+4t}}2 .
\]
For example, in the orthonormal frame from the angular tangent and its orthogonal complement the shape entries there are \(-1/a,-v/a,(1-\gamma)b\), up to simultaneous normal sign and off-diagonal sign. The two far ends of the full fold window \(z=\pm v/b\) each carry their entire circles. Their opposite extreme horizontal points give \(D/a\ge\sqrt{(2+3\gamma)^2+4\gamma/t}\). Both bounds increase with \(\gamma\ge8/5\) for fixed \(t\), so substitute \(8/5\). Then \(t=\lambda(\lambda-1)/(1+.6\lambda)\); writing \(q=\lambda-1>0\) gives the following necessary price for **any** closed surface containing the full annulus at that pose:
\[
 (D/R)^2\ \ge\ 60.32+96.32q+46.24q^2+10.24/q
 \ >\ 60.32+2\sqrt{96.32\cdot10.24}>11.09^2 .
\]
Here \(R\) is a two-sided reach and \(D\) is the diameter at the stated pose, so the direct exclusion relative to the problem's \(D_0\) applies when this is the initial pose. This estimate uses actual full circles and a true local principal curvature. It does not price a smaller spatial cusp patch, a neck with variable lateral acceleration, or another return that changes its profile outside the cusp neighborhoods.
