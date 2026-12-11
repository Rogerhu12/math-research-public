# R2155. Whole-time tangent rank, embedding and the focal-radius criterion on the exact fine physical sphere

**Computer-assisted proof.** On the R2151 fixed and exactly seam-repaired fine R2138 movie, the largest change in the full two-row tangent matrix from the original R2118 geometry is $<.002372073$ on the shoulder and $<.008519443$ on the disk, continuously over the full material and time domains. Both matrices use the same regular frames as R2185. Every new map is a $C^2$ embedding; its actual oriented normal has weighted support surplus $>.11476$ at radius $.3308$. On each physical time slice the only obstruction to reach up to $.3308$ is its own focal radius. [R2151](R2151-geometry-transfer-to-the-fixed-fine-sphere-from-position-and-normal-cones.md) · [R2185](R2185-certified-curvature-and-normal-tubes-for-damped-local-time-expansions.md)

## Directed comparison in the two material frames

Read the three sets of R2151 frozen binary64 basis matrices, the fixed fine state, the original R2118 reference, and the two preceding design states by their checksums. The coefficient products are interpreted as exact real sums of products of the supplied dyadics. Use the same exact Hermite repair on the shoulder as R2151, without changing the waist position. Compare the whole continuous maps. For each of the three correction groups differentiate the separated positional series. The two columns on the shoulder are the derivative in the original physical shoulder coordinate $x$ and $\partial_q$. At the disk they are $\partial_r$ and $\partial_q/r$, where $r=R_{\rm disk}y$ and $0\le y\le1$. This includes the limiting tangent bases around the pole.

For a disk term $y^mP_j^{(0,m)}(2y^2-1)$ the radial row is the sum of the two terms
$$
 R_{\rm disk}^{-1}m y^{m-1}P_j^{(0,m)}(2y^2-1),\qquad
 2R_{\rm disk}^{-1}y^{m+1}(j+m+1)P_{j-1}^{(1,m+1)}(2y^2-1).
$$
Omit the first term for $m=0$ and the second for $j=0$. With the opposite longitude quadrature and its appropriate sign, the normalized longitude row uses just the first radial polynomial. This cancels the apparent division at the pole *before* evaluation. On the shoulder $T_l'(\cos v)=l\sin(lv)/\sin v$ with its exact endpoint values is scaled by $2/X$. The longitude derivative has its usual factor $m$.

The two time denominators and the independent three-variable norming argument are as in R2151; differentiating these physical coordinates makes no new time denominator. The maximum temporal, radial and longitude degrees are still at most 112, 119 and 57. The interval counts are 560 in the time angle, 595 in the radial angle and 171 in each longitude quadrant. R2151's exact file of frozen bases has SHA-256 244d228fa488a0916809c4bc3fa90e51de36609ea71279b5443eb98f0492b668. Every loaded array was checked against the individual digest list in its companion report.

On the Cartesian difference of the two regular derivatives evaluate the $2\times3$ operator norm as the square root of the larger eigenvalue of the $2\times2$ Gram matrix. For norming apply the scalar trigonometric inequality to every fixed pair of unit source and target test vectors and then maximize. The pretabulated radial derivatives use 320-bit Arb, rounded only after a check of absolute error $<10^{-13}(1+|\text{entry}|)$. For the angular factors the allowance remains $2\cdot10^{-15}$. The full Euclidean matrix comparison uses the nodal absolute-product bounds, maximum checked table magnitude, fewer than 256 terms per contraction, and the explicit $10^{-10}(1+\text{maximum basis})(1+\text{nodal absolute mass})$ grid enlargement. The R2151 shoulder seam first-derivative allowance is added after norming. The independent grid operator maxima before enlargement were $.00207197317$ and $.00744285653$ respectively.

| Whole-time operator | Strict upper bound |
|---|---:|
| $\|D(F-P)\|_{\rm op}$ in shoulder coordinates | .002372073 |
| $\|D(F-P)\|_{\rm op}$ in flat polar coordinates | .008519443 |

## Real tangent lower bounds and the signed normal

The original R2185 certificate concerns precisely these two material frames of R2118, including the physical polar divisor $r$. It places the minimum singular value of the old full-time tangent matrices above $.228$. Consequently, without an inverse fit,
$$
 \sigma_{\min}(DF)>.225627927\quad\text{on the shoulder},\qquad
 \sigma_{\min}(DF)>.219480557\quad\text{on the disk}.
$$
In particular the new full-sphere Gram eigenvalues in these frames exceed $.04817$ everywhere. At the pole these statements refer to orthonormal rotations of the Cartesian material tangent basis. Along the seam each chart uses the same transition as the locked $C^2$ representative.

Let $e=\|D(F-P)\|_{\rm op}/\sigma_{\min}(DP)<.0374$. Any unit vector $u=DP(v)$ in the old tangent plane is within $e$ of the vector $DF(v)$ in the new plane. Thus the sine of the angle between their unoriented normals is at most $e$. Along $DP+\lambda D(F-P)$, $0\le\lambda\le1$, all tangent pairs retain rank, so the continuously oriented new normal has positive dot product with the old outward normal. Its Euclidean difference from that old normal is at most $\sqrt{2-2\sqrt{1-e^2}}<.0375$ at the *same material point*. This comparison does not use the curvatures of the new movie.

The entirety of this normal range and the R2151 positional error lie in the already certified cones of radius $.091$ and spatial balls of radius $.000671$. Therefore the actual new map and its actual continuous normal satisfy at every time and material point
$$
 n\cdot WF-.3308\,n\cdot Wn>.11476,\qquad W=\operatorname{diag}(1,1,.12).
$$
Already the projection of $F$ along the orbits of $\exp(uW)$ is a local diffeomorphism to the ordinary sphere. Compactness makes it a covering and the simple connectivity of the target makes it one-sheeted. This proves whole-time embedding independently of an all-time curvature estimate. The chosen sign is outward on the resulting embedded sphere.

## Exact remaining tube test

Put $k_t=\max_{p,i}|\kappa_i(F_t,p)|$. At each time
$$
 \min\{\operatorname{reach}(F_t),.3308\}
 =\min\{1/k_t,.3308\}.
$$
Indeed for any $r\le.3308$ and $k_t\le1/r$, every offset $F_t+s n$ at $|s|<r$ is regular and has the positive weighted support just established. Its flow projection is again a one-sheeted cover. Along a fixed orbit the level coordinate is strictly increasing in $s$ by the positive normal component of the flow. The disjoint embedded levels give unique nearest points throughout the open $r$-tube. This argument allows equality at the boundary radius. Conversely the secant characterization of reach, on approaching any material point along a normal-curvature direction, bounds reach above by the reciprocal of the largest absolute principal curvature. This proves the identity. [R2034](R2034-a-convex-full-jet-test-for-the-moving-normal-tube.md)

Since $D'_0<3.30795$, the whole-time geometric threshold would follow from $k_t\le1/.3308$ throughout. A discrete curvature maximum cannot settle that remaining local condition. The ordinary embedding, signed support, two macroscopic displacements, and elimination of a smaller nonlocal tube obstruction are full-domain results for the exact locked movie.

## Reproduction

The [complete tangent workflow](https://github.com/Rogerhu12/math-research-public/blob/2e89c3d3c74cb27eb967758492a061b69950a0f8/.github/workflows/larger-6b811939-fine-sphere-immersion.yml) reads the exact basis and source-state checksums of R2151. [Public run 48871963080](https://github.com/Rogerhu12/math-research-public/actions/runs/48871963080), job 150290555808, artifact 16568435316. ZIP SHA-256 e7852ea634e94a8addd082802f4afa09dfd298aaca57f345e1bf3ba5a621689f. Result JSON SHA-256 331f1c2096ca64939cfc4c897830c3967494a0b2f7840172a1a23426a87ba8fb.
