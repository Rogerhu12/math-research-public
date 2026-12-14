# Moving the thirty-three physical nodes and recovering the common comparison on the entire sphere

## The price of the full corrected motion

[Source](https://github.com/Rogerhu12/math-research-public/blob/6f9b0ffe8ae0885341b4eb7e204db55f1374ba89/topics/visible-flex-new-mechanism/scripts/r940_eliminate_the_free_symmetric_target_at_every_label_of_the_certified_sixteen_quartics.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/6f9b0ffe8ae0885341b4eb7e204db55f1374ba89/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49273325872](https://github.com/Rogerhu12/math-research-public/actions/runs/49273325872). Archive 16744320527 SHA-256 52b9622ad83bcd91041cbff02136d156e4568bdc6bd610408e63071f664829d8, motion-and-metric.npz SHA-256 73dce387dc394dfd875a7cf52e77d5032fd50887883282446096a64695d61ed4.

Use the [certified closed spheres](../results/R940-six-cardinal-corrections-give-the-whole-tenth-diameter-tube-and-preserve-the-central-metric-on-the-physical-quartics.md) from the true thirteen-level positions. Restore all midpoint, quarter-node, endpoint and compact fields, including the last six cardinal corrections. The eight independent quartic pieces have 33 consecutive distinct time nodes, from the symmetric center to the highly elongated end. The other half is obtained by exchange. The independent-side order of the principal knots is $18,16,14,11,9,6,4,2,0$. In the following calculations the reference $g_0$ for whitening is the same uncorrected central first form used for the previous estimate of 360 ppm.

At a fixed material point write each tested relative error in ppm in the form $E_i=\left(\begin{smallmatrix}a_i+x_i& y_i\\y_i&a_i-x_i\end{smallmatrix}\right)$, $v_i=(x_i,y_i)$. Include the exchanged entries with the sign change in the mixed component. For an additive comparison correction with traceless part $u$ the optimal scalar shift is $(P-N)/2$, and the worst operator norm after that shift is $(P+N)/2$, where
$$
 P=\max_i(a_i+|v_i-u|),\qquad N=\max_i(-a_i+|v_i-u|).
$$
This is the same plane problem as in the original static-position evaluator, here allowing all of the time values and the reflected material values together. Central ellipsoid cuts in $u$ produce trial tensors $H$. At an active pair $i,j$ for $P,N$, respectively, $(a_i-a_j+|v_i-v_j|)/2$ bounds the additive optimum below by the triangle inequality. The following numbers are numerical diagnostics. The fourth column is the largest such additive value tested. The fifth is the observed maximum after recentering divided by $1-10^{-6}\max\|H\|$. The latter division accounts conservatively for the change of reference to $g_0^{1/2}(I+10^{-6}H)g_0^{1/2}$ in the chosen orthonormal coordinates.

| Radial by angular sites | Times per piece | Original peak | Pair half-difference | Recentered estimate |
|---|---|---:|---:|---:|
| 198 by 241 | 17 equidistant | 297.560 | 249.589 | 249.642 |
| 198 by 241 | 27 Bernstein tensors | 362.496 | 291.138 | 291.199 |
| 396 by 322 | 17 equidistant | 293.503 | 255.216 | 255.276 |
| 396 by 322 | 27 Bernstein tensors | 362.566 | 308.518 | 308.591 |

The 27 tensors come from expressing each degree-eight Gram matrix in the Bernstein basis separately on three equal subintervals. Their contact prices refer to the controls, which may lie outside the actual range. The recorded archive contains the last sampled correction. On the finer actual-time grid the largest pair found was at $v=.15645,\ \theta=109\pi/642$, sector 2 at $13/16$ and sector 7 at $7/16$. At $90676$ of $127512$ tested labels the chosen comparison had a residual above 150 ppm. A spatially localized adjustment at one time or a change only in the central comparison leaves extensive residuals in this calculation. The fit therefore opens the center, the elongated end and every other physical time node. No sampled check here supersedes the earlier full-domain interval proof.

## Moving every independent position

The added displacements are cubic Cartesian spline maps of the whole sphere, with polar height and quadratic terms. At node zero the maps are exchange symmetric. All other independent nodes are free of this extra symmetry. All three coordinate reflections are retained. The incident coefficients of the equatorial mark difference are fixed, and the height increment at the pole is also fixed. Each off-node position uses the five Lagrange weights on its actual time piece. Every step recomputes the pointwise comparisons for the changed motion.

**Active-direction fit.** [Source](https://github.com/Rogerhu12/math-research-public/blob/a796f06e6710a1fea3fd007a61a5c561d53f05f3/topics/visible-flex-new-mechanism/scripts/r940_joint_changes_of_all_thirty_three_independent_quartic_nodes_with_pointwise_metric_elimination.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/a796f06e6710a1fea3fd007a61a5c561d53f05f3/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49273775586](https://github.com/Rogerhu12/math-research-public/actions/runs/49273775586). Archive 16744137984 SHA-256 c8c02cfed6e8a4edbccb5d7e9439054a8eb3ef0a8bd368e76536904c684db22b, motion-and-metric.npz SHA-256 c3317f692ffa600eafe9682c303ae6ae65150cd642909595bfca78f0c0dd37cd.

The points with large error supply the true most expensive tested direction at each active time. Couple the corresponding five shape derivatives to a single three-component comparison variable shared by every occurrence of that label, with the prescribed sign change under exchange. Mirror-axis zero constraints are automatic in the pose fields. The comparison is recomputed after solving the linearized step. Include both signs in selecting the absolute extremal focal value and its directional derivative. Regularize separately at every node by the metric linearization and first and second derivatives. The four updates were accepted with factors $.55,.28,.14,.03$. The fitted grid went from $251.273$ to $214.131$ ppm, with final focal sample $.998697$. On an independent 396 by 256 grid with 21 times per piece, the initial and final estimates were $251.372$ and $243.421$ ppm. The latter has focal sample $1.000376$ at $s=7.9,\ v=.01375,\ \theta=1.55231637$.

**All-label fit.** [Source](https://github.com/Rogerhu12/math-research-public/blob/4968f31ed8744c8872b10fdb05fe34ef75dfb4d3/topics/visible-flex-new-mechanism/scripts/r940_full_label_forces_at_true_times_on_every_independent_quartic_position_and_the_recovered_metric.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/4968f31ed8744c8872b10fdb05fe34ef75dfb4d3/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49274149099](https://github.com/Rogerhu12/math-research-public/actions/runs/49274149099). Archive 16743954139 SHA-256 25ab63618df268630be848cbe97ec7de50b3102338a0d0d85d49f5af7460c205, motion-and-metric.npz SHA-256 48088f54f8909eeba998e25a202e45ae11e3e2a09548233bc66b5f3ac8bcaeda.

Accumulate the complete signed temporal residual force at every node. For time weights $l_{si}$ and pointwise scalar weights $w_s$, the right side uses $-\sum_s l_{si}w_s(E_s-H)$ while the diagonal regularized solves use metric weights $\sum_s l_{si}^2w_s$ and the node Jacobian. Add the active focal derivatives at actual interior times before moving each field. In the force computation $H$ starts between the pointwise minimax estimate and the exchange-symmetric average. The acceptance criterion always recomputes the minimax estimate. Four of eight proposals moved. On the independent 396 by 250 grid with 21 times per piece, the peak changed from $255.732$ to $242.066$ ppm, while the root-mean-square Frobenius error changed from $102.592$ to $83.029$ ppm. The final focal sample was $1.007995$ at $s=7.55,\ v=.023,\ \theta=.01261684$. In both runs the mark difference was $.8964881274$, with sampled initial circumradius about $1.49319$. The larger grid loses the required focal margin in both fits.

## Temporal and spatial scales in the original corrected input

[Source](https://github.com/Rogerhu12/math-research-public/blob/8050ad3501a677984f302516983f63a4a862fb00/topics/visible-flex-new-mechanism/scripts/r940_time_and_longitude_frequencies_of_the_metric_pressure_on_all_sixteen_corrected_physical_pieces.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/8050ad3501a677984f302516983f63a4a862fb00/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49274679459](https://github.com/Rogerhu12/math-research-public/actions/runs/49274679459). Archive 16743228954 SHA-256 20343c4264841b5b4dcd18516a1cc1ab961abaae9a3dd7c9729e0271c0809015, motion-and-metric.npz SHA-256 0c8c44016bdd398dc733edcb3d8f62f809ee0d6ebc4febd4bc0e1bcea2d6820f.

Take the original six-field correction in addition to the five archives. Subtract a *single* arithmetic comparison averaged over all eight pieces using 17 time Lobatto sites with both endpoints half weighted, averaged again with the exchange. Use a type I cosine transform in time, the same transform on the diagonal entries in angle, and a type I sine transform on the mixed entry over 384 subdivisions of the quadrant. The time and cosine endpoint coefficients have half weight in the energy by discrete orthogonality. The script additionally multiplies its energy quantity T by $.5$. Consequently the following Frobenius RMS values use $\sqrt2$ times the raw printed amplitudes. They are in ppm with equal weights over the original 198 radial sample levels within each listed band. Each angular tail includes its named index.

| Sector | Latitude $v$ | Total | Time mode 5 | Angle ≥40 | Angle ≥80 | Angle ≥128 | Angle ≥200 |
|---|---|---:|---:|---:|---:|---:|---:|
| 2 | 0 to .07 | 77.57 | 11.37 | 33.45 | 17.94 | 8.46 | 2.37 |
| 2 | .07 to .25 | 88.99 | 11.33 | 32.20 | 17.34 | 7.33 | 2.15 |
| 2 | .25 to .50 | 47.11 | 2.98 | 8.05 | 2.93 | 1.17 | .38 |
| 2 | .50 to 1 | 12.45 | .05 | .94 | .70 | .50 | .08 |
| 7 | 0 to .07 | 121.10 | 17.13 | 37.97 | 20.24 | 5.40 | 2.00 |
| 7 | .07 to .25 | 139.29 | 17.96 | 32.99 | 16.01 | 5.51 | 1.89 |
| 7 | .25 to .50 | 128.60 | 8.91 | 10.41 | 3.43 | 1.24 | .36 |
| 7 | .50 to 1 | 79.78 | .81 | .98 | .50 | .33 | .08 |

This measures the actual residuals, with the same 198-level spatial input throughout. In particular appreciable energy above angular order 80 persists near the waist, while at high latitude sector 7 has a large lower-frequency component. A correction of just a few low angular harmonics is a poor model of the full force. The table does not bound the response to a change in the immersions.
