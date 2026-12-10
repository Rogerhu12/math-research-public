# Changing two interior material functions of the nonmirror coaxial lid

Numerical evidence. Use the [script](../scripts/r940_free_the_meridional_rate_and_shear_in_the_nonmirror_material_disk_while_changing_the_whole_physical_lift.py) and [parameters](../computations/20261210-two-interior-material-fields-in-the-full-centered-nonmirror-disk.json) for run 48631468179. Recover the saved physical pole, the 2D physical layer and the radial density, then vary all of them along with a cubic log speed and shear. The meridian factor is $L\exp v$ and the angular one-form is $Jd\phi+Lw\,dy$. For the physical derivatives $S=X_y/L$, $T=X_\phi/J$, the two columns for the comparison are $(S-wT)\exp(-v),T$. Thus a large unnormalized derivative is not by itself a failure of the actual spectral test. Coordinate changes alone cannot repair physical curvature. The fit has 4668 unknowns. The first independent test of 770048 sites gives spectral maximum .09963808 and focal ratio 1.02631377. In the next step the training mesh missed a log speed just beyond the numerical search cap .62. The checking program stopped after saving the second chart.

Use the [script](../scripts/r940_preserve_the_saved_radial_chart_for_an_independent_sweep_and_stabilize_meridional_length_in_the_actual_disk.py) and [parameters](../computations/20261210-follow-the-computed-material-map-with-the-independent-radial-check-and-a-bounded-cost.json) for run 48644148660 to restore that chart unchanged, separate the search guard from the independent evaluation, and then take 45 and 60 more steps with a penalty on both interior functions. The first row below is the previously interrupted check.

|stage|sites|relative spectral maximum|focal ratio|meridian length|speed range|max shear|
|--|--:|--:|--:|--:|--|--:|
|0|770048|0.09283157|1.02169147|2.04717636|0.847160 to 1.859620|0.0211040|
|1|776192|0.09200600|1.09743449|2.04626555|0.745103 to 2.150774|0.0258016|
|2|782336|0.07905597|0.99398332|2.04535577|0.608032 to 2.619348|0.0532729|

On the last mesh the spectral peak lies at (.91978374,5.77951230), while the focal maximum is at (.70765,4.31508796). The normalized area is at least .94080 there and over the other checking sites. The center-to-rim length changes by less than .002 even though the coordinate scale $L$ changes from 1.75460 to 1.53825. On that final position ignoring both functions gives a peak of 6.09271. A new fit has to control the physical layer around the spectral peak and the variation of the actual metric. These are not refinements at frozen metric. The full normal tube is not verified.

Saved array SHA-256 values in order

- Gauge a9f519ee338fcd1b5945b011346219ddda79b8a8f21f74a842d5a3330892c85b, d4a05b21b22c337f21b91144ef4315529aeb05adc57566f4fa12a42a4b124806
- Unlocked d39bd4b49a19568e9e0eaf4454718d56c4f85b2f9a4027b5bf5dd3a80f56abc1, 038b415952acc7aea6e3d0ee4ed4ea9855c6ef1bf0421db3ee745b432302af9e.
