# A cubic physical correction and a full material angular tensor

The [script](../scripts/r940_couple_the_true_material_fourier_tensor_to_a_global_cubic_family_of_physical_caps.py) and [parameters](../computations/20261211-shared-material-harmonics-with-cubic-physical-positions-at-nine-clocks.json) for run 48711556538 start from the [actual affine-time polar caps](./R940-affine-time-physical-fields-and-two-spectral-hinges-on-the-whole-oval-cap.md) with input SHA-256 93cd01aa772133e825a1ddad28f10f584e9fa9cb56096e23aafdd489a7e235e2. Use the physical angular spline basis moving with the waist, with the degree-five compact support and half-turn signs. Each new coefficient is one cubic polynomial of time. Keep the literal moving entrance lift. The common tensor is represented at **fixed material longitude** by four Fourier frequencies and a shared quintic meridional basis, in the seed's fixed diagonal comparison frame. Thus it can have both nonradial diagonal entries and a mixed entry. At each step form the actual physical derivative blocks at nine times and accumulate their full normal matrices on the four control-time vectors. There is a single tensor vector. Check also all odd sixteenths.

| stage | largest relative strain | scaled focal | initial sampled radius | smallest sampled opposite-center distance |
|---|---:|---:|---:|---:|
|0|.032487|1.096601|1.479742|.59198053|
|1|.028065|1.180514|1.479464|.59196623|

The determinant of the comparison tensor in the seed frame is at least .96231981 and .92174744 on the respective finite tests. The maximum initial radius only uses $t=0$. Later radii reach about 1.57253 and do not by themselves violate the initial-diameter convention. Principal curvature and opposite-center failures remain. The largest final strain is near the initial radial coordinate .0039306 and material longitude .4609375 in the script's period-eight coordinate. The largest focal value is at $t=1$, radial coordinate .985, longitude .2353515625. Several intermediate clocks have excess focal curvature as well.

Both assembled objective gradients agree with independent centered directional differences to below $1.7\cdot10^{-7}$ in absolute value (second test derivative approximately $-2278.84$). The physical coefficients and the tensor all changed in this experiment. The final pole quadratic has one negative diagonal coefficient. Any exact common smooth metric would in particular require its Gaussian curvature to match at the same marked pole. The target angular corrections used here vanish cubically at the pole, so its second metric jet stays fixed by the seed radial profile. Enforcing that condition in the new physical steps can remove a spurious pole freedom in the approximate search.

The `harmonics-j.npz` hashes, in order, are

- 46fa1ba9aab693e0ce44acd2686a20a910edf096f77632a127e7632627b21e47
- d8887130977e34f8f58cc22bb2cdea154ac78fba834146756f57561fc0c63d62
