# The physical rays of the first full 4.24 cap system do not close

Use [this boundary](./2026-12-10-a-new-radius-424-seat-through-the-complete-ramp-and-opposite-signed-full-rim-donors.md), [the shape and position solver](../scripts/r940_balance_the_entire_positive_curvature_disk_on_the_new_424_port_and_develop_its_physical_rays.py) and [the fixed discretization settings](../computations/20261210-new-protected-424-waist-and-positive-disk.json). This stage seeks a metric, not refinement at a frozen solution. Actual output from 48547878543 artifact 16406947289, ZIP SHA256 4c684d844114f1545d8636b9ab75673860a4e31ba5df5707298f80e6926bbffd. The full 4096-row input is return-4096.json (a235829eb1dbbd18f264dd991486d855b4669ae94a8a66c9116ab11faa4acb55). Each level inherits the previous accepted field; only the first row is reset to actual rim values. At each nonlinear step the positive Gaussian curvature is shared by the whole ring. Nonlinear residuals, including both Codazzi equations, both radial equations, focal penalty and the truncated pole restriction, are repriced after damping. Directional tests of the assembled Jacobian had relative norm error below 5.73e-11.

|quarter angular, radial|accepted|weighted rms before to after|independent Codazzi rms|entry interpolation error|spatial peak Gram error|minimum oriented area ratio|predicted pole scatter|
|---|---:|---:|---:|---:|---:|---:|---:|
|24,88|32|.72620 to .23552|2.52782|.42556|113032.1|−142.54|.48344|
|48,144|28|.82257 to .22356|1.05655|.56198|12257.0|−67.22|.50271|
|88,224|24|.39455 to .22546|.84321|.27666|9758.7|−51.67|.53981|

The final independent pointwise Codazzi peak is 17.7713 at conformal depth .01146563, angle .4106085. Even positive knot values of K interpolate down to −.03133. The apparent terminal angular tensor mismatch .000391 does not fix this. Integrating the spatial frame with both angular variations from the actual position and its own periodic interpolant, the final truncated radius is .026998 but the ray forecasts X+LV differ from their mean by as much as .53981. All three reconstructed strips reverse orientation. No physical cap from this trial should be installed.

Retain actual-424-physical-ring-88-224.npz (eeb5eed45d742a589c83a80af73412bf1af82f215a28741c7ace3c84d8ed1152) with its parent, for comparison at adapted angles. A new solve must resolve the fast rim transition, prevent negative interpolated curvature and enforce actual closure. These results are not an obstruction for other positive disks.
