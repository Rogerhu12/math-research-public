# Analytic global jet derivatives on the physical support

The [script](../scripts/r940_analytic_pole_and_waist_derivatives_for_the_complete_physical_support_equations.py) and [parameters](../computations/20261211-complex-directional-geometry-and-analytic-stretch-on-the-elliptic-sphere.json) for run 48713095686 start from stage 1 of [the released pole and waist fit](./R940-a-shared-elliptic-pole-and-free-gap-preserving-curvature-spectrum-in-the-horizontal-sphere.md) with hash 0a658292217c18a0843949a83e72b7215477c1ea3ffd05b716c56663bc7831b3. Evaluate the shape and inverse-chart jets holomorphically in the 16 real global parameters, using the analytic arctangent on the first quadrant. Evaluate the profile variation by its exact chain rule at the real label. In the strain and shape excesses, freeze each base eigenvector and differentiate its Rayleigh quotient, followed by the exact smooth excess derivative. All physical spline derivatives remain those of the original sparse operator.

The two finite five-clock tests give the following maxima.

| stage | relative strain | scaled focal | scaled normal-height derivative | initial radius |
|---|---:|---:|---:|---:|
|0|.029624|.952627|.958340|1.480154|
|1|.031213|.999363|.999363|1.482715|

The full centered-difference directional tests give relative discrepancies $1.75\cdot10^{-6}$ and $3.21\cdot10^{-6}$, and largest absolute discrepancies .00718 and .05120. The new analytic dense block therefore removes a numerical source of error without producing a useful improvement of the physical maximum. The result does not justify an impossibility statement. The actual shapes must be changed further or the common equations parameterized differently.

The `stable-support-j.npz` hashes, in order, are

- a2e5914aa6f418d2554f6e3cff1fab3fced2454d07a36deb739006feaab92311
- 6809bcd42fbc3bb6278a833c29abb9744c299d9b5ef49019cc1a568d9b50580b
