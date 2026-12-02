# R471. Two elliptic-circle obstructions to one realization and their repair on the same fixed metric

Consider the entire R435 closed, marked waist, its six original material charts, the fixed 53d metric, and the original phase interval $0\le h\le\pi/3$. On each of the two flat-chart circles of material radial parameter $r=1.05$, the following statements hold.

1. There is a spatial $C^2$ neighborhood of the e743 initial immersion in which no exact isometry of the fixed metric exists.
2. The actual spline position a925, obtained from e743 by a compactly supported axial displacement, has strictly positive definite oriented second form at every point of both circles at every phase.

This is a local sign repair on two complete circles. The fixed-metric error rose during the repair and the new closed field has no complete 1 ppm or normal-tube certificate.

## Exclusion near e743

Set $v=(r-1.02)/.1=3/10$. The fixed tensor is $E(v)dv^2+G(v)du^2$ on the active chart. The signed-meridian coefficient below uses the production orientation $-(X_x\times X_u)$, with the equivalent radial-coordinate sign convention on each chart. Outward enclosures from the literal e743 and 53d fields give the following strict bounds.

| Chart | Lower bound for fixed $K_g$ | Two angles $u/(2\pi)$ | First $L$ lower bound | Second $L$ upper bound |
|---:|---:|---|---:|---:|
| 4 | .00273797456 | $5/256,113/768$ | .00050349222 | −.00038998298 |
| 1 | .00273856504 | $0,1/6$ | .00069140120 | −.00055665547 |

By rotational invariance, $K_g>0$ all around each connected circle. For any exact immersion the Gauss equation forces the oriented second form to be definite there. Consequently $II(\partial_v,\partial_v)$ is nonzero and has constant sign. On e743 the two strict signs on a single circle persist under sufficiently small $C^2$ perturbations. Either circle gives the asserted exclusion. No determinant assumption on the approximate immersion is needed. Full signed intervals, the physical curvature formula, checks of the meridian chart orientation, and the reproduction command are in the [directed e743 computation](../notes/2026-12-02-2f975-fixed-e743-two-directed-elliptic-circles.md).

## Construction and verification of the repaired field

Add $b(x)e_z$ to the e743 position in two disjoint compact native radial supports. This changes 21 zero-order axial controls on each side. The angular tangent is unchanged. For $N=-X_x\times X_u$ and $n_1=-e_z\times X_u$, the new unnormalized normal is $N+b'n_1$. In particular $n_1\cdot e_z=0$, so all three unnormalized second-form entries are affine in $b'$ and $b''$. Their exact formulas, sampled positive-matrix constraints, native controls, and full commands defining the actual new field are given in the [axial construction and complete angular certificate](../notes/2026-12-02-2f975-fixed-restored-two-complete-latitudes.md).

For completeness, the outward sign calculation evaluates the original fixed meridian integral and the quintic controls containing each requested radial parameter. A scalar triple product of the world-coordinate tangent and second derivatives has angular trigonometric degree at most $3m$ with $m=97$. The determinant of the unnormalized second form has degree at most $6m$. After checking literal D3 symmetry, the computation encloses these scalars on the fundamental sector of 12,288 full-angle nodes. If $M$ is the greatest absolute sample enclosure for a real polynomial of degree $d$ and $\eta=(\pi d/12288)^2/2$, Taylor's formula at a global extremum and the Bernstein second-derivative inequality give $\|p\|_\infty\le M/(1-\eta)$. The departure of either extremum from the sample hull is at most $\eta M/(1-\eta)$. Here $\eta<1$ for both degrees. The resulting lower bounds are

| Chart | $L$ on the entire circle | $\det II^{\mathrm{unnorm}}$ on the entire circle |
|---:|---:|---:|
| 4 | $>.00103578917$ | $>1.18577379\cdot10^{-6}$ |
| 1 | $>.00135441104$ | $>4.35484141\cdot10^{-7}$ |

Both matrices are positive definite by their two leading principal minors. The original world rotation and body argument $u-h$ preserve the result for every phase. The a925 coefficient SHA-256 is `a9252c94f1d4b4097139966cae948267e1f155f4c90c9c2c0e6d9b67ff51202a`, its archive SHA-256 is `6c720fc29ef842afc74630c34d6970506a18ca037a42ea87609c1496d5afa762`, and the unchanged reference coefficient SHA-256 is `53d87bcba619a254ca6829d006d8f219a007125dc029d15c9ffa7e2d9eb5854d`.

The equatorial labels retain their exact coordinates, giving the previous all-Euclidean absolute material bound $>.19600892910$. Numerical observations across the six material meshes give peak relative Gram discrepancy .005018112503, maximum absolute curvature 2.639264655 and minimum support .4278225858. The Gram discrepancy, curvature, and support observations in this paragraph are finite-mesh measurements. The theorem concerns the two indicated curves and does not exclude other realizations of the same metric.
