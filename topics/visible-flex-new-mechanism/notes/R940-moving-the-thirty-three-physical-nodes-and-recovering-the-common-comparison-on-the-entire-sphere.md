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
