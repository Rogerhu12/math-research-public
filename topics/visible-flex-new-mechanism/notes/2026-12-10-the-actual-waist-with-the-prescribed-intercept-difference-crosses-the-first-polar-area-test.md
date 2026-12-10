# Moving a real terminal mouth across zero polar-height margin

Start with [the preceding control](2026-12-10-changing-the-actual-waist-and-both-waves-together-recovers-most-of-the-polar-height-area-gap.md) and use [this continuation](../scripts/r940_change_the_taper_and_the_planar_waist_further_with_both_exact_quarter_degree_and_unit_slice_tests.py) with [these inputs](../computations/20261210-continued-height-closure-of-the-two-true-waist-bands.json). Twenty-seven function-evaluation budget on the 1024 mesh, the same physical controls at 2048 and 4096. This uses actual time-of-flight, reintegrating the spatial and Weingarten equations at each trial. For the charge checks we now also sweep the two actual quadrant polygons independently of the optimization charges. The potential ceiling here is 1.47.

|angles|first focal ratio|last focal ratio|height gap|negative vertical test distance|horizontal failure found|
|---:|---:|---:|---:|---:|---|
|1024|0.96242279|0.95827281|0.04405749|3.79840e-7|no|
|2048|0.96254349|0.95826695|0.04707246|7.47760e-8|no|
|4096|0.96259354|0.95826587|0.04782484|1.45414e-8|no|

The whole vertical polygon has index two at (1,0), nearest vertex distance .42203595 at 4096. The detected negative quarter lobe is near (.24595913,0) and recedes toward the closure segment on refinement; it is not an exclusion of the true trace. At 4096 the two simultaneous slice margins including the entry branch are .30273080 and .18815310; the separate tilt margins .29288556 and .07301007. The planar price −5.13431693 becomes +.04782484 by the actual shoulder, with support 3.69474184, horizontal moments 2.04557893 and 1.63198113 and translation area 4.48791908. This does not pay any extra height required by positive thickness.

Radial peak 1.445990 or less on these sampled front and tail nodes at 4096. Waist intercepts 1.417380536 and .532380536, scale 1.0539757938; terminal J=1.0706453589 and slope .1467070783. Run 48599794115, archive 16429044796, achieved-physical-4096.npz SHA256 6c033e4eb81cdcdbbe7c10cd0030581fcba6f8f334d1b78dc58a18035f7092f3. No actual cap or nonlocal rolling certificate follows from these finite tests.
