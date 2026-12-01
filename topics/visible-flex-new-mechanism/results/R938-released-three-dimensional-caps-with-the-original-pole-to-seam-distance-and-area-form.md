# R938. Released three-dimensional caps with the exact initial pole-to-seam distance and the original area form

**Proved for a new explicit initial immersion.** There is a continuous family of closed \(C^2\) embeddings retaining its full original material area element, both required endpoint amplitudes, and reach \(>.1D\) throughout. The starting metric has two macroscopic negative-curvature rings. The ending caps replace the entire former planar rim and fillet by genuine rounded three-dimensional caps. On either side the maximum intrinsic distance to that side's belt seam is **exactly the same at the two endpoints**. The original pole can be marked to attain this value at both ends. Moreover every initial belt-to-belt distance is its flat-cylinder distance as in the preceding construction. These statements remove the particular short-cap obstruction of the narrow horizontal rim. They do not bound the Gram error on the full caps or guarantee the other marked distances.

## The physical shape and its signed offsets

Use \(h=.01,\ d=.0005,\ R=.235,\ r=.24,\ b_e=.035,\ l=.47,\ B=.018\). Keep the original closed-oval belt \(K_s=(1-s+sr)B_2+scE\) of perimeter \(2\pi\), where \(E\) has semiaxes \((1,b_e)\) and \(c=2\pi(1-r)/|\partial E|\), \(1.10<c<1.195\). The marked belt uses horizontal physical arclength and height \([-h,h]\). Add a common straight length \(d\) above and below it. The next actual ring of height \(L>0\) has horizontal parallel offset
\[
 b_L(z)=B(L/l)^2\sin^4(\pi z/L),\qquad 0\le z\le L .
\]
Its area on each side is \(I(L)=2\pi\int_0^L(1+b_L)\sqrt{1+b_L'^2}\,dz\), a strictly increasing smooth function of \(L\) by the substitution \(z=Lx\). Its total meridian length is at most
\[
 L+\tfrac12\int b_L'^2
   =L+\frac{5\pi^2B^2 L^3}{16l^4}.
\]
At the initial value \(L=l\) the two rings reproduce the fixed nonvanishing negative-curvature budget of [the macroscopic ring construction](R938-two-macroscopic-negative-curvature-rings-with-exact-parallel-lengths-and-common-area.md), with combined integral of the negative part \(>\pi\). The width and curvature of this initial region do not shrink in the construction.

Set \(P_s=K_s\ominus RB_2=(1-s+sr-R)B_2+scE\); it has positive analytic curvature, perimeter \(2\pi(1-R)\), and center zero. Write \(p_s\) for its gauge. Choose \(\delta=10^{-4}\) and a smooth increasing convex \(f\) on \([0,\infty)\) with \(f(0)=0\), \(0<f'\le1\) on \(x>0\), \(f'\equiv1\) above \(\delta\), and \(f\) flat to all orders at zero. For instance integrate a smooth nondecreasing step from zero to one on \([0,\delta]\) which is strictly positive on the interior and flat at both ends. Then \(x-\delta\le f(x)\le x\). For \(t>0\) form the symmetric three-dimensional convex core
\[
 C_{s,t}=\{(x,z): f(p_s(x))+f(|z|/t)\le f(1)\}.
\]
The gauge is smooth away from zero, and the flat composition is smooth at zero. The defining gradient is nonzero at every boundary point. Its equator is \(P_s\), its two unique apex points are \((0,\pm t)\), and its equatorial profile meets a vertical cylinder with zero first and second derivatives of horizontal displacement as a function of height. The upper half of \(\partial(C_{s,t}+RB_3)\) is the new **whole** upper cap beyond the ring, translated so that its equator is the ring's far end. Reflect it below. The parallel surface is smooth, since on the smooth convex core the outward parallel map is regular. This cap has no imposed narrow horizontal rim.

The reach of the assembled surface is at least \(R\). On the deep pieces all signed parallels, at signed distance \(v\in(-R,R)\), are the upper or lower halves of \(\partial(C_{s,t}+(R+v)B_3)\), smoothly embedded and strictly nested. Their equators stay at the same height and their horizontal sections there are \(K_s+vB_2\) in support-function notation, using inward parallels for negative \(v\). The preceding ring has \(\max|b_L''|\le4B\pi^2/l^2<1/R\), independent of \(L\), and \(\rho_s+b_L+v/\sqrt{1+b_L'^2}\ge r-R>0\). Its signed parallel height is strictly monotone, with the same two boundary heights for every \(v\), and its horizontal offsets at fixed height are strictly increasing in \(v\) by the calculation in the ring proof. The common straight cylinder has the same property. At either seam the normal footpoints from the two parametrizations coincide at the single shared latitude and cannot arise elsewhere. These signed parallels are embedded and pairwise disjoint over the entire surface, including opposite caps. This proves the reach assertion by the nearest-point normal characterization.

## Initial diameter and all belt distances

Set \(L_0=l\) and \(t_0=.0005\). This initial surface is rotational about the vertical axis, with ring and deep cap as just defined. The initial ring lies at distance at most \(\sqrt{(1+B)^2+(h+d+l)^2}<1.14\) from the origin. The initial deep cap lies at distance at most \(\sqrt{(1-R)^2+(h+d+l+t_0)^2}+R<1.14\), since its core fits inside that radius before adding its ball. Thus \(D<2.28\).

Let \(J\) be the pole-to-near-seam meridian length. In the initial unrounded core its meridian from equator to apex has radial decrease \(1-R\) and height increase \(t_0\). Its length lies in \([1-R,1-R+t_0]\) by monotonicity. Rounding by \(R\) adds exactly \(R\pi/2\) to that meridian length, by the plane parallel curve arclength formula and the outward normal's total turn of \(\pi/2\). Hence
\[
 1.60<d+l+(1-R)+R\pi/2\ \le J
 \le d+l+\frac{5\pi^2B^2}{16l}+(1-R)+t_0+R\pi/2<1.611.
\]
On a rotational cap every point reaches the seam along a meridian of length at most \(J\), and from the pole every such path requires at least \(J\) by the meridian coordinate's unit Lipschitz bound. The first meeting with the seam gives the same distance even if paths on the full closed sphere are allowed.

For the entire initial cap set \(T\) equal to meridian arclength measured from its belt seam, and \(p(T)\) equal to its ring radius. On the straight segment and new ring \(p\ge1\). At the deep cap entrance \(T_0\ge .47\). Thereafter the meridian tangent angle \(\beta\) starts at zero, is nondecreasing, and satisfies \(0\le\beta\le\min((T-T_0)/R,\pi/2)\) by the exterior rolling radius. For \(w=T-T_0\le\pi R/2\) this gives \(p\ge1-R+R\cos(w/R)\ge\cos(.47+w)\). For the second inequality the difference has derivative \(\sin(.47+w)-\sin(w/R)\) with at most one sign change from positive to negative, and both endpoint differences are positive. For \(w\ge\pi R/2\) we have \(p\ge1-R+\pi R/2-w>\pi/2-T\). Thus \(p(T)\ge\cos T\) whenever \(0\le T\le\pi/2\). The map to longitude and latitude \(\min(T,\pi/2)\) on the unit hemisphere is length nonincreasing. As in the preceding proof all cap excursions can be replaced by arcs of their seam. Every pair of marked belt points therefore retains its flat-cylinder distance in the initial full sphere.

## Use actual cap area as an equation

Let \(S(s,t)=\frac12|\partial(C_{s,t}+RB_3)|\) denote the area of one complete rounded deep cap. For fixed \(s\) the function is smooth and strictly increasing on \(t>0\), tends to infinity, and has at \(t=0\) the continuous limit
\[
 S(s,0)=|P_s|+\tfrac\pi2 R|\partial P_s|+2\pi R^2 .
\]
The limit is the parallel body of a planar convex disk. Its flat face contributes \(|P_s|\) and the outer quarter circle integrated around the rim contributes the two other terms. For strict monotonicity, \(C_{s,t}\) is a vertical dilation of \(C_{s,1}\) with nested sections. Surface area is nondecreasing under convex inclusion by the Cauchy projection formula. In the three-dimensional Steiner formula
\[
 S(s,t)=\tfrac12 |\partial C_{s,t}|+R M(C_{s,t})+2\pi R^2 ,
\]
the total mean curvature \(M\) is the spherical integral of the support function. Increasing \(t\) by \(\Delta>0\) strictly increases that support by at least a positive constant times \(\Delta\) on a fixed open set of directions near the north pole: every maximizing point there in the unit-height core has height greater than \(1/2\), and the vertical component of the direction exceeds \(1/2\). On other directions the increase is nonnegative. This proves \(\partial_t S>0\). Smooth dependence follows also by integrating over a smooth parametrization of the parallel of the known regular level surface. Unboundedness follows by projecting onto the vertical plane through a diameter of \(P_s\). The convex formulas used here follow from Steiner's formula and the intrinsic-volume projection formulas; see [Besau, Hoehner and Kur, IMRN 2021](https://doi.org/10.1093/IMRN/RNZ277), §§1 and 3.

Exclude the common straight collar from both sides of the following area equation. Fix \(A=I(l)+S(0,t_0)\). We have \(6.90<A<7.00\). For the lower bound use \(I(l)\ge2\pi l\), \(S(0,t_0)\ge S(0,0)=\pi(1-R)^2+\pi^2R(1-R)+2\pi R^2\). For the upper bound the initial core is in the radius-\((1-R)\) cylinder of half-height \(t_0\). Its half-area after rounding is \(S(0,0)+2\pi t_0\), and \(I(l)\le2\pi(1+B)(l+5\pi^2B^2/(16l))\). At all later times require
\[
 I(L)+S(s,t)=A .
\]

## Two genuine terminal positions bracket the full intrinsic inradius

On the final oval let \(L_{\rm hi}=.005\). At \(t=1.385\) the deep cap area is less than \(6.82\). Here is a bound accounting for the complete three-dimensional closure. The function inequality gives
\[
 p_1(x)+|z|/t\le1+2\delta .
\]
The core therefore lies inside the prism whose section in the \(xz\)-plane is a rhombus of half-diagonals \(a<1.201,\ T<1.386\), with transverse half-width \(w<.048\). Indeed before dilation the support extents are \(r-R+c<1.20,\ r-R+b_ec<.047\) and \(t=1.385\). Put \(s_d=\sqrt{a^2+T^2}<1.836\). The half-area of that prism after adding the full three-dimensional radius-\(R\) ball is
\[
 2aT+4ws_d+2\pi R(s_d+w)+2\pi R^2<6.82 .
\]
The two flat rhombus faces and the four side rectangles give the first two terms. For the linear term the prism's total mean curvature is half the sum of edge lengths times exterior angles, namely \(2\pi(s_d+w)\); the spherical term is common to convex bodies. Convex area monotonicity gives the bound for the actual deep cap. The new ring has \(I(.005)<.032\), so the area equation requires \(t>1.385\) at this height. Its actual apex is at vertical distance \(d+L_{\rm hi}+t+R>1.625>J\) from **every** point of its belt seam. Its intrinsic distance to that seam is therefore greater than \(J\).

At the other extreme set \(t=t_0\) and solve \(I(L_{\rm lo})=A-S(1,t_0)\). The right side is greater than \(I(.005)\) by the preceding bound. Since \(S(1,t_0)\ge S(1,0)\ge\pi^2 R(1-R)+2\pi R^2>2.11\), while \(I(L)\ge2\pi L\), the unique \(L_{\rm lo}\) is less than \(.8\). Every point of this shallow terminal rounded cap can reach its equator along a section by a vertical plane of constant long-axis coordinate \(x\). Each section is convex and symmetric in \(y\) and in height about that equator. In its upper \(y\ge0\) quadrant the boundary path to the equator has monotone \(y\) and height; use the reflected quadrant when \(y<0\). Segment faces, if present, satisfy the same length bound. Its length is at most the total coordinate variations, hence at most \(t_0+R+(r+b_ec)<.52\). At a degenerate extreme-longitudinal section the point is already on the equator. The ring and straight portion then cost at most \(d+.8+5\pi^2B^2(.8)^3/(16l^4)<.82\). The same partial meridians cover all points already in the ring. Thus the **maximum** intrinsic distance to the belt seam on this true terminal cap is \(<1.34<J\).

For every \(L\in[L_{\rm hi},L_{\rm lo}]\) the area equation has a unique smooth positive \(t(L)\), since the largest \(I(L)\) occurs at \(L_{\rm lo}\) and its remaining area is \(S(1,t_0)>S(1,0)\). The corresponding metrics on a fixed compact material cap vary continuously and remain positive definite. The intrinsic distance to its boundary and its maximum therefore vary continuously, by uniform quadratic-form comparison. A path starting inside the cap cannot leave it before reaching that boundary. By the intermediate value theorem there is an \(L_*\) whose actual complete cap inradius is **exactly** \(J\). The other cap has the same value by reflection.

## A complete thick path to that endpoint, with the original material area element

Choose \(L_s\) by
\[
 I(L_s)= I(l)+s^2[I(L_*)-I(l)] .
\]
For the inner parallel planar ovals the area difference is \(|P_0|-|P_s|=\pi s^2[(1-r)^2-b_ec^2]\) by mixed area and the common perimeter. It follows that the gap \(A-I(L_s)-S(s,0)\) is the positive convex combination, with weights \(1-s^2,s^2\), of the corresponding gaps at the two endpoints. Thus the equation \(S(s,t(s))=A-I(L_s)\) defines a positive smooth height at all times, with \(t(0)=t_0\) and the required terminal \(t(L_*)\). The construction uses actual normal-offset surfaces and moving spatial caps at all intermediate times.

Choose smooth material coordinates on the rings and cap halves, agreeing with the belt marking on the common straight collar. Such coordinates also follow from the regular level-surface formula by radial parametrization of the centrally symmetric smooth convex core and its regular outward normal map, followed by the heights and rings above. All cap totals match their initial totals and the area densities already agree near each belt seam. Relative Moser on the two material disks fixes the boundary collars and matches the original area form everywhere, initially by the identity. To prescribe the original pole at the endpoint, choose any actual maximizer of the distance-to-seam function on the upper cap. It is an interior point since \(J>0\). A compactly supported area-preserving diffeomorphism of the open material disk carries its original pole to the required terminal label: join the labels by an interior path and use a local Hamiltonian field with its first derivative prescribed along that path. Compose with this isotopy smoothly in shape time, and use reflection below. It leaves the belt unchanged and preserves the images and the established intrinsic distances.

The material belt witnesses still give \(\delta_{\rm mat}\ge1-r-b_ec>.718>.3D\), and its long terminal chord gives the independent image bound \(\delta_{\rm E}\ge r+c-D/2>0\). The signed parallels give uniform reach at least \(.235>.1D\). The short-cap distance obstruction is removed by changing the actual height and three-dimensional shape of both caps, and by selecting their true global inradius. Equal inradii and equal area elements do not imply equality of the two metric tensors.
