# Both physical screw strips propagated to a signed pole

Numerical evidence. Shell uses the [script](../scripts/r940_join_the_alternating_flat_screw_strip_to_two_true_poles_and_solve_the_signed_closed_metric_in_physical_positions.py) and [parameters](../computations/20261210-entire-helical-sphere-with-an-inward-and-an-outward-meridian-at-the-two-mirrors.json) for run 48643236154. Switch uses the [script](../scripts/r940_reverse_the_space_waist_torsion_before_the_axes_and_lift_the_actual_signed_caps_on_the_same_screw.py) and [parameters](../computations/20261210-change-both-meridian-tangents-using-the-two-real-torsion-reversals-at-each-axis.json) for run 48643403795. Start from the position and full two-jet of each true strip. Couple the other half by the spatial symmetry. The discrete fit changes all three Cartesian coordinates, the radial scale function and the circle length function. The independent tests have 139929 sites in the meridional and angular chart.

The second strip changes the sign of the torsion before the axes. Its smoothed frame has c=.6096798663, pitch parameter 1.883231463, frame closure residual below 1.64e−15 and vertical launch component .65733912. The material mark estimate .803430216 sets the diameter allowance 2.67810072. This allowance is not an observed diameter of a successful sphere.

|shape and stage|independent spectral peak|focal ratio|pole height|two sampled contact radii|
|--|--:|--:|--:|--:|
|Shell 0|0.73730218|1.25321156|1.43255468|0.2781571, 0.2882251|
|Shell 1|0.74494561|1.12152272|1.42054598|0.2743678, 0.2715335|
|Switch 0|0.72620539|1.32150702|1.31537228|0.2552319, 0.2555068|
|Switch 1|0.74141214|1.16650406|1.31135901|0.2475818, 0.1760251|

The SHA-256 values of the saved charts in stage order are

- Shell e6ca7e6d4728a9175ba137bed46dc74367ef8938aee683a058db1764517eede7 and 30e6ed4b6d4d83cfabb2459c9a737e2aab99292d750968d667a80893bde1822e
- Switch 37b84a937245642ce2ef9c6502f6b5e7fdff83dbee08c46914035ba080b0a574 and 5ba4dfb867b3084d16d117779693180d317a79d5d77af94cadf819bd7e10bfaa.

The exit toward the pole is still expensive. The final largest spectral errors occur at (.336125,.957520) and (.299072,.910645), whereas the final focal maxima occur at (.169872,.177246) and (.241760,0). Both local and two-point tests fail. The second radial path lifts the low tangent but does not produce a common metric.
