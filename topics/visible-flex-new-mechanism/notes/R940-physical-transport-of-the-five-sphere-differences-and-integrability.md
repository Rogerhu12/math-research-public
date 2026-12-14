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
