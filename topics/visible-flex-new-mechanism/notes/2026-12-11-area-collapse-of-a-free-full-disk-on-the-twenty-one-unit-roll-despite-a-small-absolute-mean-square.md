# Area collapse in the unweighted physical disk fit

Use the [oblique material collar](../results/R940-an-oblique-seam-and-the-eliminated-common-target-on-the-moving-half-turn-disks.md) with the [decaying full circular modes](../results/R940-a-regular-polar-lift-with-modewise-decay-of-the-real-seam-and-free-physical-pole-data.md). The [script](../scripts/r940_jointly_solve_the_regular_opposite_disk_of_the_actual_even_moving_ribbon.py) and [parameters](../computations/20261211-one-regular-polar-disk-on-the-actual-rotating-rolling-band.json) for run 48683144568 take half-24.json with SHA-256 4fe7204922d9d6eb5df916d79464aa07313517a6ea7f2efe44628948fbbcaff9. This uses the actual 337-phase parent, not the subsequent interval-corrected roots. The rim samples use 4,096 angles. There are 92 free scalar basis functions for each of the three coordinates at each of five signed phases. A second disk is supplied by the physical half turn. The common symmetric matrix at each site is the time mean of the three Gram components. The objective includes the phase-centered Frobenius loss, a soft area floor and a curvature hinge in eight directions. The independent spatial grid has 5,841 sites per phase.

|fit|absolute component RMS|maximum relative spectral error|maximum focal ratio|least scaled area density|
|---|---:|---:|---:|---:|
|0|0.6871108300332954|1.357594591888799|4.304431972543706|0.4617615202491613|
|1|0.02969699255892551|3.235705298339022|798771.1231738441|0.0029009621195125236|
|2|0.027365080863093375|3.514310429587776|161402.00713300807|0.0033511352969431436|

The two fitted stages lower the unweighted residual at the expense of almost singular physical derivatives. The curvature penalty in the tangent direction scales with the squared speed and is ineffective near collapse. The two directional derivative checks of the complete loss were 24.482714 versus 24.482709 and 1.074165 versus 1.074165. Checking four intermediate phases with cubic coefficient interpolation against the **unchanged** last five-phase target gives relative error 1.91706 and minimum area density .00169468. The sampled initial diameter at stage two is 11.59328, outside the budget for the established marked lower bound. These are real failures of this fit.

Reducing the boundary sample count to 2,048 with unchanged coefficients changes the largest positional component by .000291 or less on the check grid, but changes the three second-derivative columns by maxima of about 3.04, 1.49, 3.03. Thus there is also a significant boundary-resolution issue for any contact or focal conclusion based on the finite lift. The unoptimized disk already has focal peak 4.3044. The numerical results do not exclude other disk data, charts or controls.

The physical outputs one-disk-0.npz through one-disk-2.npz have SHA-256 in order

- fb5b067e69200a04740ee396653e2abcb4b5666b3ed97660727158fb099a84e3
- 6228e451c0c02b34cb461a7ca8ffe132435286cad684274c69a8084f0e3ec118
- 14c02f6e449c8043b5928ddb1b762ee6e17435492ccece026e374b2d16cd8b13
