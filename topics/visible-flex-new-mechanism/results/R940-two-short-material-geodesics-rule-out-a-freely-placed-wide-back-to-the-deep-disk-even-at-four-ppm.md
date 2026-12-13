# Two short initial geodesics obstruct even a freely placed wide back

Keep the initial [two-disk hairpin](R940-a-deep-material-core-a-second-exact-disk-and-an-area-test-for-the-hairpin-return.md). Its front material disk has radius \(a=3.64\). Choose the smooth convex back development to contain a closed round \(a\)-disk about zero, with a collar. This choice is possible since the outer domain contains the disk of radius \(A=3.67\), and the smooth convex inner approximations can converge in Hausdorff distance. Choose both smoothings equivariant under reflection of the signed longitudinal parameter. On the initial front and back use the original registration at the four labels \((0,\pm a)\).

The two mirror curves linking the matching labels have initial length
\[
                       L=2(A-a)+\pi r+o(1),\qquad r=1.006.
\]
They run along the front to the transverse lip, around the edge semicircle, then back to the back label. They are fixed curves of the mirror isometry, hence geodesics. Their length converges by the \(C^1\) convergence of the smoothed levels in symmetric regular transverse charts. Take \(3.22043<L<3.22046\). Both curves prolong inside both prescribed disks along their diameters.

Keep the terminal front disk with its specified quarter rotation. Its two labels have the same vertical outward radial tangent and equal height. Their separation tends to \(2u\), \(u=1.019\). The back is the wide material cylinder of the previous construction, allowed an **arbitrary terminal spatial rigid motion**. Its longitudinal curvature everywhere is at most \(1/\rho\), with \(\rho=u+2r=3.031\), also after the original turn smoothing. Indeed its longitudinal speed along the original generator is \(1+r\omega'\), and \(\omega'\le1/(u+r)\). All unit-speed developed straight segments on the back thus have space curvature at most \(1/\rho\). The material registration on the convex back patch can also change. Any closed terminal surface in the theorem has reach at least one.

## The exact obstruction and the fixed-height price

For a unit-speed space arc of length \(l<\pi\rho\) and curvature \(\le1/\rho\), its chord has length at least \(2\rho\sin(l/(2\rho))\), and the directed chord makes angle at most \(l/(2\rho)\) with either forward endpoint tangent. The first inequality follows by projecting all tangents onto the middle tangent. For the second put \(\alpha=l/(2\rho)\), \(T=T(0)\). For any unit \(n\perp T\), the projection on \(\sin\alpha\,T-\cos\alpha\,n\) at station \(s\) is at least \(\sin(\alpha-s/\rho)\), by the tangent angle bound. Its integral is zero. Taking all \(n\) gives the stated circular cone.

In an exact extension the back diameter is intrinsically straight in its own development, under any registration. Its oriented space chord gives a unit axis \(e\), with half-length at least \(\rho\sin(a/\rho)\). At the two feet the respective incoming tangents directed into the back make angle at least \(\beta=\pi-a/\rho\) with the respective signed axes \(e,-e\). The two initial mirror geodesics remain geodesics in this terminal world. Their initial directions there agree. At arclength \(s\) the half-difference of their tangent projections on the signed axes is at most \(\sin(\min(s,\pi/2))\). Reversing the estimate from the end gives the second upper bound \(\cos(\max(\beta-L+s,0))\). Thus the increase in the terminal half-chord along \(e\) is bounded by the integral of the lesser of these two quantities. The required increase is at least
\[
                             d=\rho\sin(a/\rho)-u-o(1)>1.8069 .
\]
In the overlapping range the integral is \(1+\sin\beta-2\cos((L+\pi/2-\beta)/2)\). This requires length \(>3.3859\) for sufficiently small smoothing. The limiting threshold is \(3.3860334\ldots\). These inequalities are invariant under translation, rotation and reflection of the whole back.

If the back retains its original position and the same quarter rotation, the terminal vertical drop is \(q=a-\pi u/2+\rho\cos(a/\rho)>3.13505\) up to an arbitrarily small smoothing error. The starting tangent points up, and the angle from the last tangent to downward is \(\alpha=\pi/2-a/\rho\). The terminal chord length exceeds \(\pi+\alpha\), so projecting on the downward axis costs in addition the two disjoint endpoint deficits \(\pi\) and \(\alpha-\sin\alpha\). The required geodesic length exceeds \(6.2850\). If the back keeps its initial developed labels, the drop is instead \(a-\pi u/2+\rho\) and the last tangent is horizontal, requiring length \(>8.7827\).

## A finite obstruction with four parts per million of metric error

Suppose both full surfaces satisfy the relative metric window \(1\pm e\) to one common material tensor, \(e\le4\cdot10^{-6}\). Their intrinsic length ratio then lies in \([1/\lambda,\lambda]\), where \(\lambda=\sqrt{(1+e)/(1-e)}<1.00000401\). The argument below only uses this ratio. In particular it does not transfer the geodesic equation between the two worlds. Allow any re-registration mapping the original complete convex back development onto a convex terminal patch of the wide back. Distances in these two developments also satisfy the same length window because their straight joining segments stay inside the respective patches.

Divide each initial mirror geodesic into 64 equal intervals of length \(h=L/64\), and add one more interval inside each material disk at either end. For any triple of consecutive images in the terminal world let \(p\) be its middle point, and \(m\) the midpoint of the terminal intrinsic shortest line between its extremes. The true endpoint distance is between \(2h/\lambda\) and \(2\lambda h\). Indeed subsegments of the original geodesic of these lengths minimize locally and globally: the intrinsic injectivity radius of a closed reach-one surface is at least \(\pi\), by the curvature bound, the injectivity-radius alternative and the total curvature bound for a closed space geodesic. The same facts apply to the terminal surface. The three terminal points form a small comparison triangle of curvature at most one. Spherical comparison at the midpoint gives
\[
  d(m,p)\le\delta=\arccos\frac{\cos(\lambda h)}{\cos(h/\lambda)}<.000202.
\]
To see the direction, in the spherical comparison triangle the sum of the two endpoint cosines is twice the cosine of the half-base times the cosine of the distance to its midpoint. The CAT(1) inequality bounds the true midpoint distance from above. All sides and their sum lie strictly in the comparison range. For a \(C^2\) surface use smooth approximations in \(C^2\), with curvatures and uniform lower reach arbitrarily close to the stated bounds, then pass to intrinsic distances. The numerical upper bound also follows from \(1-\cos\delta\le(\lambda^2-1)h^2/(1-h^2/2)\).

Let \(V=X_++X_--2p\) be the second difference of the space positions. Its component normal to the surface at \(p\) has magnitude at most \((\lambda h)^2\), by the two tangent-ball chord inequalities. For the tangential component subtract the analogous second difference based at \(m\). On the terminal shortest line parametrized by \(s\in[-\alpha,\alpha]\), \(\alpha\le\lambda h\), the acceleration is normal with magnitude at most one. The difference of the oriented normal from that at \(p\) is at most \(|s|+\delta\). Integrating acceleration against \(\alpha-|s|\) therefore gives
\[
 |P_{T_p}V|\le 2\delta+(\lambda h)^3/3+\delta(\lambda h)^2 .
\]
Every space chord of a single step has length in \([2\sin(h/(2\lambda)),\lambda h]\subset[.050313,.050321]\), by the short-arc bound on its minimizing line. Combining the perpendicular components of \(V\) by the Euclidean norm and using \(|V|^2=(l_1-l_2)^2+4l_1l_2\sin^2(\theta/2)\) shows that consecutive chord directions turn by at most \(\theta<.05113\).

Write \(S\) for the terminal *developed* distance of the two back feet. It is in \([2a/\lambda,2a\lambda]\). The extra step from either endpoint into the back makes developed angle \(\phi\) with the full diameter chord toward the opposite foot, where
\[
  1-\cos\phi\le\frac{\lambda^2(2a-h)^2-(2a/\lambda-\lambda h)^2}
                       {4ah/\lambda^2}
             \le a(\lambda^4-1)/h,\qquad \phi<.049 .
\]
This follows from the cosine law at that endpoint using the three developed distances. Developing each of these straight chords into space changes its angle relative to its endpoint tangent by at most its length divided by \(2\rho\). Consequently the **space direction** of the extra step makes angle at least \(\pi-\lambda a/\rho-.049-\lambda h/(2\rho)>1.883\) with the appropriate signed axis of the full back space chord. On the front, the extra steps leading out of the two straight legs have exactly the same direction.

For step \(i=0,\ldots,63\), the signed mean projection of the two unit chord directions is bounded by
\[
  v_i=\min\{\sin(\min(\pi/2,(i+1)\,.05113)),
                    \cos(\max(0,1.883-(64-i)\,.05113))\}.
\]
Both lengths differ from \(.050317\) by at most \(.000004\). Their signed mean displacement projection is thus at most \(.050317v_i+.000004\), including when \(v_i<0\). The [integer Taylor sum](../scripts/r940_price_the_two_short_bridges_to_a_freely_placed_wide_back.js) bounds the sum of all 64 terms by \(1.799996\). But the two feet of the back chord must gain at least \(\rho\sin(a/(\lambda\rho))-u-o(1)>1.8069\) over the initial front half-chord. This contradiction excludes four ppm for all the stated placements and registrations. Altering the initial bridge geometry or the curvature of the actual back removes hypotheses of this result.