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
