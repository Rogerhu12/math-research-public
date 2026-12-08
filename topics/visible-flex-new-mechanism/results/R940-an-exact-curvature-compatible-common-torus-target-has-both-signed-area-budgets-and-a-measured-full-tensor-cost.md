# A fixed new torus target passes the two-sided curvature and signed-area tests

We froze the returned 129 by 67 periodic quintic scalar $v$ and the original 99 by 49 Fourier log-Cholesky field $H$. For $h=e^{2v}H$ the verifier covers the entire material torus with 715212 rectangular leaves. There are zero undecided leaves and their exact rational material areas sum to one. It obtains
$$
1.1452618473<\max|K_h|<1.1749944954,\quad
229.43236823< A_h <240.05096698,\quad
\int K_h^+\,dA_h=\int K_h^-\,dA_h>16.56791017 .
$$
The equality of the two signed integrals follows from Gauss–Bonnet. In particular $A_h\max|K_h|<282.058565$, within the necessary scale-independent $144\pi$ budget for genus one.

For a selected working radius of 0.948 define the new common target by $h_*=(52957009/50000000)h$. Its curvature is bounded in absolute value by $516768044077782421875/465814777341906255872$, below $1/.948^2$. Its positive-curvature area still exceeds $4\pi$. Only the proposed target was scaled. All world positions, initial diameter, physical reach price and witnesses stay those of the [six-exchange parent](./R940-six-physical-torus-exchanges-improve-the-largest-registered-error-but-both-frozen-targets-fail-on-intrinsic-discs.md). The same scale factor applied to both the objects and the target would leave the dimensionless tests unchanged.

The source is a degree-five periodic scalar with all 8643 coefficients free. Five active-set solves enforced both linear sufficient curvature bounds and a positive-area inequality, using all three returned tensor components at 48 by 3072 physical sites. Its unscaled maximum log error was 0.13577952, compared with 0.14698094 on these same sites for $H$. The 557 by 283 independent material grid missed the actual maximum curvature. On the final fixed $h_*$ the 48-phase maximum relative tensor error is 0.17571337, maximum absolute log error 0.19323695, and RMS log error 0.08541786. These finite physical measurements still exceed the target tolerance. The curvature and signed-area certificates are necessary conditions for a thick embedding in three-space.

At each cell center the verifier encloses the Fourier jets using separated finite sums, with Arb-enclosed roots of unity. Known unit roundoff and subnormal floors bound each finite complex product and sum. Spline jets use finite differences of the exact stored binary coefficients and exact rational cardinal weights. A second-order Taylor enclosure and an independent whole-box curvature expression bound the material extrema. The exponential is evaluated by outward polynomial range reduction and seven squarings. The final rational scaling is checked separately. Mean area and signed curvature include every accepted leaf. [Whole-target verifier](../scripts/r940_enclose_the_curvature_and_positive_gaussian_area_of_the_complete_fourier_and_quintic_torus_metric.py)

The unconstrained coefficient fit is native 48084285246/J147540419214, artifact 16179575633, 571883 bytes, SHA256 075f695dcf92a4fc45972dc6330ae0927952cb44a6b7d375e602df02cff04003. The directed complete enclosure is 48086372930/J147547858972, 39.32 scientific seconds, artifact 16179797404, 770 bytes, SHA256 1c12765f5c39fdf487c6b1394e3d949d3842fc2cd3375b2760f17b034409963b.
