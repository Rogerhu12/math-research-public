# R459. Two exactly isometric nonplanar annuli with boundary and a common existence width

For each family below there is a positive meridian half-width \(\ell\) on which its prescribed motion is an exact \(C^2\) embedding of the same annular material metric at every phase. The common width is existential. Both annuli have two boundary circles. The explicit finite-width continuations and the six-chart closed returns at the end of this report have separate numerical errors. Closure at the exact metric remains open.

The complete fixed metric identifier is b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db. Its R447 marker changes have support on charts 1 and 4. Near the outer equator in charts 0 and 5 it equals the R395 metric \(ds^2+f(s)^2du^2\), where \(s\) is signed meridian arclength and \(u\) has period \(2\pi\). The R433 directed target calculation gives \(f'(0)=0\), \(-.603272<K(0)<-.603268\). In every bound \(D\) is the diameter of the initial annulus. Material displacement uses the same labelled points at the two endpoints and allows every ambient Euclidean isometry, including reflection. Unlabelled displacement uses Hausdorff distance after the same class of registrations.

| Accurate annular family | Uniform reach | Initial \(D\) | Absolute material lower bound | Unlabelled endpoint motion |
|---|---:|---:|---:|---|
| Actual moving space equator from 17ff | \(\ge .40\) | \(<3.288003\) | \(>.1857325184\) | Strictly positive by separation of bending energies |
| Explicit planar-to-space three-wave equator | \(\ge .45\) | \(<3.179703\) | \(>.2087509720\) | \(>.0159919431\) |

The annular widths can be chosen simultaneously by taking a smaller common positive width. No positive decimal width is asserted by this table.

## Spatial Cauchy problem on the two sides

For either input scale each real closed curve by the exact factor \(\sigma=2\pi f(0)/\int|C_\theta|\,d\theta\). Use its true arclength label, with the angular anchor specified below. Denote the resulting curve by \(Y(u)\), \(T=Y_u/f(0)\), \(B=(Y_u\times Y_{uu})/|Y_u\times Y_{uu}|\), \(n=B\times T\). Prescribe \(X_s=B\) and
\[
 N=n\cdot Y_{uu},\qquad M=n\cdot B_u,\qquad L=(K f^2+M^2)/N.
\]
The Frenet equations and \(f'(0)=0\) give both angular frame equations on the true curve. In the orthonormal meridian and longitude frame the second form at the equator has entries \(a=(K+\tau^2)/c,\ b=-\tau,\ c=\kappa_{\rm curve}\), for the usual torsion convention. Only \(b^2\) enters the two principal-curvature budgets. In particular \(N=f^2c\) is uniformly positive for both fields.

In signed arclength the Codazzi equations are \(N_s=M_u+(f'/f)N+ff'L\) and \(M_s=L_u-(f'/f)M\). The right sides are analytic functions of the data, the unknowns and first angular derivatives while \(N>0\). The target is analytic on each one-sided source patch near the equator. The initial angular Fourier fields and the elliptic arclength inverses have a common complex strip over the compact phase set by their uniform real speed and transversality and compactness. The first input is piecewise analytic and \(C^2\) in phase; its finitely many time intervals use the same noncharacteristic margin. Cauchy–Kowalevski with parameters gives a common smaller positive width. Uniqueness patches the angular neighborhoods into periodic coefficients. Integrating the meridian Gauss–Weingarten frame equations from \(Y,T,B,n\) preserves the angular frame and position equations by compatibility. There is no free period vector: the initial position and frame agree at angles separated by \(2\pi\), and their meridian ODEs agree. The two one-sided integrations have the same complete two-jet in signed arclength. The induced metric is the target everywhere on the resulting band.

## Directed data for the actual 17ff curve

The raw closed field is 17ff3fa312de03b08860ea84d8565be47effcd031951ea97939edacdc0da5472. The 384-point length-scaled and finite arclength-registered field is 8276ece80c8a261b327422f588128e62e0f22ac16e97819a5427d58a7e100058. The underlying space equator of 17ff has degree at most 13 in the co-rotating azimuth. On eight time intervals its moving body coordinates are cubic in time. For \(U=C_\theta,D=C_{\theta\theta},J=C_{\theta\theta\theta}\), the actual controls for \(U\times D\) and \((U\times D)\cdot J\) have time degrees 6 and 9, and angular degrees at most 26 and 39. Their Bernstein products use all mixed pairs and triples. A fixed-covector angular Bernstein bound in 480 equal angular intervals controls the entire sphere of tangent directions. The resulting bounds for the true length-scaled curve are
\[
 \kappa_{\rm curve}\in(.3275266499,1.217755786),\qquad
 |\tau|<.011444928,\qquad \max(|\kappa_1|,|\kappa_2|)<1.841902026.
\]
The raw vertical cross product is \(>1.112025492\), the raw speed is between 1.491653681 and 1.501986134. The horizontal tangent has winding one because its tangential component differs by at most .334237 from the positive bare value \(r>1.48169703\). Strictly positive horizontal signed curvature then gives one supporting maximum in every planar normal direction and a simple strictly convex projected curve.

For a short azimuth separation \(\delta\le .8\), arclength \(l\) satisfies \(C l<\pi/2\), using the valid \(C=1.222968\) space-curve curvature cap. A unit tangent turns through at most \(C|t|\) in arclength \(|t|\). Integrating its component in the central tangent direction gives a chord lower bound \(2\sin(Cl/2)/C\); integrating its component normal to either endpoint tangent gives an upper bound \((1-\cos(Cl))/C\). Thus the tangent-ball quotient is at most \(C\). On longer arcs project the horizontal chord onto its middle bare azimuthal tangent. Its lower bound is
\[
 .998\,[2r\sin(\delta/2)-.334237\delta-16|b|(1-\cos(\delta/2))].
\]
The radial bare derivative is \(8b\sin(3\theta)\); its component along that fixed horizontal line is bounded using the integral of \(|\sin(\theta-\theta_{\rm mid})|\). The bracket is concave on \([.8,\pi]\), and both endpoints give a chord \(>.8402525266\). Hence the whole space curve has reach \(>.4201262633\). The exact initial nonconstant Cartesian correction has coefficient amplitude sum \(<.052275905\), after dropping the common centre. It gives initial curve diameter \(<3.286002933\).

The full speed-square error relative to \(f^2\) is \(<.003893063\). For \(z=|U|^2/f^2-1\), the degree-14 half-power Taylor polynomial has angular degree at most 364; the 384-point mean integrates it exactly. Its uniform tail is below \(.004^{15}/(1-.004)\). The true inverse angular convention and total length scale change each translated endpoint witness by less than \(10^{-32}\), since the primitive spans at most \(2\pi\), the inverse derivative is \(<1.005\), and the centred positions are bounded by the circumference. This transports the actual three-label lower bound to \(>.1857325184\).

To distinguish the two unlabelled space curves use the dilation-invariant \(\langle |U|\rangle\langle |U\times D|^2/|U|^5\rangle\), in which angle brackets denote uniform means. The endpoint interval values are \([1.1426333054,1.1426519717]\) and \([1.1432351007,1.1432537691]\). For the second factor the degree-14 expansion of \((1+z)^{-5/2}\) times the squared cross product has angular degree at most 416, strictly below 480. Its tail after the first omitted order is bounded by \(\binom{17}{2}(.004)^{15}/(1-.005)\); the raw cross-product square is \(<18\). Both integral discrepancies affect the dimensionless product by less than \(10^{-29}\). Distinct interval values rule out any Euclidean congruence of the endpoint curves. Their best Hausdorff discrepancy \(d_*\) is positive because both are compact and the translations in a minimizing sequence stay bounded. Every point of the two-sided band is within \(\ell\) of its own equator, as the meridian speed is one. Taking \(\ell<\min(.001,d_*/3)\) gives a strictly positive unlabelled discrepancy for the entire band.

## Explicit visible space curve

Put \(h\in[0,\pi/3]\), \(\alpha=(3h/\pi)/50\). Before rotation by \(h\), the raw curve is
\[
 C(\theta)=(r-3b\cos3\theta)e_r(\theta)+b\sin3\theta\,e_\theta(\theta)
              +\alpha\cos3\theta\,e_z,\qquad b=(r-r_{\rm high})/3.
\]
Use the true R395 radius \(r\in[1.4816970305,1.4816970308]\) and \(r_{\rm high}\in[1.5858100,1.5858113]\). The angular anchor is in the rotating frame: set \(\theta=\psi_\alpha(u-h)\), where \(\psi_\alpha(0)=0\) and the scaled curve has exact speed \(f(0)\).

Write \(k=8b,\ c=\cos3\theta,\ y=1-c^2\). The raw speed square is \(v^2=r^2+(k^2+9\alpha^2)y\); the vertical signed cross product is \(p=r^2-3rkc+k^2y\). Its full square and the scalar triple-product square are
\[
 H=p^2+\alpha^2(3ky-9rc)^2+9\alpha^2r^2y,\qquad
 T^2=\alpha^2 y(24r^2+27krc-3k^2y)^2.
\]
The actual \(\kappa=\sqrt H/(\sigma v^3)\) and \(\tau^2=T^2/(\sigma^2 H^2)\) enter the preceding Gauss equation. The integer kernel partitions \(c\) into 384 closed intervals and retains all \(\alpha\in[0,.02]\) in every cell. For \(x=(k^2+9\alpha^2)/r^2\), the mean of \(\sqrt{1+x\sin^2(3\theta)}\) is at least \(1+x/4-3x^2/64\) by the signed Taylor lower polynomial and the two exact circle moments. Jensen gives the upper mean. The kernel encloses \(.99959715<\sigma<1.00002513\), \(p>.96129965\), \(.29533910<\kappa<1.05815062\), \(|\tau|<.49006357\), and the two absolute surface principal curvatures below 2.04264177 at every initial Cauchy circle.

For \(\delta\le .9\) the same short-arc tangent argument applies; for \(\delta\ge .9\) the bare circular chord minus the two horizontal perturbations gives \(|\Delta C_{\rm scaled}|\ge \sigma(2r\sin(.45)-6|b|)\). The space curve has reach \(>.5399285265\). Its horizontal projection is simple by the same positive winding and curvature test. At both endpoints every multiple of \(\pi/3\) is fixed by the anchored arclength map because the speed is \(\pi/3\)-periodic. The RMS radius of the even labelled triangle changes by at least \(r_{\rm high}-\sigma_{\rm end}(2r-r_{\rm high})>.2087509720\); the initial scale is at least one. RMS radius is 1-Lipschitz under a common maximum point displacement, after free translation and every orthogonal transformation. This proves the material bound.

Initially the equator is planar. At the final phase, the six marked points form two centred horizontal equilateral triangles at heights \(\pm\sigma_{\rm end}/50\). The covariance of all six has horizontal eigenvalues \(\sigma_{\rm end}^2(R_{\rm even}^2+R_{\rm odd}^2)/4\) and least eigenvalue \((\sigma_{\rm end}/50)^2\). The maximum distance from these six points to any plane is at least \(\sigma_{\rm end}/50\). The complete initial band lies within \(\ell\) of its plane. Hence the unlabelled Hausdorff distance of the bands after every registration is at least \(\sigma_{\rm end}/50-\ell>.0159919431\), taking \(\ell\le1/250\). Initial \(D\le2(\sigma_{\max}r_{\rm high}+\ell)<3.179703\).

## Positive reach, including both edges of a band

For a compact \(C^2\) submanifold with smooth boundary, it suffices for reach \(\ge R\) that \(2w\cdot(q-p)\le |q-p|^2/R\) for all \(p,q\) and every unit vector \(w\) in the outward normal cone at \(p\). Indeed any two nearest points to a point at distance \(d<R\) would give equality with \(1/d\) for the corresponding unit proximal normal. At an edge the normal cone contains both the surface-normal component and an outward meridian component. The following argument includes them.

Suppose there are failures for widths tending to zero and phases converging to \(h_*\). If the two limiting angles differ, the limiting normal is perpendicular to the equatorial tangent, since both angular directions are feasible even at a boundary. Embeddedness keeps the limiting chord nonzero. Its quotient is at most the inverse space-curve reach, uniformly strictly below \(1/R\). If the angles coincide, take the short angular lift and the coordinate line from the first material point to the second. It stays in the rectangular two-sided strip. Its first physical derivative has nonpositive scalar product with the outward normal cone at the first point, including either edge. In the coordinates \((s,f(0)u)\) the metric is the identity and all Christoffel symbols vanish at the equator. The squared chord divided by the squared coordinate difference tends uniformly to one. Taylor's formula along the coordinate segment now bounds the limiting quotient by the uniform norm of the surface second form at the equator; its tangential connection term tends to zero. The \(C^2\) bounds are uniform over phase by compactness of the actual local families. In the first family \(R=.40\) is strictly below both separation limits; in the second \(R=.45\) is too. This contradiction proves the common sufficiently small width with the stated reach. It also establishes joint embeddedness after restriction; local immersions near an embedded compact curve are embeddings on a sufficiently small strip, by the same split into distinct and coincident limiting angles.

## Reproduction and finite-width scope

The 17ff typed inputs, normalized material proof, 3,191,886-point independent closed observation and exact angular moving data are identified in the earlier 17ff/C463 notes and in `2026-12-01-3f95-nonplanar-moving-equator-and-finite-fronts.md`. Run `3f95_strong_waist_moving_equator_torsion.py EXTERIOR P1 P2` and `3f95_strong_waist_moving_curve_reach.py EXTERIOR P1 P2` for the first family's interval statistics. Run `node 3f95_strong_waist_exact_space_equator.cjs` for the second family's integer certificate. The three-wave elliptic inverse and both real radial Cauchy initial jets are in `3f95_strong_waist_explicit_space_front.py`.

On the nine numerical phase knots, both actual 96-mode Hermite fronts of the first family over \(v\in[.94,1]\) yield an observed Gram peak \(1.239\times10^{-10}\). Its first nine-node complete time/space interpolation has .000507412 on the unblended region and .0108159 or .0151029 on the complete joining belt at 19 phases. For the distinct explicit input, five phases and both sides over \(v\in[.85,1]\) give maximum observed Gram error .00220878 with 36 angular modes and .00047505 with 64; the latter maximum observed curvature is 2.68844. These finite intervals are numerical observations. Their physical locations, support and widths do not replace the common existence width or furnish a complete exact closed surface.
