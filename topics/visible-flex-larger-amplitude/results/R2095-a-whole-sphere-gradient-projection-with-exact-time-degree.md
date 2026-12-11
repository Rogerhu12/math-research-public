# A whole-sphere gradient projection with exact time degree

Keep the initial metric and the physical motion of R2118. At every material point let $A$ be the two-by-three derivative frame in an orthonormal material basis for the initial metric. A first Newton step towards an orthonormal frame prescribes the differential increment
$$
        T=-\tfrac12(AA^T-I)A .
$$
With $E=AA^T-I$, the metric error of $A+T$ is exactly $-3E^2/4+E^3/4$. A prescribed differential need not integrate. Here one fixed least-squares solve projects this target to the differentials of actual global displacement fields, including the material two-jet constraints. The results give modest RMS improvement and bounded time interpolation in both spatial spaces. They do not demonstrate a vanishing maximum norm.

| Panels | Largest RMS among 65 test times, initial / half / unit step (ppm) | Largest peak at those test times, initial / half / unit step (ppm) | Separate whole-time envelope, half / unit (ppm) |
|---|---|---|---|
| 36, 23, 18 | .21576 / .18861 / .17575 | .78650 / .74812 / .77230 | .78836 / .82218 |
| 84, 54, 37 | .21777 / .18365 / .16841 | .78647 / .77319 / .77759 | .80594 / .81812 |

The test-time columns use three shifted samples per spatial panel. The whole-time column uses two other samples per panel. A result on either finite collection of spatial nodes does not bound the complementary spatial regions.

## Projection and time dependence

Use the Cartesian spline space of R2087, with zero-displacement gauge at the initial time. For each coordinate write $D$ for its two whitened derivative matrices. Use positive trapezoidal initial area weights at the interior nodes. The polar row has zero area weight and is independently evaluated with its proper Cartesian two-jet. Solve the regularized weighted least-squares problem for $Dz-T$ at each time, with a fixed diagonal scaling and $10^{-11}$ diagonal regularizer in the scaled variables. The matrix is independent of time. Taking its normal equation against $z$ gives $\langle Dz,T\rangle_W=\|Dz\|_W^2$ plus the nonnegative regularization term. The returned gradient and its selected scalar multiple are derivatives of one spatially $C^2$ position.

On each of the three original time slabs $A$ has denominator $d$ of degree 25. Thus $d^3T$ has degree at most 75. The fixed spatial projection preserves that degree. Use 76 cosine nodes for the homogeneous correction, retaining identical dehomogenized endpoint rows at each join and zero at the initial time. The new derivative is rational with denominator $d^3$; its metric numerator has degree at most 150. Check it with a 151-node cosine transform and 768 fine angle subdivisions per slab, using the scalar interpolation estimate in R2087. The computed coefficients are floating-point. The comparison in the table is directly with the same initial metric at every time. The tests also evaluate the radius, support and principal curvatures from the true position jets at 17 more densely resolved spatial slices for each audited step size.

## Reproduction

Use run 48840663118 with NumPy 2.2.6 and SciPy 1.15.3. Its complete project.py source, the exact previous atlas, the radius and angle data, and the frozen state are specified in .github/workflows/larger-6b811939-whole-sphere-gradient-projection-of-the-fixed-polar-frames.yml at commit 846478296361402bc3efe4922790e099aabcee96.

| Job | Archive and bytes | Archive SHA-256 | polar-gradient.npz SHA-256 | gradient.json SHA-256 |
|---|---|---|---|---|
| 150179421979 | 16553523441, 5919252 | 01b2f07594f976ac155b8a81f11e828db6dbe842d41907e5f6e004fcd0ce0b36 | da57beac9634e0a81690e6fad8da6e32648ca22c394e04f32c1279505b4a4e9b | 30c03f71473a292fdf1fda96d5bdf3cc2f5a0f56bed5eb7f41542291d64ef218 |
| 150179423040 | 16554351019, 27612015 | c04f40b28d77c8d4f4b70ecf08f77c33ef26800db4897201af66f0c59e733200 | b264617725cba203b65656ad4a5ba8bacd57b6fd318f2c674c961ac4fedb7488 | 63a01a7f871a665ba326f5331de6033a13bfb96bd1e3ceb3dddd77f03be34d19 |
