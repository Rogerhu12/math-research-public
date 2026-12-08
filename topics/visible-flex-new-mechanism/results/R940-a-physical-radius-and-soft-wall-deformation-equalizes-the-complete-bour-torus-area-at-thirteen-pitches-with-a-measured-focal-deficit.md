# Physical changes equalize the complete torus area on thirteen pitches

Start with the [balanced physical Bour return](R940-the-balanced-physical-bour-return-exceeds-both-displacement-thresholds-and-passes-the-seven-phase-focal-and-ball-checks.md). At each pitch release the physical return radius \(R\), move its entire spine to \(C-Rn\), and rebuild its actual normal frame, circle, hard graph and two balanced shoulders. Add a second true radial displacement supported outside the registered hard strip. The four profiles tested are of the form
\[
 L(u,w)=\left[\frac{(\cos(.30)-\cos w)_+}{1+\cos(.30)}\right]^3
 (1+A\cos(ku-\phi))\,n_w .
\]
Each support cutoff has two continuous derivatives. Both complete spatial tangents and all three second derivatives include the moving \(n_w\). The winning profile has \(A=0\). For fixed \(R\), solve a scalar \(b\) for whole-surface area. With \(F\) the full new graph, the cross product that defines this area has the exact finite form
\[
 (F_u+bL_u)\times(F_w+bL_w)=U+bV+b^2 Z.
\]
The independent quadrature includes both signs of all knots of the hard graph and of the balanced curvature tail, and the boundary of this new radial profile.

A first calculation stopped with a syntax error before scientific evaluation. The corrected calculation evaluated 435 different combinations of common area, profile and initial radius with a complete seven-pitch continuation. The selected initial radius is .2763941618330342; the terminal radius is .2683941618330342. Shape-preserving cubic interpolation specifies \(R(v)\) through all seven radius stations. At the six new intermediate pitches the scalar \(b\) is solved again for the selected whole area. These are actual changed physical shapes, including both endpoints.

The original fixed-radius area's seven values ranged from 13.5244189852 to 13.8496642407. The common target is 13.840539715135929. The independent \(171\)-longitude, split eight-point Gauss rule and the \(139\)-longitude, split six-point rule differ by at most \(1.34929\,10^{-10}\) on the thirteen resulting shapes. All thirteen actual derivatives of area with respect to \(b\) exceed 17.0102. This is a numerical certificate of continuation at the thirteen tested pitches. It does not enclose the area quadrature error or nonvanishing derivative for the full pitch interval.

On the independent physical six-jet grid the true initial diameter estimate is 2.68376635256. Its tenth times the greatest sampled absolute principal curvature is 1.00475522346, at pitch \(-.4178739153130092\). The ordered and inside rolling-ball gaps there are about \(-.000824858\). The complete pairwise log Gram peak on all 78 pairs of the thirteen registered material fields is 2.17899061227. The weighted physical marker lower estimate is \(.3249140883 D_0\), and the terminal-minus-initial diameter estimate divided by two is .18866252. The curvature and ball tests reject this selected family's requested radius. Achieving equal total area has left a substantial local metric defect.

The underlying source is commit f44b57ced58ebdea2897296fd08c615669b9e47f, blob 8182662fae849d30d02fd0f8bff61f762451d3af. The successful run is 48018813254, job 147314453307. Artifact 16149940350 has 14,108,491 bytes and SHA256 0d8b06a76cafad703b6629dbba841f5fd268ffe94b348ae1b9d838d0a04f52fd. It retains the twenty leading designs, every actual held radius, area, derivative and geometric measurement, and both new full endpoint fields.