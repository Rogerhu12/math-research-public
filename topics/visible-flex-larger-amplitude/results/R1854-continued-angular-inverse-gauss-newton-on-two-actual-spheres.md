# R1854. Two continued angular inverse solves on their actual fixed spheres

## Inputs

Words 0 and 2 retain the completed 38 and 48 steps of R1824 and start from its saved physical control arrays. Each retains its own Gaussian profile, its full matrix $S$, its actual target $g$, the original polar construction and the same time and space bases. They differ from the strict $b=.004$ mother of R1808. That pair's thickness, diameter, noncongruence and balancing certificates cannot be transferred. The literal matrices here are

~~~
0 [[.0015863322090805849, 0, .0004000000000009522],
   [0, .0015863036171469545, 0],
   [8.728036424331791e-10, 0, .0027510188048325904]]
2 [[.001035708349351427, 0, .0004000000000000726],
   [0, .0010356799457086052, 0],
   [2.4118119850011104e-10, -2.2996714437364517e-19, .0011643305471909253]]
~~~

The parent files material-arc-metric.npz are in run 48735693759 at 2cd3d404f9ba0d8ffedb7b4b0886a1626fc8ee5a.

| Word | Artifact | NPZ bytes | NPZ SHA256 |
|---|---|---|---|
| 0 | 16496404260 | 1681863 | bc5b4e9a3f77654aa101cc937c201c2445e00e359de6e9a3692aa8e44566df63 |
| 2 | 16496762166 | 4220551 | 3853773d20b313c75724eaaed5f9af8d776952b1f42a6314ba932e6d3a377ec8 |

## Differential and control convention

For the raw latitude $(H,z)$ put $h=|H_q|$, $\sigma=(g_{qq}-z_q^2)^{1/2}$, $c=\int\sigma/\int h$. The world position is $(cH(\eta),z(q))$, with
$c\int_0^\eta h=\int_0^q\sigma$.
The residual differentiates this inverse integral at its converged root, including $c$ and the motion of $\eta$. The integrals use Fourier interpolation on fixed grids. Exact angular preservation refers to the continuous inverse with positive speeds. Numerical primitives are checked separately.

For either of the remaining normalized errors $r$ the least-squares row is
$r\sqrt{1+4a/(4+a)}$ with $a=(r/.0025)^2$.
At each time and latitude the linearized row factors through the two raw spline jets, value and meridional derivative. If $K_0,K_1$ are their Jacobian blocks, the coefficient diagonal contracts $K_0^2,2K_0K_1,K_1^2$ with the corresponding products of meridian basis columns and squared temporal columns. Angular coefficients are already included in the two blocks. This gives the diagonal before the small positive numerical floor. The adjoint reverses the same tensor contractions.

LSMR uses at most 220 iterations per trial, diagonal scaling, adaptive damping and a physical trial rescaling using .04 for position and .12 for relative first derivatives. On the initial state the relative centered directional errors at increments $10^{-5},10^{-6},10^{-7}$ were respectively

| Word | First | Second | Third | Adjoint relative gap |
|---|---|---|---|---|
| 0 | 2.12411e-5 | 2.12430e-7 | 1.20951e-8 | 1.61903e-15 |
| 2 | 1.43719e-5 | 1.43755e-7 | 3.00169e-8 | 3.48576e-15 |

Eight separate coordinate columns per word passed the diagonal check. These are derivatives with respect to controls. In the central region the inherited intermediate base uses spatial central differences at .00031 for $F_x,F_{xx}$. The two time endpoints use the actual endpoint jets. The independent grids below still use that base convention. See R1858 for differences of the original parent positions themselves.

## Complete allocations and independent readings

The fixed raw angular counts are 97 and 129. The training dimensions in time, meridian, test angle and quadrature are $(14,33,53,195)$ and $(14,33,67,259)$. The separate checks use $(54,73,103,293)$ and $(54,73,127,389)$, with shifted angles, additional times and meridians through $|x|=14$. These are array sizes. A near duplicate of half-time is retained by floating-point uniqueness. The error columns use the initial $E,\sqrt{EG},G$ as denominators. The last column is the sampled maximum absolute principal curvature.

| Word | Accepted | max E error | max mixed error | max G error | C |
|---|---|---|---|---|---|
| 0 | 0 | 0.005606533775808442 | 0.010395276614207988 | 9.826361946352336e-12 | 2.975428666026536 |
| 0 | 6 | 0.006945240886469084 | 0.009028309448516965 | 1.0245027048938482e-11 | 2.9633479519294283 |
| 0 | 12 | 0.006797910665665596 | 0.008989784953147839 | 1.2380430014502508e-11 | 2.976055763541236 |
| 0 | 18 | 0.006860274829095903 | 0.008969742963608602 | 1.6032841720914348e-11 | 3.0273053625377893 |
| 0 | 24 | 0.006867743568388485 | 0.008974272021409333 | 1.6380452549924485e-11 | 3.031055292682746 |
| 2 | 0 | 0.008307787956350787 | 0.012281020268981722 | 2.0539125955565396e-12 | 3.1242361834472803 |
| 2 | 6 | 0.01168726909039619 | 0.01375762195982318 | 5.6350479837874445e-12 | 3.234256461328303 |
| 2 | 12 | 0.013185161416602975 | 0.01399654627650152 | 8.106404436603043e-12 | 3.2440506071561086 |
| 2 | 18 | 0.013547127056090957 | 0.013797590769522954 | 1.0758505197827617e-11 | 3.243414512689042 |
| 2 | 24 | 0.013775798860365063 | 0.013457898489003249 | 1.5296208744075557e-11 | 3.3284000001954723 |

The first objective decreased from 3.87269053606921e-6 to 3.1636581100791092e-6 and its independent two-row RMS changed from .001361638627847211 to .0012494760981829201. The second decreased from 4.684687862965719e-6 to 3.565846151680653e-6 with RMS .0015184336077577255 to .0014204802969073449. The worst independent meridional errors grew. At half-time the final first two errors reach .00271929/.00332244 and .00275821/.00450122 respectively. Neither final movie passes. These finite results establish neither a uniform reach bound nor a positive lower bound on all future approximations.

## Failures, resumption and reproducibility

The original workflow is .github/workflows/larger-6b811939-angular-normalized-gauss-newton.yml. Its three immutable triggers and NEW_SOURCE Git blobs identify the exact initial, corrected and continued producers.

| Run | Trigger | Source package |
|---|---|---|
| 48739375926 | c1fe546b7c237a4cf09793b2919632057683b561 | 138b1f07451ea8297cfe12f3baf0b7785000a20c |
| 48740283040 | 03d067239cf0b448eeaf673bfa413a75d14cb076 | 180755fe2ccb2c082622c6d600557548f07b030b |
| 48742522816 | 9e860531048525d55242c817d3216f9eaba7779c | 4f9aa9475d2fcf045bf5abb9886f249b67386d84 |

The first run failed before fitting when converting a sparse angular basis to a dense JAX array. The repair converts three sparse bases only in the new operator. Word 0 then accepted all 24 steps. Word 2 accepted 17 and exhausted 18 trials for step 18. Even the last trial improved the loss but had training curvature 3.01678722 above the optional 3.015 cutoff. The initial training restrictions of curvature below 3.015 and support above .33134 were exploratory. They did not certify the validation grid or the physical tube.

The restart verified the original 48-step parent, the same full $S$, angular count, fixed sample count and both knot arrays. The actual 17-step checkpoint has 90044 bytes and SHA256 454fbc82a256b4b8979d3f05f2dda936e096fe43bec690c285d45b988f76cf95. Its saved damping .08239249066094448, controls, full earlier history and checks were restored. Only the seven outstanding accepted steps were run. They keep the trust rescaling, positive slack and converged inverse requirements and report geometry without the two optional cutoffs. No failed iterate was promoted to a solution.

| Run | Word | Job | Artifact | ZIP bytes | ZIP SHA256 |
|---|---|---|---|---|---|
| 48739375926 | 0 | 149827547748 | 16497518434 | 4476 | e0ca5f4b567dd6614ee3befce3fdf36de25fd4cf50e8e01928719d22596b253c |
| 48739375926 | 2 | 149827548067 | 16497599153 | 4476 | e0ca5f4b567dd6614ee3befce3fdf36de25fd4cf50e8e01928719d22596b253c |
| 48740283040 | 0 | 149830562323 | 16499550502 | 130765 | 286491d5aff785691d6561aba9eba9721c3d3f647ce5a15658a2e105b57fe24e |
| 48740283040 | 2 | 149830561743 | 16499287491 | 101654 | 62aa48c6d6ade25c77dfc93e040b47d207c9fd0c6c91ccecd1df8be05b6ca35e |
| 48742522816 | 2 | 149837992500 | 16498769638 | 217515 | 522b120b5992b2db3f6e639fd96ac29c2ef118cbd184466b16434bd2db89ff70 |

The completed arc-gn-metric.npz files have 47453 and 90607 bytes. Their SHA256 values in order are 9a589b8cdc1f785add06c8167eee2d5795f7f9434ce04ef152c7337331497bfb and 92e41fefe5021ee139c9542068cc9c0afd5bba9c1f315e435c1707df0ae7cff3. Each subsequent computation on these controls must retain all 24 new accepted steps.

The [corrected producer](../scripts/r1854/arc_gauss_newton.py) and its [two exact source variants](../scripts/r1854/restore.py) preserve the Python changes. With the original R1824 material_arc_metric.py, use python restore.py original, corrected or resume and redirect stdout into the separate run directory. The resume package also includes the original independent starting readings. Its manifest and pinned run inputs are in the corresponding immutable workflow. Do not re-run an already completed optimization to recover a missing diagnostic.
