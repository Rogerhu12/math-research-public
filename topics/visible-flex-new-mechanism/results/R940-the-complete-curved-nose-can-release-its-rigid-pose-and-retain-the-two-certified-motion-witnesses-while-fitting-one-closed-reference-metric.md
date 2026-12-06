# Releasing the upper nose except at the two material witnesses

Take case 24 of [the enclosed eccentric sphere](R940-three-closed-rolling-spheres-with-a-clamped-oscillatory-opening-pass-the-whole-diameter-reach-and-both-motion-tests.md). Its true initial diameter is less than 9.853836482 and its reach is at least 1. Fix this particular initial induced metric. The [directed paths](R940-diagonal-material-paths-exclude-three-rigid-stations-of-the-contracted-handle-while-its-two-motion-witnesses-remain-available.md) exclude the original rigid mouth and the start and middle of the original rigid nose at the terminal pose. Release all three of these sections. Prescribe only the positions of the two upper material points at nose meridional parameters \(34/52,\ 45/52\) and respective bearings \(72/144,\ 123/144\) turns. The first is the original unmarked-distance witness, and the second is the only moving point with nonzero weight in the marked-distance certificate. Every point on the stationary exterior remains fixed.

## Complete spatial definition

Let \(x\) increase inwards. In the oscillatory entrance set \(x=\sqrt{1+q_{\rm end}^2}(r_0-r)\), continuing it by meridional or centerline arclength through the flare, straight cylinder, elbow, upper cylinder and curved nose. At the incoming flare the first and second derivatives of this coordinate agree because \(q=q_{\rm end}\) and \(q_r=0\). On the elbow \(x\) measures centerline arclength and the actual meridian speed is \(1-a\kappa\cos u\). At both elbow ends \(\kappa=\kappa'=0\), giving the same two jets across each adjoining cylinder. Write the displacement in the three **fixed world components**:
\[
 Y=X_0+\sum_{j,m} b_{jm}\,B_j(x) f_m(u)
       +W(x)\{v+A(X_0-X_{\rm pole})\}.
\]
The \(B_j\) are degree-five splines with their first and last three endpoint controls removed. They have zero value, slope and second derivative at their support ends, join to the unchanged plate, and stop at the nose station .961. The angular functions are the constant and the sine and cosine through harmonic 4. The quintic step \(W\) is zero below the flare's upper seam and one on the complete nose. The entire last polar neighborhood is thus an affine image in the original regular Cartesian chart, including the pole. This spatial definition is \(C^2\); strict immersion and injectivity for its large finite coefficients require additional tests.

The prescribed trajectories use the true world yaw \(-2.38t\), height \(-.96(3t^2-2t^3)\), and the original material bearings. Each fixed-time solve imposes six Cartesian equalities. To impose them literally on a mathematically exact family from stored floating coefficients, write \(P,Q\) for the distinct initial witness points, \(L(X)=(X-P)\cdot(Q-P)/|Q-P|^2\), and let \(e_P,e_Q\) be the desired minus actual displacements evaluated on those two labels. Add \(W(x)[(1-L(X_0))e_P+L(X_0)e_Q]\). This is inside the same four affine columns per coordinate. It preserves the exterior and introduces no new pole or seam condition. Continuous interpolation of the 12 coefficient arrays, followed by this two-point correction, defines an entire spatially \(C^2\) time family. At \(t=0\) the displacement vanishes. At \(t=1\) the original support of the three integer Procrustes weights and the two endpoints of the diameter witness are exactly restored. Hence their lower bounds 2.96460145 and .48022957 on the marked and unmarked displacements respectively still apply to these image maps. This transfer uses the known initial diameter and the exact witness locations. It gives no lower bound on the reach of the deformed image.

## Actual tensor, curvature and contact data

The independent Gauss–Newton steps used 265 scalar shape functions for each of the three spatial components. On every time slice the physical metric was computed from the actual new pair \(Y_x,Y_u\) relative to the one initial Gram matrix. Every output contains position, two first and three second Cartesian derivatives on two different layouts. The first has 2850 material points and the second 7353. Each includes all six sections, all angular positions of its layout, the turn smoothstep breakpoints as radial boundaries and the four cutoff points of each of the outermost five stored tail layers. The analytic shape formula covers the remaining entrance. The table gives the maximum relative spectral error and the largest absolute physical principal curvature on the independent layout. The last column is the largest observed relative penetration into an ordered ball of radius .9854, over both signs, including the directly sampled stationary exterior.

| Time | Relative metric error | Largest absolute curvature | Relative penetration |
|---:|---:|---:|---:|
| .0001 | .00004752235 | .983935 | \(<10^{-14}\) |
| .001 | .0004795559 | 1.020142 | .00002728 |
| .01 | .005541526 | 1.336285 | .059551 |
| .08 | .04149253 | 3.103780 | .341466 |
| .32 | .177394 | 12.85465 | .947828 |
| .72 | .359580 | 15.21160 | .998564 |
| 1 | .447524 | 20.02078 | .991906 |

The two work and independent terminal errors are .445129 and .447524. The largest measured hard-position residual over all 12 frames is below \(1.1\,10^{-14}\) before the symbolic two-point correction. Positive sampled area and positive determinant of the terminal affine polar part do not certify global embedding. These fields fail the metric and rolling conditions. Moving the complete nose and preserving its actual large displacements removes the previously excluded boundary condition but does not solve the full isometric flex.

Run 47609733297, job 145956418610, source `287a9dc58703edb906aac7e2efd5d4e20a6ce26f`, configuration `1e2e230cfc66da786566df420baa2e81bf9f3aa2`. Artifact 15971205002, 16468669 bytes, SHA-256 `e47ea692af8385d8cecf6472f79086a16e3b0f0804c968449ed84f5f9a9c22a0`. It stores the coefficients, every successful step, both complete arrays of six jets at each time, the two original witness coordinates, the common reference jets and the sampled stationary exterior.


## Joint spatial corrections from the measured focal and ordered-contact failures

On five stored frames keep the reference and both prescribed endpoint positions. Enrich the radial spline knots and use all three Cartesian components across the full handle. For a tangent-column matrix \(P\), a true principal direction \(v\) normalized by \(v^TP^TPv=1\), and \(A=\sum v_iv_jY_{ij}\), put \(t=(P^TP)^{-1}P^TA\). With \(II=N\cdot D^2Y\), the fixed-ray first variation of the signed principal curvature is
\[
 \delta\kappa=N\cdot(\delta A-\delta P\,t)-2\kappa(Pv)\cdot(\delta P\,v).
\]
For an ordered chord \(D=Y_j-Y_i\) and sign \(\sigma\), the squared ball residual is
\[
 B=\{2\sigma r\,N_i\cdot D-|D|^2\}/r^2 .
\]
Its derivative includes both endpoint changes and \(\delta N_i=-P_i(P_i^TP_i)^{-1}(\delta P_i)^TN_i\). Both signs, all three components of material strain and the true stationary exterior contribute inequalities in a single linear program. Fixed-ray and fixed-chord finite differences checked the full assembled derivatives on each of the five actual inputs; their maximum relative discrepancy, with denominator \(1+|\mathrm{derivative}|\), was below \(7.57\,10^{-9}\).

Two newly shifted angular layouts, with independent radial points in the enlarged spline partition, reevaluated every tried amplitude. The work objective combined the three maximum violations rescaled by their starting magnitudes. At .001, .01 and .08 none of the finite trials lowered that aggregate on the two layouts. Times .32 and 1 accepted four steps apiece. On the independent layout the following values were obtained before and after changing the actual shape.

| Time | Largest relative metric error | Peak absolute curvature | Largest positive squared ball residual |
|---|---:|---:|---:|
| .32 | .180723 → .169329 | 12.9751 → 12.1998 | .998332 → .999641 |
| 1 | .453855 → .423003 | 20.2930 → 14.1513 | .999965 → .999861 |

The curvature and Gram improvements leave definite large rolling failures, and the independent ball residual at .32 increased. Only eight spatial steps were accepted. The updated values at the two material witnesses differed from their saved positions by at most \(7.32\,10^{-12}\) before the exact affine correction stated above. The independent layouts here use different angular points from the first table.

Run 47610258865, job 145958061987. Artifact 15970809169, 7467207 bytes, SHA-256 `86e62c9eaed74b742281237ef037daba9170cf94975f88b992b40b34d4410808`. The ten actual arrays of six Cartesian jets and the two coefficient layers are retained. Source `d558dde384fdc095522eb3e70ea060418c814c2e`.

## Distances from the initial sphere to the two retained upper material points

Run 47610901815, job 145960132073, restored the actual initial six-jet array and stationary shell from the same input, thinned the radial samples, and formed a material route graph. Every selected edge shorter than 1.8 used the unit-reach arc estimate \(2\arcsin(d/2)\) with a working coordinate allowance, followed by an upward integer weight. At the stationary end the real normal adds a one-ended tangent-turning loss. For the two upper material positions the largest numerical values of terminal chord plus that loss minus dilated initial route length were −.646003269 and −.202259109. The trial searched every selected free material point as well, using convex combinations of upper-distance balls centered at the retained anchors and both normal balls of each stationary boundary point. After 125 dual steps the largest upper-ball squared gap was −.000215668 and the strongest exterior-ball gap was −.0270140791. The tests found no strict new exclusion. These finite comparisons apply to the defined stationary exterior and prescribed two upper points. The all-moving shell and nose in the subsequent work change these assumptions.

Artifact 15970949212, 9299573 bytes, SHA-256 `e482f107d1a1e55f0150b156b76e293e7a61481091a49a7ee629837b7e0c9f0c`, contains the initial graph with its predecessor arrays, both coordinates of the true upper points, the chosen convex weights, and both endpoint route chains.
