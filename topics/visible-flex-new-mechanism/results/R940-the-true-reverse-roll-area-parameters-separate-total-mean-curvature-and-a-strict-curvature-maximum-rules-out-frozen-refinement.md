# The actual area roots, total mean curvature and a frozen local obstruction on the reverse roll

The [complete nonconvex reverse sphere](R940-a-reverse-rolling-sphere-has-two-flat-material-balls-one-changing-negative-plate-and-a-complete-equal-area-tube.md) satisfies the global reach and displacement requirements. Its area calibration chooses a particular convex core at each phase. Two independent calculations locate where this specific input needs to change.

### Three true area coordinates

Write \(M(K)=\int_{\partial K}(\kappa_1+\kappa_2)/2\,dA\) for the signed integral with outward \(S=dN\), with its Steiner extension for convex bodies. The bare area target is \(124-\Delta A(t)\), with \(0\le\Delta A<.000001109\). The following strict bounds are for the **actual area roots** in the smooth kernel, between the two displayed parameter values. The mean-curvature bounds are for the full convex outer parallel at those roots.

| \(\phi\) | interval for \(\lambda\) | upper area at lower endpoint | lower area at upper endpoint | interval for \(M\) |
|---:|---:|---:|---:|---:|
| .86 | (.77812,1.01191) | 122.992042 | 124.387327 | (42.58383253,43.58511276) |
| .43 | (.54434,.63785) | 123.423505 | 125.387033 | (43.08717680,44.29494138) |
| 0 | (.26379,.35730) | 122.160592 | 124.480487 | (45.65338806,46.88470068) |

The three-dimensional core is the same smoothed intersection of the cylindrical gauge, the sphere constraint and the dual entropy barrier as in the [area-window construction](R940-a-reverse-roll-has-an-all-phase-steiner-area-window-for-two-complete-flat-marked-balls-and-an-independent-planar-control.md). At each tested parameter it is bracketed by two rational polar polytopes. Here are the containment details.

* All material cloud points have known counterparts on the \(1/8192\) spatial grid at distance less than \(e=1/3000\). Given any tested normal \(n\), the outer entropy constraint costs at most the rounded cloud support plus \((\lambda+e)|n|\). For the inner constraint pick a rounded support winner in each of the 384 sampled directions and the six axis directions. Put an additional grid vertex at distance less than \(\lambda-.0025\) from it in that direction. Every vertex of the convex hull of the augmented cloud has \(V_\sigma<\lambda^2/2-2\nu\), by the squared-distance bound including \(\sigma\log N<.0000041\). No directional covering estimate is needed for this inner inclusion.
* The front contour is evaluated on 3,073 deterministic transverse sites clear of both rounded corners. Its rounded convex polygon has support error at most .003 for the **upper** inclusion by the arclength gap and the two corner widths. In the other direction the true cylinder contains the convex hull of the real sampled sites. Shrinking the rounded polygon by 1% about the rational point \((8000,9700)/8192\) pays at least .002 of support in every direction, by its facewise inradius certificate. This exceeds the position error and the margin needed for the gauge to be at most \(-2\nu\). For the latter, depth \(.002-e\) divided by the cross-section diameter (less than 15) already suffices. The inner sphere polytope has all vertices at true distance \(<S-.001\); the outer spherical support in tested directions is exact before outward rounding. Each of the two smoothed maxima costs at most \(\nu=10^{-6}\).
* The intersection inequalities have rational form \(\langle n,X-c\rangle\le b\) about a common rational interior point, with \(b>0\) verified exactly. The dual points \(n/b\) are scaled by 1.003 for inner tests or .997 for outer tests and rounded componentwise at scale 8192. The induced dot-product error on \(|X-c|<20\) is at most \(20\sqrt{3}/16384<.003\). The sphere bounds this radius in the true outer problem; the inner verification checks every vertex of the rounded polar. Thus the polar of the integer dual hull gives a correctly directed body. Its facets are proposed by floating hull routines and tested exactly against every integer point, with the full supporting polygon, two faces on every edge and Euler's relation. The resulting polar vertices are exactly \(8192n/h\) relative to \(c\), for dual supporting planes \(\langle n,x\rangle=h\). Dual vertex links give cyclic primal faces. Projected cross-products give the primal face areas; adjacent dual vertices give the exact edge-normal directions for the exterior angle.
* For a convex polyhedron \(P\), the area after adding \(r\mathbb B\) is \(A(P)+r\sum_e l_e\alpha_e+4\pi r^2\). Its total mean curvature is \(\tfrac12\sum_e l_e\alpha_e+4\pi r\). Both functionals are monotone for convex containment. The scalar bisection and its choices of normal sets affect only the proposed parameter endpoints. The table uses independent 160-bit directed face, edge, area and curvature sums at the retained endpoints. Opposite inclusions at the two parameter endpoints bracket \(M\) throughout the interval.

### The complete signed integral and a metric-variation bound

The two fixed negative graphs and the compact cylindrical graft have phase-independent changes in \(M\). On the free planar graph let \(u=Z'(\rho)\in[0,a]\) for its outward coordinate \(Z=-f\). The exact change relative to the plane is
\[
 -\pi\int_0^w [\rho u'/(1+u^2)+u]\,d\rho
 =-\pi\int_0^w [u-\arctan u]\,d\rho .
\]
The endpoint term vanishes and \(0\le u-\arctan u\le a^3/3\). Therefore the **whole nonconvex sphere** has terminal minus initial signed integral greater than \(2.06827528\).

For a differentiable marked family of closed surfaces the Schläfli first variation is
\[
 M'(t)=\tfrac14\int (\operatorname{tr}S\,G^{ij}-{\rm II}^{ij})\dot G_{ij}\,dA .
\]
For \(vN\) this follows from \(\dot G=2v\,{\rm II}\), \(\dot H=-(\Delta v+|S|^2v)/2\) and \(\dot{dA}=2Hv\,dA\). The tangential part gives zero after integration by Codazzi. Thus it is valid under any sufficiently regular time-dependent material registration. The area is below 124.001 by the slope and footprint bounds in the preceding proof. If a registration is differentiable in time and the variation formula applies, its total variation in relative metric operator norm must exceed
\[
 {2(.89029158)(2.06827528)\over 124.001}>.0296 .
\]
This excludes a differentiably marked exact flex of these actual images. A bound on total variation alone does not bound the supremum single-time strain for arbitrary oscillatory registrations.

### A local obstruction with no time regularity of the registrations

In a second-countable space, the strict local maxima of a real function are at most countable. Assign to each such point a basic open neighborhood on which it is the unique maximizer; distinct points cannot be assigned the same neighborhood. Consequently any intrinsically defined scalar evaluated at these maxima takes at most countably many values on one fixed metric space. One can use a second local invariant even when the extremal value itself is constant.

In our free plate set \(b=a/(wC)\), \(\alpha=t/5\). Its outward slope is \(u=b\rho[1+(\alpha-3)\rho^2/w^2+O(\rho^4)]\). The Gaussian curvature at intrinsic distance \(d=\rho+O(\rho^3)\) from the center is
\[
 K(d)={u u'\over \rho(1+u^2)^2}
      =b^2+\left[{4b^2(\alpha-3)\over w^2}-2b^4\right]d^2+O(d^4).
\]
Every phase has a strict local curvature maximum there. Its radial quadratic coefficient is an isometry invariant and takes a continuum of values. Thus **no fixed metric can realize these plates at every phase**, even if the rest of the sphere is physically replaced and the registrations may be chosen independently at every time. The same argument excludes refinement to zero distortion with the local plates frozen. Indeed, take a sufficiently small closed subdisk about the center, leaving a fixed intrinsic collar. Distances between its points sufficiently near the center cannot be shortened by leaving the larger plate. If distortions to one compact target tend to zero, Arzelà–Ascoli gives a local distance-preserving limit into that target separately at each phase. Its restriction to the open disk is open by invariance of domain. On each image open set the intrinsic curvature and its coefficient are defined by the smooth metric, equivalently by distance and small metric ball area. The uniqueness on each open set gives the same countability contradiction. No differentiability of a time-dependent rigid alignment or material clock is used.

The last obstruction coexists with the **verified finite** \(8.001094\,10^{-7}\) bound on the complete free plate. Keeping the initial slope law fixed in its material coordinate removes this artificial local obstruction. The core still needs a genuinely different shape parameter if both total area and the signed total mean curvature are to stay fixed.

[Directed polar containment and Steiner integrals](../scripts/r940_enclose_the_literal_entropy_core_area_parameters_and_mean_widths_by_polar_polyhedra.py), [three phases and common area target](../computations/20261211-real-area-coordinates-of-the-four-disk-reverse-rolling-sphere.json), [full interval results](https://github.com/Rogerhu12/math-research-public/actions/runs/48722881745/artifacts/16490812866), ZIP SHA-256 9e0c779b2705b6e5d57cc5f303ea9799a4d7849a390af5953f22197b2ad2086c.
