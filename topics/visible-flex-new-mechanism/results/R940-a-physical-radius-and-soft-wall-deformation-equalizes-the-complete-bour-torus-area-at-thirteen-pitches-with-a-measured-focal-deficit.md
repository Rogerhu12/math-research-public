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

## Seven initial diameter steps

A separate 120-coordinate program changes the entire initial world return and its early-time neighborhood through forty smooth tensor functions in three ambient components. All vanish with their two derivatives along the hard strip. At each candidate physical field the preceding area scalar is solved again. Its derivative subtracts the derivative of area with respect to each world coefficient divided by the derivative with respect to that scalar. The constrained program uses all competing sampled diameter pairs and the two signed principal curvatures. Every accepted line-search step also checks the two ordinary rolling balls and the opposing ball centers.

Seven steps lowered the working initial diameter from 2.68315686 to 2.67565855 before the eighth search found no acceptable step. A separate 197-longitude grid offset by half a cell gave diameter 2.67595292729, compared to 2.68376635 for the earlier unperturbed first time. The initial focal product at the program's radius .267 is .99947126 with all three sampled ball signs at roundoff. A newly tested intervening pitch .2758998916 has focal product 1.00197388 and an opposing ball gap of \(-2.85\,10^{-6}\). The prescribed tenth of the actual measured initial diameter is itself .26759529, greater than the program radius. On all fifteen actual complete fields the independently recalculated area differs from 13.840539715135929 by at most \(2.90\,10^{-9}\). The registered pairwise log peak is 2.191905809 and the new physical marked estimate is .3265928654 of the initial diameter. The terminal diameter difference divided by two is .19251136. The true initial geometric change helps the diameter gate but does not clear the intervening focal or requested radius gates.

Run 48020197352, job 147319116026, artifact 16148283885, 4,859 bytes, SHA256 26cb1ab6506721fecd05c5b686e03b8fc2811fba6b30504292d11b543d8f5eb7. Its complete coefficients, line-search results, and all fifteen independent diagnostics are saved. The source is commit c3e2ada4572e046c368dfa69ccfa9d665898091a, blob 395ba7b933b5ced448a99153ddf119df43973686.
