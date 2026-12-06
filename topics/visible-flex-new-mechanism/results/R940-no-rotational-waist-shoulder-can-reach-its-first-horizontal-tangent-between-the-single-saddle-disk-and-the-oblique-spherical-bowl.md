# No rotational waist extension of the prescribed size can reach its first horizontal tangent

Use the fixed [single saddle disk and obliquely cut lower shell](R940-a-single-complete-Enneper-disk-and-a-broad-obliquely-truncated-lower-sphere-have-a-common-thick-waist-window-and-a-large-marked-phase-motion.md), with material radius .86, upper center height 1.71, spherical waist radius \(b=1.30\), required rolling radius \(r=.45\), and diameter ceiling \(D=4.50\). Consider **any** regular \(C^2\) complete circular shoulder leaving that waist with its vertical tangent, inside a closed completion of the stated diameter and rolling radius. Its meridian never reaches a horizontal tangent before the hard ball and diameter constraints become incompatible. This conclusion permits arbitrary changes of signed meridional curvature.

Write the shoulder as \((R e_r,Z)\), with unit meridional tangent \((-v e_r,c)\), where \(v=\sin\gamma\), \(c=\cos\gamma>0\) before the first horizontal tangent. The true outward normal is \((c e_r,v)\). At the waist, \((R,Z,v)=(b,0,0)\). The principal curvature bound implies
\[
 |dv/dZ|\le1/r,\qquad dR/dZ=-v/\sqrt{1-v^2}.
\]
The signed center at displacement \(i r\), for \(i\in\{-1,0,1\}\), has cylindrical radius and height \((R+i r c,Z+i r v)\). Its radius is nonnegative since the angular curvature bound gives \(R\ge rc\). The two extreme signed heights never decrease, since their derivatives with respect to meridian arclength are \(c(1\pm r\gamma')\). In particular \(Z\ge r|v|\).

Every true hard point and both of its signed centers are available in the meridian test. A full circular shoulder can meet their bearing, so the two-dimensional distance from a source radius-height pair to a hard pair at the same bearing must exceed or equal \(r\) for ordered point/center comparisons and \(2r\) for opposite centers. The initial convex hull must contain all compulsory interior balls. For the farthest pair the bearings can be opposite, giving horizontal separation equal to the sum of the two radii. Comparing opposite points on the new circular latitude also gives
\[
 R\le D/2,\qquad R-rc\le D/2-r.
\]
These conditions concern actual closed bodies. They make no assumption on the shape of the unknown remainder.

For a direct additional one-height test, let \(p=v(r)\), necessarily reached before or at any first horizontal tangent. At the fraction \(t=Z/r\), Lipschitz continuity bounds \(v\) between \(\max(-t,p-1+t)\) and \(\min(t,p+1-t)\). Integrating the strictly increasing function \(v/\sqrt{1-v^2}\) gives
\[
 b-r[1+c(p)-2c((1+p)/2)]\le R(r)\le
 b+r[1+c(p)-2c((1-p)/2)],\qquad c(p)=\sqrt{1-p^2}.
\]
The endpoint singularities are integrable. The computation below uses all preceding heights.

## Directed enclosure of all possible profiles

The [integer reachable-interval program](../scripts/r940_propagate_directed_reachable_meridian_intervals_from_the_round_waist_against_the_actual_saddle_cap_and_lower_ball_hull.py) is commit **9b1665857ff5c12b759fbaa669ac0b97b00675c8**, blob **7b4a4292f756ff3066f35a744a91fcaaa44fc02e**. It represents lengths and the slope variable in units of \(10^{-7}\). It retains unions of possible **continuous** radius intervals for each closed slope cell at each height. It does not round a reachable radius to a coarse spatial node. The input uses nine genuine saddle material radii and 49 exact cosine-of-double-angle values plus true points on the stationary bowl. For \(p=|z|\), \(u=\cos(2\arg z)\), and hard sign \(j\), their coordinates are
\[
 \rho_j^2=\left[-\frac{2jrp}{1+p^2}+(p-p^3/3)u\right]^2+
 (p+p^3/3)^2(1-u^2),\qquad
 z_j=1.71+p^2u+jr\frac{1-p^2}{1+p^2}.
\]
All target components have enclosing integer endpoints obtained by exact rational arithmetic and integer square roots. Static targets on the untouched radius-1.30 sphere are first tested on the exact unchanged branch of the smoothed surface. The normal direction of its other, oblique spherical patch gives an additional true target.

For one height step \(h\), a starting slope cell \([u,v]\) can only reach slopes between \(u-h/r\) and \(v+h/r\), even at an interior time. The monotonic radial derivative then encloses the entire step's radial displacement. When that coarse bound permits an endpoint slope of modulus one, dropping the corresponding radial bound to the whole diameter is conservative. If an actual first horizontal tangent could occur *inside* the step, the procedure separately tests that exact slope on the whole closed height slab and retains the whole relevant radial half-range. In all three runs \(2\lceil hS/r\rceil/S+\Delta v<1\) in consistent world units, i.e. twice the rounded slope allowance plus one slope-cell width is strictly below one. Thus the sign of the slope is constant throughout any such terminal slab. At each new height, filter the transported radius intervals against every necessary ball and size condition. An interval is removed only when its whole radius and slope box violates a strict inequality. Each square-root seed is verified with two exact integer comparisons. Forbidden ranges use the square root of the strict integer threshold minus one, so closed threshold equality survives. The finite ranges are below signed 64-bit overflow at the stated scale.

Run **47615367156**, job **145974168114**, produced the following outer enclosures. Each next height layer is empty.

| Height step | Slope-cell width | Last occupied height | Union of surviving slope boxes | Possible first-horizontal slabs, either direction |
|---:|---:|---:|---|---:|
| .02000 | .0100 | .42000 | [−.1800,.6600] | 0 |
| .01000 | .0050 | .42000 | [−.1800,.6550] | 0 |
| .00625 | .0025 | .41875 | [−.1825,.6550] | 0 |

Even the coarsest enclosure terminates below the obligatory height .45. Artifact **15973675514**, 101,733 bytes, SHA-256 **8b166193690ca8bee84eae9a46af2e8e0b6f1a593c37d9fb82ca8e28c0457212**, retains every integer radius interval, all occupied slope levels and both empty terminal-event lists. The geometry of the prescribed objects is unchanged. This closes the rotational continuation class extending the [eight rejected finite profiles](R940-the-actual-first-saddle-bridge-violates-six-ordered-lower-shell-tests-during-the-physical-quarter-turn.md).

## What an angularly analytic exact bridge would imply

Suppose an exact regular upper bridge has a metric whose three coefficients are independent of its periodic material angle. Completing the square, applying a radial angle shift and using meridional arclength gives \(g=ds^2+P(s)^2du^2\). The change is smooth enough for the following calculation if the original bridge is \(C^2\) with a \(C^1\) metric. When needed the distributional Gauss equation gives \(P''=-KP\) with continuous \(K\), so \(P\) is \(C^2\) in the regular annulus. In the oriented orthonormal material frame denote \((b_{11},b_{12},b_{22})=(n,m,k)\). Where \(k\ne0\), Gauss and Codazzi become
\[
 n=(K+m^2)/k,\qquad m_s=P^{-1}n_u-2P'm/P,\qquad
 k_s=P^{-1}m_u+(P'/P)(n-k).
\]
For \(C^2\) immersions, the latter identities can be read distributionally by commuting the frame's mixed derivatives. Their right sides are continuous once the required angular derivatives are continuous.

If the spatial map has **uniformly finite angular Fourier degree**, its two tangents and all their spatial cross products do as well. The true normal is \((X_s\times X_u)/P\). Consequently \(m,k\) are finite trigonometric polynomials with common local degree bound. Project the two equations onto all these angular modes. Angular differentiation is a finite matrix. On the open set where \(k\) is uniformly separated from zero, division by the trigonometric polynomial \(k\) and subsequent projection are locally Lipschitz functions of its coefficients. The resulting nonautonomous finite-dimensional ODE has unique solutions, permitting all signs and zeros of the merely continuous function \(K(s)\). At the round waist \(m,k\) are constant in angle. The subspace of such data is invariant. Thus the actual coefficients remain angle-independent through every interval where \(k\) is nonzero.

More generally, the same conclusion holds if \(m,k\) and their angular derivatives extend with locally uniform bounds to a common positive-width complex strip in \(u\), and the physical fields are continuous in \(s\). One can reduce the strip so that the real nonzero \(k\) extends without zeros there, uniformly near any given noncharacteristic circle. Compare the actual solution to the angle-independent solution of the preceding ordinary equations. Their difference \(W\) satisfies \(W_s=A(s,u)W_u+B(s,u)W\) with bounded, strip-holomorphic coefficients. This follows by subtracting the rational formulas, or locally interpolating their arguments in a zero-free neighborhood of the common constant initial data. The real weak equation integrates in \(s\) and the resulting identity extends in \(u\) by holomorphy. Denote coefficient bounds by \(a,b\) in a compatible matrix norm. For two nested strips of width difference \(d\), divide the strip loss into \(N\) equal increments. Starting at a zero trace, \(N\) iterations of the time-integral identity and Cauchy's inequality give
\[
 \|W(s)\|_{\rm smaller}\le
 \sup\|W\|_{\rm larger}\,(aN/d+b)^N |s-s_0|^N/N!.
\]
This tends to zero when \(e a|s-s_0|<d\), after shortening the interval if necessary. The proof uses no radial analyticity and no hyperbolic or elliptic type assumption.

When both first and second forms are independent of \(u\), the Euclidean frame equations transport the true rigid rotation of the waist to every connected registered circle. This produces a genuine rotational shoulder. Its angular normal curvature is \(k=\pm\cos\gamma/R\). Reaching \(k=0\) at a regular latitude requires a horizontal meridional tangent. It must reach such a latitude before it can meet the prescribed nonaxisymmetric Enneper rim, whose position and two-jets are fixed and are not those of a coaxial circle. The directed exclusion therefore rules out an **exact** bridge in either angular class, under the stated hard shape, diameter and reach requirements. It concerns exact radial metrics. A finite fit with an angular Gram defect has no such conclusion. A sequence with increasing angular degree can lose every uniform strip at its limit, and a general \(C^2\) bridge is not assumed angularly analytic.
