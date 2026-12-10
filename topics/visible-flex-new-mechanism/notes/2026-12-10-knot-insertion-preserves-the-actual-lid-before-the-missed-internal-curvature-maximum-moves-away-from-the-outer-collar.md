# The missed focal extremum moves into the disk

Run 48622932464, [physical insertion and coupled solve](../scripts/r940_insert_physical_spline_directions_at_the_interior_focal_maximum_and_refit_the_joined_signed_disk.py), [settings](../computations/20261210-actual-inserted-knot-meridian-at-the-missed-inner-maximum-on-the-jointly-moved-waist.json). Retain the [actual low-error shoulder](2026-12-10-the-literal-closed-meridian-has-sub-7e-9-shoulder-error-but-the-physical-cap-alone-misses-the-metric-and-focus.md) in full. Insert five radial and six angular knots into the disk. Before any optimization the separate projection check found maximum position discrepancy 1.083e−15 and maximum discrepancy in the derivatives through order two 1.665e−11. There are 6154 physical coefficients and 28 other unknowns including the constrained radial law.

|stage|working Gram|independent Gram|working focal|independent focal|
|--|--:|--:|--:|--:|
|entry on the added sites|.08835689| |1.02053485| |
|32 steps|.11479712|.11495267|.99131838|1.15986834|
|42 more|.08964444|.08975027|.98453527|1.01193541|

The first independent miss was at (.99815490,.18150404). Its coordinates went into the next step. The independent 485030-site test then placed the new maximum at (.26842303,.46164303), far inside the cap. Minimum area .92941782, flow .13468939, radius 1.4686712. Since the spectral maximum is above the starting one and the focal maximum still exceeds unity, retain the original meridian as well. The independent test includes the earlier missed sites. It is a lower bound on the sampled defect and does not bound the whole tube.

Artifact 16444023180, inserted-real-meridian-1.npz SHA256 2b7582b7669d817f80b7af70f9c5e76d32abff1bd772a542b5816342b5313735.
