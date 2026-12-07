# Every registration of the two fixed inward forearm images fails at two parts per million

Let $S_0,S_1$ be the two endpoint images of the [complete initially open inward forearm sphere](R940-an-initially-open-inward-facing-two-elbow-sphere-has-global-reach-two-terminal-motion-witnesses-and-a-single-tensor-with-uniform-error-below-one-tenth.md). There is no choice of material diffeomorphisms and positive metric keeping both images within relative first-form error $2\,10^{-6}$. This excludes a pure remapping of this specific pair of physical surfaces at the requested one part per million. Its proof uses lengths and areas that a bilipschitz material map controls. Physical changes to the initial or final surface require a fresh test.

## Transporting two small intrinsic balls

A hypothetical common metric with relative error $\epsilon$ induces a material bijection $f:S_0\to S_1$ with both Lipschitz constants at most $L=\sqrt{(1+\epsilon)/(1-\epsilon)}$ for the intrinsic distances. It maps every intrinsic $r$-ball into the $Lr$-ball about the image center and can reduce its area by at most the factor $L^{-2}$. We test $\epsilon=2\,10^{-6}$.

On the center of the inner meridian of each initial elbow, select the station at centerline arclength $a=.0902$ from the connector boundary. Take $r=.045$ and the elbow radius $R=2$. In physical untwisted coordinates the tube metric and Gaussian curvature on the elbows are
$$
I=(1-\kappa\cos u)^2ds^2+du^2,\qquad K=-\frac{\kappa\cos u}{1-\kappa\cos u}.
$$
Here $u=0$ is the inner direction in each elbow's own plane. Every path of length at most $r$ from either selected point satisfies $|\Delta s|\le2r$ and $|\Delta u|\le r$ until it reaches the edge of the elbow. Since $a-2r>.00001$, both balls lie entirely in the constant $\kappa=1/2$ portion. On the two balls $K\le-\cos r/(2-\cos r)<-.9979$. The complete balls are embedded geodesic neighborhoods. For instance, on the lifted angular window $|u|<.1$ the function $1-\frac12\cos u$ is positive and strictly convex. Extend its second derivative by a smooth nonnegative cutoff agreeing on this window, with its original central value and derivative. The resulting positive even convex function $b(u)\ge1/2$ gives a complete simply connected surface $du^2+b^2ds^2$ of nonpositive curvature on the plane. All geodesics of length at most $r$ from the selected point and all competing paths of that length stay in the common coordinate rectangle by the preceding elementary bounds. The complete nonpositive-curvature extension has no cut or conjugate point.

Write $A_k(x)=4\pi\sinh^2(\sqrt{k}x/2)/k$. In geodesic polar coordinates the radial Jacobi length has initial slope one and solves $j''+Kj=0$. Scalar comparison at $K\le-k$ below the cut radius gives ball area at least $A_k(x)$. For $K\ge-k$ the area is at most $A_k(x)$, cutting off each polar ray at its cut time if necessary. The latter upper estimate also holds on any prescribed sector, in proportion to its angular size. Thus each initial ball has area at least $A_{.9979}(r)$.

At either corresponding terminal center let $l=Lr$. A terminal $l$-ball containing no point with $K<-.948$ has area at most $A_{.948}(l)$. Directed arithmetic gives
$$
\frac{A_{.9979}(r)}{L^2 A_{.948}(l)}-1>4.1970\,10^{-7}.
$$
Hence each terminal ball contains a point in one of the two elbows at which $K<-.948$.

In fact each terminal center is inside an elbow. A center on a rounded cap has intrinsic distance at least 3.94 to either adjacent elbow because any route must traverse its entire straight arm. A center in a straight arm or the central cylinder with an elbow inside its $l$-ball is within $l$ of precisely one elliptical-bend boundary: the central cylinder length is 3.68 and a straight arm length is 3.94. At least half the unit directions from the center point away from that boundary in a flat cylinder and stay flat up to length $l$. This applies on the circular seam itself as well. The remainder has $K\ge-1$ on every ray, since both rounded caps are convex and all tube centerline curvatures are at most $1/2$. The ball area is at most $[\pi l^2+A_1(l)]/2$. After multiplication by $L^2$ and division by $\pi$ this upper is below .002025188, whereas the initial area lower divided by $\pi$ exceeds .0020253410. That rules out each of the non-elbow center locations.

## Separation forced in the terminal image

Whenever $K<-.948$ the tube formula gives $\cos u>2(.948)/(1+.948)$. The physical absolute azimuth, measured from the respective elbow plane, is 1-Lipschitz in the angular circle metric throughout each tube piece. Across the adjacent open cylinder the coordinates agree after adding the constant angle of that elbow plane. No path of length $l$ reaches the other elbow from such a point. The terminal center is thus within angular distance
$$
\delta=\arccos(2(.948)/(1+.948))+l<.276576
$$
of its inner meridian.

If both centers belong to the same elbow, connect them to that elbow's inner meridian by angular arcs and follow the meridian between them. The entire inner-meridian length is $RB+e-B=2.00001$, where $B=2$ is the total turn and $e=10^{-5}$. Their distance would be below 2.553162. The initial centers are on opposite sides of a central cylinder of length $C=3.68$ and every joining path must traverse it. This contradicts their required terminal separation of at least $C/L$.

The two centers consequently lie on opposite elbows. The relative angle of their inner directions is 1.49 at the terminal time; their absolute azimuth separation is at least $1.49-2\delta>0$. Any joining path of length less than 3.94 stays off both rounded caps. On the remaining full tube there is a distance-decreasing map to the cylinder of length $C$: retain the absolute azimuth around the connector and clamp the longitudinal coordinate to its two end values. In an elbow use its local azimuth plus the positioning angle of its plane. On each elbow and straight arm the pullback metric under this clamp is simply $du^2\le I$. On the connector it is the actual product metric. The formulas agree at every interface. The terminal center distance therefore exceeds
$$
\sqrt{C^2+(1.49-2\delta)^2}>3.7973786
$$
for paths avoiding the caps. A path that reaches a cap is already longer.

In the initial image, walk down each selected inner meridian to the flat connector and use its straight developed slant with angular difference .42. The first $a$ of centerline arclength on either elbow has inner-meridian length $a(1-1/R)+e/(2R)$. Hence the initial distance is below 3.79409485, and $L$ times this upper is below 3.79410244. The strict incompatible terminal gap exceeds .00327624. All inequalities use the entire actual surfaces and permit arbitrary material relabeling, translation, and orthogonal rigid motions.

## Computation

The 160-bit Arb source uses exact rational parameter inputs and the stated comparison functions. Native run `47861738614`, job `146777347690`, artifact `16078822600`, 774 bytes, SHA-256 `b569a50b8b4c00bbbf04af88f706282a668a5eb5c4ebd6ec532d48d1ae1c46df`, checks every strict scalar comparison. [Directed area and length calculation](../scripts/r940_test_intrinsic_small_ball_area_growth_and_separation_on_the_complete_two_inward_forearm_images_under_every_material_registration.py).
