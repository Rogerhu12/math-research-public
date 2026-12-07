# Two centered reflected planar actuators and the required material stroke

Consider two copies of a circular isometric connector on opposite horizontal faces of a fixed rounded body. Normalize the required rolling radius to one, so the diameter of the **whole initial closed surface** is ten. The common material metric on each annulus is rotationally invariant. Its actual collars are planar at the inner and outer circular interfaces, with arclength radial tangents pointing into the annulus from each boundary. Write \(a\le b\) for the two radii, \(H,h\) for the upper inner and outer center heights. Assume both centers lie on the same vertical axis and the lower copy is the reflection of the upper in \(z=0\) at the initial time. The two phase clocks can subsequently differ. The normal of the upper inner disk points outward and makes an angle \(0\le\beta\le\pi/2\) with \(e_z\). The two connectors attach to the rest of the surface only at their respective outer circles. No prescribed graph, analytic regularity, harmonic truncation, surface of revolution in space, or monotonic circumference profile is needed.

**Result.** Such a complete \(C^2\) realization with reach at least one cannot reach material displacement three on the pair of rigid inner disks and fixed exterior. The conclusion restricts that marking mechanism. The unknown deforming parts could supply different material marks. Laterally displaced centers, nonparallel rigid faces, and independent nonsymmetric initial placements require their own tests.

## What the two clocks would have accomplished

Write \(S e_z=(\sin\beta,0,\cos\beta)\) after a rotation of the world axes. In an upper or lower rigid port the centered horizontal material coordinates undergo \(R_j S R_{-j}\), with \(R_j\) vertical rotation by the phase \(j\). An initial material point in a rigid disk moves at most \(2a\sin\beta\) at any phase. Indeed write \(S=(q_0,q_x,q_y,q_z)\) in unit quaternions. The horizontal part has squared norm \(\sin^2(\beta/2)\). The scalar product of the quaternions of \(S\) and \(R_j S R_{-j}\) is \(1-2\sin^2(\beta/2)\sin^2(j/2)\ge0\). The largest chord for a vector of length \(a\) is therefore at most \(2a\sin\beta\). Taking the identity world alignment proves the same upper bound for a collection of marks from the two disks and fixed exterior. A necessary condition is \(k=a\sin\beta\ge3/2\).

Conversely, for the two clocks ending at \(\pi-\eta\) and \(\pi+\eta\), choose the initially lowest material point of the upper inner circle and its reflection. Both final heights increase in absolute value by \(a(1+\cos\eta)\sin\beta\). Half the change in their Euclidean distance gives this lower bound for the material displacement after every rigid alignment. If the two maximal planar disk components can be recognized as a pair on the unmarked image, the dot product of their outward normals changes from \(\sin^2\beta-\cos^2\beta\) to \(\sin^2\beta\cos(2\eta)-\cos^2\beta\). This would give a simultaneous positive unmarked displacement for unequal phases. Both formulas refer to whole rigid disks. The following geometric restrictions preclude paying the material threshold this way in the model above.

## Bounds on material radii and center heights

Put \(s=\sin\beta\) and \(c=\cos\beta\). The centers of the unit interior balls at diametrically opposite points of the two outer circles give
\[
b^2+(h-1)^2\le16,\qquad h\ge1.
\]
The second inequality follows by testing one ordinary interior tangent ball against the corresponding point of the other stationary circle. Disjoint reflected inner disks have \(H>k\). The two high mirrored points have interior ball centers with signed heights \(\pm(H+k-c)\), so \(H\le4-k+c\). The interior balls lie in the bounded body, whose diameter equals its boundary diameter.

A further lower bound on \(H\) uses the actual bending cost of continuing the low inner lip. Let \(\ell\) denote the intrinsic meridian interval between the two circular boundaries in unit orthogonal radial coordinates. Any radial geodesic from one boundary reaches the other after this length; a possible common intrinsic shear only changes its arrival phase. The inner point with greatest absolute vertical separation from the outer plane has projected radius \(ac\), giving
\[
\ell\ge\sqrt{(b-ac)^2+(|H-h|+k)^2}.
\]
If this lower bound exceeds \(22/7>\pi\), follow the outward radial geodesic from the *lowest* inner point for length \(\beta\). Its initial vertical tangent component is \(-\sin\beta\). Unit reach bounds the curvature of the space curve by one, hence its vertical component at distance \(v\le\beta\) is at most \(-\sin(\beta-v)\). The endpoint has height at most \(H-k-(1-c)\). It has remained above the reflection plane, since a first point on that plane would coincide with its reflected material counterpart. Its distance in the closed initial metric to that counterpart is at least \(2(\ell-\beta)\ge\pi\): every connecting route traverses both remaining annuli. The chord–intrinsic-distance inequality for reach one requires their Euclidean distance to be at least two. Thus \(H\ge k+2-c\) under the displayed sufficient test. This use of the reflected initial time is essential.

## Opposite ball and two continued tangent tests

Set \(z=|H-h|\). For every \(x/a\in[-1,1]\) one of the two opposite normal-center comparisons has squared separation
\[
(b-\sqrt{(cx-s)^2+a^2-x^2})^2+[z-sx-(1+c)]^2 .
\]
The outer circle point has the same azimuth as the inner signed center. For \(H<h\) reflect the horizontal abscissae and interchange the two signs to obtain the same expression. Every such separation must be at least four.

Take two planar unit directions \(e,f\), and allow the reflected abscissae when \(H<h\). Start at these inner and outer material points and continue each unit-speed geodesic into the connective material for lengths \(v,t\). Geodesic completeness suffices even if a continuation later leaves a collar. Since both points have the specified tangents at the rims and both space curvatures are bounded by one, the new Euclidean separation satisfies
\[
D_\text{near}\le
\left\|\big((a+v)c e_x-(b-t)f_x,\ (a+v)e_y-(b-t)f_y,\ z-(a+v)s e_x\big)\right\|
+\frac{v^2+t^2}{2}.
\]
The intrinsic distance of the two original points, computed in the **entire closed surface**, is at least \(\ell\). Every route from the rigid inner disk to the exterior crosses the annulus from one boundary circle to the other. In its orthogonal radial arclength coordinate, length dominates radial displacement. Conversely a radial geodesic from the vertically extreme inner point reaches some point of the outer circle in length \(\ell\), regardless of angular shear. Its endpoint chord gives the lower bound \(\ell\ge L_0=\sqrt{(b-ac)^2+(z+k)^2}\) already obtained. The triangle inequality now gives intrinsic distance at least \(L_0-v-t\) between the new points. Consequently their separation must be at least
\[
2\sin\left(\frac{\min(\max(0,L_0-v-t),\pi)}{2}\right).
\]
This deals with all paths through the caps as well as paths remaining in the annulus.

## Complete parameter cover

The four interval variables are \(a,b\in[3/2,4]\), \(u=\tan(\beta/2)\in[0,1]\), and \(z\in[0,4]\). The preceding radius and height bounds cover all eligible objects. The script evaluates \(c=(1-u^2)/(1+u^2)\) and \(s=2u/(1+u^2)\) using monotonicity and directed integer arithmetic at scale \(2^{18}\). It checks nine disk abscissae and twelve rational pairs of unit directions with fixed continuation lengths. For the reach lower chord it clamps the length to \(3.1415<\pi\) and evaluates the lower Taylor polynomial through degree seven. Every strict comparison excludes the whole closed parameter box.

The rational point \(a=9/5,\ b=199/50,\ s=440/521,\ c=279/521,\ H=3,\ h=201/200\) illustrates the distinction between the unoriented parts test and the finished connector. Take \(e=(3,4)/5,\ f=(5,12)/13,\ v=9/10,\ t=4/5\). Before continuation \(L_0>4.62\); after continuation the near-chord upper bound is below \(1.784\). Reach would require a chord above \(1.98\). Its formal two-marker amplitude and bare center clearances do not repair this contradiction.

## Reproduction

The standard-library source is [the integer parameter certificate](../scripts/r940_certify_all_centered_reflected_circular_actuators_against_the_full_thickness_and_rigid_mark_amplitude.py), blob `44fa6e18fbd60df7cb804cafc05dbef6a9b07e71`. Native run `47811134089`, job `146601500804`, returned **1,907 boxes, 954 terminal exclusions, zero unresolved**. The leaf counts are 272 by rigid material displacement, 262 by opposite open balls, 243 by paired tangent continuation, 17 by circle ordering, 92 by forced vertical turning and 68 by center-height limits. Artifact `16054728924` has 6,238 bytes, SHA-256 `daa937e5053e3210c4cf26463cdd101719961733ba15669d9824514d65633284`. Its complete integer leaf table has SHA-256 `26166b6e5db38fa918da7b360602ae2ffe28a0ddec51c4d1a2702e776811603d`. The depth-first elementary enclosure and all queried directions are reproducible without prior artifacts.
