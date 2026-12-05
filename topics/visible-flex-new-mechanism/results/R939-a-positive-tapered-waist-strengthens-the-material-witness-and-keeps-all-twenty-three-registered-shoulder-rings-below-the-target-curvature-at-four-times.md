# A tapered positive curvature radius improves the marked motion and the measured bending of the complete shoulder

**已证明新腰的等周长、严格正曲率半径和材料位移下界，已计算同一初始度量在四个时刻的整肩六迹。** Use the [radially repaired initial sphere](R939-a-compact-radial-expansion-removes-the-positive-gauss-curvature-next-to-the-native-waist-and-preserves-a-certified-thick-initial-sphere.md) and its actual material tensor. The measured shoulder ends at native ring 23. Its material radial length in the original parameter is about $.09657545$.

Let $2\pi P$ denote the true length of the initial waist, $r=31/100$, and $a=(a_0,\ldots,a_d)$ a nonzero vector of positive integers. For horizontal outward normal angle $\phi$, prescribe the terminal curvature radius
\[
 \rho(\phi)=r+(P-r)\frac{\left|\sum_{j=0}^{d}a_j e^{2ij\phi}\right|^2}{\sum_{j=0}^{d}a_j^2}.
\]
Its mean is $P$, and its only nonconstant modes are even. Inverting $h+h''=\rho$ on those modes gives a unique centrally symmetric support function. Equivalently, integration of $\rho(-\sin\phi,\cos\phi)$ closes the curve, since its first harmonic vanishes. The lower bound $\rho\ge r$ gives strict convexity. Interpolate the original and terminal support functions linearly and identify their latitudes by true arclength. The cylindrical waist then carries the same material metric at every time. The largest value of the normalized squared polynomial is $(\sum a_j)^2/\sum a_j^2$, attained at zero. Its first cosine coefficient divided by two is $\sum_{j<d}a_j a_{j+1}/\sum_j a_j^2$.

The program enclosed the positions at 192 original material labels on each new terminal waist. It inverted the integrated trigonometric arclength using the certified derivative floor $r$ and outward Arb arithmetic. The weighted Procrustes lower bound includes translation, rotation and reflection in three-dimensional space. For six actual tapers the resulting material displacement bounds were:

| Integer coefficients in order | Certified lower bound for $\delta_{\rm mat}$ | Working-grid maximum positive shoulder curvature |
|---|---:|---:|
| $2,4,6,7,6,4,2$ | $.91993680$ | $3.03164$ |
| $3,6,8,9,8,6,3$ | $.92066946$ | $3.13307$ |
| $1,2,3,4,3,2,1$ | $.91656666$ | $2.96047$ |
| $3,4,5,5,5,4,3$ | $.91360826$ | $3.38955$ |
| $2,5,8,10,8,5,2$ | $.91757105$ | $2.85493$ |
| $1,2,4,5,6,5,4,2,1$ | $.92308387$ | $3.53245$ |

The initial diameter satisfies $D_0<2.962799032$, hence $.3D_0<.888840$. The strict lower bounds above continue to apply when the rest of the surface retains these marked waist points.

For $a=(1,2,3,4,3,2,1)$ the relative Gauss–Codazzi solve used 1,920 angular unknowns. The actual Cartesian two-jet was reconstructed by an angular primitive and radial quintic Hermite interpolation. The separate evaluation grid had $236$ radial positions and $977$ shifted angles. Its two signed curvature extrema and maximum absolute relative Gram eigenvalue error included **all 23 native rings**.

| Time | Maximum metric error in ppm | Signed curvature extrema |
|---:|---:|---:|
| $1/4$ | $.364$ | $[-3.22648,2.50005]$ |
| $1/2$ | $.549$ | $[-3.22581,1.73819]$ |
| $3/4$ | $.571$ | $[-3.22581,2.27233]$ |
| $1$ | $.578$ | $[-3.22581,2.95968]$ |

At terminal time the 640-angle solve had maximum relative error $3.841$ ppm on its evaluation grid, and the finer solve had $.578$ ppm on its separate layout. Each layout uses the same reference, terminal taper and time. These two evaluations record numerical refinement. Continuous curvature and reach of the moving shoulder and estimates between the four times remain open.

With both the former marked screw caps still in their old poses, endpoint-turn charges at radii $0,6,12,18,23$ exceeded the available length ceilings. Even after adjusting two horizontal translations and one yaw, the maximum sampled excess remained $.04542$ or less, with a positive value above $.04540$ at ring 23. Thus the available certificate for the initial sphere and the sub-ppm data on the shoulder leave a physical boundary matching problem for the cap and the free annulus.

Run 47568219764, job 145824774924, took 52.863 seconds. Artifact 15953281938 contains the eleven control fields and the five finer independent two-jets (282,416,235 bytes, SHA-256 `82bb7f59aa0d75306378f4e287dca6d9c43edb43fd8b4a90756b697051165b60`). [Spectral factors, directed material marks and shoulder development](../scripts/r939_taper_the_positive_spectral_factors_of_the_moving_equal_perimeter_waist_before_propagating_the_complete_repaired_shoulder_metric.py)

## Releasing all eleven cap parameters on the same four moving shoulders

A single new endpoint pose produced positive sampled margins on both hard-part layouts at each quarter time. The cap retains intrinsic radius $S=1.10$ and material cut $.83$. Its terminal pole is $(.13137078752,-.01182611359,1.05474136379)$, with shape parameters $h=.87925520533$ and pitch $.00406517650$. The complete eleven parameters and their time interpolation are in the receipt. The original initial material, the positive waist factor and all four saved shoulder solutions are the same as above.

The binding test at terminal time compares an initial surface-path length ceiling to the terminal shoulder-to-cap displacement including the required turns at both hard tangent planes. The two endpoint layouts gave margins $.00158184406$ and $.00146011436$. On the second layout the corresponding margins at times $1/4,1/2,3/4$ were $.04418529,.050141,.06176$. At terminal time the waist distance test had slack $.007671$, and the smallest of the six ordered rolling-ball tests between the sampled hard sets had slack $.025022$. Both layouts participated in the cap search. A second layout here checks different locations and does not constitute a holdout from pose selection.

The final registered upper shoulder rim and cap rim have paired chord lengths $.5988468$ to $.8655311$. The angles between their signed normals span $37.58$ to $78.63$ degrees. These are boundary data for constructing the free annulus. The positive margins do not furnish that annulus or a continuous reach certificate.

Run 47568801944, job 145826604928, used ten accepted physical pose changes and 18.919 scientific seconds. Artifact 15952483833 is 7,001 bytes with SHA-256 `f6a32da2b4e5a25d1da44b585ea9a7c24256318e764a5ad75c8d4758fa67c9bf`. The full summary has SHA-256 `3f6efc18f25b6bebbf75696cec3f7fa864a43a1e7209cc0ba2a04d6184cb0a6c`. [Eleven-parameter cap and both orders of the normal-ball tests](../scripts/r939_refit_the_eleven_actual_screw_cap_parameters_against_every_saved_tapered_shoulder_front_and_both_normal_ball_orders_at_four_times.py)
