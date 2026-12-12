# The complete integral profiles of two physical sphere motions

We evaluated the actual eighteenth-degree motion and the motion using piecewise cubics on 54 intervals of half the physical time. The latter uses four **positions** of the former at fractions \(0,1/3,2/3,1\) in each physical-time interval, then adds its saved not-a-knot Cartesian spline. The position increment at the initial time is retained. The other half of each movie follows by the quarter-turn exchange of the two vertical mirrors. The frozen target is the same tensor used by the physical position code.

| Quantity on 649 physical times | Eighteenth degree | Joint cubic |
|---|---:|---:|
| Initial area | 23.54864609832 | 23.54882266054 |
| Area range | 23.54850634732 to 23.54926292113 | 23.54858529920 to 23.54901372368 |
| Total mean curvature range | 18.10615438908 to 18.10746800908 | 18.10609213174 to 18.10746460321 |
| Either vertical mirror perimeter range | 9.16691304375 to 9.16799941863 | 9.16697758623 to 9.16803397816 |
| Horizontal mirror perimeter range | 6.29086920268 to 6.29128944193 | 6.29090627013 to 6.29130590695 |
| Registered eigenvalue range on these grids | .9994789080 to 1.0005193446 | .9996418528 to 1.0003558748 |
| Area price in ppm | 16.0638991 | 9.0965248 |

The area price is \((A_{\max}-A_{\min})/(A_{\max}+A_{\min})\). A relative eigenvalue error \(\varepsilon\) against any common metric requires this quantity to be at most \(\varepsilon\), including after independent material re-registration. These prices use numerical quadrature. Rigorous enclosures of two actual physical areas would certify the corresponding lower bound.

## Simultaneous area and total mean-curvature correction

For a homothety \(d\) and an additive outward normal offset \(z\) on the positive parallel branch, the corrected integrals are \(d^2 A+2dzM+4\pi z^2\) and \(dM+4\pi z\). Here \(M\) is the integral of half the trace of the shape operator. At every sampled time we used the positive solution
\[
 d^2=\frac{A_0-M_0^2/(4\pi)}{A-M^2/(4\pi)},\qquad z=\frac{M_0-dM}{4\pi}.
\]
For the actual registered metric \(G\), physical second form \(b\), and Gaussian curvature \(K\), the corrected form is exactly
\[
 (d^2-z^2 K)G+(2dz+z^2\operatorname{tr}_G b)b.
\]
The field calculation therefore assesses the actual physical change, including its directional strain.

| Fine-grid values | Eighteenth degree | Joint cubic |
|---|---:|---:|
| Positive scale \(d\) | .9997200654 to 1.0004133902 | .9999469921 to 1.0007173933 |
| Additive normal offset \(z\) | −.00054401991 to .00035799765 | −.00093544212 to .00006806324 |
| Eigenvalues after both corrections | .9967234736 to 1.0046905162 | .9949687366 to 1.0078342373 |

The cubic reduces the area variation. Forcing both integral corrections through these two physical parameters increases its largest sampled error against the frozen tensor to about 7,834 ppm. A correction that takes advantage of position-dependent normal responses may distribute this cost differently. Applying the [five-integral calibration](R940-a-physical-change-on-six-planar-vertices-and-twelve-cylindrical-edges-gives-a-common-flat-neighborhood-throughout-a-closed-thick-motion.md) on the same time samples, including reflection before fitting the unequal initial vertical periods, gives a smallest initial triple of half-widths \((.00011746473,.00007970263,0)\) for the cubic. Its best inherited diameter allowance using the *assumed* unmodified radius .298832 is 2.98087972. Inherited global tube bounds for a physically different movie still require that movie's own lower radius.

The fine level used Gauss quadrature of order 7 on each of the 53 radial spans and composite Simpson quadrature on 240 intervals in the angular quadrant. A separate level used order 4 and 120 angular intervals. Their cubic area ranges were [23.54859075737, 23.54901923442] and [23.54858529920, 23.54901372368]. Both used six subdivisions on every physical-time interval in the half-movie. The archive contains both complete time tables, including the per-time physical corrections and metric prices. Run 48981513858, job 150655239398, artifact 16620757427, ZIP SHA-256 83bf1a74bcda3b858c572d53b4334ac548dbd7c7133f1a327c5cc7664666bd18. The original [610 ppm proof](R940-one-polynomial-thick-sphere-motion-with-the-whole-material-and-time-error-below-610-ppm.md) applies to its own eighteenth-degree object.