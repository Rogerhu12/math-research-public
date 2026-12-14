# Physical transport of the five-sphere differences and integrability

[Run 49225692381](https://github.com/Rogerhu12/math-research-public/actions/runs/49225692381), job 151437435154, [script](https://github.com/Rogerhu12/math-research-public/blob/d0e1374da7dc7f5932e64e29f00342723d156c79/topics/visible-flex-new-mechanism/scripts/r940_transport_the_true_sixteen_level_pose_changes_across_the_original_continuous_motion.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/d0e1374da7dc7f5932e64e29f00342723d156c79/.github/workflows/angular-projection-at-seventeen-spheres.yml). The pinned sources include the eight archives of the [142-piece motion](../results/R940-the-entire-fixed-middle-motion-is-within-106-ppm-including-all-56-cubics-at-96-ppm.md) and two for the [sixteen-level five positions](../results/R940-all-five-sixteen-level-spheres-pass-one-ppm-on-the-whole-material-domain.md). The transient inputs for the five positions are 16602995023 and 16693264218 with inner SHA-256 hashes 5942790f92722618220befc2fcbd3d9fac09b523be2e8bd3d369476e1827768a and cf80568159958aa2f18aeebb2bb4ac0f736d21a25fe82d5809617f6c932f3858. SHA-256 of the ordered position coefficients 29721ed93cafa207dc1d386a7cc285de194bb1a10fbe7e062ab9fd74d5e39dd1.

## Comparing the two sets of material maps

Write $X_t$ for the old motion with time in link units. Its positions $X_0,X_{55},X_{71}$ correspond to the three material labels $0,9,18$. Use the actual sixteen-level positions $Y_0,Y_9,Y_{18}$ with the same labels. The pointwise test metric in this run is **the induced metric of $Y_{18}$**. The certified common comparison of the five poses is a separate tensor. The positions can therefore have sampled errors above 1 ppm in this test while passing the original one-ppm criterion.

| Label | Old error, ppm | New error, ppm | Maximum shift | Maximum derivative shift |
|---:|---:|---:|---:|---:|
| 0 | 848372 | 1.876 | .071378 | .401027 |
| 9 | 848540 | 1.884 | .058481 | .369636 |
| 18 | 848482 | below .000001 | .050463 | .368698 |

These are large changes of differential center. The old waist gaps $.896486,.512928,0$ change to $.896452,.533686,0$.

## Transport and recovery

Between adjacent anchors $i,j$, use weights $w_i,w_j$ from the old waist gap by linear interpolation, clipped to $[0,1]$. Let $D_i$ denote the actual difference between a new anchor and its corresponding old position. Form the orthonormal frame $B_X$ by Gram-Schmidt on the two physical derivatives in meridian and angular order, followed by the cross product. The world-coordinate interpolation and the virtual differential field are
$$
 W=X_t+\sum_i w_iD_i,\qquad
 U=dX_t+\sum_i w_iB_{X_t}B_{X_i}^\top dD_i .
$$
Here the anchor subscript $i$ on $X_i$ stands for the old position of that label. The virtual differential need not be integrable. Recover true positions $W+H$ by a fixed linear least-squares fit for $dH$ to $U-dW$ with a squared second derivative penalty of weight $\ell^2$. Use the third radial control mesh, 64 angular spline intervals and the three smooth polar coefficients. The fit uses 180 angular intervals per quadrant and two radial offsets. Recheck with 480 angular intervals and four radial offsets, using the 102 original radial spans. Time samples are spaced by half a link. At an anchor the transported minus world-coordinate difference vanishes. The shared linear solve extends continuously between all samples and across the two anchor intervals. Reflection with the exchange of axes gives the other half of the sphere motion. All quantities in the table except the virtual column come from the two jets of actual positions.

| Link range | Virtual ppm | World ppm | Recovered ppm, $\ell=.001$ | Recovered ppm, $\ell=.014$ | Focal product at $\ell=.014$ |
|---|---:|---:|---:|---:|---:|
| 0 to 55 | 7055.19 | 34175.18 | 34193.20 | 29240.26 | 1.7050 |
| 55 to 71 | 4782.64 | 50488.86 | 12697.95 | 11446.61 | 2.0410 |

The focal factor uses $.298654$. The worst derivative discrepancies between recovered and virtual fields for $\ell=.014$ are $.01582$ and $.01362$. Both the virtual error and the integrability cost are substantial. These samples give no tube or common-metric certificate for the interpolated positions.


## Exact anchor metric as a virtual field

[Run 49226089560](https://github.com/Rogerhu12/math-research-public/actions/runs/49226089560), job 151438744495, [script](https://github.com/Rogerhu12/math-research-public/blob/4d794509a0577e264d6c3cbf7d912ee223ac9fa8/topics/visible-flex-new-mechanism/scripts/r940_an_exact_virtual_metric_and_a_physical_recovery_of_the_sixteen_level_interpolation.py), arguments 25 75 87 110 126 139. The same ten geometry archives were verified. SHA-256 of the ordered coefficients 193925c36aed5b5ac0b066753535fcc43626e4fed072b9efcdfce863e8282b7d.

Orthonormalize the two columns of $U$ wherever they have rank two. Multiply that frame by the upper triangular positive diagonal factor whose Gram is $\sum_i w_i Y_i^*e$. The resulting virtual field has exactly this last Gram. Each of the five actual anchor metrics is within one ppm of the same comparison metric by the prior certificate. So is their convex combination. This gives a prescription for a pointwise field, with no assertion of integrability. For the numerical table we still measure everything against the actual $Y_{18}$, so the virtual numbers need not be below one.

Recover a true position as above with $\ell=.014$, fitting at 176 angular intervals per quadrant and two radial offsets. On each selected pose improve the actual Cartesian coefficients through up to five successive linearizations of strain and focal inequalities and a line search on the actual fields. Check at 480 angular intervals and four radial offsets. The latter independent step does not enforce continuity in time. At link 55 the anchor itself is included to measure drift under this optimization.

| Link | Virtual ppm | First physical recovery ppm | Last physical ppm | Last focal product |
|---:|---:|---:|---:|---:|
| 12.5 | 1.860 | 9222.54 | 1298.65 | 1.02777 |
| 37.5 | 1.819 | 26171.98 | 22199.93 | 1.19480 |
| 43.5 | 1.819 | 26724.31 | 24528.65 | 1.21429 |
| 55 | 1.884 | 1.885 | 4.408 | .99579 |
| 63 | .921 | 9402.72 | 4024.05 | 1.02437 |
| 69.5 | .194 | 3799.22 | 826.83 | 1.02740 |

The correction at link 55 reduced RMS but spoiled the peak. It should be discarded at that anchor. Every final peak in this table occurs on $v=.12645$. The next trial tests the radial resolution there against the actual sixteen-level knots.


## Extra control knots near the common peak

[Run 49226626265](https://github.com/Rogerhu12/math-research-public/actions/runs/49226626265), job 151440473830, [script](https://github.com/Rogerhu12/math-research-public/blob/225e7210368a269ed7143053b14d80ecb4a28d00/topics/visible-flex-new-mechanism/scripts/r940_material_resolution_of_the_actual_five_anchor_recovery_near_the_compressed_parallel.py), arguments 25 75 87 126 139. Coefficient SHA-256 0d9b6900725c76f040e205525044bff750ba59c4cfd77d95c0e9a553a79e5557. Use 145 radial spans including original sixteen-level knots in three bands and 56 angular control intervals. Fit with 144 angular intervals and two radial offsets, check on 384 intervals and four offsets. The smaller singular value in the native scaled coordinates has sampled minimum .44756 on the original middle around $v=.189$ and .38019 on the new middle around $v=.19631$. At $.12695$ the minimum of this value across the angle is .69880 on the old middle and .68771 on the new one.

After seven attempted steps the sampled peaks at the five times in order are 3821.73, 22972.17, 26059.35, 6183.53 and 1185.83 ppm. The first three occur at $.0902055$, the next two at $.0578635$ and $.0655$. Each focal product exceeds 1.02. The earlier common peak moves when the radial mesh changes. More radial sites by themselves have not repaired the strain and curvature violations.

## Infinitesimal velocity at the actual static inputs

[Run 49226937075](https://github.com/Rogerhu12/math-research-public/actions/runs/49226937075), job 151441476500, [script](https://github.com/Rogerhu12/math-research-public/blob/2029429bff2008c39908699d982917566ef9418d/topics/visible-flex-new-mechanism/scripts/r940_the_actual_five_pose_tangent_cost_and_a_sixth_order_cartesian_prediction.py), same archives and 145-span mesh as above, no further arguments. The ordered coefficient SHA-256 is 55b2817b1d20f2eb6c532a165b1e2f446e8c8053a66b519cfeba0327536274a2. The prior [direct continuation trial on the middle pose](./R940-conformal-material-gauges-and-curvature-controlled-continuous-spheres.md) used 96 angular freedom intervals and refused its first $.0005$ target after backtracking.

Here treat each of $Y_0,Y_9,Y_{18}$ separately with its own true tensor and fit a unit rate of the physical waist gap. Use all 56 angular control intervals and the three additional polar coefficients. Write $X_0=Y_i$ and $X_1,\ldots,X_6$ for the coefficients of a polynomial in a physical increment $h$. At these three anchors the signs of the first gap coefficient are respectively $-1,-1,+1$, and all higher gap coefficients are zero. With $J$ the linearized Gram operator and $S$ the derivative regularizer, solve with $J^TJ+\mu S$. For order $j\ge2$ use the normal-equation right side
$$
 -J^\top \sum_{k=1}^{j-1} (dX_k)^\top dX_{j-k},
$$
then project to the imposed zero gap with the same factor. All derivatives here use the initial orthonormal frame of that particular anchor. The first-order row uses the constrained regularized least-squares solution at the specified rate.

On the independent spatial grid form all twelve nonconstant coefficients $G_j$ of the physical Gram polynomial. The conservative sampled step $h_*$ solves $\sum_{j=1}^{12}h_*^j\max_{\rm grid}\|G_j\|=10^{-6}$. It bounds the sampled Gram error along the whole step. The focal test in the last column is at its end only.

| Label | $\mu$ | Peak first strain per unit | Peak first derivative norm | $10^6 h_*$ | Focal product at $h_*$ |
|---|---:|---:|---:|---:|---:|
| 0 | $10^{-4}$ | .09442 | 11.44 | 10.58 | .9970 |
| 0 | $10^{-6}$ | .03200 | 40.16 | 29.30 | 1.0234 |
| 0 | $10^{-8}$ | .03500 | 126.62 | 22.61 | 1.1386 |
| 9 | $10^{-4}$ | .02744 | 9.95 | 35.53 | .9975 |
| 9 | $10^{-6}$ | .00906 | 15.41 | 93.50 | 1.0331 |
| 9 | $10^{-8}$ | .01454 | 28.35 | 58.16 | 1.0727 |
| 18 | $10^{-4}$ | .01601 | 8.61 | 58.38 | .9858 |
| 18 | $10^{-6}$ | .01704 | 17.42 | 54.23 | .9858 |
| 18 | $10^{-8}$ | .02365 | 28.84 | 38.38 | .9858 |

The lower linearized RMS objective can produce large derivatives. The endpoint and label 9 already cross the focal bound on several small sampled steps. This is a test of particular directions in three different metrics. It gives no lower bound for a general infinitesimal motion and no continuous connection between anchors.


## Unit rate with active linear principal constraints

[Run 49227421755](https://github.com/Rogerhu12/math-research-public/actions/runs/49227421755), job 151443058566, [script](https://github.com/Rogerhu12/math-research-public/blob/5639bfe24ce1df251d1183f85d738552a0b32acc/topics/visible-flex-new-mechanism/scripts/r940_active_linear_principal_constraints_at_unit_physical_waist_rate.py), same archives and 145-span mesh. The ordered coefficient SHA-256 is 045e75257fd774aaf6413b507a063ff7ec52013878e96a3a4ef1e517e778a11f.

Keep the first marker rate fixed in every new step. For a sparse factor $A$ of the regularized normal equations with the additional focal rows, let $m$ be the linear mark and $v=A^{-1}m/(m^TA^{-1}m)$. Use the constrained response $A^{-1}f-vm^TA^{-1}f$ both in the active stress solve and in recursive orders two through six. Select the active principal directions on a 252 by three-offset grid, taking twelve exchanges in the marker nullspace. The independent grid uses 480 angular intervals and five radial offsets. The notation for the conservative sampled step is that of the preceding section.

| Label | $\mu$ | Focal row square weight | First strain per unit | $10^6h_*$ | Focal product at $h_*$ |
|---|---:|---:|---:|---:|---:|
| 0 | $10^{-5}$ | 1 | .017798 | 51.97 | .99845 |
| 0 | $10^{-6}$ | 9 | .022016 | 42.94 | .99666 |
| 9 | $10^{-5}$ | 1 | .004058 | 168.48 | .99550 |
| 9 | $10^{-6}$ | 9 | .004161 | 152.41 | .99545 |
| 18 | $10^{-5}$ | 1 | .004021 | 185.41 | .98584 |
| 18 | $10^{-6}$ | 9 | .004101 | 195.70 | 1.00300 |

The first strain peaks fall, particularly at the two interior anchors. The last trial has a failing focal test. Even the improved local steps are small relative to the distance to the next anchor. No common-target continuation is inferred.
