# Seven direct world tori in harmonic material coordinates

We sample the world positions of the balanced parallel at the inverse of the [certified uniformizing chart](R940-a-globally-invertible-harmonic-registration-changes-both-endpoint-motion-witnesses-and-the-full-spectrum-of-the-balanced-parallel.md). At every knot and midpoint we remove a translation, fit a periodic $77\times87$ cardinal quintic in both variables and round its Cartesian control vectors to denominator $2^{34}$. Nonnegative two-knot time interpolation of the new controls defines the physical sections. The time-dependent material translation acts outside this interpolation. These are new exact definitions with their own area, diameter and endpoint positions.

For the fixed positive reference tensor $g=LL^T$ and the actual two tangents $T$ as the rows of a matrix, let $Z=L^{-1}T$. The desired row-isometric frame is $L(ZZ^T)^{-1/2}Z$. Integrating the difference of this frame and $T$ by a periodic elliptic solve yields a single three-dimensional displacement rather than independently selected tangent vectors. The screened biharmonic regularizers use length scales .022 and .045 in the parameter torus. All trial world controls are rounded anew to the same denominator. This integral projection does not guarantee that the new induced metric will be closer.

Each input's diameter upper bound comes from the convex hull of its initial controls, with a conservative integer grid rounding allowance. For the unperturbed reconstruction $D_0\le11173901/4194304$. Each endpoint orthogonal-component witness is reevaluated in the actual dyadic spline with directed arithmetic. A separate true terminal chord is compared to the full initial diameter upper bound. Numbers in the first three numeric columns below are strict lower bounds for that trial. Geometry and spectral values in the last three columns are independent finite evaluations.

| Length scale, step | Proper motion / $D_0$ | Improper motion / $D_0$ | Absolute image gap | Full spectral interval | Focal | Ordered ball |
|---|---:|---:|---:|---|---:|---:|
| Base | .32397461 | .35963070 | .08801740 | .505794 to 1.498338 | .999894 | .997334 |
| .022, 8/256 | .32366695 | .35938293 | .08889908 | .502967 to 1.499371 | 1.002131 | 1.000413 |
| .022, 24/256 | .32300718 | .35883559 | .09044178 | .495816 to 1.502090 | 1.007979 | 1.006757 |
| .022, 48/256 | .32203956 | .35803301 | .09275243 | .485210 to 1.506217 | 1.051196 | 1.047711 |
| .045, 12/256 | .32352729 | .35915761 | .08915313 | .501873 to 1.500906 | 1.002989 | 1.001043 |
| .045, 40/256 | .32244033 | .35800201 | .09154652 | .490977 to 1.507656 | 1.027864 | 1.021011 |
| .045, 72/256 | .32123002 | .35671047 | .09427907 | .478710 to 1.519173 | 1.080696 | 1.068043 |

The six integrated steps raise the independent focal and ball prices beyond one. The base clears that particular sampled test, with little margin. The measured base area range is about 15.0921 to 15.3061, so registration alone cannot be assumed to equalize the metric. All seven candidates already retain strictly positive unmarked motion and large signed material motion, leaving room to release both physical endpoints. Continuous reach, the full common metric and its refinement remain open.

[World controls, finite physical corrections and interval endpoint witnesses](../scripts/r940_rebuild_the_whole_balanced_torus_in_its_certified_harmonic_material_coordinates_and_integrate_actual_periodic_metric_corrections_at_every_phase.py), blob f37ad95bf1f05ed0fd9832ce40c91bde2730c58c. Native 48315133729, job 148342390669, artifact 16291741209, 96,305,068 bytes, SHA-256 3a5168abfe2189602bae60a61414495c03a3881fa9ba7586d0208f03b75c0d41. The artifact stores the new integer world controls and both actual displacement families.
