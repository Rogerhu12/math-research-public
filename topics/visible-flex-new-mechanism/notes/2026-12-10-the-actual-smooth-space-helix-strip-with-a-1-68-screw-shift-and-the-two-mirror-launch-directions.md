# Actual space screw strips, numerical evidence

Run 48643204300 with [the smooth frame and strip](../scripts/r940_build_the_exactly_closed_smooth_alternating_space_helix_and_sample_the_actual_two_sided_flat_strip.py) and [finite parameters](../computations/20261210-real-alternating-screw-waist-and-normal-collar-with-four-moving-marks.json). See the [limiting frame](../results/R940-four-alternating-helices-give-a-smooth-space-waist-with-an-exact-flat-screw-strip-and-a-large-four-mark-displacement.md) and the [pole estimate](../results/R940-the-second-volume-moment-separates-the-two-images-of-a-swept-screw-patch-without-a-rigidity-assumption-on-either-lid.md). The taper has four continuous derivatives at its joins, sufficient for the collar. Here the half-width is .001, flight 1.68 and comparison ball radius .290. The mark column uses the two-pole bound conditional on poles at least 1.32 apart. The launch column is the lowest vertical component of the upward meridian on 1024 waist positions.

|transition length|frequency|mark|launch|focal upper estimate|sampled minimum normal radius|
|--|--|--:|--:|--:|--:|
|0.03|1.5707963|0.8718962|0.016663|0.701912|0.497024|
|0.03|1.5710000|0.8720634|0.016378|0.702003|0.496960|
|0.075|1.5707963|0.8711596|0.041692|0.666747|0.496884|
|0.075|1.5850000|0.8828086|0.021988|0.672716|0.492446|
|0.12|1.5707963|0.8697285|0.066805|0.659369|0.496625|
|0.12|1.6100000|0.9018218|0.013026|0.675373|0.484642|
|0.151|1.5707963|0.8683072|0.084182|0.657494|0.496378|
|0.151|1.6100000|0.9004162|0.030880|0.673509|0.484388|

The last column takes the smaller value over both signs of the contact inequality on five strips of 2048 labels each, omitting squared distances below 1e−9. It is a search on those labels. The focal column instead uses the analytic upper bound on strip curvature from the extrema of the taper derivative and the fitted parameters. Across all eight retained frames, the neighboring off-center screw tests have maximum displacement discrepancy below 4.5e−16 at 77 times.

The first full cap trial uses width .12 with frequency π/2. The limit's .872 lower bound does not apply at that finite width. Its measured .86972848 only allows diameter 2.89909494. With width .12 and frequency 1.61 the measured bound rises to .90182177 at the cost of a much smaller vertical component. The reversed-torsion construction makes a different trade by changing this component substantially.

The generated physical-strip.json has SHA256 592b07b49a9c9af24c721411a99070280d7910992ef12a75bc503238fc748a86 and contains the individual SHA256 values for all eight generated strips. In particular alternating-helix-0.12-0.npz and alternating-helix-0.12-1.npz have SHA256 778ee5e28a4d98119e3ca37702f831bf52aafd26804763c9869a1a8565357139 and a379524605803d13396d0999a81f43f4cd136a7d262f5325f9a5ad18625f40b2. Neither complete cap nor full-surface reach follows from these data.
