# Six more complete disks against the three-clock metric

The [script](../scripts/r940_transport_the_actual_correction_fields_with_the_spline_knots_and_solve_six_fixed_tensor_times.py) and [parameters](../computations/20261211-three-unchanged-material-tensors-and-six-additional-whole-disk-time-fields.json) for run 48708055498 start from the [three full disks](./2026-12-11-an-unrestricted-common-full-material-tensor-on-the-analytic-oval-at-three-times.md) with SHA-256 3fc37f9da27f09cfd09ce909bf6e3c510ed27fd722b8cac734bcbf5de39981c8. Their arithmetic mean pullback **at the same material labels** defines the comparison metric kept fixed in this experiment. To use an angular basis following the waist, translate the 28 angular knots per half period by $0,7,14$ sites at these clocks. Wrap horizontal coefficients with a minus sign and vertical with a plus sign. Use angle addition to transport the remaining pole quadratic (the sine term contributes to the difference of the cosine-square and sine-square coefficients). This preserves the three maps up to numerical errors. Test again at six intermediate eighths and eight odd sixteenths. For stages 1 and 2 move all three physical coordinates at each of the six additional eighths, charging the whitened strain against the fixed mean. Evaluate the other times by cubic interpolation in the moving basis.

| stage | max original three | max six more | max odd sixteenths |
|---|---:|---:|---:|
|0|.021740|.518546|.443712|
|1|.021740|.114082|.276728|
|2|.021740|.108373|.268533|

Rounded up finite spectral errors. The direct solves improve the six new placements, but the full metric obtained from just the original three has not yielded a useful continuum. The losses at 1/4 and 3/4 in particular have not been removed by following the waist in the basis. This is a failure of this construction with this comparison tensor, not a lower bound on other tensors or placements.

SHA-256 of `frames-j.npz` in order:

- 0c64dc6f8e6f7bc25f1b8bcc3f308be751fe31c923ed83a293e58f5acf89f62f
- 94ec7b6db6071a67f0fdc85599dfd19966be63482a5f643d62b63040e3248745
- 89062a17355c0d549f1d3937a9574cf6b2db7581908e7a66fb7d39a29af8bd2d
