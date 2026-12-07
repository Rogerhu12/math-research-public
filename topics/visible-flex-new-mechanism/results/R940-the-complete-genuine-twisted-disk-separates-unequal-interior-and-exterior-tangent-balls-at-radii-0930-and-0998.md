# The complete twisted donor fits separate inward and outward tangent radii of 0.930 and 0.998

For the actual fixed nonreal disk 0≤P≤4, the open balls centered at X(p)−0.930 N(p) and X(q)+0.998 N(q) are disjoint for every ordered pair p,q, including both sites on the complete physical rim. Every smaller ordered radius pair is covered by inclusion. The native disk is shared by all phases as a world point set. The separate phase-dependent shoulder and free initial cap have their own tests.

The source reuses the directed frame bank and the already certified material routes from [the full native-disk calculation](R940-the-entire-nonreal-donor-disk-separates-both-signed-balls-and-satisfies-the-full-phase-short-chord-test.md). For R=0.930, U=0.998 and 0≤t≤1, subtract t²(R+U)² from the squared opposite-center distance. The resulting polynomial in t is

    |D|²+2t D·(R N_p+U N_q)−t² RU|N_q−N_p|²,   D=X_q−X_p.

At coincident sites the equality is the required tangency. Near them, in each unit principal tangent with normal curvature k its leading quadratic coefficient has the form (1+tRk)(1−tUk), up to simultaneous normal-sign change. It remains positive because max(R,U)|k|<1. At a general unit tangent the coefficient is the convex average over its squared principal components. Compact C² regularity therefore excludes a sequence of off-diagonal first contacts approaching the diagonal, uniformly in t. At any putative first contact with an interior foot and true short geodesic length l<1.56, tangent projection gives |D·T|≤t max(R,U)sin(B l), contradicting |D·T|≥sin(B l)/B with B=1.00010042.

For rim pairs the proof uses the directly evaluated upper bound b on |dN/ds| along the real unit-speed rim, world rim-curvature bound C, and bound M on |d²N/ds²|. Splitting the weighted normal sum into its symmetric and antisymmetric parts gives a sufficient inequality, valid for either ordering,

    sinc²(C l/2)−RU b²−|U−R|b−(R+U)(Cb+M)l/6 > 0.

Here |D·(N_q−N_p)|≤b l² and the symmetric normal-sum term uses the ordered double-integral estimate of the preceding result. The coefficient of the true corner interpolation remainder for X±0.88N is an affine expression in 0.88 with nonnegative terms. Multiplication by 0.998/0.88 therefore safely encloses the new two radii. Endpoint coordinates are rounded independently at the actual radii and the two inherited position/normal errors are rescaled. The separation is compared to 1.928 in integer arithmetic.

| Domain | Unresolved counts after refinement |
| --- | --- |
| Entire ordered material disk product | 53,734, 70,038, 1,760, 0 |
| Entire ordered rim product | 164, 152, 128, 0 |

Run 47764308577, job 146445814204, spent 0.622428514 seconds on these independent unequal-radius classifications. Artifact 16035189696 contains 997 bytes, SHA256 505582f23351e86ae0e830a70f99bdc44a2d8e2eab59de3914f799a822abb914. The [registered configuration](../computations/registered-unequal-radius-full-directed-native-donor-test-20261207.json) pins source aac09a7b3e8646d61c898b49248d20d6cb75508a. The shorter-chord metric result at 0.82 was retained from the original test.
