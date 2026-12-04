# Four positive speed programs on a uniform heading grid do not close the registered polar meridians

Run [47339523132](https://github.com/Rogerhu12/math-research-public/actions/runs/47339523132), job 145063469203, tested independent speed fields on the two mirror meridians before selecting their common metric. The restored pole height was 1.1575000000000002. The physical length from the pole to the inner edge of the native flat collar was 1.4792999999998175 and the collar added .0007. The two target pairs of horizontal radius and vertical descent were (1.1108189688029118, .9085635755565066) and (.38655476953062284, .9140158215881602). The positive turning angles were 1.5844957671505453 and 1.9353217441078818 radians. The finite native circumferential curvatures at the two axes were 3.38960584287596 and .32911372886775725.

The independent parameter on each axis was y in [0,1], with heading θ(y)=θ(1)y(3−y²)/2. Its speed was θ′/4.315 plus a positive field obtained by cubic smoothstep interpolation of 49 uniformly spaced node values. Each physical endpoint provided three linear equations for length, horizontal displacement and descent. The first two excess-speed coefficients were tied on each curve. The last two speeds were coupled so that one radial Gaussian curvature could have the required limiting ratio to both actual meridional curvatures.

| Case | Cost of maximum slope | Excess-speed floor | Minimum terminal speeds |
|---|---:|---:|---|
| 0 | .04 | .002 | .80, .22 |
| 1 | .17 | .006 | 1.40, .35 |
| 2 | .012 | .001 | .10, .02 |
| 3 | .24 | .0005 | 1.86, .39 |

HiGHS returned infeasible on all four finite programs. The run issued no common-radius programs and produced no closed meridian pair. It repeated no previous nonlinear endpoint fit, quarter-frame optimization, height search or shoulder development. This outcome concerns the specified interpolation widths and node constraints. It supplies no exclusion of general positive speed measures at these two angles or of the entire polar metric.

A general construction can concentrate the excess speed on three disjoint angular intervals. For terminal angle θ and curvature budget B let ℓ=R−θ/B and D=(r,d)−(sinθ,1−cosθ)/B. The normalized excess displacement D/ℓ belongs to the convex hull of the circular arc from angle zero to θ. When this point is strictly between the straight chord and the circular boundary, it lies inside the triangle with vertices at the two endpoints and at angle arg D. Three sufficiently concentrated positive speed functions near those directions have a nonsingular moment matrix and positive coefficients solving all three equations. The source LP restricted how tightly the first direction could be localized. A finite angular margin or the measured positive coefficients of the new construction still have to be checked for the actual registrations.

The trigger was `2f5f765047f4ef39a3ad2599520305b5eb1cdc37`. Core `fa0683cf5203c62ae04eb075ccddb727b3ff525a`, entry `705815d0478aab24dc99507039c691a794ada3e2`, configuration `87c99484dc94e5345423c6c1c760b2b5d40aac3c`, workflow `68ffb6e5b33706c61dd69c8a82c34b75bb378a45`. The archive 15842507270 has 1520 bytes and SHA-256 `0a0ba582075840a1bd1191655d78619caed932d948566e3ba11c0cffa66b26d9`. The summary has 2254 bytes and SHA-256 `e5b8955a44061a40c6c8ed72e5d1d02ed566083a1bd5f6c4bc8e1cd378541e4f`. The scientific interval was 64,913,561 ns, included in the outer 819,105,033 ns.
