# Every ordered radius-0.716 normal ball on the union of the two true helicoidal caps clears the union throughout all four motions

For each of the four screw-pitch histories, each \(0\le t\le1\), every ordered pair of points \(x,y\) in the union of the two prescribed closed material disks and either unit normal \(\nu_x\) to its source disk,
\[
 |x\pm0.716\,\nu_x-y|\ge0.716 .
\]
The statement includes pairs on different disks and both orders. Each disk carries its original spherical metric exactly. This result concerns the prescribed caps. There are separate necessary tests involving a source or a target on the free part of the closed sphere.

## Early time

Write \(P_i\) for the two material poles, \(d=|P_1-P_0|\), \(e=(P_1-P_0)/d\), and take the inward-pointing chord directions \(e_0=e,e_1=-e\). For \(r=0.716\) let
\[
 H_i^j=\sup_{x\in D_i} e_i\cdot(x-P_i+jrN_x),\qquad j=0,1,-1 .
\]
Then the distance from every signed center \(x+jrN_x\) to every \(y\in D_{1-i}\) is bounded below by \(d-H_i^j-H_{1-i}^0\). This uses an actual unit direction at the same time on both disks.

The material meridian from a pole to any cap point has length at most \(L=Sa<0.619080\). The already verified curvature bound \(B<1.320293\) gives normal angle variation at most \(BL\). The evaluation checked in every time interval that the angle of the pole normal to both chord directions exceeds \(BL\). A linear height maximum in the interior of any of the three caps \(x,x+rN,x-rN\) would require one of those chord directions as a normal. The original cap is regular and \(rB<1\) keeps the two parallel caps regular with the same normals. Hence the maxima of all three heights lie on their full genuine rims.

The initial chord heading is evaluated from the saved pole positions. For time \(t\) in the early interpolation, let \(d_0=d(0)\), \(\delta=d-d_0\), and let \(q\) be the prescribed quintic blend. Relative to the initial chord, the first normalized direction has turn at most \(\arctan(\delta |f_{xy}|/d_0)\). Blending it with another unit direction moves it by at most \(\arcsin(q/(1-q))\), by the tangent cone of the ball of radius \(q\) about a point of length \(1-q\). The northern rigid frame contributes at most \(\delta |f_{\rm rot}|+\pi q\). Its saved initial extra rotation is the identity. Each donor includes its actual material tilt, its varying spindle parameter and pitch and the orthogonal pole-frame alignment. The interval evaluation transports the true initial chord into the native donor, computing signed supports relative to its moving pole. A remaining direction angle \(\Delta\) costs at most \(L\Delta\) for the position or \((L+r)\Delta\) for the signed center.

For a rim point at angle \(u\), the material speed is \(S\sin(a)\). The sampled-to-continuous support error therefore is bounded above by \(S\sin(a)\pi/512\) for positions and \((1+rB)S\sin(a)\pi/512\) for signed centers. No normal, position or phase interpolation is required between nodes. A 160-bit Arb evaluation used 32 contiguous time intervals covering \([0,27/1000]\), 512 rim angles on each end in each interval, and 24 enclosing integration subintervals for the two non-elementary position primitives. It enclosed the four terminal parameter choices together. All four ordered signed lower bounds, in every early interval, exceed **0.81294321085**. The archive includes all 32 time boxes, signed upper supports, angle cone margins and maximizing grid indices.

## All times

After \(t=27/1000\) the prescribed pole chord increases and the two caps each remain within intrinsic, hence ambient, distance \(L\) of their poles. Their point pairs are more than 1.43619645 apart. Subtracting \(r\) for a signed center proves both orders and signs through the remainder of the interval. On one disk, the previously certified whole-cap principal curvature, intrinsic diameter and geodesic comparison give the two ordered ball inequalities at a radius above 0.75740764, for all times. Applying the three bounds to the relevant pairs gives the stated result. [Late cross-cap distance](R939-the-real-pole-poses-separate-all-four-helicoidal-cap-pairs-after-the-first-point-zero-two-seven-of-the-motion.md). [Whole-cap ball comparison](R939-the-eight-helicoidal-spindle-disks-keep-their-common-spherical-metric-and-two-sided-balls-throughout-every-pitch-history.md).

[Run 47562075365](https://github.com/Rogerhu12/math-research-public/actions/runs/47562075365), job 145805401929. The new early calculation took 6.582 seconds including imports. Trigger `22cfee723ab528a3461bb3455f0dbfe7169ba2fc`, [source](../scripts/r939_enclose_both_signed_rim_supports_of_the_actual_helicoidal_caps_during_the_early_pole_motion.py) blob `72e585630215f4631f53f7628608a9aea237ef72`, [configuration](../computations/two-signed-helicoidal-rim-support-functions-on-the-unresolved-early-time-interval-20261205.json) SHA-256 `bdfc54fa30f43e3cd8f4ca6c80557b2adb3cd925cbf6f7a891e473be52ca8d52`. Artifact 15951000513 has 12,461 bytes and SHA-256 `761f83030f1a3d9e69aa72742157949fa228a41e01b69062dc1dd9f8968bc7cd`. The 43,545-byte summary SHA-256 is `3b54be1d02ce49d941c43de282686abc0280d461746233229e841a3f02f9fdda`.
