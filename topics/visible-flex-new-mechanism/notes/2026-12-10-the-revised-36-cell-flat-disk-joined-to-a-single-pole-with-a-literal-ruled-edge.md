# A single-mirror extension of the 36-cell amended disk

Numerical evidence. Use the [script](../scripts/r940_complete_the_non_symmetric_ruled_euclidean_disk_to_a_C2_cartesian_pole_in_a_single_metric.py) and [parameters](../computations/20261210-actual-asymmetric-rolled-disk-and-a-single-mirror-to-the-pole.json) for run 48656276156. The weight and curvature data are those of the revised_tip_fan_input with half-smoothing width $10^{-5}$. The directrix angle uses the exact quintic-step primitive. Its position integral is evaluated by 12-node Gauss quadrature on each smooth interval. The exterior only mirrors the axial coordinate. For radial fraction $y$ the starting radius in the disk coordinates is
$$
 3.88+\frac{L}{u}\frac{y}{(1+(y/.047)^3)^{1/3}},\qquad L=2.15,\qquad u=.25.
$$
This has the physical outward first and second radial data of the ruled disk after the scale factor $u$. A quintic switch replaces the narrow transitions after leaving the boundary, preserving the complete two-jet of this input. There are no angular Fourier seam derivatives. The additional position controls and the scalar circle and meridian laws vanish through second order at both ends. The terminal pole uses Cartesian Taylor data.

All reported distances include scaling by .25. The reach goal in these units is .2437. The target diameter in fitting is 2.4354. The independent tests cover 187223 chart sites and additionally compare full positions in the two mirror signs, with both signed tangent balls.

|stage|spectral peak|focal ratio|maximum diameter|exterior contact radius|cross radius|original disk radius from balls|
|--|--:|--:|--:|--:|--:|--:|
|0|.87102046|1.511644|2.446100|.173914|.221720|.250125|
|1|.83600703|1.269907|2.446214|.191803|.224386|.250125|

In the last pass the spectral and focal peaks share a radial fraction .270114, with distinct angular coordinates 1.25065 and 1.45378 in period eight. The pole height is 1.54092 in the shifted frame and both fitted pole curvatures are negative. Continuing this particular radial search cannot settle the problem, by the [subtracted-sector bound](../results/R940-subtracting-the-two-circle-equations-before-integration-rules-out-the-revised-short-rolled-disk.md). The physical data of the rolled patch remain usable for an exterior changing with time and a common nonradial metric.

The SHA-256 values of rolled-physical-chart-0.npz and rolled-physical-chart-1.npz are 3e70d70e16517f031029a1abb8aa03aa76476dfec88a595685a960f9818a52c9 and b68008a20c11b98bbba6e6cfcb0402656c611e9eabb9a7787393b960de8d3f5a.
