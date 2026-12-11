# R1921 Two coordinate signs force embedding and make reach equal to the focal radius

Let M be a compact connected surface without boundary and let
\(F=(x,y,z):M\to\mathbb R^3\) be a \(C^2\) immersion with a continuous unit normal \(n=(n_x,n_y,n_z)\). Assume only
\[
 x n_x\ge0,\qquad y n_y\ge0.                                  \tag{1}
\]
Put \(K=\max_M\max(|\kappa_1|,|\kappa_2|)\). Then F embeds M as a sphere and
\[
 |n_x|\le K|x|,\qquad |n_y|\le K|y|,\qquad
 {\rm reach}(F(M))=1/K.                                       \tag{2}
\]
There are no mirror hypotheses. No condition on \(zn_z\), Euclidean radial support, genus, or global distances is needed. The signs may be imposed in any one orthonormal coordinate system.

For the moving counterturn constructions, after verifying regularity, (1) and the principal curvature bounds on all the filling sectors suffice to eliminate the separate global rolling test. The actual R1905 belt and all its extruded meridians already satisfy (1) in the supplied axes. The missing faces of an arbitrary completion, including that of R1917, are not asserted to satisfy these local conditions.

## A sign on the plane follows from compactness

We first prove automatic embedding under the weaker hypotheses that F is a \(C^1\) immersion and n is \(C^1\). This version will be used on the parallel surfaces. All compactness arguments take place on the material manifold, so they also apply before injectivity is known.

If \(x=0\), we claim \(n_x=0\). Otherwise reverse the first coordinate if necessary to have \(n_x>0\) at the point, and write the local surface as \(x=f(y,z)\). Then \(f\ge0\) in this neighborhood by (1), and
\[
 y f_y=-y n_y/n_x\le0 .
\]
From a zero of f, hold z fixed and move toward increasing \(|y|\), choosing the positive direction if initially on \(y=0\). The function stays zero, so at each such point both derivatives vanish by local minimality. The unit normal is \(e_x\) throughout the segment. The continuation cannot end at finite \(|y|\). Indeed the lifted straight segment has the corresponding finite length in the induced metric, hence has a limit on compact M, and the same plane graph argument continues it at that limit. This would allow unbounded \(|y|\), a contradiction. The argument for \(n_y=0\) on \(y=0\) is identical. Consequently
\[
 x n_x+y n_y>0 \quad\text{whenever }(n_x,n_y)\ne(0,0).          \tag{3}
\]

## Tilted height separates all sheets

Put \(R=\sqrt{x^2+y^2}\). Points on the vertical axis have vertical normal, hence are isolated there by local graph coordinates \((x,y)\). The set of axis points is finite. On \(R>0\) use the circle-valued angle \(\phi\) of \((x,y)\) and set
\[
 u=z-\epsilon n_z R^2,\qquad
 W=n\times(-y,x,0)/R^2 .
\]
Here W is a tangent direction on the immersed sheet, transferred to M by \(dF\). It is nonzero since
\[
 D_W z=(x n_x+y n_y)/R^2,\qquad D_W R^2=-2n_z.
\]
Moreover \(D_W\phi=0\), while
\[
 D_W u=\frac{x n_x+y n_y}{R^2}
           +\epsilon(2 n_z^2-R^2D_W n_z)>0                    \tag{4}
\]
for a single sufficiently small \(\epsilon>0\). In fact, taking B to bound the norm of \(dn\) in the induced metric, the error \(R^2|D_W n_z|\) is at most \(B R\sqrt{1-n_z^2}\) by \(dn\perp n\). On a neighborhood of all vertical normals the parenthesis is strictly positive. On the remaining compact set the first term has a positive minimum by (3). The differential of \(\phi\) is nonzero since its tangent gradient has length \(|W|\), so \((\phi,u)\) is a local coordinate map.

At an axis point with upward normal, the height z in the plane graph is nonincreasing on every small outward ray. This follows from
\(R\,\partial_R z=-(x n_x+y n_y)/n_z\).
For u the decrease is strict with strictly negative radial derivative for all sufficiently small positive R, by the additional term \(-2\epsilon R n_z-\epsilon R^2\partial_R n_z\). At a downward normal the corresponding derivative is positive. Thus the only possible extrema of u are these strict axis maxima and minima. In particular there must be axis points of both types.

For detail on the number of sheets, remove the finite axis set. The remaining surface is connected. From any point lift a constant angle while increasing u by the local coordinates (4). A maximal lift ends at an axis maximum. Indeed its parameter u is bounded by compactness. If a sequence near the increasing end converged to a nonaxis point, an inverse coordinate rectangle there would continue the lift past its endpoint, by uniqueness on overlaps. Its accumulation set is therefore contained in the finite axis set, and is connected as an intersection of nested compact connected closures of terminal segments. Its single limiting point must be a maximum by the radial derivative there. Similarly the decreasing end is an axis minimum.

The endpoint assignment is locally constant. Follow a compact segment of the lift by a finite chain of inverse coordinate rectangles into a small punctured neighborhood of its terminal axis point. Nearby initial data follow the same chain up to this neighborhood, where the radial derivative ensures continuation to that very point. Connectedness now gives one common maximum and one common minimum. Every axis point occurs as one of these endpoints by its own graph. Near the maximum there is only one branch per angle. By continuation, for each angle there is exactly one point at each intermediate u. The regular part is thus a cylinder with one point added at each end, giving the sphere.

Along each fixed-angle fibre z is nondecreasing by (4). If two different u values had equal z, the intervening interval would have \(D_W z=0\), hence vertical normal everywhere by (3). The sign of \(n_z\) is then constant and \(u=z-\epsilon n_zR^2\) forces different radii. Therefore the two spatial points cannot coincide. The axis points themselves have different heights, and compactness upgrades injectivity to embedding.

## Bound each normal component by its distance to the plane

Return to \(C^2\) regularity. We have \(K>0\), since a surface of constant normal cannot be a compact boundaryless immersion. First, near \(x=0\) the coordinate x has nonzero tangential gradient. Use its gradient curves parametrized by x. Their velocity in the surface metric has norm \(1/\sqrt{1-n_x^2}\) and
\[
 |d n_x(V)|\le K\sqrt{1-n_x^2}\,|V| .
\]
Integrating from \(n_x=0\) on the plane gives \(|n_x|\le K|x|\) there and on a neighborhood, using compactness of the zero set. 

Suppose the bound fails. Then the positive ratios \(x/n_x\) with \(n_x\ne0\) have a minimum \(a<1/K\) attained away from the zero set. This follows by compactness and the preceding neighborhood bound. After a coordinate reversal take \(x>0\) at a minimizer. The function \(x-a n_x\) has a zero local minimum. The image of \(dF-a\,dn\) is the entire tangent plane because \(aK<1\), so its vanishing x component forces \(n=e_x\). In particular \(x=a\).

We claim that at **every** such point the local graph \(x=f(w)\), \(w=(y,z)\), satisfies \(f\ge a\) nearby. Its gradient vanishes there, and its Hessian there has operator norm at most K. Choose a small convex coordinate neighborhood with Hessian norm bounded by \(K'<1/a\). Write \(P(w)=(f(w),w)\). The local centres
\[
 C(w)=P(w)-a n(w)
\]
have first coordinate nonnegative by minimality of a. Their projection to w coordinates is a local diffeomorphism at the given point by \(aK<1\). For any two parameters in this neighborhood Taylor's inequality gives
\[
 \begin{split}
 |P(v)-C(w)|^2
 &=a^2+|P(v)-P(w)|^2+2a\, n(w)\cdot(P(v)-P(w))\\
 &\ge a^2+(1-aK')|v-w|^2 .
 \end{split}
\]
For each nearby v choose w so \(C(w)\) has transverse coordinates v. The first coordinate of \(P(v)-C(w)\) is positive by continuity at the given point, hence is at least a. This proves the claim locally, without any prior use of reach.

Now increase \(|y|\) at fixed z as in the initial plane argument. The graph cannot increase, so remains equal to a. By the local lower bound the normal stays \(e_x\). At a finite endpoint of the continuation the same equality and normal would hold, so the unbounded continuation again contradicts compactness. This proves the first component bound. Interchange the coordinates for the other.

## Normal tube

For \(|s|<1/K\), the map \(F_s=F+s n\) is a \(C^1\) immersion with the same \(C^1\) unit normal. Both signs (1) persist since
\[
 (x+s n_x)n_x\ge (1-|s|K)x n_x
\]
and likewise in y. Thus each individual parallel surface is embedded by the first part.

We also need to exclude intersections of different parallel levels. If the normal map fails to be injective in the indicated open tube, take the smallest value d of \(\max(|s|,|t|)\) at a repeated image. Such a positive minimum is attained by compactness on a closed smaller tube containing a repeat and local invertibility of \((p,s)\mapsto F(p)+s n(p)\) there. If one level has magnitude below d, its open inverse neighborhood permits moving the other level slightly inward while retaining a repeat with smaller maximum. Thus both magnitudes are d. The repeated point cannot lie on the original surface by this same argument. Equal signs have already been excluded by embedding of the individual levels. Opposite signs are impossible because the positive and negative normal segments from an embedded connected closed surface start on different sides and cannot hit the original surface up through distance d. Hence the normal map is injective. Every nearest point of an off-surface point is a normal foot, giving reach at least \(1/K\).

For completeness, if a radius \(\rho>1/K\) had unique nearest points throughout the open distance tube, its nearest-point projection would be continuous by compactness. The map taking a tube point to its foot and signed normal displacement is continuous and injective into \(M\times(-\rho,\rho)\), hence open by invariance of domain. Its image is also relatively closed, by reconstructing the spatial limit from any limiting foot and displacement and using uniqueness there. Thus each point \(F(p)+s n(p)\), \(|s|<\rho\), has foot p. The resulting two tangent-ball inequalities give
\(2|s|\,|n(p)\cdot(F(q)-F(p))|\le |F(q)-F(p)|^2\).
Passing to a tangent direction and then taking \(|s|\uparrow\rho\) bounds every principal curvature magnitude by \(1/\rho\), a contradiction. This finishes (2).
