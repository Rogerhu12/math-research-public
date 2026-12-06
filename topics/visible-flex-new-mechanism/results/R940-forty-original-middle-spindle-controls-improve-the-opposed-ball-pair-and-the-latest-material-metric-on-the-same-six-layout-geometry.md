# Spatial changes at the original middle shoulder under six material and six closed-mesh tests

Run 47654532988, job 146097803862, changed the amplitudes of forty previously installed middle-shoulder primitives. All forty multipliers remained in ([-1,1]). They multiply the original fields before the subsequent spatial maps and retain the original time supports. The extra height was zero. Five new local linear models produced four accepted nonlinear steps. The computation took 338.028921010 seconds.

| Finite measurement on the same physical object | Before | After |
|---|---:|---:|
| Maximum over the retained short-chord witnesses | 3.2504084021 | 3.0869627053 |
| Largest inverse radius, negative ordered normal | 3.5406616027 | 3.5406616027 |
| Largest inverse radius, positive ordered normal | 3.7478893955 | 3.7125376258 |
| Positive ordered-ball penetration at radius .356055 | .00113120813 | .00105424105 |
| Largest absolute principal curvature on 92,310 bare points | 3.7651655600 | 3.7651421724 |
| Latest two material relative metric peaks | .2496274834 / .2507775710 | .2495828132 / .2507274570 |

The relative metric uses the actual initial metric of the size-bounded 47568014074 immersion. The two bare area quadratures ended at relative errors (-46.8869) and (-40.7047) ppm. Across six labeled closed meshes, the finite spectral ratios ended between 1.00320028 and 1.00575235. None of those numbers is a continuous bound.

The physical coefficient masks cover 39,770 bare points; the six labeled material sets contributed 193, 353, 192, 348, 185 and 338 affected points. The six closed meshes contributed 458, 750, 454, 740, 440 and 720. Earlier inverse computations at the same points were reused. The four original extreme rolling contacts were included on both the source and target sides. Every accepted step was then tested on the entire retained oriented point cloud, with independently recomputed focal, area, marked metric, piecewise-linear area and closed spectral measurements. One curvature proposal produced no improvement after exact composition and was rejected at every trial amplitude. In the last chord proposal three trial amplitudes increased a marked curvature beyond its prescribed window. The accepted fraction was .13.

The [driver](../scripts/r940_refit_the_earlier_spindle_coefficients_on_all_six_middle_materials_with_the_complete_bare_surface_and_closed_meshes.py) has blob `8e28900afcb68fde9e4a8b6a6c4ab5f345f5cb5e`. The input is [the forty-control configuration](../computations/registered-forty-middle-physical-controls-with-the-original-solver-and-oriented-rolling-feet-20261206.json). Artifact 15990231875, 129057186 bytes, SHA-256 `81f68d60ba9155bfdb3a439dc5842803a0d367511550aeeb4ad9cee40a7dda4e`, contains the accepted coefficient array, six material two-jet tables, the complete bare table, six closed spectral outputs, all new model proposals and both extreme ordered rolling pairs. The unrepaired large negative and positive principal curvatures still obstruct the desired thickness on this object.
